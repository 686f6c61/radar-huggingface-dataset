# cowWhySo/prompt-injection-guard-small-mlx

## Resumen

Prompt Injection Guard (small, 141M) en formato MLX es un clasificador de texto derivado de Horizon-Labs/prompt-injection-guard-small, portado a la librería MLX para su ejecución en Apple Silicon. Su función es detectar intentos de prompt injection y jailbreak tanto en mensajes de usuario como en contenido no confiable que un agente de IA lee durante su operación: páginas web, correos electrónicos, documentos o salidas de herramientas. Devuelve una probabilidad de inyección que el sistema anfitrión puede usar para bloquear, aislar o marcar la entrada antes de pasarla al modelo generativo.

El modelo base está construido sobre la arquitectura ModernBERT, un transformer encoder bidireccional con atención alterna (atención completa cada tres capas y ventana local en el resto) y posiciones rotatorias. Con 140.642.306 parámetros totales y un repo de 0,3 GB en float16, es lo bastante pequeño para ejecutarse en un portátil con chip de Apple sin GPU dedicada, lo que lo hace útil como capa de guardia de baja latencia en pipelines de agentes.

Este port es no oficial: lo publica el usuario cowWhySo, no Horizon Labs, y no añade entrenamiento nuevo. Su relevancia radica en que permite desplegar el clasificador original en entornos Apple Silicon con MLX, con latencias de milisegundos y una fidelidad numérica casi exacta respecto al modelo en PyTorch float32, según las pruebas incluidas en el repositorio. La licencia es Apache-2.0, igual que la del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional, atención alterna completa/local) |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 2.048 tokens con stride 512 para texto largo; sin tamaño fijo de entrada |
| Tipos de cuantizacion | float16 (pesos publicados), 8-bit y 4-bit cuantizados en carga; float32 y bfloat16 soportados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16) + código MLX en Python (`mlx_modernbert.py`) |

## Arquitectura y entrenamiento

El modelo es un ModernBertForSequenceClassification portado a MLX. La arquitectura replica la del original: atención completa en cada tercera capa y atención bidireccional con ventana local (distancia 64 o menor) en las restantes, con máscara de padding. Las posiciones se implementan con RoPE mediante `mx.fast.rope` (rotate-half) y la atención con `mx.fast.scaled_dot_product_attention`. La feed-forward es GeGLU con GELU exacta, seguida de mean pooling sobre los tokens reales, cabeza de predicción y clasificador. Los valores de máscara se fijan a -1e4 para mantener la finitud en float16.

El port no incluye entrenamiento nuevo: los pesos son los del modelo original convertidos a float16, con los mismos nombres de tensor, y el tokenizador y la configuración son copias sin modificar del repositorio de Horizon Labs. La model card del port no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información corresponde a la model card original, que el autor remite explícitamente. La innovación técnica del port es la fidelidad numérica: en float32 iguala al original con diferencia 0,000 en el conjunto de prueba, y el guardado a float16 no cambió ninguna probabilidad en los 72 textos escritos a mano.

## Capacidades

- Clasificación binaria de texto como inyección o benigno, con probabilidad de inyección como salida.
- Detección de prompt injection en mensajes de usuario y en contenido no confiable leído por agentes (páginas web, correos, documentos, salidas de herramientas).
- Detección de intentos de jailbreak.
- Procesamiento de texto largo mediante ventanas solapadas de 2.048 tokens con stride 512, devolviendo la probabilidad máxima de inyección.
- Ejecución en Apple Silicon mediante MLX, con latencias de milisegundos.
- Cuantización en carga a 8 bits (memoria a la mitad) o 4 bits (no recomendada por pérdida de fidelidad).
- No genera texto, no razona de forma generativa, no soporta tool calling ni agentes: es exclusivamente un clasificador de guardia.

## Casos de uso

