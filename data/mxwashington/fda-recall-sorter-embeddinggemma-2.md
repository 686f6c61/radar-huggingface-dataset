# mxwashington/fda-recall-sorter-embeddinggemma-2

## Resumen

El modelo `fda-recall-sorter-embeddinggemma-2` es un clasificador de texto multietiqueta desarrollado por el usuario `mxwashington` que ordena automáticamente los motivos de retirada de alimentos (`Reason for Recall`) publicados por la FDA en siete categorías de peligro: `allergen`, `pathogen`, `contamination`, `mislabeling`, `processing_failure`, `regulatory_violation` y `other`. Se trata de un ajuste fino del modelo base `google/embeddinggemma-2` de Google DeepMind, cargado en modo solo texto (sin las ramas de visión y audio), con 271 millones de parámetros en el backbone y una cabeza lineal de 7 salidas.

El modelo resuelve un problema concreto de triaje en el dominio de la seguridad alimentaria: convertir texto libre descriptivo en etiquetas estructuradas de peligro para permitir el análisis agregado, la priorización y la monitorización de retiradas. Es relevante como ejemplo de ajuste fino eficiente de un modelo de embeddings moderno para una tarea de clasificación de nicho, con un coste de entrenamiento de apenas 11 minutos en una NVIDIA L4.

