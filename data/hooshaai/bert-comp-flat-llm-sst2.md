# Hooshaai/bert-comp-flat-llm-sst2

## Resumen

`bert-comp-flat-llm-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` y ajustado sobre GLUE SST-2, publicado por el usuario Hooshaai dentro del ecosistema NeuralOps. No es un modelo generativo ni un LLM en el sentido habitual: es un BERT-Base encoder-only de 12 capas y dimensión oculta 768, sometido a una compresión física mediante el compresor `flat_llm` (`FLATLLMCompressor`) y posteriormente "curado" con adaptadores LoRA de bajo rango.

El checkpoint empaquetado corresponde al rango de exhibición `k=32`, con 84.004.322 parámetros frente a los 109.483.778 del BERT-Base original, lo que supone una reducción del 23,27 % y una ratio de compresión física de 1,303x. El repositorio ocupa 0,2 GB e incluye pesos en `pytorch_model.bin`, configuración, resumen de compresión y activos del tokenizador estándar de BERT uncased.

Su relevancia es metodológica más que de producto: documenta una técnica de poda de canales de salida guiada por activaciones, con recuperación mediante LoRA, y publica la evaluación multi-rango (k=256, 128, 64 y 32) que permite inspeccionar el compromiso entre compresión y precisión. El propio autor etiqueta el modelo como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT-Base), 12 capas, D=768, con capas Linear sustituidas por `PrunedChannelLinear` de almacenamiento factorizado |
| Parametros totales | 84.004.322 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | No disponible; los artefactos se distribuyen en `pytorch_model.bin` (float32/float16 segun el estado serializado, no especificado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizador en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |
| Libreria | `neuralops` |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | `nyu-mll/glue`, configuracion `sst2`, split `validation` |
| Tarea | Clasificacion de texto (analisis de sentimiento binario) |
| Rango de compresion | `k=32` (rango de exhibicion empaquetado) |
| Ratio de compresion | 1,303x (-23,27 % de parametros) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estándar: transformer encoder-only con 12 capas, 768 dimensiones ocultas y 109.483.778 parámetros, preentrenado por Google y ajustado para clasificación binaria sobre GLUE SST-2. Sobre esa base, NeuralOps aplica el compresor `flat_llm`, cuyo procedimiento es el siguiente: primero recolecta la energía por canal de salida a partir de activaciones de calibración; después ordena los canales por energía; conserva los `k` canales con mayor energía, con `k = round(keep_ratio * out_features)`; y finalmente reemplaza cada capa `Linear` por una `PrunedChannelLinear` con almacenamiento factorizado. Opcionalmente admite esparsidad estructurada 2:4, aunque esa opción es solo de cómputo y no reduce el almacenamiento salvo que se use un kernel disperso.

El pipeline de recuperación aplica LoRA "healing" cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. En este caso, con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos, la precisión pasa del 69,27 % zero-shot al 78,10 % tras el ajuste LoRA. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). El profesor original alcanza el 91,63 % de precisión, por lo que la paridad final es de -13,53 puntos.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) en inglés, con dos etiquetas de salida.
- Codificación de texto en inglés mediante el tokenizador `bert-base-uncased` estándar (vocabulario de 30.522 tokens, minúsculas, sin acentos).
- Extracción de representaciones contextuales a nivel de token y de secuencia, aprovechable para tareas derivadas de clasificación o embedding.
- No soporta generación de texto, razonamiento multi-paso ni modo "thinking".
- No soporta tool calling ni function calling.
- No soporta agentes ni planificación.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés; el vocabulario uncased no cubre de forma fiable otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo clasifica cada reseña en positiva o negativa con una precisión del 78,10 % en SST-2, suficiente para agregados de opinión a gran escala donde el coste por inferencia prima sobre la precisión individual.
- Moderación de comentarios y detección de toxicidad indirecta: como clasificador binario de polaridad, puede integrarse como primera etapa de filtrado en pipelines de moderación, dejando los casos dudosos a un modelo mayor.
- Monitorización de marca en redes sociales: procesamiento por lotes de menciones en inglés para calcular series temporales de sentimiento, aprovechando el reducido tamaño del checkpoint (0,2 GB) para despliegue en CPU.
- Enriquecimiento de datasets para entrenamiento: etiquetado automático de grandes volúmenes de texto en inglés como paso previo a modelos de mayor tamaño, con la ventaja de que el modelo es ligero y determinista.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para comparar técnicas de poda de canales guiada por activaciones frente a destilación o cuantización, dado que el repositorio publica la telemetría de los rangos k=256, 128, 64 y 32.
- Evaluación de pipelines de recuperación LoRA: permite medir el coste y el beneficio de un ajuste LoRA de 50 pasos con r=8 tras una poda agresiva, con presupuesto de 45 segundos en una RTX 3090.
- Clasificación en entornos con restricciones de memoria: al reducir parámetros un 23,27 %, encaja en dispositivos donde el BERT-Base completo resulta ajustado, siempre que la caída de precisión sea aceptable.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint empaquetado, k=32, con LoRA) | 78,10 % |
| GLUE SST-2 Validation Accuracy (zero-shot, sin LoRA) | 69,27 % |
| Teacher Baseline (`google-bert/bert-base-uncased` ajustado) | 91,63 % |
| Parity Delta frente al teacher | -13,53 % |

