# cowWhySo/prompt-injection-guard-base-mlx

## Resumen

Prompt Injection Guard (base, 308M) es un clasificador de texto derivado de `Horizon-Labs/prompt-injection-guard-base`, un modelo basado en la arquitectura ModernBERT entrenado para detectar intentos de prompt injection y jailbreak en mensajes de usuario y en contenido no confiable que lee un agente de IA (paginas web, correos, documentos, salidas de herramientas). La version aqui descrita es un port no oficial a MLX realizada por el usuario cowWhySo, pensada para ejecutarse en hardware Apple Silicon.

El modelo original lo desarrolla Horizon Labs y se distribuye con licencia Apache-2.0. Esta variante MLX mantiene los mismos nombres de tensor que el original, conserva los ficheros de configuracion y tokenizer sin modificar, y anade un unico fichero `mlx_modernbert.py` que depende solo de la libreria `mlx`. El objetivo es ofrecer inferencia local rapida en macOS sobre chips M-series sin necesidad de PyTorch ni CUDA.

Con 307.531.778 parametros (aproximadamente 308M) y un peso de repositorio de 0,6 GB, es un modelo pequeno y ligero que cabe holgadamente en memoria unificada de un Mac moderno. Su relevancia actual radica en la creciente necesidad de guardrails ligeros y desplegables en local para pipelines de agentes, donde la latencia y la privacidad del contenido inspeccionado son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) para clasificacion de secuencias |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 2.048 tokens con stride de 512 para textos largos (recomendacion del modelo original) |
| Tipos de cuantizacion | float16 (fichero publicado), 8-bit en carga, 4-bit en carga (no recomendado), bfloat16, float32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float16) + implementacion MLX en Python (`mlx_modernbert.py`) |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT aplicada a clasificacion de secuencias (`ModernBertForSequenceClassification`). El port MLX replica el comportamiento de transformers con las siguientes decisiones: atencion completa en cada tercera capa y ventana bidireccional de distancia menor o igual a 64 en las restantes, con enmascaramiento de padding; posiciones rotatorias mediante `mx.fast.rope` (rotate-half); atencion con `mx.fast.scaled_dot_product_attention`; feed-forward GeGLU con GELU exacto; mean pooling sobre tokens reales seguido de la cabeza de prediccion y el clasificador. Los valores de mascara se fijan a -1e4 para mantener finitos los calculos en float16.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO; esos detalles corresponden al modelo original y no se incluyen en la informacion proporcionada. Este port no anade entrenamiento nuevo: la precision es la del modelo original, y la unica diferencia son pequenas discrepancias numericas documentadas (0,004 en float16 frente a PyTorch float32 sobre 274 textos de prueba).

## Capacidades

- Clasificacion binaria de texto para detectar prompt injection y jailbreak, devolviendo una probabilidad de inyeccion.
- Inspeccion de mensajes de usuario y de contenido no confiable leido por agentes (paginas web, correos, documentos, salidas de herramientas).
- Manejo de entradas de longitud arbitraria mediante ventanas solapadas de 2.048 tokens con stride de 512, devolviendo la probabilidad maxima.
- Deteccion de instrucciones ocultas en contenido aparentemente benigno (por ejemplo, comentarios HTML con ordenes dirigidas al asistente).
- Ejecucion local en Apple Silicon con MLX, sin dependencia de CUDA ni de PyTorch en inferencia.
- Umbral de decision por defecto de 0,5, ajustable segun los datos del usuario.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en agentes LLM: antes de pasar un mensaje de usuario al modelo generativo, el clasificador puntua el mensaje y bloquea o marca aquellos con probabilidad alta de inyeccion, anadiendo una capa de defensa en el pipeline.
- Inspeccion de contenido web recuperado por un agente RAG: cuando el agente lee paginas o documentos externos, se ejecuta el clasificador sobre el texto recuperado para detectar instrucciones ocultas antes de incorporarlas al contexto del modelo.
- Analisis de correos y adjuntos en flujos automatizados: el modelo puntua el cuerpo y los metadatos textuales de correos entrantes para detectar intentos de manipulacion dirigidos a asistentes de correo.
- Validacion de salidas de herramientas (tool output): en agentes que invocan APIs o ejecutan comandos, el clasificador revisa la salida antes de realimentarla al modelo, previniendo ataques de inyeccion indirecta.
- Guardrail en aplicaciones de escritorio para macOS: gracias al port MLX, se puede integrar en apps nativas de Apple Silicon con latencia de milisegundos (6,1 ms para 128 tokens, 15,2 ms para 512 tokens en M4 Max) sin enviar datos a la nube.
- Moderacion de contenido en plataformas de chat: clasificacion rapida de mensajes en tiempo real para marcar intentos de jailbreak antes de que lleguen al modelo principal.
- Evaluacion y auditoria de seguridad: uso del clasificador como referencia para medir la tasa de evasión de otros sistemas o para construir datasets etiquetados de intentos de inyeccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del script de conversion del port, que compara cada variante MLX con el modelo original en PyTorch float32 sobre 274 textos (72 resultados de herramientas escritos a mano, 200 elementos de InjecAgent y dos textos de 800 tokens). La latencia es la mediana de 20 ejecuciones individuales en la GPU de un Apple M4 Max con MLX 0.32.5.