La ficha corresponde a una *research preview* publicada en diciembre de 2026, con licencia Apache 2.0, orientada a experimentación y no a la toma de decisiones reales de seguridad alimentaria. El modelo solo soporta inglés y su ventana de contexto efectiva está limitada por el entrenamiento a 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (solo texto, hidden_dim 768) + mean pooling con máscara + Dropout(0.1) + Linear(768, 7) |
| Parametros totales | 271.008.007 (271.002.624 backbone + 5.383 cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; contexto nativo del backbone no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (sujeta además a la Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-2`, un transformer de 271 millones de parámetros, instanciado en modo texto puro mediante `vision_config=None, audio_config=None`. Sobre las representaciones del backbone se aplica un *mean pooling* que respeta la máscara de atención, seguido de `Dropout(0.1)` y una capa lineal de 768 a 7. La función de pérdida es `BCEWithLogitsLoss`, adecuada para clasificación multietiqueta con etiquetas independientes por clase. La inferencia aplica un umbral plano de 0,5 a todas las etiquetas, suprime `other` cuando cualquier etiqueta de peligro se activa y, si ninguna supera 0,5, devuelve la etiqueta de mayor probabilidad.

El entrenamiento usó 7.582 eventos de `FDARecall_train_v2.csv` con un split estratificado 90/10 por etiquetas raras (6.824 de entrenamiento, 758 de validación), AdamW con `lr=3e-5` y `weight_decay=0.01`, schedule coseno con 10 % de warmup lineal, 6 épocas (mejor checkpoint en la época 4), batch efectivo 32 (16 × 2), `max_length=256`, autocast `bf16` con pesos maestros en FP32 y semilla `20261203`. Se ejecutó en una NVIDIA L4 en Modal con un coste de 666,93 segundos de GPU (11,12 minutos). Las etiquetas de entrenamiento fueron generadas por el modelo `kimi-k3.1-pro`, no por anotadores humanos, y se eliminaron 73 eventos casi duplicados (211 filas) para evitar fuga de información respecto al conjunto de test.

## Capacidades

- Clasificación multietiqueta de texto en siete categorías de peligro alimentario con probabilidades independientes por etiqueta.
- Detección de alérgenos no declarados, patógenos (por ejemplo, *Listeria monocytogenes*), contaminación física, errores de etiquetado, fallos de procesamiento e infracciones regulatorias.
- Salida probabilística interpretable con umbral plano de 0,5 y lógica de supresión de `other`.
- Procesamiento de texto libre corto en inglés, típico de los comunicados de retirada de la FDA.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.

## Casos de uso

- Triaje de comunicados de la FDA: ingerir el campo `Reason for Recall` de nuevos avisos y asignar etiquetas de peligro para alimentar un panel de monitorización agregada por categoría.
- Priorización de alertas internas: usar las probabilidades por etiqueta para ordenar retiradas por severidad percibida (por ejemplo, `allergen` y `pathogen` por delante de `mislabeling`) antes de la revisión humana.
- Enriquecimiento de bases de datos históricas: etiquetar retroactivamente miles de retiradas sin estructura para habilitar consultas analíticas por tipo de peligro.
- Filtrado previo en pipelines de calidad: descartar o marcar avisos que no encajan en ninguna categoría de peligro conocida mediante la etiqueta `other`.
- Investigación académica sobre seguridad alimentaria: cuantificar la distribución de causas de retirada por año, empresa o categoría de producto con etiquetas homogéneas.
- Prototipado rápido de clasificadores de nicho: servir como referencia de ajuste fino eficiente de un modelo de embeddings de 271 M en una GPU de consumo moderado.

## Benchmarks y rendimiento

Evaluación sobre `FDARecall_test_labeled_v6.csv` (500 eventos, umbral plano de 0,5, sin entrenamiento ni selección de umbral sobre test):

| Etiqueta / metrica | Soporte test | Precision | Recall | F1 modelo | F1 profesor `kimi-k3.1-pro` |
|---|---:|---:|---:|---:|---:|
| `allergen` | 196 | 0,9799 | 0,9949 | 0,9873 | 0,9949 |
| `pathogen` | 160 | 0,9748 | 0,9688 | 0,9718 | 0,9907 |
| `contamination` | 84 | 0,9011 | 0,9762 | 0,9371 | 0,9882 |
| `mislabeling` | 48 | 0,8810 | 0,7708 | 0,8222 | 0,8989 |
| `processing_failure` | 12 | 0,7273 | 0,6667 | 0,6957 | 0,9565 |
| `regulatory_violation` | 11 | 1,0000 | 0,8182 | 0,9000 | 1,0000 |
| `other` | 10 | 0,7778 | 0,7000 | 0,7368 | 0,8889 |
| **Micro F1** | **521** | **0,9481** | **0,9463** | **0,9472** | **0,9817** |
| **Macro F1** | | | | **0,8644** | **0,9597** |
| **Exact match** | **500** | | | **465/500 (93,0 %)** | **486/500 (97,2 %)** |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,1 GB en FP16 (271 M parámetros) más overhead de activaciones; el repo completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; probado en NVIDIA L4 para entrenamiento e inferencia en CPU en Modal.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, Apple Silicon, etc.
- Opciones de despliegue: `transformers` (versión 5.26.0 según el ejemplo verificado), `safetensors`, `sentencepiece`, `protobuf`; no se publican pesos GGUF ni recetas para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles; el entrenamiento consumió 666,93 segundos de GPU para 6 épocas sobre 6.824 eventos, lo que da una idea del orden de magnitud, pero no se documentan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mxwashington/fda-recall-sorter-embeddinggemma-2` | 271 M | 256 tokens (entrenamiento) | Clasificación multietiqueta FDA | Apache 2.0 | Hugging Face y Kaggle |
| `google/embeddinggemma-2` (base) | 271 M | no disponible | Embeddings generales multimodales | Apache 2.0 | Hugging Face |
| `kimi-k3.1-pro` (profesor) | no disponible | no disponible | Generación y etiquetado | no disponible | DigitalOcean Serverless Inference |

No se dispone de comparativas publicadas frente a otros clasificadores específicos de seguridad alimentaria.

## Limitaciones y advertencias

- No apto para decisiones de seguridad alimentaria, determinaciones de cumplimiento ni alertas públicas de retirada; es una *research preview*.
- Las etiquetas de entrenamiento fueron generadas por el modelo `kimi-k3.1-pro`, no por personas, lo que introduce sesgos y errores del profesor en el ajuste.
- La clave de test fue etiquetada por modelos (GPT Astra y Claude) con supervisión parcial; 37 de los 500 eventos siguen marcados como `unsure=true`.
- Las reglas de etiquetado se actualizaron después de inspeccionar los fallos de test y no se reentrenó el modelo, por lo que existe deriva entre reglas y comportamiento aprendido.
- Las etiquetas raras (`processing_failure`, `regulatory_violation`, `other`) tienen solo 10-12 ejemplos en test, por lo que sus F1 son muy sensibles a pocos eventos.
- Solo soporta inglés y textos cortos; no procesa documentos largos ni otros idiomas.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso.
- Sujeto adicionalmente a la Gemma Prohibited Use Policy de Google, además de la licencia Apache 2.0.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación; el umbral plano de 0,5 no está calibrado por etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/mxwashington/fda-recall-sorter-embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Kaggle: https://www.kaggle.com/models/mwashington4/fda-recall-sorter-embeddinggemma-2
- Licencia Gemma: https://ai.google.dev/gemma/docs/gemma_4_license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
