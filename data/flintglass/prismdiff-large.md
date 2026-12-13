# flintglass/PrismDiff-Large

## Resumen

PrismDiff-Large es un codificador de clasificación de texto de 395 millones de parámetros desarrollado por Flintglass Labs, afinado a partir de answerdotai/ModernBERT-large. Su tarea es la revisión automática de pull requests: recibe el título, la descripción, el diff unificado y el fichero base de un PR, y emite un veredicto binario (aprobar o solicitar cambios) junto con una categoría de bug entre ocho clases posibles. Está pensado como un filtro de alta precisión y baja latencia que se ejecuta antes de la revisión humana.

El modelo se entrenó sobre PrismDiff-Hard-Corpus, un corpus 100 % sintético de pares contrafactuales de diffs verificados por ejecución, distribuidos en 14 dominios de ingeniería en entrenamiento y evaluados sobre 4 dominios no vistos. La propuesta de valor es que un encoder de 395M supera en precisión de pares a modelos generativos de 27B a 120B parámetros evaluados zero-shot, a una fracción del coste computacional.

Se distribuye bajo licencia Apache-2.0 con pesos PyTorch (safetensors) y un ONNX FP32 de paridad exacta verificada (diferencia máxima absoluta de 6,00e-06 frente a PyTorch). No incluye pesos INT8 porque la cuantización dinámica degradaba la precisión de pares al 47,80 %. El contexto de inferencia recomendado es de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer), cabeza de clasificación de secuencias |
| Parametros totales | 395.840.521 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (max_length usado en inferencia) |
| Tipos de cuantizacion | FP32 PyTorch y ONNX FP32; INT8 descartado por pérdida de precisión |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx) |
| Etiquetas de salida | 9 (0 = APPROVE; 1-8 = categorías de bug) |
| Modelo base | answerdotai/ModernBERT-large |
| Dataset de entrenamiento | flintglass/PrismDiff-Hard-Corpus |
| Tamaño del repo | 3,2 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-large con 395M de parámetros, adaptado como AutoModelForSequenceClassification con num_labels=9. No es un modelo generativo: produce logits de clasificación directamente, lo que elimina la latencia de decodificación autoregresiva y permite procesar diffs completos en una sola pasada. La entrada combina metadatos del PR (título, descripción), el diff unificado y el fichero base, truncados a 2048 tokens.

El entrenamiento se realizó sobre PrismDiff-Hard-Corpus, un conjunto 100 % sintético generado por un pipeline dual de dos modelos (openai/gpt-oss-120b y google/gemma-4-26b-a4b-it) con verificación por ejecución. El corpus impone cero solapamiento de dominios entre splits: 14 dominios en entrenamiento, 2 en validación (300 pares) y 4 en el test duro (500 pares contrafactuales, 1.000 diffs). El checkpoint (época 6) y el umbral (0,20) se seleccionaron exclusivamente sobre validación, con una precisión de pares de validación del 83,67 %. No se documenta RLHF ni DPO; el ajuste es supervisado sobre etiquetas de bug y aprobación.

La regla de decisión publicada es p_bug = 1,0 - softmax(logits)[0], con veredicto REQUEST_CHANGES si p_bug supera el umbral (0,50 por defecto para un FPR del 5,60 %, o 0,20 ajustado en validación) y categoría predicha mediante argmax sobre logits[1:] + 1.

## Capacidades

- Clasificación binaria de PRs: aprobar o solicitar cambios con una probabilidad calibrada de bug.
- Categorización de bugs en 8 clases: off_by_one_boundary, null_empty_edge_case, security_auth_bypass, state_mutation_aliasing, numerical_rounding_overflow, ordering_tiebreak_logic, error_handling_swallow y expiry_window_logic.
- Detección de bugs quirúrgicos en pares contrafactuales: distingue un PR limpio de su versión con un bug inyectado mínimamente.
- Procesamiento de diffs unificados junto con el fichero base, lo que permite razonar sobre el contexto del cambio, no solo sobre las líneas modificadas.
- Inferencia nativa en transformers y onnxruntime sin código personalizado.
- Ejecución en CPU viable gracias al tamaño del encoder y al ONNX FP32 de paridad exacta.
- Capacidades multilingües: no disponibles; el modelo solo declara inglés.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador, no un generador.

## Casos de uso

