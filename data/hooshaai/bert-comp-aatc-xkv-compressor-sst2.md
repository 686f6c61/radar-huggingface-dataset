# Hooshaai/bert-comp-aatc-xkv-compressor-sst2

## Resumen

`bert-comp-aatc-xkv-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido con el operador `AATC_XKVCompressor` (Attention-Aware Cross-Layer KV Cache Compression) de la librería NeuralOps, mantenida por el autor Hooshaai (tahamajs). No es un modelo generativo ni un LLM: es un encoder BERT de 12 capas y dimensión oculta 768 destinado a clasificación binaria de texto en inglés.

El interés del repositorio es metodológico más que de rendimiento final: documenta un pipeline de compresión física con selección de rango por Pareto (`k = 256, 128, 64, 32`) y una rutina de "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`) que se activa cuando la caída de precisión supera el 2 % con una reducción superior a 1,10x. En este checkpoint el rango serializado es `k=32`, con 102.129.227 parámetros frente a los 109.483.778 del BERT base (reducción del 6,72 %, ratio de compresión 1,072x).

La relevancia práctica es limitada pero clara: sirve como ejemplo reproducible de compresión de un encoder pequeño y como referencia de que una reducción de parámetros del 6,7 % en esta configuración concreta degrada la precisión en SST-2 de 91,63 % (profesor) a 84,40 %, una pérdida de 7,23 puntos que el autor reporta como no recuperada por el healing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 102.129.227 (comprimido); 109.483.778 en el BERT base original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el BERT base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en `pytorch_model.bin` (float32/float16 segun el estado serializado, no especificado) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

La base es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 109.483.778 parámetros y dimensión oculta 768, afinado para clasificación de secuencias con dos etiquetas sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `aatc_xkv_compressor` (`AATC_XKVCompressor`, familia `kv_cache`), que el autor describe como compresión de caché KV consciente de la atención y entre capas. El resultado físico es un state dict de 102.129.227 parámetros, con factores de bajo rango y buffers de cuantización integrados, y una reducción del 6,72 % (ratio 1,072x).

El autor reporta una evaluación multi-rango sobre el split de validación de SST-2 (872 muestras) en una RTX 3090 de 24 GB. Los rangos `k=256`, `128`, `64` y `32` producen todos el mismo recuento de parámetros (102.129.227) y la misma precisión (84,40 %), lo que sugiere que el rango no altera el tamaño efectivo del checkpoint en esta implementación. La rutina de LoRA healing se describe como condicional (se dispara si la caída supera 2 puntos con reducción mayor que 1,10x); en la tabla publicada aparece como no aplicada (`LoRA Recovery Applied: False`) y la columna de precisión "healed" coincide con la zero-shot. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en un encoder de clasificación no sería esperable).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos estilo SST-2.
- Codificación de texto con el vocabulario `bert-base-uncased` (tokenización WordPiece en minúsculas).
- Inferencia por lotes mediante `BertForSequenceClassification` de Transformers tras reconstruir la topología comprimida con `compress_model`.
- Carga simplificada mediante la API `load_surgeried_model` de `neuralops.hub`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de pensamiento: es un clasificador, no un modelo instructivo.
- No hay soporte multilingüe declarado; el tag de idioma es únicamente `en`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede procesarse por lotes con `BertForSequenceClassification`, con la ventaja de un checkpoint de 0,2 GB que cabe en cualquier GPU consumer.
- Filtrado de retroalimentación en pipelines de datos: clasificar automáticamente comentarios de incidencias o tickets como positivos o negativos antes de enrutarlos, usando el modelo como primer nivel de triaje.
- Monitorización de reputación en redes sociales: puntuar menciones en inglés a escala con throughput alto gracias al tamaño reducido del encoder (102 M de parámetros).
- Validación de modelos comprimidos en investigación: el repositorio incluye `compression_summary.json` con telemetría de los rangos `k=256, 128, 64, 32`, lo que permite reproducir el estudio de Pareto y comparar curvas de compresión frente a precisión.
- Benchmark de referencia para técnicas de compresión: sirve como línea base documentada (profesor 91,63 % frente a comprimido 84,40 % en SST-2) para evaluar otros compresores de KV cache o métodos de destilación sobre BERT.
- Docencia y prototipado de despliegue: el código de "Quick Start" muestra el flujo completo de descarga, reconstrucción de topología comprimida y carga de pesos con `strict=False`, útil como ejemplo de integración de checkpoints no estándar en Transformers.
- Clasificación de polaridad en encuestas abiertas: procesar respuestas de texto libre en inglés y agregar la proporción de respuestas positivas por segmento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados, `verified: false`):

