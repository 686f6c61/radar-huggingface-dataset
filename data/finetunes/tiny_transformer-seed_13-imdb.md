# finetunes/tiny_transformer-seed_13-imdb

## Resumen

`tiny_transformer-seed_13-imdb` es un clasificador de texto binario de 9,5 millones de parámetros entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` (reseñas de películas en inglés, dos clases: positiva y negativa). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos y hiperparámetros y difieren únicamente en la semilla aleatoria, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos pequeños.

La arquitectura es un transformer encoder elemental: embeddings de tokens y posicionales aprendidos, 2 capas de encoder, pooling por media y una cabeza lineal de clasificación, con `d_model` de 256, 4 cabezas de atención y FFN de 1024. El modelo se entrenó 10 épocas con longitud máxima de 512 tokens, batch 32 y AdamW, sin selección de modelo (se publica el estado tras la última época). El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos del split de test en orden de dataset.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible y determinista para analizar cómo varían las predicciones entre semillas de entrenamiento idénticas, y como ejemplo mínimo de transformer entrenado desde cero con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento y en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 2 capas con `d_model` de 256, 4 cabezas de atención, FFN de 1024 unidades, pre-LayerNorm, activación GELU y dropout de 0,1. La entrada se tokeniza con el tokenizer WordPiece sin distinguir mayúsculas de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), se trunca a 512 tokens, se promedia sobre la secuencia y se pasa por una capa lineal de dos salidas.

El entrenamiento se realizó sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) durante 10 épocas con batch 32, AdamW con lr 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 8,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla global (python/numpy/torch, inicialización, dropout y orden de datos) fue 13, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5).

## Capacidades

- Clasificación binaria de texto (positivo/negativo) en inglés, con salida de logits por clase.
- Procesamiento de entradas de hasta 512 tokens con truncado.
- Inferencia en PyTorch mediante la clase `TinyTransformerClassifier` y `AutoTokenizer`.
- Evaluación reproducible: el repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de test en orden de dataset.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Multilingüe: no; solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o películas en inglés: el modelo clasifica textos de hasta 512 tokens en dos clases, suficiente para reseñas cortas y medias; su tamaño de 9,5 M permite ejecutarlo en CPU.
- Estudio de multiplicidad predictiva: al existir 20 modelos idénticos salvo por la semilla, se pueden comparar sus logits (`eval_logits.npy`) para medir la varianza de las predicciones entre ejecuciones y detectar ejemplos inestables.
- Línea base reproducible en investigación: la configuración determinista, el `uv.lock` y las versiones fijadas permiten reproducir el resultado bit a bit en el mismo hardware, útil como punto de partida para experimentos de arquitectura o datos.
- Filtrado de comentarios en pipelines de datos: como clasificador rápido de positividad/negatividad en inglés, puede prefiltrar grandes volúmenes de texto antes de pasar a un modelo mayor.
- Docencia y prototipado: con 2 capas y 9,5 M de parámetros es un ejemplo didáctico de transformer encoder completo (embeddings, atención, pooling, cabeza lineal) entrenado desde cero en menos de 10 minutos.
- Monitorización de opinión en redes sociales o foros en inglés: con inferencia en CPU y latencia baja, puede procesar lotes de mensajes para obtener una señal binaria de sentimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo | Dataset | Split | Accuracy | Macro F1 |
|---|---|---|---|---|
| tiny_transformer-seed_13-imdb | stanfordnlp/imdb | test | 0,8607 | 0,8607 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (9,5 M de parámetros, unos 38 MB de pesos) más el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento original se hizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con `transformers` (`AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio de entrenamiento); no se documentan conversiones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (10 épocas sobre IMDB) tardó 8,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de la misma categoría (clasificación de sentimiento en IMDB), los modelos clásicos basados en transformers preentrenados como BERT-base suelen superar el 0,90 de accuracy, mientras que este modelo entrenado desde cero con 9,5 M de parámetros alcanza 0,8607; no obstante, no se dispone de datos verificados de esos modelos en esta ficha para establecer una comparación formal.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no soporta otros idiomas.
- Ventana de contexto limitada a 512 tokens con truncado, por lo que reseñas más largas pierden información.
- Entrenado desde cero con 9,5 M de parámetros y sin preentrenamiento: su rendimiento (0,8607 de accuracy) es inferior al de transformers preentrenados de mayor tamaño.
- Sin selección de modelo: se publica el estado tras la última época, no el mejor checkpoint según validación.
- Riesgo de alucinación no aplica (no genera texto), pero sí de errores de clasificación en textos ambiguos, sarcásticos o fuera de dominio.
- Sesgos: al entrenarse solo con reseñas de películas de IMDB, puede degradarse en otros dominios (reseñas de productos, redes sociales).
- Licencia MIT: permite uso comercial, pero el modelo no incluye garantías ni documentación sobre evaluación fuera de IMDB.
- Reproducibilidad bit a bit solo garantizada con la misma GPU (RTX 5070 Ti) y el mismo stack de software; en otro hardware puede haber diferencias numéricas.
- Los resultados de benchmarks están marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_13-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizer base: https://huggingface.co/google/multiberts-seed_0
