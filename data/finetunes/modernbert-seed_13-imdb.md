# finetunes/modernbert-seed_13-imdb

## Resumen

`modernbert-seed_13-imdb` es un modelo de clasificación de texto en inglés obtenido por ajuste fino (fine-tuning) de `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb`, que contiene reseñas de películas etiquetadas como positivas o negativas (dos clases). Lo publica el usuario `finetunes` con licencia Apache 2.0 y 149.606.402 parámetros totales.

El modelo forma parte de una serie de 20 ejecuciones sobre la misma tarea, con el mismo modelo base, los mismos datos y los mismos hiperparámetros, que difieren únicamente en la semilla de ajuste fino. La semilla 13 es la que corresponde a esta ficha. Esta serie está pensada para estudiar la variación entre semillas, por lo que el repositorio incluye artefactos de evaluación adicionales: `eval_logits.npy`, con los logits de cada ejemplo del split de test en orden del conjunto de datos, y `eval_embeddings.npy`, con la entrada de la capa lineal final en float16 para esos mismos ejemplos.

Sobre el split de test de IMDb declara una precisión (accuracy) de 0,9573 y un macro F1 de 0,9573. No hay datos de descargas ni de "likes" en el Hub en el momento de la consulta, y el modelo no ha sido verificado de forma independiente por la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, familia BERT modernizada) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible en la model card; compatible con text-embeddings-inference y formatos derivados de safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8) |
| Dataset de entrenamiento | stanfordnlp/imdb (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT en su variante base, con 149,6 millones de parámetros, adaptado a una tarea de clasificación binaria mediante una cabeza lineal sobre la representación de la secuencia. La model card no describe en detalle las innovaciones internas de ModernBERT (rotary embeddings, atención alternada local/global, etc.); lo que sí queda documentado es el procedimiento de ajuste fino.

El entrenamiento se realizó sobre el split `train` de `stanfordnlp/imdb` con `max_length` de 512 tokens (truncando las secuencias más largas), durante 2 épocas, con tamaño de lote 8 y 2 pasos de acumulación de gradiente. Se usó AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, planificador lineal con un 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 5,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se activaron algoritmos deterministas, y la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software.

La peculiaridad experimental es la parametrización por semilla: la semilla de ajuste fino (`13`) controla la inicialización de la cabeza clasificadora, el dropout y el orden de los datos. Con `train_sampling_strategy: group_by_length`, transformers 5 agrupa también los lotes de evaluación por longitud, de modo que los logits de evaluación se guardaron en el orden del sampler; el archivo `eval_logits.npy` publicado se reordenó a orden del split de test invirtiendo el `LengthGroupedSampler` con semilla, y su precisión coincide con la de `metrics.json`. El código completo, la configuración y `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto binaria en inglés, concretamente análisis de sentimiento en reseñas de películas (positivo/negativo).
- Acepta secuencias de hasta 512 tokens con truncado; las partes que excedan ese límite se descartan.
- Inferencia mediante la librería `transformers` con la tarea `text-classification`; también funciona a través de `text-embeddings-inference` y está marcado como `endpoints_compatible`.
- Devuelve logits y etiquetas de dos clases; los logits de evaluación están publicados para análisis de calibración y de variación entre semillas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de código; es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés: la model card declara únicamente `en`.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o películas en inglés: el modelo clasifica cada texto como positivo o negativo con 0,9573 de precisión en el test de IMDb, lo que permite monitorear la opinión de clientes a escala por lotes.
- Moderación y filtrado de comentarios: en un pipeline de preprocesado, clasificar mensajes de usuario de hasta 512 tokens para priorizar revisiones humanas de los casos con mayor probabilidad de negatividad.
- Enrutado de tickets de soporte en inglés: usar la polaridad del texto como señal auxiliar en una cola de atención para asignar prioridad o escalar casos críticos.
- Estudio de reproducibilidad y variación entre semillas: comparar los logits y las embebidas publicados (`eval_logits.npy`, `eval_embeddings.npy`) con los de las otras 19 ejecuciones de la serie para cuantificar la varianza que introduce la semilla.
- Distilación o destilación de un clasificador de sentimiento propio: los 149,6 M de parámetros y la licencia Apache 2.0 permiten reutilizar el modelo como profesor o como punto de partida en dominios propios.
- Evaluación de pipelines de embeddings y clasificación: al ser compatible con text-embeddings-inference y con `endpoints_compatible`, sirve para pruebas de integración de despliegues de inferencia ligeros.
- Investigación sobre calibración de clasificadores: los logits por ejemplo disponibles en el repositorio permiten analizar la confianza del modelo sin volver a ejecutar el entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,9573 |
| Macro F1 | stanfordnlp/imdb, test | 0,9573 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149,6 M de parámetros, aproximadamente 0,6 GB en fp32, 0,3 GB en fp16/bf16 y alrededor de 0,15-0,2 GB en cuantización de 8 bits o 4 bits, más el coste de las activaciones y del batching.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; cabe sobradamente en consumer GPU como la RTX 5070 Ti usada en el entrenamiento, RTX 3060, RTX 4060 o superiores, y también en A100 o H100 para volúmenes grandes.
- Cabe en GPU consumer y en CPU para lotes pequeños, dado el tamaño reducido del modelo.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, text-embeddings-inference (el repo está marcado como `endpoints_compatible`), ONNX u otros runtimes derivados de safetensors; no hay GGUF publicado.
- Latencia y throughput estimados: no disponibles. El entrenamiento de 2 épocas completó en 5,2 minutos sobre una RTX 5070 Ti, lo que da una idea del coste pero no sustituye a una medición de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_13-imdb | 149,6 M | 512 tokens (entrenamiento) | Clasificación binaria IMDb | Apache 2.0 | Hub, 0 descargas, 0 likes |
| answerdotai/ModernBERT-base | ~149 M | no disponible en esta ficha | Encoder base multitarea | no disponible en esta ficha | Hub público |
| Otras semillas de la serie (19 ejecuciones) | 149,6 M | 512 tokens | Clasificación binaria IMDb | Apache 2.0 | Repositorio del mismo autor |
| Clasificadores de sentimiento sobre BERT-base en IMDb | no disponible en esta ficha | no disponible | Clasificación binaria IMDb | no disponible | Hub público |

No hay datos comparativos de rendimiento entre estas alternativas en la información disponible; el único número declarado es el 0,9573 de precisión y macro F1 de esta ejecución.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en inglés: el rendimiento en otros idiomas no está documentado y es previsiblemente bajo.
- Dominio estrecho: ajustado solo sobre reseñas de películas de IMDb; generalize con cautela a otros dominios (productos, redes sociales, soporte técnico).
- Truncado a 512 tokens: las reseñas más largas pierden información al final de la secuencia.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones seguras y erróneas en textos fuera de dominio; no hay selección de modelo ni validación con umbrales calibrados.
- Sesgos: no hay documentación de análisis de sesgos en la model card; al heredar el modelo base y un corpus de reseñas de películas, puede arrastrar sesgos de dominio y de estilo lingüístico.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no hay restricciones adicionales conocidas.
- Estatus experimental: 0 descargas y 0 likes, y resultados no verificados por la plataforma; el modelo está pensado para investigación sobre variación entre semillas, no como referencia de producción.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack (CUDA 13.2, torch 2.16.0, transformers 5.27.1, etc.).
- No hay cuantizaciones publicadas ni pesos GGUF; el despliegue en entornos con requisitos estrictos de memoria requiere generarlas.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/finetunes/modernbert-seed_13-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