| Metrica | Valor | Notas |
|---|---|---|
| GLUE SST-2, validacion, accuracy | 84,40 % | Checkpoint serializado (`k=32`), zero-shot |
| GLUE SST-2, validacion, accuracy | 84,40 % | Tras LoRA healing (no aplicado, `LoRA Recovery Applied: False`) |
| GLUE SST-2, validacion, accuracy | 84,40 % | Rangos `k=256`, `128`, `64` y `32` (identicos) |
| GLUE SST-2, profesor (BERT base afinado) | 91,63 % | Baseline de referencia del autor |
| Delta de paridad frente al profesor | -7,23 % | Perdida reportada tras la compresion |

Evaluación realizada sobre el split de validación de SST-2 con 872 muestras en una NVIDIA GeForce RTX 3090 (24 GB). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, y no serían aplicables a un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-0,5 GB en float32 (102 M de parámetros) y aproximadamente 0,2-0,3 GB en float16; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090). Para evaluación por lotes a gran escala son adecuadas A100, H100 o L4, aunque el modelo está sobredimensionado para ellas.
- Cabe holgadamente en GPU consumer, incluidas iGPU con memoria compartida si se ejecuta en CPU.
- Opciones de despliegue: `transformers` con `BertForSequenceClassification` tras reconstruir la topología con `neuralops.core.compression_pipeline.compress_model`; la API `neuralops.hub.load_surgeried_model`; exportación a ONNX o TorchScript es posible pero no está documentada en la información disponible. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que el presupuesto de LoRA healing es de 45 segundos, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-aatc-xkv-compressor-sst2` (este) | 102,1 M (comprimido) | no disponible | 84,40 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor afinado, segun el autor) | 109,5 M | 512 tokens (BERT base) | 91,63 % | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| `roberta-base` afinado en SST-2 | ~125 M | 512 tokens | no disponible en la informacion proporcionada | MIT | Hugging Face, `transformers` |

La comparación relevante es frente al propio profesor: este checkpoint reduce un 6,72 % de parámetros a cambio de 7,23 puntos de precisión en SST-2. Un DistilBERT afinado en SST-2 ofrece una reducción de parámetros mucho mayor (~40 %) con un flujo de carga estándar en Transformers, aunque no se dispone de su cifra exacta en la información proporcionada.

## Limitaciones y advertencias

- La precisión cae 7,23 puntos respecto al profesor (84,40 % frente a 91,63 %), una degradación sustancial para una reducción de solo el 6,72 % de parámetros.
- El checkpoint no se carga con `from_pretrained` estándar: requiere reconstruir la topología comprimida con `compress_model` y cargar el state dict con `strict=False`, lo que añade fragilidad y dependencia de la versión de NeuralOps.
- El código de ejemplo de la model card referencia el repositorio `tahamajs/bert-comp-aatc-xkv-compressor-sst2`, mientras que el ID de este repositorio es `Hooshaai/bert-comp-aatc-xkv-compressor-sst2`; hay que ajustar el `repo_id` para que la descarga funcione.
- El resultado de 84,40 % está marcado como no verificado (`verified: false`) y procede únicamente del autor.
- Modelo exclusivamente en inglés y para una única tarea (sentimiento binario); no generaliza a otras tareas de clasificación sin reentrenamiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de clasificación en textos sarcásticos, negaciones complejas o dominios distintos de SST-2 (por ejemplo, reseñas largas o jerga técnica).
- Los sesgos del corpus SST-2 (reseñas de películas) y del BERT base en inglés se heredan sin mitigación documentada.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) debe respetarse igualmente.
- No hay información sobre cuantización, latencia ni soporte de despliegue en servidores de inferencia estándar; en producción habría que validar el pipeline de reconstrucción antes de adoptarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-aatc-xkv-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/aatc_xkv_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
