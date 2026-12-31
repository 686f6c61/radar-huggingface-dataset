# aili-yasi/bert-finetuned-ner

## Resumen

`aili-yasi/bert-finetuned-ner` es un modelo de reconocimiento de entidades nombradas (NER) obtenido al afinar `google-bert/bert-base-cased` sobre un conjunto de datos no identificado en su model card. lo publica el usuario `aili-yasi` en Hugging Face con licencia Apache 2.0 y pipeline `token-classification`, lo que lo hace directamente consumible con la librería `transformers`.

El modelo cuenta con 107.726.601 parámetros en pesos completos (el tamaño habitual de BERT-base en versión cased, con cabecera de clasificación por token) y un repositorio de 1,3 GB en formato safetensors. Su relevancia es acotada: se trata de un checkpoint generado automáticamente con `Trainer` a partir de una plantilla, sin model description completada, sin idioma declarado y con descargas y likes nulos en el momento de la consulta.

El autor reporta sobre su conjunto de evaluación una pérdida de 0,0604, precisión de 0,9372, recall de 0,9517, F1 de 0,9444 y accuracy de 0,9864. Esos números son la única evidencia de calidad disponible y no van acompañados de identificación del dataset ni de métricas por tipo de entidad, por lo que no permiten valorar su comportamiento real en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer bidireccional) con cabecera de clasificacion por token; derivado de `google-bert/bert-base-cased` |
| Parametros totales | 107.726.601 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la arquitectura base BERT-base-cased admite 512 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible (el modelo base es `bert-base-cased`, en ingles, pero la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Libreria | transformers |
| Tamano del repositorio | 1,3 GB |
| Modelo base | bert-base-cased |

## Arquitectura y entrenamiento

Se trata de un BERT estándar (encoder transformer con atención bidireccional completa) al que se ha añadido una capa de clasificación por token para etiquetado de secuencias. El checkpoint parte de `bert-base-cased` y se afinó con el `Trainer` de `transformers`, según queda reflejado por el tag `generated_from_trainer`. No consta ninguna modificación arquitectónica, técnica de decodificación especulativa ni mecanismo híbrido.

El procedimiento de entrenamiento que declara el autor usa una tasa de aprendizaje de 2e-05, tamaño de lote de train y evaluación de 8, semilla 42, optimizador `ADAMW_TORCH_FUSED` con betas (0,9; 0,999) y epsilon 1e-08, planificador lineal y 3 épocas. Se registran 5268 pasos al final de la tercera época, con pérdida de entrenamiento descendente (0,0773 en la época 1, 0,0337 en la 2 y 0,0212 en la 3) y una validación que se estanca entre 0,0642 y 0,0604, lo que sugiere convergencia rápida y posible sobreajuste leve. El conjunto de datos de entrenamiento y evaluación no está identificado: la model card lo describe literalmente como "unknown dataset". Las versiones de framework declaradas son `Transformers 5.24.1`, `Pytorch 2.14.1+cu130`, `Datasets 5.0.1` y `Tokenizers 0.23.3`.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas (NER) sobre texto en mayúsculas y minúsculas, heredando el vocabulario cased de `bert-base-cased`.
- Etiquetado secuencial en general (no consta el esquema de etiquetas usado, por lo que no se puede afirmar el conjunto de tipos de entidad soportados).
- Inferencia por lotes con `transformers` (`pipeline("token-classification")`), con soporte para aceleración en GPU.
- Compatibilidad con `endpoints_compatible`, según los tags del Hub.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes, multi-step reasoning ni modos de razonamiento explícitos.
- No consta capacidad de generación de texto, visión, audio ni matemáticas; es un modelo discriminativo de etiquetado, no generativo.
- Capacidades multilingües: no disponible; el modelo base es de inglés, pero la model card no lo declara.

## Casos de uso

- Extracción de entidades en documentos estructurados (facturas, contratos, partes médicos): usar la salida de `token-classification` para identificar nombres, organizaciones o fechas mediante las etiquetas del esquema empleado en el afinado, siempre que el esquema sea compatible con el que se entrenó.
- Normalización y anonimización de datos personales antes de volcados a analítica: el modelo permite localizar menciones a entidades y sustituirlas por marcadores, útil como paso previo a procesos de minimización de datos.
- Enriquecimiento de registros en bases de datos: extraer entidades de campos de texto libre (descripciones, observaciones) y almacenarlas en columnas estructuradas para búsqueda facetada.
- Indexación semántica y extracción de entidades para motores de búsqueda corporativos: el modelo puede preprocesar documentos antes de construir índices o grafos de conocimiento.
- Clasificación de menciones en moderación de contenidos: señalar personas, organizaciones o localizaciones en texto de usuario para revisión posterior, dado que el etiquetado no genera texto y por tanto no introduce contenido inventado.
- Evaluación comparativa y baseline de investigación: al ser un `Trainer` de referencia con hiperparámetros documentados (2e-05, 3 épocas, batch 8), sirve como punto de partida reproducible para comparar estrategias de afinado de BERT en NER.

## Benchmarks y rendimiento

Los datos disponibles proceden exclusivamente de la model card del autor. El campo `model-index` está vacío (`results: []`), por lo que no hay benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

| Métrica (conjunto de evaluación no identificado) | Valor |
|---|---|
| Loss | 0,0604 |
| Precision | 0,9372 |
| Recall | 0,9517 |
| F1 | 0,9444 |
| Accuracy | 0,9864 |

Evolución por época reportada por el autor:

| Época | Step | Validation Loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 1756 | 0,0642 | 0,9138 | 0,9384 | 0,9259 | 0,9826 |
| 2.0 | 3512 | 0,0656 | 0,9361 | 0,9487 | 0,9423 | 0,9861 |
| 3.0 | 5268 | 0,0604 | 0,9372 | 0,9517 | 0,9444 | 0,9864 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 (pesos completos de 107,7 M de parámetros) del orden de 0,43 GB solo en pesos, más activaciones; la cifra exacta no está publicada.
- El tamaño del repositorio en el Hub es de 1,3 GB, lo que sugiere que el repositorio incluye pesos en fp32 y artefactos adicionales del entrenamiento.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para un BERT-base; modelos de referencia como RTX 4090, A100 o H100 quedan muy sobredimensionados para esta carga.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, `TorchServe`, `TGI` si se exporta en formato compatible, y conversión a ONNX para despliegue optimizado; no se distribuyen pesos GGUF por lo que `llama.cpp` y `Ollama` no lo consumen directamente.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aili-yasi/bert-finetuned-ner` | 107,7 M | no disponible (base BERT-base: 512 tokens) | F1 0,9444, accuracy 0,9864 en dataset no identificado | Apache 2.0 | Hub de Hugging Face, 0 descargas |
| `dslim/bert-base-NER` | ~110 M | 512 tokens | no disponible en la informacion proporcionada | MIT | Hub de Hugging Face |
| `dbmdz/bert-large-cased-finetuned-conll03-english` | ~340 M | 512 tokens | no disponible en la informacion proporcionada | MIT | Hub de Hugging Face |
| `google-bert/bert-base-cased` (base sin afinar) | ~110 M | 512 tokens | no disponible (modelo preentrenado, sin cabecera NER) | Apache 2.0 | Hub de Hugging Face |

La comparación cuantitativa con alternativas no es posible con la información proporcionada: el modelo no declara el esquema de etiquetas ni el dataset, por lo que sus métricas no son directamente equiparables a las de checkpoints NER entrenados sobre CoNLL-2003 o similares.

## Limitaciones y advertencias

- Dataset de entrenamiento y evaluación no identificado ("unknown dataset"): las métricas reportadas (F1 0,9444, accuracy 0,9864) no son reproducibles ni comparables con otros modelos, porque se desconoce el esquema de etiquetas y la distribución de los datos.
- Model card incompleta: las secciones "Model description", "Intended uses & limitations" y "Training and evaluation data" aparecen como "More information needed", y el aviso de la propia plantilla indica que debe revisarse y completarse.
- Riesgo de alucinación: al ser un modelo de clasificación por token y no generativo, no inventa texto, pero sí puede etiquetar falsos positivos (entidades inexistentes) con más frecuencia en dominios distintos al de entrenamiento.
- Sesgos conocidos: no disponible; al heredar de `bert-base-cased`, es probable que arrastre los sesgos demográficos y geográficos del corpus de preentrenamiento, aunque no se documentan.
- Limitaciones de idioma: la model card no declara idiomas; el modelo base es de inglés con vocabulario cased, por lo que el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Limitación de contexto: no se especifica el máximo de tokens; hereda el límite de posición de BERT-base (512 tokens), lo que obliga a trocear documentos largos y puede romper entidades a caballo entre fragmentos.
- Ausencia de cuantizaciones publicadas: no hay versiones GGUF, AWQ ni GPTQ, lo que limita su despliegue en entornos sin soporte de safetensors/PyTorch.
- Madurez y soporte: 0 descargas y 0 likes en el momento de la consulta, con última actualización el 2026-12-31; no hay evidencia de mantenimiento posterior.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; no se han declarado restricciones adicionales.
- Antes de cualquier uso en producción es imprescindible reentrenar o validar con un conjunto propio etiquetado, e inspeccionar `config.json` para conocer el esquema exacto de `id2label`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aili-yasi/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Repositorio de la librería transformers: no disponible en la informacion proporcionada
- Paper de BERT: no disponible en la informacion proporcionada
