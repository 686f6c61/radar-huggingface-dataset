# fdd27-gr3/qa-user-distilbert-base-uncased-rf14c65da-d924-4631-889d-19690485e9a1

## Resumen

El modelo `qa-user-distilbert-base-uncased-rf14c65da-d924-4631-889d-19690485e9a1` es un clasificador binario de discurso de odio (hate speech) obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`). Lo ha desarrollado el grupo 3 de FDD (UDC, curso 2026/2027) bajo el identificador de autor `fdd27-gr3` y la petición `qa-user` (request `f14c65da-d924-4631-889d-19690485e9a1`).

Se trata de un modelo de clasificación de texto en inglés con dos etiquetas: `0` = no hate speech y `1` = hate speech. Emplea la arquitectura DistilBERT (transformer encoder destilado de BERT), con 66.955.010 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 0,3 GB. Las entradas se truncan a 256 tokens.

Su relevancia es limitada pero concreta: es un ejemplo reproducible de pipeline de moderación de contenido entrenado con LoRA sobre un dataset pequeño (4000 filas), publicado con licencia Apache 2.0 y métricas de evaluación sobre un split independiente de 500 filas. No obstante, el rendimiento reportado (F1 macro 0,7424, accuracy 0,79) es modesto para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.955.010 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en entrada) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 según el repo; no se documentan variantes GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas derivado por destilación de BERT-base. Sobre esa base se aplica un fine-tuning con LoRA (Low-Rank Adaptation) y posterior fusión de pesos en el modelo final. La cabeza de clasificación produce dos logits correspondientes a las etiquetas `0` (no hate speech) y `1` (hate speech).

El entrenamiento se realizó sobre el dataset `1c89b843-98da-4ac6-be88-acb6cad5807c`, versión `v3`, con 4000 filas de entrenamiento, usando el 0,8 de las filas para entrenar, 3 épocas y una tasa de aprendizaje de 2e-05. No se documenta en la model card el uso de RLHF, DPO ni técnicas de decodificación especulativa. Tampoco se especifica la composición del dataset ni el proceso de anotación de las etiquetas.

## Capacidades

- Clasificación binaria de texto en inglés: devuelve `0` (no hate speech) o `1` (hate speech).
- Entrada de hasta 256 tokens; los textos más largos se truncan.
- Compatible con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles según los tags del Hub.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: limitada al inglés; no se documenta soporte para otros idiomas.

## Casos de uso

- Moderación de comentarios en foros y redes sociales en inglés: el modelo clasifica cada comentario en hate speech o no hate speech, permitiendo filtrar o marcar contenido antes de su publicación. Es adecuado por su tamaño reducido (0,3 GB) y su latencia baja al ser un encoder de 6 capas, aunque el F1 macro de 0,7424 exige revisión humana en los casos positivos.
- Pre-filtrado en pipelines de moderación a gran escala: al ser un modelo de 67 millones de parámetros, puede procesar lotes grandes en CPU o GPU consumer y descartar la mayoría del contenido no problemático antes de pasar el resto a un modelo mayor o a revisores humanos.
- Clasificación por lotes de datasets históricos: útil para etiquetar corpus de comentarios en inglés y generar conjuntos de datos preliminares de hate speech, siempre con validación posterior dado el recall de 0,60 en la clase positiva.
- Prototipado académico y docencia: el modelo documenta un flujo completo (fine-tuning con LoRA, fusión de pesos, evaluación en split independiente) que sirve como referencia reproducible para cursos de NLP.
- Señal auxiliar en sistemas de confianza y seguridad: puede actuar como una de varias señales (junto a listas de términos y clasificadores adicionales) para priorizar revisiones, aprovechando su bajo coste de inferencia.
- Integración en APIs de contenido generado por usuarios: mediante el pipeline de `transformers` o Text Embeddings Inference, se puede exponer como endpoint HTTP que devuelva la etiqueta y la puntuación para cada texto entrante.

## Benchmarks y rendimiento

Métricas reportadas por el autor sobre un split de test de 500 filas no utilizado ni para entrenamiento ni para selección de época:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7900 |
| F1 (macro) | 0,7424 |
| F1 clase 1 | 0,6316 |
| Precision clase 1 | 0,6667 |
| Recall clase 1 | 0,6000 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la información disponible. No hay comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (66,9 M de parámetros) y menos de 0,2 GB en fp16; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), y endpoints compatibles. No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por texto en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | 256 tokens | Apache 2.0 | Clasificador binario de hate speech en inglés; F1 macro 0,7424 |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens | Apache 2.0 | Modelo base sin fine-tuning para clasificación; no es un clasificador de hate speech |
| BERT-base-uncased | 110 M | 512 tokens | Apache 2.0 | Alternativa más grande y sin destilar; mayor coste de inferencia |
| RoBERTa-base | 125 M | 512 tokens | MIT | Encoder más grande con mejor rendimiento típico en clasificación, a mayor coste |

No se dispone de comparativas publicadas frente a clasificadores específicos de hate speech (por ejemplo, modelos fine-tuned de BERT o RoBERTa sobre datasets como HateXplain o Davidson) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: F1 macro de 0,7424 y recall de 0,60 en la clase positiva implican que aproximadamente el 40 % de los casos de hate speech no se detectan; no es apto para moderación automática sin revisión humana.
- Sesgos desconocidos: la model card no documenta análisis de sesgos por género, raza, orientación sexual ni otros ejes; el dataset de entrenamiento (4000 filas) es pequeño y su composición no se detalla.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos por la limitada capacidad del clasificador.
- Limitación de contexto: las entradas se truncan a 256 tokens, por lo que comentarios largos pueden perder la parte donde aparece el contenido ofensivo.
- Limitación de idioma: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con métricas de evaluación limitadas a un split de 500 filas.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha; conviene validarlo en un conjunto propio antes de cualquier despliegue.
- El autor no documenta el proceso de anotación del dataset ni la definición operativa de "hate speech" empleada, lo que dificulta evaluar su alineación con políticas de moderación concretas.

## Enlaces

- Hugging Face: https://huggingface.co/fdd27-gr3/qa-user-distilbert-base-uncased-rf14c65da-d924-4631-889d-19690485e9a1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Revision del modelo base: `12040accade4e8a0f71eabdb258fecc2e7e948be`
