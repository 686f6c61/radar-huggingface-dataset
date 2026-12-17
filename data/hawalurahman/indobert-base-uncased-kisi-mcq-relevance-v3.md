# hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3

## Resumen

`indobert-base-uncased-kisi-mcq-relevance-v3` es un modelo de clasificación de texto en indonesio obtenido mediante ajuste fino de `indolem/indobert-base-uncased`, un BERT base entrenado sobre corpus indonesios. Lo publica el usuario hawalurahman en Hugging Face con licencia MIT y está orientado a una tarea muy concreta: puntuar la relevancia de opciones en preguntas de elección múltiple (MCQ) del tipo KISI, probablemente para filtrar o priorizar respuestas candidatas en un sistema de evaluación educativa.

El modelo tiene 110.558.977 parámetros y una arquitectura transformer encoder estándar tipo BERT, sin cabeza generativa: su salida es una clasificación o puntuación de relevancia. Se entrenó durante 15 épocas con un learning rate de 3e-05, batch de 8 y precisión mixta nativa, y en el conjunto de evaluación alcanza una accuracy de 0,8074, un F1 de 0,675 y un AUC de 0,8096.

Su relevancia radica en que cubre un nicho poco poblado: modelos de scoring de relevancia para MCQ en indonesio, un idioma con menos recursos que inglés o castellano. Aun así, la documentación del autor es muy escasa (la model card está generada automáticamente y deja varias secciones como "More information needed"), lo que limita su uso directo en producción sin una validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), `indolem/indobert-base-uncased` |
| Parámetros totales | 110.558.977 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los BERT base suelen ser 512 tokens, pero no se especifica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en metadatos; el modelo base está entrenado en indonesio |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Tarea | text-classification |
| Tamaño del repositorio | 11,5 GB |
| Modelo base | `indolem/indobert-base-uncased` |
| Descargas | 141 |
| Fecha de creación | 2026-12-14 |
| Fecha de actualización | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `indolem/indobert-base-uncased`, un BERT base de 12 capas de encoder con 110,5 millones de parámetros, preentrenado por el grupo IndoLEM sobre corpus en indonesio. La cabeza de clasificación se añade para la tarea de relevancia de MCQ, de modo que el modelo recibe un par (pregunta/contexto, opción) y devuelve una puntuación o etiqueta de relevancia.

El entrenamiento se realizó con `transformers` (versión 5.27.1), PyTorch 2.8.0+cu129, Datasets 4.2.0 y Tokenizers 0.23.3. Los hiperparámetros declarados son: learning rate 3e-05, `train_batch_size` 8, `eval_batch_size` 16, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler linear con 225 pasos de warmup, 15 épocas y precisión mixta nativa (AMP). El dataset de entrenamiento no se identifica en la model card ("on the None dataset"), lo que impide reproducir el pipeline.

La curva de entrenamiento muestra un sobreajuste progresivo: la pérdida de entrenamiento baja de 0,7087 en la época 1 a 0,2685 en la época 12, mientras la pérdida de validación toca mínimo en la época 4 (0,5623) y sube hasta 0,7882 en la época 12. El mejor punto de validación por accuracy y F1 se alcanza en la época 11 (accuracy 0,8074, F1 0,6977), y la métrica AUC llega a su máximo en la época 9 (0,8241). Esto sugiere que un checkpoint intermedio (época 4-9) podría generalizar mejor que el final.

## Capacidades

