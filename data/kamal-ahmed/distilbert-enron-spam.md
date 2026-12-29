# kamal-ahmed/distilbert-enron-spam

## Resumen

DistilBERT fine-tuneado para clasificación binaria de spam sobre el corpus Enron. Lo publica el usuario kamal-ahmed como un ajuste de `distilbert-base-uncased` mediante la librería Transformers (entrenamiento generado con el `Trainer`), con licencia Apache 2.0. El problema que resuelve es etiquetar correos electrónicos como spam o no spam, una tarea clásica de filtrado en pipelines de correo.

El modelo es un transformer encoder de tipo DistilBERT (6 capas, derivado de BERT-base) con 66.955.010 parámetros registrados en los metadatos del Hub, lo que incluye la cabeza de clasificación. El repositorio pesa 0,3 GB y los pesos están en formato safetensors. Se trata de una publicación reciente (creada y actualizada el 29 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un modelo experimental y no validado por la comunidad.

La relevancia es limitada pero concreta: sirve como ejemplo reproducible de un clasificador de spam ligero y desplegable en CPU, aunque la model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento ni las limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) con cabeza de clasificación de texto |
| Parámetros totales | 66.955.010 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT-base: típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo base es `distilbert-base-uncased`, de vocabulario en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert-base-uncased` para clasificación de texto. DistilBERT es un transformer encoder obtenido por destilación de BERT-base, con la mitad de capas (6 frente a 12) y parámetros reducidos. Los pesos publicados suman 66.955.010 parámetros, cifra que corresponde al backbone más la cabeza de clasificación.

El entrenamiento se realizó con el `Trainer` de Transformers durante 3 epochs, con learning rate 2e-05, `train_batch_size` 64, `eval_batch_size` 32, semilla 42, optimizador AdamW fusionado (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal y precisión mixta Native AMP. El conjunto de datos de entrenamiento es desconocido según la propia model card, aunque la denominación del modelo (`enron-spam`) sugiere el corpus de correos Enron. El número de pasos registrado es 1395 en total (465 pasos por epoch), lo que implica aproximadamente 29.700 ejemplos de entrenamiento con batch 64. No se documenta ningún proceso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Clasificación binaria de texto: distingue entre spam y correo legítimo.
- Tarea específica de la pipeline `text-classification` de Transformers.
- Compatible con Text Embeddings Inference y con los endpoints del Hub (`endpoints_compatible`).
- Despliegue estándar mediante `transformers` y `pipeline`.
- No soporta tool calling, agentes, multi-step reasoning, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no documentada; el modelo base usa vocabulario en inglés en minúsculas.

## Casos de uso

- Filtrado de correo en pasarelas SMTP: el modelo se invoca como clasificador previo al filtro antispam y puede ejecutarse en CPU gracias a su tamaño reducido.
- Moderación de formularios y mensajería: clasificación de textos cortos entrantes para bloquear contenido promocional o fraudulento antes de llegar a una cola de revisión.
- Clasificación por lotes de buzones históricos: procesamiento offline de archivos mbox o EML y etiquetado masivo con la pipeline de Transformers.
- Extracción de conjuntos de datos: como etiquetador auxiliar para generar datos de entrenamiento de modelos más grandes o de validación.
- Servicio de inferencia desacoplado: despliegue con Text Embeddings Inference o con los endpoints de Hugging Face para exponer una API HTTP de clasificación.
- Prototipado académico: punto de partida reproducible para comparar técnicas de ajuste fino de DistilBERT en tareas de detección de spam.

## Benchmarks y rendimiento

La model card ofrece resultados de validación y de evaluación, pero el `model-index` está vacío (`results: []`), por lo que no se declara ningún resultado estructurado de benchmarks estándar (MMLU, GLUE, etc.).

Resultados declarados por el autor sobre el conjunto de evaluación:

| Métrica | Valor |
|---|---|
| Loss | 0,0131 |
| Accuracy | 0,9965 |
| Precision | 0,9970 |
| Recall | 0,9960 |
| F1 | 0,9965 |

Evolución por epoch (conjunto de validación):

| Epoch | Step | Validation Loss | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 1,0 | 465 | 0,0156 | 0,9945 | 0,9941 | 0,9950 | 0,9946 |
| 2,0 | 930 | 0,0163 | 0,9940 | 0,9941 | 0,9941 | 0,9941 |
| 3,0 | 1395 | 0,0131 | 0,9965 | 0,9970 | 0,9960 | 0,9965 |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (67 millones de parámetros a 4 bytes) más activaciones, del orden de 0,3 a 0,5 GB en lotes pequeños.
- VRAM estimada en fp16/bf16: aproximadamente 135 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU consumer desde una GTX 1050 o superior; también A100, H100, L4, T4 y RTX 4090, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en cualquier GPU consumer actual y en CPU, lo que permite despliegue en entornos sin acelerador.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (el Hub marca `text-embeddings-inference`), endpoints de Hugging Face. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-enron-spam | 66.955.010 | no disponible | Clasificación de spam | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | ~66 millones | 512 tokens (modelo base, no confirmado en la información) | Modelo base de lenguaje | Apache 2.0 | Hugging Face |
| Alternativas de detección de spam | no disponible | no disponible | Clasificación de spam | no disponible | no disponible |

No se han identificado modelos comparables adicionales en la información disponible.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: no ha sido validado por la comunidad; el uso en producción conlleva riesgo no cuantificado.
- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento, los sesgos ni las limitaciones.
- Riesgo de sobreajuste al dominio Enron: las métricas (F1 0,9965) proceden de un conjunto de evaluación no caracterizado y probablemente del mismo corpus, por lo que no garantizan generalización a correos reales de otros dominios.
- Las métricas de accuracy, precision, recall y F1 no especifican la clase positiva ni el umbral utilizado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de cambios correspondientes.
- Idioma no documentado; el vocabuario `uncased` de DistilBERT es en inglés, lo que limita su uso en castellano u otros idiomas.
- No hay información sobre cuantización, contexto máximo efectivo ni rendimiento fuera de la tarea de clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamal-ahmed/distilbert-enron-spam
- Modelo base: https://huggingface.co/distilbert-base-uncased