| Variante | Misma decision que el original (umbral 0,5) | Mayor diferencia de probabilidad | 128 tokens | 512 tokens | Pesos |
|---|---|---|---|---|---|
| float16 (fichero publicado) | 274/274 | 0,004 | 6,1 ms | 15,2 ms | 615 MB |
| 8-bit, cuantizado en carga | 274/274 | 0,050 | 5,2 ms | 15,2 ms | 329 MB |
| float32 (upcast) | 274/274 | 0,000 | 6,9 ms | 17,7 ms | 1230 MB |
| bfloat16 | 272/274 | 0,030 | 6,1 ms | 15,2 ms | 615 MB |
| 4-bit, cuantizado en carga | 256/274 | 0,693 | 5,2 ms | 15,1 ms | 175 MB (no recomendado) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- Requiere Apple Silicon (el port esta probado unicamente en un Apple M4 Max).
- VRAM/memoria unificada estimada: 615 MB en float16, 329 MB en 8-bit, 1230 MB en float32, 175 MB en 4-bit (no recomendado).
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se ha probado en otras plataformas.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX (libreria `mlx`) con el fichero `mlx_modernbert.py` incluido; el tokenizer requiere `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este port.
- Latencia medida en M4 Max: 6,1 ms para 128 tokens y 15,2 ms para 512 tokens en float16; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cowWhySo/prompt-injection-guard-base-mlx | 308M | ventanas de 2.048 tokens | Clasificador ModernBERT en MLX | apache-2.0 | Hugging Face (MLX) |
| Horizon-Labs/prompt-injection-guard-base | 308M | ventanas de 2.048 tokens | Clasificador ModernBERT original en PyTorch | apache-2.0 | Hugging Face |
| Otros clasificadores de prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- Port no oficial: no esta hecho ni respaldado por Horizon Labs; la evaluacion y los limites del modelo original son los que aplican.
- Probado en una sola maquina (Apple M4 Max); el comportamiento en otros chips Apple Silicon no esta verificado.
- La cuantizacion a 4-bit cambia demasiadas decisiones (256/274 frente al original) y no se recomienda.
- Un clasificador puede ser evadido con formulaciones no vistas durante el entrenamiento; no debe usarse como unica proteccion para un agente que ejecuta acciones.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos (al ser un clasificador, el riesgo de alucinacion se traduce en falsos positivos y falsos negativos).
- El umbral de 0,5 es el valor por defecto del modelo original; conviene calibrarlo con datos propios.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE del modelo original.
- La ventana de contexto efectiva es de 2.048 tokens por ventana; textos mas largos requieren el esquema de ventanas solapadas, lo que puede aumentar la latencia en documentos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cowWhySo/prompt-injection-guard-base-mlx
- Modelo original: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Repositorio InjecAgent (MIT), usado en las pruebas: no disponible en la informacion proporcionada
- Documentacion de MLX: no disponible en la informacion proporcionada
