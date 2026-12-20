# finetunes/tiny_transformer-seed_6-imdb

## Resumen

`tiny_transformer-seed_6-imdb` es un clasificador de texto binario entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `stanfordnlp/imdb` (resenas de peliculas en ingles, dos clases: positiva y negativa). Se trata de un transformer encoder pequeno de 9,5 millones de parametros con embeddings de tokens y posicionales aprendidos, dos capas de encoder y un cabezal lineal de clasificacion tras un pooling por media.

Su relevancia no reside en el rendimiento, sino en su proposito experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva (predictive multiplicity), es decir, hasta que punto modelos con el mismo entrenamiento pero distinta inicializacion discrepan en sus predicciones. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset, lo que facilita ese analisis.

Es un modelo de investigacion reproducible, no un modelo de produccion: el entrenamiento completo dura 3,3 minutos en una RTX 5070 Ti y no se aplica seleccion de modelo (se publica el estado tras la ultima epoca).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezales, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La arquitectura consta de embedding de tokens, embedding posicional aprendido, dos capas de encoder con 4 cabezales de atencion, dimension de modelo 256 y red feed-forward de 1024, con pre-LayerNorm, activacion GELU y dropout de 0,1. Sobre la salida se aplica mean pooling y un clasificador lineal de dos clases. No emplea pesos preentrenados: solo se reutiliza el tokenizador WordPiece sin caja baja de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`).

El entrenamiento se realizo sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) con longitud maxima de 512 tokens, 10 epocas, tamano de lote 32, optimizador AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normalizaciones), 6 % de warmup lineal seguido de decaimiento lineal, recorte de gradiente de 1,0 y precision fp32. No hubo seleccion de modelo ni tecnicas de alineacion como RLHF o DPO. La semilla global es 6 y el entrenamiento es determinista en el mismo hardware y pila de software (RTX 5070 Ti, CUDA 13.2).

## Capacidades

- Clasificacion binaria de sentimiento en texto en ingles (positivo/negativo).
- Generacion de texto: no soportada (no es un modelo generativo).
- Razonamiento, codigo y matematicas: no soportadas por diseno.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: salida de logits por ejemplo almacenada en `eval_logits.npy` para estudios de multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla con los de las otras 19 ejecuciones para medir el desacuerdo entre modelos identicos salvo por la inicializacion. Es el caso de uso principal para el que se publico el modelo.
- Analisis de sentimiento en resenas de peliculas en ingles: clasificar resenas de IMDB en positivas o negativas con una exactitud del 86,3 % en test, suficiente para experimentos academicos de bajo coste.
- Docencia y formacion en transformers: servir como ejemplo minimo y reproducible de un encoder desde cero, con codigo de entrenamiento completo en `training/` y `uv.lock`.
- Linea base (baseline) en experimentos de NLP: comparar modelos mas grandes o preentrenados frente a un transformer entrenado desde cero con 9,5 M de parametros.
- Pruebas de infraestructura de entrenamiento determinista: validar pipelines de reproducibilidad bit a bit en un mismo hardware y versiones de librerias.
- Filtrado rapido de texto en ingles: clasificar lotes de resenas o comentarios con un modelo ligero que cabe en cualquier GPU consumer y tarda minutos en entrenarse.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `stanfordnlp/imdb` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8633 |
| Macro F1 | 0,8632 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, aproximadamente 38 MB de pesos), mas el coste de las activaciones con contexto de 512 tokens.
- GPU recomendadas: cualquier GPU con CUDA; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (3,3 minutos para 10 epocas).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: libreria `transformers` de PyTorch con el codigo `model.py` del repositorio (`TinyTransformerClassifier.from_pretrained`). No hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se situa en la categoria de clasificadores de sentimiento entrenados desde cero sobre IMDB, con 9,5 M de parametros y contexto de 512 tokens; no hay cifras de parametros, contexto ni rendimiento de alternativas en la documentacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con resenas de IMDB en ingles, hereda los sesgos del dataset.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si puede producir clasificaciones erroneas con confianza alta en textos fuera de dominio.
- Limitaciones de contexto e idioma: contexto maximo de 512 tokens con truncado, y solo ingles.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, el modelo es de investigacion y no se valida su robustez en produccion.
- Caveats para produccion: no hubo seleccion de modelo (se publica el estado de la ultima epoca), no se aplico calibracion de probabilidades, la reproducibilidad bit a bit solo se garantiza en el mismo hardware y pila de software, y el modelo forma parte de una serie disenada para estudiar desacuerdo entre semillas, no para maximizar rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_6-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` del repositorio (https://huggingface.co/finetunes/tiny_transformer-seed_6-imdb/tree/main/training)
