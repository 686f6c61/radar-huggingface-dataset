# ddxalter/gemma-4-E2B-it-UD-MLX-4bit-decision

## Resumen

`gemma-4-E2B-it-UD-MLX-4bit-decision` es un conjunto de adaptadores experimentales publicados por el usuario ddxalter sobre una revisión concreta del modelo base `unsloth/gemma-4-E2B-it-UD-MLX-4bit` (a su vez derivado de Google Gemma 4 E2B IT). No es un modelo completo, sino tres presets de adaptadores de cuantización QSVD / SVQ-LoRA de 4 bits que aproximan el comportamiento de Strands Decider v2 E2B, un modelo orientado a la toma de decisiones estructuradas (clasificación de opciones, preguntas de sí/no y puntuaciones). El objetivo declarado por el autor es disponer de un runtime ligero en Apple Silicon que comparta una única instancia del modelo base cuantizado entre generación de texto e inferencia de decisión.

La relevancia del artefacto es doble. Por un lado, demuestra una técnica de extracción de adaptadores de bajo rango con cuantización afín de 4 bits que ocupa entre 33,51 MB y 118,60 MB de datos tensoriales, es decir, entre el 0,94 % y el 3,34 % de la memoria MLX activa del modelo base (unos 3,55 GB). Por otro, introduce un formato propio, `svq-lora-v1`, que no es compatible con los cargadores estándar de PEFT ni de MLX LoRA y requiere el runtime `gemma-decision-mlx`.

