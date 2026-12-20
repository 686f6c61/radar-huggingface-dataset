# finetunes/multiberts-seed_3-imdb

## Resumen

`finetunes/multiberts-seed_3-imdb` es un modelo de clasificación de texto binaria basado en `google/multiberts-seed_3` (una instancia del conjunto MultiBERTs, con inicialización BERT-base) y ajustado sobre el conjunto de datos IMDb de reseñas de películas en inglés. Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (seeds 0 a 4) diseñadas para estudiar la variación entre semillas, tanto en el preentrenamiento como en el ajuste fino.

El modelo resuelve una tarea concreta: clasificar una reseña de película en positiva o negativa. Con 109,5 millones de parámetros y una ventana de 512 tokens, es un modelo pequeño y ligero, pensado más para experimentación reproducible y análisis de sensibilidad a la semilla que para despliegue de propósito general. Su relevancia actual reside en su valor metodológico: permite cuantificar cuánta varianza introduce la aleatoriedad en el ajuste fino de BERT sobre una tarea estándar.

La ficha se completa con los datos disponibles en el Hub y en la model card; muchos detalles de arquitectura interna y de entrenamiento del modelo base no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base de `google/multiberts-seed_3` |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de BERT-base, un transformer encoder con atención bidireccional, heredada de `google/multiberts-seed_3` (commit `e7349d42b02a2c42b87f6a01046f3f4278361e37`). Sobre el encoder se añade una cabeza de clasificación de dos clases para la tarea de análisis de sentimiento. El preentrenamiento corresponde a la semilla 3 del conjunto MultiBERTs de Google, que replica el entrenamiento de BERT con distintas semillas para estudiar la variabilidad.

El ajuste fino se realizó sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), usando el split `train` para entrenar y `test` para evaluar. La configuración fue: `max_length` de 512 con truncado, 2 épocas, batch de 8 con acumulación de 2, optimizador AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) es también 3, de modo que cada ejecución de la serie combina la semilla de preentrenamiento y la de ajuste fino con el mismo índice.

## Capacidades

- Clasificación binaria de texto (positivo/negativo) en inglés, orientada a reseñas de películas.
- Generación de etiquetas con puntuación de confianza mediante el pipeline `text-classification` de transformers.
- Procesamiento de entradas de hasta 512 tokens con truncado.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento extendido, visión ni audio.
- Compatible con text-embeddings-inference y endpoints del Hub según las etiquetas del repositorio.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o películas en inglés: el modelo clasifica cada texto en positivo o negativo con una precisión de 0,9402 en el split de test de IMDb, adecuado para moderación o agregación de opiniones a escala.
- Estudio de reproducibilidad y varianza entre semillas: al formar parte de una serie de cinco ejecuciones con semillas distintas, permite medir la dispersión de métricas atribuible a la aleatoriedad del preentrenamiento y del ajuste fino.
- Línea base en experimentos de ajuste fino: sirve como referencia rápida (entrenamiento de 3,6 minutos) para comparar técnicas de fine-tuning, regularización o selección de hiperparámetros sobre IMDb.
- Clasificación de reseñas en pipelines de analítica de opinión: integrable vía el pipeline de transformers o text-embeddings-inference para procesar lotes de textos en inglés.
- Filtrado de contenido en foros o comentarios: con 109 millones de parámetros y 512 tokens de contexto, puede desplegarse en CPU o GPU modesta para prefiltrar textos negativos o tóxicos en inglés.
- Docencia y validación de metodología experimental: el repositorio incluye el código de entrenamiento, la configuración y el `uv.lock` en `training/`, lo que facilita replicar el experimento y verificar la reproducibilidad bit a bit en el mismo stack de hardware y software.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset `stanfordnlp/imdb`, split `test`, métricas no verificadas):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9402 |
| Macro F1 | 0.9402 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para los 109,5 millones de parámetros; menos en fp16/bf16 o con cuantización.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo base se ajustó en una RTX 5070 Ti, pero la inferencia cabe en GPUs consumer de gama baja.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también es viable en CPU.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (según las etiquetas del Hub) y endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo tardó 3,6 minutos en una RTX 5070 Ti, lo que da una idea del coste reducido del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDb | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_3-imdb | 109,5 M | 512 tokens | Accuracy 0.9402, macro F1 0.9402 | apache-2.0 | Hugging Face |
| google/multiberts-seed_3 (base sin ajustar) | 109,5 M | 512 tokens | no disponible (no ajustado a la tarea) | no disponible en la informacion | Hugging Face |
| Otras ejecuciones de la serie finetunes/multiberts-seed_k-imdb | 109,5 M | 512 tokens | no disponible en la informacion | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparativa se limita a los miembros de la misma familia y al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre reseñas de IMDb, puede heredar sesgos del dominio y del idioma inglés.
- Riesgo de alucinación: no aplica en sentido estricto por ser un clasificador, pero puede producir etiquetas erróneas con confianza alta en textos fuera de dominio.
- Limitaciones de contexto e idioma: ventana de 512 tokens con truncado y soporte exclusivo de inglés; textos más largos pierden información.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribución; conviene revisar las condiciones del modelo base `google/multiberts-seed_3` y del dataset IMDb.
- Caveats para producción: el modelo se publica sin selección de checkpoint (última época), las métricas no están verificadas y el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción. La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software.
- No está pensado para tareas distintas de la clasificación binaria de sentimiento en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_3-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_3
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
