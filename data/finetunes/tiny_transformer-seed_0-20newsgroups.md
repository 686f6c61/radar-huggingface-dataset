# finetunes/tiny_transformer-seed_0-20newsgroups

## Resumen

`tiny_transformer-seed_0-20newsgroups` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorías de grupos de noticias en inglés. El modelo emplea una arquitectura transformer encoder mínima: embeddings de tokens y posicionales aprendidos, dos capas de encoder y una cabeza lineal de clasificación sobre el pooling medio.

Su relevancia no reside en el rendimiento —alcanza un 55,66 % de accuracy en el split de test—, sino en su propósito experimental: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que difieren únicamente en la semilla aleatoria y que están diseñadas para estudiar la multiplicidad predictiva, es decir, la variabilidad de las predicciones entre modelos idénticos salvo por la inicialización y el orden de los datos. El repositorio incluye los logits de evaluación de todo el split de test (`eval_logits.npy`), el código de entrenamiento completo y un entorno bloqueado con `uv.lock` para garantizar la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) con pooling medio y cabeza lineal |
| Parametros totales | 9.529.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero, sin inicialización a partir de pesos preentrenados. Consta de embedding de tokens, embedding posicional aprendido, dos capas de encoder con `d_model` 256, 4 cabezas de atención, feed-forward de 1024 dimensiones, normalización previa a cada subcapa (pre-LayerNorm), activación GELU y dropout de 0,1. La representación de la secuencia se obtiene mediante pooling medio y se pasa a una capa lineal que produce las 20 clases. El tokenizador es un WordPiece sin distinción de mayúsculas tomado de `google/multiberts-seed_0` (solo el tokenizador, no los pesos).

El entrenamiento se realizó sobre el split `train` de `SetFit/20_newsgroups` con longitud máxima de 512 tokens, 20 épocas, tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 0,0005, decaimiento de peso 0,01 (excluyendo embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente de 1,0 y precisión fp32. No se aplicó selección de modelo: se publica el modelo resultante de la última época. El entrenamiento completo tardó 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) fue 0, y se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en inglés en 20 categorías de grupos de noticias (temas como deportes, política, tecnología, ciencia, religión, etc.).
- Entrada de hasta 512 tokens por documento, con truncado del texto excedente.
- Inferencia directa con PyTorch y `transformers` mediante la clase `TinyTransformerClassifier`.
- Salida de logits por clase, lo que permite análisis de confianza, calibración y estudios de multiplicidad predictiva.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente.
- No es multilingüe: está entrenado y evaluado únicamente en inglés.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo permite comparar las predicciones de cinco ejecuciones con semillas distintas sobre los mismos ejemplos de test, usando `eval_logits.npy` para medir el desacuerdo entre modelos y cuantificar la inestabilidad de las predicciones en clasificación de texto.
- Investigación sobre reproducibilidad en aprendizaje profundo: el repositorio incluye el código de entrenamiento, el `uv.lock`, el commit del repositorio y las versiones exactas de las dependencias, lo que permite reproducir el experimento en el mismo hardware y stack.
- Docencia y formación en transformers: al ser un modelo de 9,5 millones de parámetros entrenado en 2,7 minutos, sirve como ejemplo didáctico para explicar embeddings, atención, pooling y cabezas de clasificación sin la complejidad de un modelo preentrenado grande.
- Baseline de clasificación de documentos: puede utilizarse como referencia rápida en tareas de clasificación de noticias o textos temáticos en inglés para comparar contra modelos preentrenados como BERT o DistilBERT.
- Prototipado de pipelines de clasificación con Hugging Face: el modelo se carga con `AutoTokenizer` y la clase `TinyTransformerClassifier`, lo que facilita integrarlo en pruebas de extremo a extremo de un pipeline de `text-classification`.
- Análisis de calibración y confianza: los logits almacenados permiten estudiar la distribución de probabilidades y el comportamiento del modelo en clases con distinto grado de dificultad dentro de las 20 categorías.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.5566 |
| Macro F1 | 0.5481 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 para los 9,5 millones de parámetros, más el overhead de activaciones y del tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch con `transformers` (la vía documentada por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación de 9,5 millones de parámetros no son necesarias.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 20 épocas tardó 2,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_0-20newsgroups | 9,5 M | 512 tokens | 0,5566 | MIT | Hugging Face |
| Modelos preentrenados tipo BERT-base (referencia) | 110 M | 512 tokens | No disponible en la informacion proporcionada | MIT / Apache 2.0 segun variante | Hugging Face |
| Modelos preentrenados tipo DistilBERT (referencia) | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento moderado: un accuracy de 0,5566 y un macro F1 de 0,5481 sobre 20 clases indican que el modelo comete errores frecuentes y no es adecuado para producción sin una evaluación adicional.
- Entrenado desde cero y sin preentrenamiento: carece de conocimiento lingüístico general más allá de lo aprendido en el corpus de 20newsgroups, lo que limita su generalización a otros dominios.
- Solo inglés: no soporta otros idiomas.
- Contexto limitado a 512 tokens con truncado: los documentos más largos pierden información.
- Sin selección de modelo: se publica el modelo de la última época, no el mejor según validación, lo que puede no ser óptimo.
- Sesgos: al entrenarse sobre un corpus de grupos de noticias de los años 90, puede reflejar sesgos temáticos y de estilo de ese dataset; no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no está pensado para ello dada su naturaleza experimental.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y el mismo stack de software documentado.
- No se documentan cuantizaciones ni optimizaciones para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_0-20newsgroups
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: incluido en el repositorio del modelo, carpeta `training/` (commit `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`)