- Puerta de calidad en CI/CD: ejecutar el modelo sobre cada PR antes del merge y bloquear automáticamente aquellos con p_bug por encima de 0,50, reduciendo la carga de revisores humanos en cambios de bajo riesgo.
- Triaje y priorización de revisiones: usar la categoría de bug predicha para enrutar el PR al revisor especialista adecuado (por ejemplo, security_auth_bypass a seguridad, numerical_rounding_overflow a equipos de cálculo numérico).
- Detección de regresiones en cambios pequeños: el modelo está entrenado para detectar bugs de un solo carácter o una sola condición, como cambiar >= por >, un caso que los revisores humanos y los linters suelen pasar por alto.
- Filtro previo a modelos generativos: usar PrismDiff-Large como primera etapa barata que descarta PRs limpios y reserva los modelos generativos grandes solo para los casos ambiguos, reduciendo el coste de inferencia.
- Análisis retrospectivo de historial de commits: clasificar PRs ya fusionados para identificar patrones de bug recurrentes por dominio y alimentar métricas de calidad del equipo.
- Despliegue en entornos con CPU: al ser un encoder de 395M con ONNX FP32, puede ejecutarse en servidores sin GPU, lo que facilita su integración en infraestructura de CI existente.
- Auditoría de seguridad en cambios de autenticación: la clase security_auth_bypass permite señalizar específicamente diffs que tocan lógica de autorización, como caso de uso de revisión reforzada.

## Benchmarks y rendimiento

Evaluación sobre PrismDiff-Hard (hard_test, n = 500 pares contrafactuales / 1.000 diffs, 4 dominios no vistos). La precisión de pares solo otorga crédito si el modelo aprueba el PR limpio y señala el contrafactual con bug.

| Modelo | Pairwise Acc | Bug F1 | Hard-Benign FPR | Bug Recall | 8-Class Cat Acc |
|---|---:|---:|---:|---:|---:|
| PrismDiff-Large (th=0,50, 395M) | 80,80 % | 88,84 % | 5,60 % | 84,40 % | 80,20 % |
| PrismDiff-Large (th=0,20, 395M) | 80,20 % | 89,34 % | 9,00 % | 88,00 % | 83,40 % |
| Gemma-4-31B-IT | 53,80 % | 75,88 % | 26,60 % | 77,40 % | 63,40 % |
| Qwen3.8-27B | 51,80 % | 76,49 % | 35,00 % | 83,60 % | 66,00 % |
| Qwen3.6-35B-A3B | 50,40 % | 74,88 % | 35,00 % | 80,80 % | 63,00 % |
| GPT-OSS-120B | 47,00 % | 74,62 % | 41,80 % | 84,40 % | 63,80 % |
| DeepSeek-V3.2 | 39,20 % | 73,12 % | 53,40 % | 88,40 % | 72,00 % |

Los modelos de referencia se evaluaron zero-shot, sin ajuste sobre el corpus. El umbral 0,50 por defecto ofrece el mejor equilibrio con un FPR del 5,60 %; el umbral 0,20 mejora la exhaustividad y la precisión de categoría a costa de duplicar aproximadamente el FPR.

## Requisitos de hardware

- VRAM estimada: unos 1,6 GB para pesos FP32 (1584,2 MB el ONNX), más memoria de activaciones para secuencias de 2048 tokens; en la práctica cabe holgadamente en 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 sobran para esta carga. El modelo también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), onnxruntime (pesos FP32 de paridad exacta), y servidores de inferencia compatibles con modelos de clasificación de transformers. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (395M, encoder, sin decodificación) se espera una latencia muy inferior a la de los modelos generativos comparados, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Pairwise Acc (hard_test) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| PrismDiff-Large | 395M | Encoder clasificador | 2048 | 80,80 % (th=0,50) | Apache-2.0 | Hugging Face, pesos PyTorch + ONNX |
| Gemma-4-31B-IT | 31B | Generativo | no disponible | 53,80 % | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | Generativo | no disponible | 51,80 % | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | Generativo (MoE) | no disponible | 47,00 % | no disponible | Hugging Face |

La comparación no es del todo equivalente: los modelos generativos se evaluaron zero-shot y no están especializados en revisión de diffs, mientras que PrismDiff-Large está afinado específicamente para la tarea. Aun así, el resultado muestra que un encoder pequeño y especializado puede superar en esta tarea concreta a modelos generativos mucho mayores, a costa de perder generalidad.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte de otros idiomas, por lo que su uso en equipos con PRs en castellano u otras lenguas no está validado.
- Corpus 100 % sintético: todos los splits fueron generados por el mismo pipeline de dos modelos, lo que puede introducir sesgos de distribución y limitar la generalización a código real escrito por humanos.
- Riesgo de sobreajuste a los 14 dominios de entrenamiento: el rendimiento en dominios de ingeniería no representados en el corpus no está medido.
- Falsos positivos: con el umbral por defecto el FPR es del 5,60 % sobre PRs benignos difíciles; en producción esto puede generar fricción si se bloquea el merge automáticamente.
- Falsos negativos: la exhaustividad de bugs es del 84,40 % con el umbral por defecto, por lo que aproximadamente uno de cada seis bugs no se detectaría.
- No es un generador: no produce explicaciones ni parches, solo una etiqueta y una probabilidad; requiere un sistema externo para la comunicación al usuario.
- Sin cuantización INT8: la única opción publicada es FP32, lo que descarta despliegues con pesos de 8 bits.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones del modelo base ModernBERT-large, también Apache-2.0.
- Sin datos de latencia ni throughput publicados: la planificación de capacidad en producción requiere medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-Large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
