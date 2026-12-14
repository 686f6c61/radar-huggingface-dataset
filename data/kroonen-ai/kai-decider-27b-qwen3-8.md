# kroonen-ai/kai-decider-27b-qwen3.8

## Resumen

kai-decider-27b-qwen3.8 es un modelo de decisión derivado por fine-tuning de Qwen/Qwen3.8-27B (revisión `3756181`), desarrollado por kroonen-ai en el marco de Muse Spark Open y la White Circle Halo Competition. A diferencia de un modelo generativo convencional, no escribe texto: lee un estado (texto libre o JSON) y una o más preguntas tipadas (`choice`, `noul`, `score`), y devuelve una distribución de probabilidad sobre las opciones de cada pregunta, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. El resultado es un clasificador de decisiones con probabilidades calibradas, no un asistente conversacional.

La arquitectura subyacente es la de Qwen3.8-27B, un transformer de aproximadamente 27.000 millones de parámetros según el nombre del checkpoint base (dato no verificado en la información disponible). El fine-tuning se realizó con LoRA mediante la herramienta Halo y posteriormente se fusionó en los pesos, por lo que el repositorio contiene un modelo denso estándar de 54,7 GB en safetensors y bfloat16, sin adaptadores separados.

Su relevancia práctica está en el nicho: sustituye la generación de texto por una interfaz de decisión estructurada con calibración explícita (temperaturas por tipo de pregunta ajustadas sobre un split de calibración reservado: 1.01 para `choice`, 1.25 para `noul`, 0.969 para `score`). Esto lo hace adecuado para enrutamiento, triaje y extracción de etiquetas donde se necesita una probabilidad interpretable en lugar de una respuesta en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B, tipo `qwen3_5` en transformers); fine-tuning LoRA fusionado |
| Parametros totales | 27B según el nombre del modelo base (no verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuración usada en los ejemplos de vLLM y SGLang) |
| Tipos de cuantizacion | bfloat16 (repo principal), GGUF (repo `rob-x-ai/kai-decider-27b-qwen3.8-GGUF`), MLX 4-bit y 8-bit, NVFP4 (repo `rob-x-ai/kai-decider-27b-qwen3.8-NVFP4`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `muse-spark-open` (licencia propia, enlazada en el repositorio) |
| Formato de pesos | safetensors (transformers), GGUF, MLX, NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se especializa mediante LoRA aplicado con Halo y fusionado después en los pesos base. La innovación principal no está en la arquitectura del transformer, sino en la interfaz: el repositorio incluye `decision.json` y `decision_template.jinja`, que definen cómo se construye el prompt de decisión y cómo se leen las probabilidades de la distribución del siguiente token sobre las etiquetas de opción. Las opciones se etiquetan de A a Z y luego de AA a ZZ, hasta 255 por pregunta. Cada tipo de pregunta tiene su propia temperatura de calibración ajustada sobre un split reservado.

El entrenamiento usó 117.870 filas publicadas como `kroonen-ai/kai-decider-data`, organizadas en seis familias. Todas las etiquetas provienen de anotación gold de los datasets de origen o de construcción determinista (el código que genera la fila fija su etiqueta); ninguna es el juicio de un modelo. El profesor Muse Spark Open, servido en Baseten, genera el texto de los escenarios sintéticos según una especificación, con una segunda llamada de profesor para filtrar. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisión tipada: responde preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Entrada de estado en texto libre o JSON estructurado, con preguntas anidadas en un mismo objeto de petición.
- Salida puramente probabilística: no genera texto libre, lo que elimina el riesgo de alucinación en la respuesta.
- Probabilidades calibradas por tipo de pregunta, aptas para umbrales y políticas de decisión.
- Soporte de hasta 255 opciones por pregunta mediante etiquetado A–Z y AA–ZZ.
- Interfaz HTTP `POST /v1/systemone` en `transformers serve`, vLLM 0.35.0 y SGLang 1.0.0.
- Capacidad multimodal heredada del pipeline `image-text-to-text` del modelo base (no documentada como entrenada en esta ficha).
- Sin soporte de tool calling, agentes ni razonamiento multi-paso: el modelo no es un generador de acciones.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta `choice` con los equipos posibles (facturación, envíos, técnico) más una pregunta `noul` sobre si se solicita reembolso, devolviendo probabilidades que se enrutan por umbral. El ejemplo aparece literalmente en la model card.
- Validación de facturas en cuentas a pagar: con un estado JSON que incluye proveedor, importe, estado de pago y fecha de vencimiento, se pregunta el estado (`choice`: pagada, vencida, borrador) y la urgencia (`score` de cuatro niveles), obteniendo un valor esperado que ordena la cola de revisión.
- Moderación y etiquetado de contenido: preguntas `noul` encadenadas (por ejemplo, "¿es spam?", "¿contiene datos personales?") con probabilidad de verdadero por cada una, útil cuando se necesita una puntuación continua y no una etiqueta binaria.
- Enrutamiento de correo entrante: clasificación `choice` sobre departamentos con contexto de 32.768 tokens, suficiente para hilos de correo largos o adjuntos textuales extensos.
- Puntuación de riesgo en procesos de onboarding: pregunta `score` con niveles definidos por criterios, cuyo valor esperado se usa como variable continua en un motor de reglas posterior.
- Evaluación de calidad de datos sintéticos: uso del modelo como juez probabilístico sobre pares estado-pregunta, aprovechando que las probabilidades están calibradas para comparar contra umbrales fijos en lugar de depender de la confianza verbal de un LLM generativo.
- Automatización de decisiones en pipelines batch: despliegue en vLLM o SGLang con `--max-num-seqs 256` y contexto de 32.768 tokens para clasificar lotes grandes con latencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una comparación de consistencia entre vLLM/SGLang y el repositorio propio sobre "Typed Decisions": en aproximadamente una de cada diez preguntas la respuesta principal difiere, medida en una RTX PRO 6000. No se aportan cifras de MMLU, HumanEval, GSM8K ni de exactitud de clasificación.

## Requisitos de hardware

- VRAM estimada en bfloat16: el repo pesa 54,7 GB, por lo que la inferencia completa requiere del orden de 60 GB o más de VRAM, sin margen para caché KV.
- Cuantización GGUF: permite ejecución en CPU, Apple silicon y GPUs NVIDIA mediante Ollama o llama.cpp; el nivel de cuantización concreto debe consultarse en el repo GGUF.
- MLX 4-bit y 8-bit: orientados a Apple silicon; el 4-bit reduce el peso a aproximadamente una cuarta parte del original.
- NVFP4: exportación para GPUs NVIDIA Blackwell, servida igual que el repo principal y verificada contra él según su model card.
- GPU recomendadas: A100 80 GB, H100, RTX PRO 6000 (usada en las pruebas del autor) para bfloat16; GPUs consumer de 24 GB solo con cuantización agresiva (GGUF Q4 o MLX 4-bit), con posible offload a CPU.
- Despliegue: transformers 5.26 o superior (`transformers serve`), vLLM 0.35.0 (requiere `--logprobs-mode raw_logprobs` para el endpoint de decisión), SGLang 1.0.0, Ollama y llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos directamente comparables en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.8-27B comparte arquitectura y tamaño, pero es generativo y no ofrece la interfaz de decisión ni la calibración por tipo de pregunta. Cualquier comparación de rendimiento con clasificadores dedicados o con LLM usados como jueces requeriría datos que no se han publicado.

| Modelo | Parametros | Contexto | Interfaz | Licencia |
|---|---|---|---|---|
| kai-decider-27b-qwen3.8 | 27B (no verificado) | 32.768 | Decisión probabilística tipada | muse-spark-open |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible en esta ficha | Generación de texto | No disponible en esta ficha |
| Otros clasificadores dedicados | No disponible | No disponible | Etiqueta única | No disponible |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está evaluado.
- No genera texto: no puede usarse como asistente, para resumir, traducir ni responder preguntas abiertas.
- Sin soporte de tool calling ni de agentes; cualquier flujo multi-paso debe orquestarse externamente.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo base, no cuantificado en la información disponible.
- Las probabilidades están calibradas sobre un split reservado del propio dataset; la calibración puede degradarse en dominios distintos.
- Inconsistencia entre servidores: vLLM y SGLang construyen el prompt desde la plantilla de chat y no desde `decision_template.jinja`, lo que produce discrepancias en aproximadamente una de cada diez preguntas.
- La licencia `muse-spark-open` es propia y no estándar: es imprescindible revisar el archivo `LICENSE-MUSE-SPARK-OPEN.md` antes de cualquier uso comercial.
- El recuento de parámetros (27B) procede del nombre del modelo base y no está verificado; no debe usarse para dimensionar VRAM sin comprobar los pesos reales.
- El pipeline declarado es `text-classification`, pero la carga correcta requiere `AutoModelForImageTextToText`; usar `pipeline("decision")` directamente construye una cabeza no entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Writeup: https://huggingface.co/spaces/kroonen-ai/kai-decider-writeup-qwen3.8
- Código (rama `ft-hf`, carpeta `kai-decider/`): https://github.com/rob-x-ai/halo/tree/ft-hf/kai-decider
- Repositorio Halo: https://github.com/whitecircle/halo
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit
- NVFP4: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-NVFP4
- Ollama: https://ollama.com/kroonen-ai/kai-decider-27b-qwen3.8
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8/blob/main/LICENSE-MUSE-SPARK-OPEN.md