Se trata de un proyecto de carácter marcadamente experimental y personal, con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso muy concreto: clasificación y decisión sobre estados de texto en entornos de agentes, sobre hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores QSVD / SVQ-LoRA (formato `svq-lora-v1`) sobre transformer Gemma 4 E2B IT; atención prefix-bidirectional en el runtime |
| Parametros totales | No disponible (el adaptador no declara recuento de parámetros; el modelo base es Gemma 4 E2B IT) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se han evaluado estados de hasta más de 8.000 tokens, sin especificar el máximo soportado) |
| Tipos de cuantizacion | 4 bits afín con `group_size` 32 (`compact`) y 64 (`balanced`, `high`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `adapter.safetensors` (factores `vt`, `s`, `u` para 275 proyecciones del decodificador de texto) más `readout.weight` en bf16 de forma `[255, 1536]` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero, sino que extrae adaptadores de bajo rango cuantizados en 4 bits que aproximan las salidas de Strands Decider v2 E2B sobre una revisión fijada del base Unsloth Gemma 4 E2B IT para MLX (commit `4d0996cddd2f1fd9a28a9c76643b5a2bdbb51feb`). Los adaptadores contienen factores (`vt`, `s`, `u`) para 275 proyecciones del decodificador de texto y conservan la capa de lectura original de Strands, una matriz de 255 filas y 1536 columnas (765 KiB) que codifica 255 códigos de respuesta (`A`..`IV`, omitiendo `GZ`). El runtime aplica actualizaciones de peso factorizadas, atención prefix-bidirectional y un escalado de logits con `final_logit_softcapping=30.0` y temperatura de `1.5456`.

Se ofrecen tres presets según rango y granularidad de cuantización: `compact` (r=32, `gs=32`, 33,51 MB), `balanced` (r=64, `gs=64`, 59,69 MB) y `high` (r=128, `gs=64`, 118,60 MB). Según la model card, todo el desarrollo técnico (experimentos, análisis matemático, implementación y optimización) fue realizado por agentes de IA (Gemini Neon High y GPT-6.2 Sol High), con el mantenedor humano definiendo objetivos y restricciones de hardware. No se documentan datos de entrenamiento en términos de número de tokens ni composición del dataset, más allá de las 1.227 preguntas de los vectores dorados de texto del proyecto upstream utilizadas para evaluar la concordancia.

## Capacidades

- Clasificación de decisión estructurada en tres modalidades: `choice` (selección entre criterios), `noul` (pregunta de sí/no) y `score` (puntuación sobre una escala de criterios).
- Aproximación del comportamiento de Strands Decider v2 E2B con una concordancia de argmax del 94,70 % al 96,50 % sobre 1.227 preguntas de referencia.
- Manejo de estados de texto largos: concordancia del 88,89 % (`balanced`) y 89,58 % (`high`) en las 144 preguntas con estados de más de 8.000 tokens.
- Uso compartido de una única instancia del modelo base cuantizado entre generación de texto e inferencia de decisión en Apple Silicon.
- Ejecución en hardware Apple Silicon mediante MLX (`mlx==0.32.5`, `mlx-lm==0.32.2`, `mlx-vlm==0.8.3`).
- Capacidad multilingüe: no disponible (solo se declara inglés).
- Tool calling, agentes multi-step, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Triaje de soporte al cliente: el runtime permite clasificar un mensaje entrante con preguntas `noul` (por ejemplo, "¿transmite urgencia?") y `choice` (asignación a equipo de facturación, ventas o retail) en una sola llamada, aprovechando el ejemplo incluido en la model card sobre fallos de pago.
- Enrutamiento de tickets en sistemas de agentes: usar la modalidad `choice` para decidir qué agente o cola debe procesar una consulta, con la ventaja de que el modelo base ya está cargado para generación de texto en la misma sesión.
- Puntuación de sentimiento o frustración: la modalidad `score` con criterios como `calm`, `frustrated`, `very angry` permite priorizar conversaciones en función de la intensidad emocional detectada.
- Moderación o filtrado previo: preguntas `noul` sobre si un texto cumple una política concreta antes de pasarlo a un modelo generativo mayor, reduciendo coste computacional.
- Clasificación sobre documentos largos: con estados de más de 8.000 tokens y una concordancia del 88,89–89,58 %, resulta adecuado para decidir sobre hilos de conversación extensos o informes.
- Prototipado de asistentes de escritorio: el autor declara que el objetivo original era "una criatura pequeña que deambula por el escritorio", lo que encaja con agentes locales reactivos que toman decisiones rápidas sobre el estado del entorno en un Mac.
- Investigación sobre extracción de adaptadores: sirve como referencia reproducible de la técnica QSVD / SVQ-LoRA con cuantización afín de 4 bits para quienes estudian compresión de adaptadores.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de concordancia con las salidas de referencia guardadas, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Preset | Rango | Cuantización | Tamano adaptador | Concordancia argmax (430 filas, 1.227 preguntas) | KL medio vs ref | KL mediana |
|---|---|---:|---:|---:|---:|---:|
| `compact` | 32 | 4 bits afín (`gs=32`) | 33,51 MB | 94,70 % | 0,01254 | 0,00292 |
| `balanced` | 64 | 4 bits afín (`gs=64`) | 59,69 MB | 95,93 % | 0,00835 | 0,00219 |
| `high` | 128 | 4 bits afín (`gs=64`) | 118,60 MB | 96,50 % | 0,00591 | 0,00152 |

En las 144 preguntas con estados de más de 8.000 tokens, la concordancia fue del 88,89 % (`balanced`) y del 89,58 % (`high`). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (probado en Apple M5 de 16 GB con macOS y Python 3.13.16).
- Memoria: el modelo base cuantizado consume aproximadamente 3,55 GB de memoria MLX activa; los adaptadores añaden entre 33,51 MB y 118,60 MB de datos tensoriales (0,94 %–3,34 % adicional).
- GPU: no aplica CUDA; el runtime está diseñado para MLX en Apple Silicon. No hay soporte declarado para A100, H100 ni RTX 4090.
- Cabe en equipos consumer Apple Silicon: sí, según la configuración probada de 16 GB.
- Despliegue: requiere el runtime `gemma-decision-mlx` instalado desde el repositorio de GitHub del autor; no es compatible con vLLM, llama.cpp, Ollama, TGI ni los cargadores estándar de PEFT o MLX LoRA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `gemma-4-E2B-it-UD-MLX-4bit-decision` (este) | Adaptadores QSVD / SVQ-LoRA sobre Gemma 4 E2B IT | No disponible | No disponible | 94,70–96,50 % de concordancia con Strands Decider v2 E2B en 1.227 preguntas | Apache 2.0 | Hugging Face, 0 descargas |
| `StrandsAgents/strands-decider-E2B-gemma4-v2-2611` | Modelo de decisión de referencia | No disponible | No disponible | Referencia frente a la que se mide la concordancia | No disponible | Hugging Face |
| `unsloth/gemma-4-E2B-it-UD-MLX-4bit` | Modelo base cuantizado para MLX | No disponible | No disponible | Generación de texto general | No disponible | Hugging Face |
| `google/gemma-4-E2B-it` | Modelo original de Google | No disponible | No disponible | Modelo instructivo general | Licencia Gemma 4 | Hugging Face |

Los datos de parámetros, contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Proyecto experimental y personal, con cero descargas y cero likes; no hay evidencia de uso en producción.
- Formato propietario `svq-lora-v1`: no carga con PEFT ni con MLX LoRA estándar; requiere el runtime `gemma-decision-mlx` del mismo autor.
- Dependencia estricta de una revisión concreta del modelo base (`4d0996cddd2f1fd9a28a9c76643b5a2bdbb51feb`); otras revisiones pueden romper la compatibilidad.
- Solo inglés declarado; sin capacidades multilingües documentadas.
- Las métricas publicadas miden concordancia con salidas de referencia guardadas, no calidad absoluta; no hay benchmarks estándar.
- La concordancia cae al 88,89–89,58 % en estados de más de 8.000 tokens, lo que indica degradación con contextos largos.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad; al ser un modelo de clasificación restringido a 255 códigos de respuesta, el riesgo de alucinación de texto libre es bajo, pero la asignación errónea de categorías es posible.
- El desarrollo fue delegado a agentes de IA según la propia model card, lo que el autor declara por transparencia; conviene revisar el código del runtime antes de usarlo.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google; verificar las condiciones de uso comercial de Gemma 4 antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ddxalter/gemma-4-E2B-it-UD-MLX-4bit-decision
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gemma-4-E2B-it-UD-MLX-4bit
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Modelo de referencia Strands Decider v2 E2B: https://huggingface.co/StrandsAgents/strands-decider-E2B-gemma4-v2-2611
- Runtime `gemma-decision-mlx`: https://github.com/ddxalter/gemma-decision-mlx
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