- Clasificación de relevancia de opciones en preguntas de elección múltiple (MCQ) en indonesio.
- Puntuación de pares (pregunta/contexto, opción) mediante una cabeza de clasificación supervisada.
- Extracción de representaciones contextuales del idioma indonesio gracias al encoder BERT subyacente.
- Integración con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`).
- No es un modelo generativo: no produce texto, no hace razonamiento multi-paso, no soporta tool calling ni function calling, y no tiene modo de pensamiento ni capacidades de visión o audio.
- Capacidades multilingües: no disponibles; el modelo base está orientado al indonesio.

## Casos de uso

- Filtrado de distractores en bancos de preguntas MCQ: el modelo puntúa cada opción candidata frente al enunciado y permite descartar las que tienen baja relevancia antes de publicar un examen o un test de evaluación.
- Priorización de respuestas en sistemas de tutoría adaptativa: dado un enunciado y varias opciones generadas por un LLM, el modelo ordena las opciones por relevancia para que el sistema presente primero las plausibles.
- Control de calidad de datasets educativos: aplicar el modelo sobre pares (pregunta, opción) de un corpus y marcar como sospechosas las opciones con puntuación baja para revisión humana.
- Detección de opciones mal formadas o fuera de tema: en pipelines de generación automática de preguntas, usar la puntuación de relevancia como filtro para evitar distractores incoherentes.
- Recuperación y re-ranking en buscadores de preguntas: combinar el score de relevancia del modelo con un recuperador léxico o denso para reordenar resultados de preguntas y opciones relacionadas.
- Evaluación automática de respuestas de estudiantes en formato MCQ: usar el modelo para verificar que la opción marcada como correcta es relevante respecto al enunciado, como comprobación de coherencia interna del ítem.
- Análisis de sesgo en bancos de preguntas: comparar las distribuciones de relevancia entre opciones correctas e incorrectas para detectar patrones sistemáticos en la redacción de los distractores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (época 12, último checkpoint):

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,7882 |
| AUC | 0,8096 |
| Accuracy | 0,8074 |
| F1 | 0,675 |
| MAE vs target | 0,2076 |

Evolución seleccionada durante el entrenamiento (checkpoints relevantes):

| Época | Step | Validation loss | AUC | Accuracy | F1 | MAE vs target |
|---|---|---|---|---|---|---|
| 1 | 150 | 0,6844 | 0,5985 | 0,5185 | 0,4961 | 0,3654 |
| 4 | 600 | 0,5623 | 0,8173 | 0,6889 | 0,6379 | 0,2760 |
| 9 | 1350 | 0,8003 | 0,8241 | 0,7852 | 0,6234 | 0,2272 |
| 11 | 1650 | 0,7370 | 0,8088 | 0,8074 | 0,6977 | 0,1967 |
| 12 | 1800 | 0,7882 | 0,8096 | 0,8074 | 0,6750 | 0,2076 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El `model-index` de la model card declara una lista `results` vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB en fp32 para los 110,5 millones de parámetros, más el overhead de activaciones y tokenizador; en fp16/bf16 baja a unos 0,3-0,4 GB. No se han publicado mediciones específicas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (RTX 3060, RTX 4090, A100, H100). El modelo es pequeño y no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, incluso en GPUs integradas o en CPU con tiempos de inferencia aceptables para batch pequeño.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI, según las etiquetas del repo), y servidores compatibles con la API de Hugging Face Endpoints. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible, aunque al ser un BERT estándar podría convertirse a ONNX o cuantizarse con herramientas externas.
- Latencia y throughput estimados: no disponibles. Para un BERT base de 110M parámetros en GPU moderna, la inferencia por par (pregunta, opción) suele estar en el orden de milisegundos, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `indolem/indobert-base-uncased` comparte arquitectura y tamaño (110,5M parámetros) y es la alternativa natural si se quiere rehacer el fine-tuning con un dataset propio. Otros modelos BERT multilingües como `bert-base-multilingual-cased` o `xlm-roberta-base` podrían servir como alternativas, pero no se han publicado comparativas con este checkpoint en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3` | 110,5M | no disponible | MIT | Hugging Face |
| `indolem/indobert-base-uncased` | 110,5M | 512 (típico en BERT base, no confirmado en la ficha) | no disponible en la información | Hugging Face |
| `bert-base-multilingual-cased` | 179M | 512 (típico en BERT base, no confirmado en la ficha) | Apache 2.0 (según información pública, no verificada en esta ficha) | Hugging Face |

## Limitaciones y advertencias

- La model card está generada automáticamente y deja sin documentar el dataset de entrenamiento ("on the None dataset"), el preprocesado, el formato exacto de entrada y las limitaciones previstas.
- El modelo muestra sobreajuste claro: la pérdida de validación sube desde la época 4 hasta la época 12, y el mejor F1 se obtiene en la época 11. El checkpoint final no es necesariamente el mejor para generalizar.
- El F1 final (0,675) es notablemente inferior a la accuracy (0,8074), lo que indica un desequilibrio de clases o una definición de la métrica que conviene revisar antes de usarlo en producción.
- El idioma de trabajo es el indonesio; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de puntuaciones mal calibradas fuera de la distribución del dataset de entrenamiento.
- Sesgos conocidos: no disponibles. Al ser un fine-tuning sobre un dataset no documentado, no se pueden evaluar sesgos de género, etnia o dominio.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base `indolem/indobert-base-uncased` tiene su propia licencia que conviene verificar antes de redistribuir.
- El tamaño del repositorio (11,5 GB) es desproporcionado para un modelo de 110M parámetros, lo que sugiere que puede contener checkpoints intermedios o artefactos adicionales; conviene revisar los archivos antes de descargar.
- No hay información sobre el tokenizador, la longitud máxima de secuencia efectiva ni el formato exacto de las entradas esperadas (pares de texto, texto único con separador, etc.).
- El número de descargas (141) y de likes (0) es bajo, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3
- Modelo base: https://huggingface.co/indolem/indobert-base-uncased
- Perfil del autor: https://huggingface.co/hawalurahman
