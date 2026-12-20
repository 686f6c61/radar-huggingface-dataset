# finetunes/tiny_transformer-seed_4-imdb

## Resumen

`tiny_transformer-seed_4-imdb` es un clasificador de texto binario entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` (reseñas de películas en inglés, dos clases: positiva y negativa). Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que difieren únicamente en la semilla aleatoria, diseñadas para estudiar multiplicidad predictiva: es decir, cuánto varían las predicciones de modelos idénticos en arquitectura y datos solo por el azar de la inicialización y el orden de los datos.

La arquitectura es un transformer elemental con embeddings de tokens y posicionales aprendidos, dos capas de encoder, pooling por media y una cabeza lineal de clasificación, con 9.525.250 parámetros totales. No es un modelo de propósito general: no genera texto ni razona, sino que produce logits para dos clases. Su interés es metodológico y docente, no de producción.

Es relevante ahora porque ejemplifica una práctica de reproducibilidad rigurosa: semilla global fijada, versiones exactas de dependencias, commits de dataset y tokenizador documentados, y publicación de los logits de test (`eval_logits.npy`) para permitir análisis posteriores de desacuerdo entre modelos. El entrenamiento completo lleva 3,3 minutos en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embeddings de token y posicionales aprendidos, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length 512`) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

Otros hiperparámetros documentados: `d_model` 256, 4 cabezas de atención, FFN de 1024, pre-LayerNorm, activación GELU y dropout 0,1. Tokenizador WordPiece sin mayúsculas/minúsculas (uncased) tomado de `google/multiberts-seed_0`.

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-only clásico para clasificación de secuencias: cada token se proyecta a un embedding de dimensión 256, se le suma un embedding posicional aprendido, y la secuencia atraviesa dos bloques de encoder con atención multi-cabeza (4 cabezas), normalización previa a cada subcapa (pre-LayerNorm) y red feed-forward de 1024 unidades con GELU. La representación de la secuencia se obtiene mediante pooling por media sobre las posiciones y se pasa a una capa lineal que emite dos logits.

El entrenamiento se realizó sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) durante 10 épocas, con tamaño de lote 32, AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente a 1,0 y precisión fp32. No hubo selección de modelo por validación: se publica el modelo tras la última época. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 4. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y pila de software. El entrenamiento completo duró 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

## Capacidades

- Clasificación binaria de texto en inglés (positivo/negativo) sobre reseñas de películas del dominio IMDB.
- Salida de logits por clase mediante la API de PyTorch (`TinyTransformerClassifier`), lo que permite umbralizar o calibrar posteriormente.
- Procesamiento de secuencias de hasta 512 tokens con truncado.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- Capacidad especial: publicación de `eval_logits.npy` con los logits de todos los ejemplos de test en orden del dataset, pensada para estudios de multiplicidad predictiva y comparación entre semillas.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 4) con los de las semillas 0 a 3 sobre el mismo conjunto de test para medir el desacuerdo entre predicciones y cuantificar la variabilidad inducida por la semilla. Es el uso principal declarado por el autor.
- Docencia de transformers desde cero: el código de entrenamiento (`training/`) y la arquitectura mínima permiten ilustrar embeddings, atención, pooling y clasificación en un caso reproducible en minutos.
- Análisis de calibración y umbrales: al disponer de logits por ejemplo, se pueden trazar curvas ROC, ajustar umbrales de decisión y estudiar la confianza del clasificador en el dominio IMDB.
- Clasificación de reseñas en un prototipo de análisis de opinión: para volúmenes pequeños de reseñas en inglés y con textos de hasta 512 tokens, el modelo ofrece una línea base funcional con precisión del 85,51 % en test.
- Referencia para experimentos de reproducibilidad: sirve como punto de comparación para validar que un pipeline propio reproduce exactamente los resultados en el mismo hardware y versiones de librerías.
- Filtrado previo en un pipeline de datos: como clasificador rápido y ligero (9,5 M de parámetros) para separar reseñas positivas y negativas antes de un modelo mayor o de un análisis más costoso.
- Evaluación de técnicas de destilación o compresión: al ser un transformer pequeño con métricas conocidas, es una línea base para medir cuánto se degrada la precisión al reducir aún más el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre el split `test` de `stanfordnlp/imdb`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8551 |
| Macro F1 | 0,8551 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 9,5 M de parámetros en fp32 los pesos ocupan aproximadamente 38 MB, más activaciones para lotes de hasta 512 tokens. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte CUDA; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti en 3,3 minutos. Para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: PyTorch nativo con `transformers` (`AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio de entrenamiento). No se documentan exportaciones a ONNX, GGUF, vLLM, Ollama ni TGI; al no ser un modelo generativo, los servidores de inferencia de LLM no aplican directamente.
- Latencia y throughput estimados: no disponible (no se publican mediciones de latencia ni throughput).

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia cualitativa, el modelo pertenece a la categoría de clasificadores transformer pequeños entrenados desde cero sobre IMDB, donde los modelos basados en BERT fine-tuneado suelen superar el 90 % de accuracy, mientras que este modelo, con 9,5 M de parámetros y 2 capas, alcanza 0,8551. No se aportan datos de otros modelos comparables en la documentación disponible.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente en reseñas de películas de IMDB en inglés; el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto libre), pero sí puede emitir clasificaciones erróneas con alta confianza; no se documenta calibración.
- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse sobre IMDB, puede heredar sesgos del corpus (vocabulario, temas y estilos presentes en reseñas de películas).
- Limitación de contexto: los textos se truncan a 512 tokens, de modo que reseñas más largas pierden información.
- Idioma: solo inglés; no hay soporte multilingüe.
- Restricciones de licencia: MIT, permite uso comercial con atribución; sin embargo, el modelo se publica como artefacto de investigación sobre multiplicidad predictiva, no como modelo listo para producción.
- Caveat de reproducibilidad: la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software; en otro hardware los resultados pueden variar ligeramente.
- Sin selección de modelo: se publica el estado tras la última época, sin validación, por lo que no hay garantía de que sea el mejor punto de entrenamiento.
- Uso de la API: requiere importar `TinyTransformerClassifier` desde el código de entrenamiento del autor, ya que no es una arquitectura estándar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_4-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: incluido en el repositorio del modelo, carpeta `training/` (commit `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`)
