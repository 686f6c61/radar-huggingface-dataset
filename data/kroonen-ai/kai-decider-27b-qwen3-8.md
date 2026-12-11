# kroonen-ai/kai-decider-27b-qwen3.8

## Resumen

kai-decider-27b-qwen3.8 es un modelo de decisión derivado por fine-tuning de Qwen/Qwen3.8-27B (revisión 3756181), desarrollado por kroonen-ai y presentado a la White Circle Halo Competition. A diferencia de un modelo generativo al uso, no produce texto: lee un estado (texto libre o JSON) junto con una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una distribución de probabilidad sobre las etiquetas de cada opción, extraída directamente de la distribución next-token del modelo base. El resultado es un clasificador estructurado y calibrado en lugar de un generador.

El modelo conserva la arquitectura del Qwen3.8-27B subyacente (27.356.728.560 parámetros totales según safetensors) y se obtiene mediante LoRA entrenado con la herramienta Halo y posteriormente fusionado. Su valor práctico está en convertir un LLM grande en un motor de decisión con salidas numéricas calibradas (temperaturas por tipo de pregunta ajustadas en un split de calibración reservado), lo que permite integrarlo en pipelines de enrutamiento, scoring y clasificación sin parsing de texto libre.

La relevancia actual reside en su formato de salida tipado y su compatibilidad con servidores de inferencia estándar (vLLM 0.35.0, SGLang 1.0.0, Ollama, llama.cpp, MLX) a través de un endpoint dedicado `POST /v1/systemone`. Está publicado bajo licencia muse-spark-open y solo declara inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B, fine-tuning LoRA fusionado) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configuración de servido documentada con `--max-model-len 32768`) |
| Tipos de cuantizacion | bfloat16 (repo principal), GGUF (rob-x-ai), MLX 4-bit y 8-bit (rob-x-ai), NVFP4 (rob-x-ai) |
| Idiomas soportados | en |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors; exports GGUF, MLX y NVFP4 en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se ajusta con LoRA mediante Halo, tras lo cual los adaptadores se fusionan en los pesos completos. La innovación principal no está en la arquitectura del backbone sino en la cabeza de decisión: el modelo no genera texto, sino que lee la distribución next-token sobre las etiquetas de opción (A a Z, luego AA a ZZ, hasta 255 opciones por pregunta) y la convierte en probabilidades. Existen tres tipos de pregunta: `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel más valor esperado). Las probabilidades se calibran con una temperatura por tipo de pregunta (choice 1.01, noul 1.25, score 0.969) ajustada sobre un split de calibración reservado.

El entrenamiento usa 117.870 filas en seis familias, publicadas como kroonen-ai/kai-decider-data. Todas las etiquetas proceden de anotaciones gold de datasets públicos o de construcción determinista (el código que genera la fila fija su etiqueta); ninguna es un juicio de modelo. El profesor Muse Spark Open sobre Baseten redacta el texto de los escenarios sintéticos según una especificación, y una segunda llamada al profesor descarta escenarios cuyo texto no coincide con la especificación. La familia `typed_public` recastiza decisiones tipadas a partir de anotaciones de datasets públicos con licencia de uso comercial.

## Capacidades

- Clasificación de decisión tipada: devuelve probabilidades por opción para preguntas `choice`, `noul` y `score`.
- Scoring con valor esperado: el tipo `score` entrega la probabilidad de cada nivel y su valor esperado.
- Entrada de estado flexible: acepta texto libre o JSON estructurado como estado de partida.
- Soporte de hasta 255 opciones por pregunta (etiquetado A-Z, AA-ZZ).
- Calibración de probabilidades por tipo de pregunta.
- Integración con tooling de inferencia: transformers (pipeline `decision`), vLLM, SGLang, Ollama, llama.cpp y MLX.
- Endpoint HTTP dedicado `POST /v1/systemone` en transformers serve, vLLM y SGLang.
- Capacidad multimodal heredada del backbone (pipeline `image-text-to-text`), aunque la función documentada es la de decisión.
- No soporta tool calling, agentes ni razonamiento multi-step como tales: no genera texto.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta `choice` con criterios por equipo (billing, shipping, tech); devuelve la probabilidad de cada equipo y permite umbralizar o escalar a revisión humana si la confianza es baja.
- Detección de solicitud de reembolso: con una pregunta `noul` sobre el estado del ticket, se obtiene la probabilidad de que se solicite reembolso, útil para priorizar la cola de facturación sin parsing de texto.
- Priorización de facturas: dado un JSON con vendedor, importe, estado de pago y fecha de vencimiento, una pregunta `choice` (paid, overdue, draft) y una `score` de urgencia permiten ordenar la cola de finanzas con valor esperado de urgencia.
- Triaje de alertas de seguridad: el estado puede ser un evento JSON y la pregunta `score` de severidad; el valor esperado sirve como señal continua para el sistema de alertas.
- Clasificación de documentos con criterios múltiples: una única llamada puede resolver varias preguntas tipadas sobre el mismo estado, reduciendo el número de invocaciones frente a un clasificador por etiqueta.
- Scoring calibrado en pipelines de ML: al devolver probabilidades calibradas, las salidas pueden alimentar modelos de decisión posteriores o reglas de negocio con umbrales justificables.
- Evaluación de escenarios sintéticos: el dataset kroonen-ai/kai-decider-data y el formato tipado facilitan construir conjuntos de evaluación de decisiones reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 55 GB solo para pesos (el repo ocupa 54,7 GB), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para servido cómodo con contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 (usada en las comprobaciones del autor) y GPUs Blackwell para el export NVFP4.
- Consumer GPU: el repo principal en bf16 no cabe en GPUs de consumo; las variantes GGUF (llama.cpp/Ollama) y MLX 4-bit/8-bit permiten ejecución en Apple silicon y en GPUs NVIDIA con memoria suficiente según cuantización.
- Opciones de despliegue: transformers 5.26 o superior (pipeline `decision`), `transformers serve`, vLLM 0.35.0, SGLang 1.0.0, Ollama y llama.cpp, MLX.
- Configuración de servido documentada: `--max-model-len 32768`, `--max-num-seqs 256`, `--logprobs-mode raw_logprobs` en vLLM; `--context-length 32768`, `--mem-fraction-static 0.85`, `--max-running-requests 256` en SGLang.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-27b-qwen3.8 | 27,36 B | 32.768 | Decision tipada con probabilidades | muse-spark-open | HF, Ollama, GGUF, MLX, NVFP4 |
| Qwen/Qwen3.8-27B (base) | no disponible en la informacion | no disponible | Generacion de texto multimodal | no disponible | HF |
| Clasificadores BERT de decision | no disponible | no disponible | Clasificacion de etiqueta unica | variable | HF |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparación se limita a parámetros, contexto, función y licencia.

## Limitaciones y advertencias

- Solo declara inglés; no hay soporte multilingüe documentado.
- No genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-step.
- Riesgo de alucinación estructural: al leer la distribución next-token, opciones mal definidas o criterios ambiguos pueden producir probabilidades poco informativas; la calibración se ajustó en un split concreto y puede no transferir a otros dominios.
- En vLLM y SGLang el prompt de decisión se construye desde la plantilla de chat y no desde `decision_template.jinja`, por lo que aproximadamente una de cada diez preguntas tipadas puede diferir en su respuesta principal respecto al repo (comprobado en una RTX PRO 6000).
- El `pipeline("decision")` requiere cargar primero el modelo y pasarlo manualmente; construirlo directamente produce una cabeza sin entrenar.
- Licencia muse-spark-open: es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de uso comercial, ya que no es una licencia estándar.
- El modelo está vinculado a la competición White Circle Halo; su mantenimiento y soporte a largo plazo no están garantizados.
- El tamaño del repo (54,7 GB) y los requisitos de VRAM limitan su despliegue a infraestructura con GPU de 80 GB o cuantizaciones derivadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Herramienta Halo: https://github.com/whitecircle/halo
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit
- NVFP4: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-NVFP4
- Ollama: https://ollama.com/kroonen-ai/kai-decider-27b-qwen3.8
