# finetunes/multiberts-seed_11-imdb

## Resumen

Multiberts-seed_11-imdb es un modelo de clasificación de texto en inglés obtenido al ajustar finamente (fine-tuning) el checkpoint `google/multiberts-seed_11` de BERT sobre el conjunto de datos `stanfordnlp/imdb`. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones destinadas al estudio de la variación entre semillas aleatorias (seed-to-seed variation) en modelos BERT multi-semilla.

La tarea resuelta es la clasificación binaria de sentimiento en reseñas de películas (positivo/negativo) con textos de hasta 512 tokens. El modelo tiene 109.483.778 parámetros, una arquitectura transformer encoder BERT clásica, y alcanza un 0,9432 de accuracy y de F1 macro en el split de test del dataset IMDB.

Su relevancia reside en la reproducibilidad y el rigor experimental: cada ejecución `k` combina la semilla de preentrenamiento `k` de MultiBERTs con la semilla `k` de fine-tuning, y se publican los logits (`eval_logits.npy`) y embeddings (`eval_embeddings.npy`) por ejemplo, lo que permite estudiar incertidumbre, calibración o sensibilidad a la semilla. No es un modelo pensado para producción general, sino como pieza de benchmark reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 12 capas, hidden 768, 12 cabezas) |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado durante el fine-tuning) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT estándar (encoder bidirectional de 12 capas) derivado de `google/multiberts-seed_11`, que a su vez sigue la metodología MultiBERTs: múltiples repeticiones del preentrenamiento de BERT con distintas semillas aleatorias para caracterizar la variabilidad del preentrenamiento. Sobre esa base se añade una cabeza de clasificación lineal de dos clases para IMDB, entrenada de cero.

El fine-tuning se realizó sobre `stanfordnlp/imdb` (split `train`), evaluando en `test`, con `max_length` 512 y truncado, durante 2 épocas, batch de 8 con acumulación de 2, AdamW con learning rate 2e-5, weight decay 0.01, scheduler lineal con un 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de preentrenamiento (`11`) y la de fine-tuning (`11`, que controla la inicialización de la cabeza, dropout y orden de datos) son idénticas por diseño. Además, `transformers` 5 sustituyó la activación GELU por el kernel del Hub `kernels-community/activation`, lo que afecta a la reproducción bit a bit.

## Capacidades

- Clasificación binaria de sentimiento positivo/negativo en texto en inglés.
- Procesamiento de textos de hasta 512 tokens, adecuado para reseñas y documentos breves.
- Exposición de logits y embeddings por ejemplo (`eval_logits.npy`, `eval_embeddings.npy`) para análisis de calibración y variabilidad entre semillas.
- Compatible con la librería `transformers` mediante `pipeline("text-classification", ...)`.
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles.
- No soporta tool calling, agentes, generación de texto, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Estudio de reproducibilidad y variación entre semillas: comparar los 20 modelos de la serie para medir cuánta varianza inducen las semillas en accuracy y F1 sobre IMDB.
- Análisis de calibración e incertidumbre: usar los logits publicados (`eval_logits.npy`) para ajustar técnicas de calibración (temperature scaling, Platt) y medir ECE antes y después.
- Análisis de representaciones: usar `eval_embeddings.npy` (float16) como entrada de la capa lineal final para estudiar separabilidad de clases, clustering o sondas lineales alternativas.
- Clasificación rápida de reseñas de películas en prototipos: con 512 tokens de contexto y un ajuste de 3,6 minutos, sirve como línea base de sentimiento en inglés.
- Benchmark de eficiencia de inferencia: al ser un BERT base de ~110 M de parámetros, permite comparar latencia y throughput entre backends (PyTorch, ONNX, TGI) o distintas cuantizaciones.
- Docencia y demostración de fine-tuning reproducible: el repositorio incluye código de entrenamiento, config y `uv.lock`, con algoritmos deterministas habilitados, útil como ejemplo didáctico de pipelines deterministas en PyTorch.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split `test` de `stanfordnlp/imdb`:

| Dataset / Split | Metrica | Valor |
|---|---|---|
| stanfordnlp/imdb (test) | Accuracy | 0,9432 |
| stanfordnlp/imdb (test) | Macro F1 | 0,9432 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, superGLUE, etc.) en la información disponible. No hay comparativa con otros modelos variebles en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 para los 109,5 M de parámetros, y menos (~0,25 GB) en fp16/bf16. La cabida en memoria es prácticamente trivial.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no se requiere hardware de datacenter. El propio autor entrenó en una RTX 5070 Ti.
- Cabida en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3050, RTX 4090, GTX 1660, incluso integrada si se cuantiza).
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (declarado en los tags) y cualquier runtime compatible con ONNX o cuantización posterior del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; se espera una latencia de decenas de milisegundos por lote pequeño en GPU consumer según el estándar de BERT base.

## Comparativa con modelos similares

No hay datos en la model card sobre modelos comparables con métricas directas. Como referencia estructural, todos los BERT base ajustados a IMDB tienen 110 M de parámetros, contexto de 512 tokens y licencia variable.

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_11-imdb | 109,5 M | 512 | 0,9432 (declarada, no verificada) | Apache 2.0 | Hugging Face |
| Otros MultiBERTs de la serie (seeds 0-19) | 109,5 M | 512 | No disponible | Apache 2.0 | Hugging Face |
| BERT base ajustado a IMDB (genérico) | ~110 M | 512 | No disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados publicados de otras alternativas en la información proporcionada, por lo que la comparativa de rendimiento no se puede completar.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo ni de toxicidad; al ser un BERT base entrenado en inglés, hereda sesgos de sus corpus de preentrenamiento y de IMDB.
- Riesgo de alucinación: bajo en cuanto a generación de texto (el modelo no genera), pero las predicciones pueden ser erróneas o sobreconfiadas en reseñas fuera de dominio.
- Limitaciones de idioma y contexto: solo inglés y máximo 512 tokens; los textos más largos se truncan, perdiendo parte del contenido.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con atribución y preservación de avisos; conviene revisar también la licencia del modelo base y del dataset IMDB.
- Caveats de producción: los resultados no están verificados por un tercero; hubo una recomposición del orden de filas de `eval_logits.npy`; el kernel GELU del Hub introduce diferencias de gradiente (~1e-6 en fp32) y puede impedir la reproducción bit a bit si no se usa la misma revisión; el determinismo solo se garantiza con el mismo hardware y stack de software.
- El modelo se publica como artefacto de investigación sobre variabilidad de semillas, no como un clasificador de sentimiento optimizado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_11-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_11
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel de activación citado en la model card: https://huggingface.co/kernels-community/activation