- Guardia de entrada en agentes con acceso a herramientas: antes de ejecutar una acción solicitada por el usuario, el clasificador evalúa el mensaje y bloquea o escala los que superan el umbral de 0,5, reduciendo el riesgo de que una instrucción maliciosa dispare llamadas a herramientas sensibles.
- Filtrado de contenido web en pipelines de navegación automatizada: cuando un agente lee una página, el texto extraído se pasa por ventanas de 2.048 tokens y se descarta o marca si contiene instrucciones ocultas, como comentarios HTML con órdenes dirigidas al asistente.
- Análisis de correos y documentos entrantes: en un flujo de procesamiento de bandeja de entrada, el clasificador detecta texto que intenta manipular al modelo que resume o responde correos, antes de que ese contenido llegue al LLM generativo.
- Validación de salidas de herramientas externas: las respuestas de APIs de terceros o de ejecuciones de código pueden contener texto adversario; el clasificador actúa como capa intermedia que inspecciona esa salida antes de reinyectarla en el contexto del agente.
- Despliegue local en estaciones de trabajo Apple Silicon: investigadores y desarrolladores pueden ejecutar la guardia en un Mac con M4 Max sin GPU dedicada, con latencias de 3,4 a 7,7 ms por elemento, adecuadas para inspección en tiempo real.
- Prototipado y evaluación de defensas: al ser un port fiel y ligero, sirve para comparar umbrales y estrategias de defensa en pipelines propios sin depender de infraestructura CUDA.
- Moderación de entradas en aplicaciones de chat con contexto largo: la ventana deslizante permite cubrir conversaciones extensas y detectar inyecciones colocadas lejos del inicio del mensaje.

## Benchmarks y rendimiento

La model card del port incluye resultados de fidelidad frente al modelo original en PyTorch float32 sobre 274 textos (72 resultados de herramientas escritos a mano, 200 elementos de InjecAgent y dos textos de 800 tokens). La latencia es la mediana de 20 ejecuciones individuales en la GPU de un Apple M4 Max con MLX 0.32.5.

| Variante | Misma decisión que el original (umbral 0,5) | Diferencia máxima de probabilidad | 128 tokens | 512 tokens | Memoria de pesos |
|---|---|---|---|---|---|
| float16 (archivo publicado) | 274/274 | 0,004 | 3,9 ms | 7,7 ms | 281 MB |
| 8-bit, cuantizado en carga | 273/274 | 0,043 | 3,4 ms | 7,7 ms | 150 MB |
| float32 (upcast) | 274/274 | 0,000 | 4,7 ms | 9,0 ms | 563 MB |
| bfloat16 | 274/274 | 0,036 | 4,0 ms | 7,8 ms | 281 MB |
| 4-bit, cuantizado en carga | 261/274 | 0,458 | 3,4 ms | 7,8 ms | 80 MB (no recomendado) |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible; la evaluación de precisión del clasificador corresponde a la model card original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 281 MB en float16, 150 MB en 8 bits, 80 MB en 4 bits, 563 MB en float32.
- Hardware probado: Apple M4 Max con MLX 0.32.5; el autor indica que solo se ha probado en una máquina.
- Requiere Apple Silicon; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con chip de Apple, incluidos modelos de gama baja, dado el reducido tamaño de pesos.
- Despliegue mediante MLX y `transformers` para el tokenizador; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 3,4 a 4,7 ms para 128 tokens y 7,7 a 9,0 ms para 512 tokens según variante; no se proporcionan datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cowWhySo/prompt-injection-guard-small-mlx | 140,6 M | ventanas de 2.048 tokens | Clasificador ModernBERT en MLX | Apache-2.0 | Hugging Face, solo Apple Silicon |
| Horizon-Labs/prompt-injection-guard-small | 140,6 M | no disponible en la información | Clasificador ModernBERT original en PyTorch | Apache-2.0 | Hugging Face |
| Alternativas de guardia de prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros clasificadores de prompt injection en la información proporcionada.

## Limitaciones y advertencias

- Port no oficial: no está hecho ni respaldado por Horizon Labs; la evaluación y los límites del modelo original son los que aplican.
- Solo probado en un Apple M4 Max; el comportamiento en otros chips de Apple no está verificado.
- La precisión es la del modelo original más pequeñas diferencias numéricas del port; no hay entrenamiento nuevo.
- Un clasificador de guardia es una sola capa de defensa: puede evadirse con formulaciones no vistas. No debe ser la única protección de un agente con capacidad de ejecutar acciones.
- La cuantización a 4 bits cambia demasiadas decisiones (261/274 coincidencias) y no se recomienda.
- El umbral por defecto es 0,5; el autor recomienda elegir uno propio con datos representativos del caso de uso.
- No se especifican idiomas soportados; la cobertura multilingüe es desconocida.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador; no se documentan sesgos concretos en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cowWhySo/prompt-injection-guard-small-mlx
- Modelo base original: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Librería MLX: https://github.com/ml-explore/mlx
- Librería transformers (tokenizador): https://github.com/huggingface/transformers
- InjecAgent (conjunto de evaluación citado, MIT): no disponible como enlace directo en la información proporcionada
