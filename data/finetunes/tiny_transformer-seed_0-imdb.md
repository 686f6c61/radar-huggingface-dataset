# finetunes/tiny_transformer-seed_0-imdb

## Resumen

`tiny_transformer-seed_0-imdb` es un clasificador de texto binario (positivo/negativo) entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` por el usuario `finetunes`. Se trata de un transformer elemental de 9,5 millones de parametros con dos capas de encoder, embeddings posicionales aprendidos, mean pooling y una cabeza lineal de clasificacion. No emplea pesos preentrenados: el tokenizador proviene de `google/multiberts-seed_0` (WordPiece sin distinguir mayusculas), pero el modelo se inicializa aleatoriamente.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva. Incluye `eval_logits.npy` con los logits de cada ejemplo del split de test en orden del dataset, lo que facilita analisis comparativos entre semillas.

Su relevancia es principalmente metodologica y educativa: sirve como referencia reproducible (semilla fijada, commit, versiones exactas de librerias y hardware documentados) para experimentos de clasificacion de sentimiento con arquitecturas minimas, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con `d_model` de 256, 4 cabezas de atencion, dimension de FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. La representacion de secuencia se obtiene mediante mean pooling sobre la salida del encoder y se pasa a una capa lineal que produce dos logits (clases positiva y negativa). El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento se realizo integramente sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), con truncado a 512 tokens, 10 epocas, tamano de lote 32 y AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, clipping de gradiente a 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti. No se aplicaron tecnicas de RLHF, DPO ni ajuste por instrucciones; es un entrenamiento supervisado estandar de clasificacion.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre resenas de cine.
- Generacion de logits por ejemplo, exportados en `eval_logits.npy` para el split de test.
- Inferencia determinista y reproducible con la semilla global 0.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni generacion de texto libre.
- Capacidad multilingue limitada al ingles (tokenizador uncased WordPiece en ingles).

## Casos de uso

- Analisis de sentimiento en resenas de cine: el modelo clasifica resenas en positivo o negativo con una precision del 86,01 % en el split de test de IMDB, adecuado para prototipos y validaciones de pipeline.
- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con semillas 0 a 4 y logits por ejemplo, permite medir el desacuerdo entre modelos identicos en arquitectura y datos.
- Referencia reproducible en investigacion: el repositorio documenta commit, versiones de librerias y hardware, lo que facilita replicar exactamente el experimento en la misma GPU y stack.
- Docencia y formacion: ejemplo minimo de transformer encoder desde cero con 9,5 M de parametros y 3,3 minutos de entrenamiento, util para explicar tokenizacion, pooling y clasificacion.
- Baseline en experimentos de NLP: sirve como linea base rapida antes de probar modelos preentrenados como BERT o RoBERTa en tareas de sentimiento.
- Clasificacion de textos cortos en ingles en entornos con recursos muy limitados: al ocupar pocos parametros y admitir truncado a 512 tokens, puede ejecutarse en CPU para lotes pequenos.
- Validacion de pipelines de evaluacion: los logits exportados permiten comprobar metricas (accuracy, macro F1) sin volver a ejecutar la inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `stanfordnlp/imdb` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8601 |
| Macro F1 | 0,8601 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 para los 9,5 M de parametros (aproximadamente 38 MB de pesos mas activaciones y overhead), aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU consumer es suficiente; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: al ser un modelo PyTorch con clase propia `TinyTransformerClassifier` y tokenizador de `transformers`, se puede servir con un script Python estandar; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el entrenamiento de 3,3 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los clasificadores de sentimiento basados en BERT o RoBERTa preentrenados suelen superar el 90 % de accuracy en IMDB, pero no se incluyen cifras verificadas en esta ficha.

| Modelo | Parametros | Contexto | Accuracy IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_0-imdb | 9,5 M | 512 | 0,8601 | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse solo con resenas de cine de IMDB, el modelo puede heredar sesgos del dataset.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en textos fuera de dominio o con sarcasmo e ironia.
- Limitaciones de contexto o idioma: solo ingles y truncado a 512 tokens; textos mas largos pierden informacion.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas, aunque el modelo no esta pensado para produccion.
- Caveats para produccion: no hubo seleccion de modelo (se publica la ultima epoca), las metricas no estan verificadas, el modelo carece de pesos preentrenados y su rendimiento (86,01 % de accuracy) es inferior al de clasificadores basados en transformers preentrenados.
- Reproducibilidad: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software documentados.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_0-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