Evaluación multi-rango publicada por el autor (RTX 3090, 872 muestras de validación):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Parity vs Teacher (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % (LoRA) | -13,53 % |
| 128 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % (LoRA) | -13,53 % |
| 64 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % (LoRA) | -13,53 % |
| 32 (empaquetado) | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % (LoRA) | -13,53 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,3-0,7 GB en float32 para los 84 millones de parámetros, más el overhead de activaciones; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs de gama de entrada (GTX 1650, RTX 3050) e incluso para CPU.
- Cabe en GPU de consumo sin problema; también es viable en inferencia solo CPU con latencias de milisegundos por secuencia corta.
- Opciones de despliegue: la model card documenta carga mediante `transformers` (`BertForSequenceClassification`) combinada con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topología comprimida antes de cargar el state dict. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estas herramientas no aplican de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ajuste LoRA documentado consumió 50 pasos en un presupuesto de 45 segundos sobre una RTX 3090, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-flat-llm-sst2` | 84.004.322 (comprimido) | No disponible (base: 512) | 78,10 % (declarado) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (teacher ajustado) | 109.483.778 | 512 | 91,63 % (baseline del autor) | Apache 2.0 (modelo base) | Hugging Face, libreria `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66.955.778 | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, libreria `transformers` |
| `roberta-base` ajustado en SST-2 | 124.645.890 | 512 | No disponible en la informacion proporcionada | MIT | Hugging Face, libreria `transformers` |

La comparativa se limita a parámetros, contexto y licencia; no se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, salvo el baseline del teacher declarado por el propio autor.

## Limitaciones y advertencias

- La precisión declarada (78,10 %) queda 13,53 puntos por debajo del teacher (91,63 %); para producción con requisitos de precisión altos, el checkpoint no es adecuado sin un ajuste adicional.
- Los resultados del `model-index` están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El modelo está etiquetado como experimental por el autor; el compresor `FLATLLMCompressor` pertenece a la familia `experimental` de NeuralOps.
- La carga no es directa con `from_pretrained`: es necesario reconstruir primero la topología comprimida con `compress_model` y después cargar el state dict con `strict=False`, lo que incrementa el riesgo de errores silenciosos de carga.
- Solo soporta inglés; el tokenizador uncased no maneja bien texto con acentos, mayúsculas significativas ni otros idiomas.
- No es un modelo generativo: no puede usarse para chat, resumen, traducción ni razonamiento; cualquier uso fuera de clasificación binaria requiere reentrenamiento de la cabeza.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio alejado de SST-2 (reseñas de cine).
- La licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que conviene revisar; la model card enlaza la licencia al repositorio de NeuralOps en GitHub.
- El repositorio tiene 72 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- La evaluación se realizó sobre 872 muestras de validación de SST-2 en una única GPU; no hay datos de robustez fuera de dominio ni de sesgo demográfico.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-flat-llm-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `flat_llm`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/flat_llm.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
