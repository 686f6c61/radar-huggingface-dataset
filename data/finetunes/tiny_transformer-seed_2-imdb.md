# finetunes/tiny_transformer-seed_2-imdb

## Resumen

`tiny_transformer-seed_2-imdb` es un clasificador de texto binario entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `stanfordnlp/imdb`. Se trata de un transformer encoder pequeño (9,5 millones de parámetros) con embedding de tokens, embedding posicional aprendido, dos capas de encoder, pooling por media y una cabeza lineal de clasificación. Su propósito no es competir con modelos de lenguaje grandes, sino servir como pieza de un estudio de multiplicidad predictiva: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) idénticas salvo por la semilla aleatoria.

El modelo es relevante dentro de la investigación en reproducibilidad y variabilidad de predicciones: al mantener fijo el código, los datos y los hiperparámetros y variar únicamente la semilla, permite cuantificar cuánto cambian las predicciones de un mismo algoritmo. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset, lo que facilita ese análisis.

Con 9,5 millones de parámetros, contexto de 512 tokens, licencia MIT y entrenamiento en 3,3 minutos sobre una RTX 5070 Ti, el modelo es extremadamente ligero y reproducible, pero sus capacidades se limitan estrictamente a clasificación binaria de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder estándar pero mínima: embedding de tokens, embedding posicional aprendido, dos capas de encoder con normalización previa (pre-LayerNorm), activación GELU, cuatro cabezas de atención y una capa feed-forward de dimensión 1024, seguidas de pooling por media y un clasificador lineal de dos clases. El tokenizador es un WordPiece sin distinción de mayúsculas tomado de `google/multiberts-seed_0` (solo el tokenizador, sin pesos), con una longitud máxima de 512 tokens.

El entrenamiento se realizó desde cero sobre el split `train` de `stanfordnlp/imdb` durante 10 épocas con batch de 32, optimizador AdamW con learning rate 0,0005, weight decay 0,01 (sin aplicar a embeddings, sesgos ni normas), calentamiento lineal del 6 % seguido de decaimiento lineal, clipping de gradiente de 1,0 y precisión fp32. No se realizó selección de modelo: se publica el modelo tras la última época. El entrenamiento completo duró 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) fue 2, con algoritmos deterministas activados, y se documentan las versiones exactas de todas las dependencias.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre reseñas de películas.
- Inferencia sobre secuencias de hasta 512 tokens con truncado.
- Salida de logits por clase (`eval_logits.npy` incluido para el split de test), lo que permite análisis de calibración y multiplicidad predictiva.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidad multilingüe nula: solo inglés.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones con semillas distintas sobre la misma tarea; comparando los logits de `eval_logits.npy` entre semillas se mide cuántos ejemplos cambian de predicción y con qué margen, un análisis habitual en investigación sobre fiabilidad de modelos.
- Clasificación de reseñas de películas en inglés: con un 85,98 % de accuracy en test, puede usarse como línea base para tareas de análisis de sentimiento en dominios similares.
- Prototipado rápido de pipelines de clasificación de texto: al pesar 9,5 millones de parámetros y entrenarse en minutos, sirve para validar arquitecturas o configuraciones antes de escalar a modelos mayores.
- Docencia y experimentación: el código de entrenamiento completo, el `uv.lock` y las versiones de dependencias permiten reproducir el entrenamiento bit a bit en el mismo hardware y stack de software.
- Benchmark de referencia para comparar tokenizadores o arquitecturas encoder pequeñas sobre IMDB, dado que el protocolo de entrenamiento está completamente documentado.
- Filtrado preliminar de textos en inglés en entornos con recursos muy limitados: el modelo cabe en cualquier GPU consumer y puede ejecutarse en CPU con latencia baja, aunque su precisión es modesta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | `stanfordnlp/imdb` / test | 0.8598 |
| Macro F1 | `stanfordnlp/imdb` / test | 0.8598 |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 millones de parámetros, unos 38 MB de pesos más activaciones para secuencias de 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o superiores, y también en CPU.
- Opciones de despliegue: PyTorch con `transformers` (cargando `TinyTransformerClassifier` desde el repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo (10 épocas sobre IMDB) tardó 3,3 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tiny_transformer-seed_2-imdb` | 9,5 M | 512 | 0.8598 | MIT | Hugging Face |
| `tiny_transformer-seed_0-imdb` (misma serie, semilla 0) | 9,5 M | 512 | No disponible en esta ficha | MIT | Hugging Face |
| `tiny_transformer-seed_4-imdb` (misma serie, semilla 4) | 9,5 M | 512 | No disponible en esta ficha | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada; las otras semillas de la serie comparten arquitectura y protocolo de entrenamiento, diferenciándose únicamente en la semilla aleatoria.

## Limitaciones y advertencias

- Solo admite inglés y clasificación binaria de sentimiento; no es un modelo de propósito general.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en reseñas ambiguas, sarcásticas o de dominio distinto a IMDB.
- La accuracy del 85,98 % es modesta frente a modelos basados en BERT o RoBERTa ajustados sobre IMDB, que superan el 94 %; no debe usarse como sustituto en producción de alta exigencia.
- El truncado a 512 tokens descarta información en reseñas largas.
- No hubo selección de modelo (se publica el checkpoint de la última época), por lo que no se garantiza que sea el mejor punto de entrenamiento.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no está pensado para aplicaciones comerciales por su alcance limitado.
- No se documenta cuantización ni formatos alternativos de pesos; el despliegue requiere PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_2-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
