# klamas/prompt-injection-guard-base-fp16

## Resumen

Prompt Injection Guard — fp16 es una conversión de precisión del clasificador multilingüe `Horizon-Labs/prompt-injection-guard-base` (revisión v2.3), publicado por el usuario klamas. El modelo original lo desarrolla Horizon Labs y está diseñado para detectar inyecciones de prompt, tanto directas como indirectas, y ataques de tipo jailbreak en entradas de texto. Esta variante concreta no introduce cambios de arquitectura ni de tokenizador: únicamente convierte los pesos de float32 a float16 y ajusta `config.json` para que el checkpoint cargue de forma nativa en fp16 sin upcast implícito.

La arquitectura es `ModernBertForSequenceClassification` con 307.531.778 parámetros (aproximadamente 308M), un encoder transformer bidireccional de la familia ModernBERT adaptado a clasificación binaria con etiquetas `SAFE` e `INJECTION`. La salida es un tensor `logits` de forma `[batch, 2]` con puntuaciones pre-softmax para cada clase, lo que permite tanto una decisión dura por `argmax` como una decisión umbralizada sobre `P(injection)`.

La relevancia de esta ficha está en el contexto de seguridad de LLM y agentes: un clasificador ligero de 308M que cabe en una GPU de 4 GB y que puede desplegarse como guardarraíl en pipelines de agentes, APIs o sistemas RAG. El repo incluye pesos en safetensors y un artefacto ONNX fp16 (opset 17, atención eager, batch y secuencia dinámicos) para inferencia en CPU o GPU con ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer bidireccional) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenamiento/evaluación con `max_length=1024`; receta de ventanas de 2048 tokens con max-pool para documentos largos |
| Tipos de cuantizacion | fp16 (esta variante); el modelo base se distribuye en fp32 |
| Idiomas soportados | multilingüe (sin listado explícito de idiomas en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (615 MB), ONNX fp16 (616 MB, opset 17) |
| Tarea | text-classification (2 clases: SAFE / INJECTION) |
| Tamano del repo | 1.3 GB |
| Modelo base | Horizon-Labs/prompt-injection-guard-base (revisión v2.3) |
| Libreria | transformers |
| Toolchain de conversion | Python 3.13, onnxruntime 1.32 (`float16` converter, `keep_io_types=True`), safetensors 0.8 |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForSequenceClassification` estándar: un encoder ModernBERT con 307.531.778 parámetros que produce dos logits por secuencia de entrada, correspondientes a las clases `SAFE` e `INJECTION`. La cabeza de clasificación es lineal sobre la representación agregada del encoder. El tokenizador y el mapeo de etiquetas son idénticos a los del modelo padre en v2.3, e incluyen la corrección del fallo de escapes ANSI OSC introducida en v2.2.2.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO o ajuste fino supervisado; esos datos pertenecen a la model card del modelo padre y no se reproducen aquí. Lo que sí se documenta es el proceso de conversión: solo se castearon los pesos de float32 a float16, con verificación de que ningún peso desborda el rango de fp16. La evaluación de calidad de la conversión se hizo contra el modelo fp32 v2.3 sobre 400 textos del `Horizon-Labs/prompt-injection-eval-suite` (40 por fichero, `max_length=1024`), midiendo acuerdo de decisión binaria con umbral 0,5 y diferencia absoluta de probabilidad.

## Capacidades

- Clasificación binaria de texto en dos clases: `SAFE` e `INJECTION`.
- Detección de inyección de prompt directa e indirecta, según la descripción del modelo padre.
- Detección de jailbreaks y entradas adversariales orientadas a manipular LLM.
- Salida de logits crudos `[batch, 2]` que permiten `argmax`, softmax con umbral configurable o calibración externa.
- Procesamiento multilingüe (el tag de idioma es `multilingual`; no se detalla la lista de idiomas).
- Inferencia por lotes con batch y secuencia dinámicos en el artefacto ONNX.
- Integración con vLLM mediante `--convert classify` y endpoint `/classify`.
- Compatible con text-embeddings-inference y endpoints según los tags del repo.
- No soporta generación de texto, tool calling, agentes ni visión: es exclusivamente un clasificador.

## Casos de uso

- Guardarraíl de entrada en agentes LLM: cada mensaje de usuario o fragmento recuperado se clasifica antes de pasarlo al modelo generativo; si `P(injection)` supera el umbral, se bloquea o se sanea la entrada. El tamaño de 308M y el fp16 permiten ejecutarlo en la misma GPU que el modelo principal o en CPU.
- Protección de pipelines RAG: los documentos recuperados pueden contener inyecciones indirectas incrustadas en el texto; el clasificador se aplica a cada fragmento recuperado antes de insertarlo en el contexto del LLM.
- Moderación de contenido en APIs públicas: clasificación por lotes de peticiones entrantes con ONNX Runtime y batch dinámico para filtrar intentos de jailbreak antes de llegar al backend.
- Auditoría de logs y conversaciones: procesamiento offline de historiales para detectar intentos de inyección y generar métricas de abuso por cliente o por periodo.
- Filtro en herramientas de agentes: clasificar las respuestas de herramientas externas (resultados de búsqueda, salidas de APIs de terceros) antes de realimentarlas al agente, mitigando inyección indirecta.
- Despliegue en edge o entornos con poca VRAM: con pesos de aproximadamente 0,6 GB en fp16 cabe en una GPU de 4 GB, lo que permite ejecutar el guardarraíl junto a otros servicios en hardware modesto.
- Evaluación comparativa de robustez: usar el clasificador como juez binario en suites de red teaming para medir la tasa de éxito de ataques de inyección contra distintos LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la conversión fp16 frente al modelo fp32 v2.3:

| Artefacto | Acuerdo de decisión (umbral 0,5) | Máx. \|ΔP\| | Media \|ΔP\| |
|---|---|---|---|
| `onnx/model_fp16.onnx` | 1.000 | 4,5e-3 | 9,5e-5 |
| `model.safetensors` (carga fp16 estricta) | 1.000 | 5,2e-3 | 1,3e-4 |

La puerta de cuantización del repo padre exige un acuerdo ≥ 0,995; ambos artefactos la superan sin ningún cambio de decisión. No se reportan métricas absolutas de precisión, recall o F1 del clasificador en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: pesos de aproximadamente 0,6 GB en fp16; con activaciones y overhead de runtime, cabe holgadamente en una GPU de 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3050/3060, T4, L4, A10, A100 y H100 son válidas. Para lotes grandes conviene más VRAM por el batch dinámico.
- CPU: el artefacto ONNX fp16 puede ejecutarse con `CPUExecutionProvider`; para cargas sostenidas se recomienda `CUDAExecutionProvider`.
- Opciones de despliegue: transformers (`from_pretrained`), ONNX Runtime, vLLM (`vllm serve ... --convert classify --dtype half`) y text-embeddings-inference según los tags.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 308M con secuencias de hasta 1024 tokens, se espera un coste por lote muy inferior al de un LLM generativo, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel estructural, la alternativa directa es el propio modelo padre:

| Modelo | Parámetros | Precisión | Contexto de evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klamas/prompt-injection-guard-base-fp16 | 307.531.778 | fp16 | 1024 tokens (`max_length`) | Apache-2.0 | Hugging Face |
| Horizon-Labs/prompt-injection-guard-base (v2.3) | 307.531.778 | fp32 | 1024 tokens (`max_length`) | Apache-2.0 | Hugging Face |

Otros clasificadores de seguridad de LLM comparables: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no razona, no responde preguntas ni ejecuta herramientas.
- El umbral por defecto de 0,5 sobre `P(injection)` es una elección de despliegue; en producción conviene calibrarlo según la tasa de falsos positivos y falsos negativos tolerada.
- Para documentos de más de aproximadamente 2k tokens hay que aplicar la receta de ventanas de 2048 tokens con max-pool del modelo padre; una clasificación sobre el texto completo truncado puede perder inyecciones en zonas no vistas.
- No se detalla la lista de idiomas cubiertos ni el rendimiento por idioma; el tag `multilingual` no garantiza cobertura uniforme.
- Riesgo de alucinación no aplica como tal, pero sí de falsos negativos ante ataques novedosos o codificaciones no vistas en entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` y citar al autor original (Horizon Labs).
- El repositorio es una conversión de precisión, no un modelo nuevo; los bugs o carencias del modelo padre se heredan.
- La model card advierte de que el fichero `SHA256SUMS` de la revisión v2.3 del padre describía blobs antiguos y fallaba la verificación; los digests corregidos están en el tag `v2.3.1` (ficheros idénticos a v2.3).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klamas/prompt-injection-guard-base-fp16
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Tag de checksums corregidos del padre: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base/tree/v2.3.1
- Dataset de evaluación: https://huggingface.co/datasets/Horizon-Labs/prompt-injection-eval-suite
- Organización Horizon Labs: https://huggingface.co/Horizon-Labs
