# finetunes/tiny_transformer-seed_15-imdb

## Resumen

`tiny_transformer-seed_15-imdb` es un clasificador de texto binario entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `stanfordnlp/imdb` (resenas de peliculas en ingles, 2 clases: positiva y negativa). Se trata de una ejecucion concreta (semilla 15) dentro de una serie de 20 entrenamientos (semillas 0-19) que solo difieren en la semilla aleatoria, disenados para estudiar multiplicidad predictiva.

El modelo es un transformer encoder elemental de 9,5 millones de parametros, con embeddings de tokens y posicionales aprendidos, dos capas de encoder, mean pooling y una cabeza lineal de clasificacion. Su relevancia no es de rendimiento de vanguardia, sino metodologica: sirve como referencia reproducible para analizar cuanto varian las predicciones de un mismo procedimiento de entrenamiento ante cambios de semilla, con logits por ejemplo disponibles en `eval_logits.npy`.

El entrenamiento completo dura 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti, con codigo, configuracion y `uv.lock` publicados, lo que lo convierte en un caso de estudio de reproducibilidad mas que en un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) con mean pooling y cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado con `max_length=512`) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con embedding de tokens y embedding posicional aprendido, dimension de modelo 256, 4 cabezas de atencion y capa feed-forward de 1024, con pre-LayerNorm, activacion GELU y dropout de 0,1. Sobre la salida del encoder se aplica mean pooling y una capa lineal de dos clases. El tokenizador es un WordPiece uncased tomado del tokenizador de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos del modelo original.

Los datos provienen de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando sobre `train` y evaluando sobre `test`, con `max_length` 512 y truncado. Se entreno durante 10 epocas con batch de 32, optimizador AdamW con lr 0,0005 y weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No se realizo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 3,3 minutos.

La reproducibilidad esta documentada con la semilla global 15 (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos), el commit del repositorio `ed77409e8a17d8bbd0000a4fdbac315de17e131a`, el hardware (RTX 5070 Ti, CUDA 13.2, cuDNN 92801), el entorno (Python 3.13.18 sobre Linux) y las versiones exactas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo o negativo) en ingles.
- Generacion de logits por ejemplo, lo que permite analisis de incertidumbre y calibracion.
- Inferencia sobre secuencias de hasta 512 tokens con truncado.
- Integracion con la API de `transformers` mediante `AutoTokenizer` y la clase `TinyTransformerClassifier`.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision, audio ni modo de pensamiento.
- Soporte multilingue limitado al ingles, dado el tokenizador WordPiece uncased y el corpus de entrenamiento.

## Casos de uso

- Analisis de sentimiento en resenas de productos o peliculas: el modelo clasifica textos en ingles de hasta 512 tokens y devuelve logits que permiten fijar umbrales de decision o medir confianza en cada prediccion.
- Estudio de multiplicidad predictiva: al existir 20 ejecuciones con semillas 0-19 y logits por ejemplo en `eval_logits.npy`, se puede cuantificar el desacuerdo entre modelos identicos en procedimiento y comparar metricas de consenso.
- Docencia y formacion en aprendizaje profundo: el codigo completo, la configuracion y el `uv.lock` permiten reproducir un pipeline de clasificacion de texto de principio a fin en menos de cuatro minutos en una GPU de consumo.
- Linea base de referencia en experimentos: con 9,5 millones de parametros y accuracy de 0,8599 en test, sirve como punto de partida para comparar arquitecturas o tecnicas de regularizacion antes de escalar a modelos mayores.
- Pruebas de infraestructura de inferencia: su tamano reducido permite validar pipelines de despliegue (serializacion safetensors, carga con `transformers`, lotes pequenos) sin coste de GPU elevado.
- Analisis de calibracion y umbrales: los logits exportados facilitan el calculo de curvas ROC, matrices de confusion y ajuste de umbrales para clases desbalanceadas en tareas de moderacion de contenido en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Conjunto | Split | Valor |
|---|---|---|---|
| Accuracy | stanfordnlp/imdb | test | 0.8599 |
| Macro F1 | stanfordnlp/imdb | test | 0.8599 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 40-60 MB para los pesos (9,5 millones de parametros), mas el estado de activaciones segun el tamano de lote y la longitud de secuencia (hasta 512 tokens).
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4090 y similares; tambien es viable en CPU para lotes pequenos.
- GPU recomendadas para entrenamiento: el autor uso una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2; cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente para el mismo regimen (batch 32, 512 tokens, fp32).
- Opciones de despliegue: carga directa con `transformers` y PyTorch mediante `TinyTransformerClassifier.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no hay soporte nativo en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo de 10 epocas tardo 3,3 minutos en la RTX 5070 Ti, lo que da una idea del coste computacional del modelo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia contextual, el propio autor indica que este modelo forma parte de una serie de 20 ejecuciones (semillas 0-19) sobre la misma tarea, pero no se incluyen metricas de las otras ejecuciones ni de alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con resenas de peliculas en ingles, el modelo puede heredar sesgos del corpus IMDB y no generalizar a otros dominios.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en textos ambiguos, sarcasticos o fuera de dominio; la accuracy de 0,8599 implica un 14 % aproximado de errores en test.
- Limitaciones de contexto e idioma: ventana maxima de 512 tokens con truncado, lo que descarta informacion en textos largos; soporte exclusivo de ingles.
- Restricciones de licencia: MIT, por lo que se permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el dataset IMDB tiene sus propias condiciones que deben revisarse si se redistribuyen datos derivados.
- Caveats para produccion: el modelo se publica tras la ultima epoca sin seleccion de modelo ni validacion intermedia; los resultados del `model-index` no estan verificados; la reproducibilidad bit a bit solo se garantiza en el mismo hardware y pila de software; no se documentan cuantizaciones ni formatos optimizados para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_15-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: incluido en el propio repositorio del modelo (carpeta `training/`), commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`
