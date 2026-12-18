# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit

## Resumen

LFM3-1.7B-Uncensored-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros disenado por Liquid AI para despliegue local en agentes y aplicaciones especializadas. La variante "Uncensored" aplica una modificacion de comportamiento de rechazo (etiquetada como "abliterix") sobre el modelo base BF16.

Arquitectonicamente no es un transformer clasico: combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, repartidas en 24 capas. El modelo base declara una ventana de contexto de 262.144 tokens compartida entre entrada y salida, y soporte para 16 idiomas, aunque esta ficha solo declara zh y en en los metadatos del repo.

Su relevancia practica radica en el despliegue en Apple Silicon: el repo contiene un unico archivo de pesos en 6 bits (aproximadamente 1,325 GiB) pensado para ejecutarse con runtimes MLX con soporte explicito de LFM3, y en la eliminacion parcial de rechazos para tareas de extraccion de datos y generacion estructurada sin friccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 gated short convolutions, 5 capas de sliding-window attention y 6 capas de atencion global |
| Parametros totales | 1,73B (especificacion del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida (especificacion upstream) |
| Tipos de cuantizacion | 6 bits MLX (unica variante incluida en este repo) |
| Idiomas soportados | zh, en (metadatos del repo); el modelo base declara 16 idiomas |
| Licencia | lfm-open-license-v1.0 (campo license: other) |
| Formato de pesos | MLX / safetensors (1 archivo de pesos, ~1,325 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura hibrida de Liquid AI que sustituye la mayoria de capas de atencion por convoluciones cortas con compuerta, manteniendo atencion de ventana deslizante y atencion global en una proporcion concreta (5 y 6 capas respectivamente). Este diseno reduce el coste computacional frente a un transformer denso de tamano equivalente y habilita ventanas de contexto muy largas (256K tokens) con menor huella de memoria.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica que el entrenamiento incluye uso de herramientas y salida estructurada, lo que permite extraer campos de conversaciones y generar argumentos que encajan con una definicion de funcion. La modificacion "Uncensored" se aplica sobre el modelo BF16 original; en el conjunto fijo de 100 prompts de Abliterix, el modelo base rechazo 15. Para 100 prompts benignos separados, la divergencia KL media entre las distribuciones de siguiente token del original y del modelo exportado fue de aproximadamente 0,022028 en una posicion por prompt, metrica que no mide diferencias de respuesta completa ni porcentaje de capacidad retenida.

## Capacidades

- Generacion de texto conversacional en chino e ingles (16 idiomas en el modelo base).
- Salida estructurada: generacion de JSON y datos estructurados a partir de texto.
- Tool calling / function calling: generacion de argumentos compatibles con definiciones de funciones.
- Extraccion de campos e informacion a partir de conversaciones.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Modificacion de comportamiento de rechazo ("uncensored") que reduce las negativas en el conjunto de prueba medido.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Extraccion de datos estructurados de conversaciones: el modelo puede recibir un dialogo en texto y devolver JSON con campos como propietario, tarea y fecha limite, usando null para valores ausentes, gracias a su entrenamiento en salida estructurada y tool calling.
- Automatizacion de agentes locales en Apple Silicon: con pesos MLX de 6 bits (~1,3 GiB), puede cargarse en un Mac con runtime MLX y gestionar llamadas a funciones en flujos de agente acotados.
- Clasificacion y enrutado de tickets: tareas de etiquetado o extraccion de entidades sobre texto corto donde el modelo de 1,73B ofrece latencia baja y no requiere GPU dedicada.
- Generacion de argumentos para APIs: dado un esquema de funcion, produce los parametros de llamada para integrar en pipelines de automatizacion.
- Prototipado rapido de asistentes conversacionales en chino o ingles: el contexto de 256K permite incluir documentacion de referencia extensa en el prompt.
- Ajuste fino para dominios con jerga especifica: el modelo base esta pensado para fine-tuning en terminologia y formatos propios, por ejemplo en extraccion de datos de sectores regulados.
- Evaluacion de comportamiento sin rechazos en entornos de investigacion controlados, donde se necesita medir respuestas a prompts que el modelo base rechaza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos son los de la evaluacion de modificacion del comportamiento:

| Metrica | Valor |
|---|---|
| Rechazos en 100 prompts de Abliterix (modelo BF16) | 15 |
| KL media en 100 prompts benignos (original vs exportado) | ~0,022028 |

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 1,4 GB y los pesos 6 bits suman aproximadamente 1,325 GiB en disco; el uso de memoria en ejecucion depende del runtime y de la longitud de contexto.
- Plataforma: los pesos estan en formato MLX, por lo que estan orientados a Apple Silicon (Mac con chip M-series); no son directamente utilizables en CUDA sin conversion.
- GPU recomendadas: no aplica GPU NVIDIA para este formato; en Apple Silicon, cualquier Mac con memoria unificada suficiente para el modelo mas el contexto elegido.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada para contextos cortos.
- Despliegue: runtime MLX con soporte explicito de LFM3 (libreria `mlx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-6bit (esta ficha) | 1,73B | 256K | lfm-open-license-v1.0 | MLX 6 bits | Variante sin rechazos, solo Apple Silicon |
| LiquidAI/LFM3-1.7B | 1,73B | 256K | lfm-open-license-v1.0 | BF16 (upstream) | Modelo base con salvaguardas originales |
| Alternativas de ~1,7B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas; hay que revisar calidad y seguridad de las salidas para cada tarea.
- El propio autor advierte de que el modelo es pequeno y puede fallar en razonamiento multi-paso complejo o programacion autonoma; es adecuado para tareas acotadas.
- La metrica KL de 0,022028 se calculo en una sola posicion por prompt y no mide la diferencia completa de respuestas ni la capacidad retenida.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- El repo solo declara zh y en, aunque el modelo base declara 16 idiomas; el rendimiento en otros idiomas no esta verificado.
- La licencia es lfm-open-license-v1.0 (campo `license: other`); deben respetarse los terminos upstream, conservar avisos de licencia y atribucion, y revisar las condiciones de uso comercial antes de desplegar.
- Los pesos estan en formato MLX: no son portables a CUDA sin conversion.
- No se documentan benchmarks estandar que permitan comparar el rendimiento frente a alternativas.
- El recuento de parametros no esta verificado en el repo; las cifras de arquitectura proceden del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/docs/zh-CN.md
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Archivo del modelo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
