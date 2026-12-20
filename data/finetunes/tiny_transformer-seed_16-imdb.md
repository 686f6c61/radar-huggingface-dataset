# finetunes/tiny_transformer-seed_16-imdb

## Resumen

`tiny_transformer-seed_16-imdb` es un clasificador de texto binario desarrollado por el usuario `finetunes`, consistente en un transformer elemental entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` (resenas de peliculas en ingles, dos clases: positiva y negativa). El modelo tiene 9.525.250 parametros y una arquitectura sencilla: embeddings de tokens y posiciones aprendidas, dos capas de encoder transformer, mean pooling y una cabeza lineal de clasificacion.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren unicamente en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva: como modelos con el mismo procedimiento de entrenamiento pero distinta inicializacion producen predicciones distintas. El repositorio incluye ademas `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset, lo que facilita analisis comparativos entre semillas.

Es relevante como artefacto reproducible y didactico: el entrenamiento completo tarda 3,3 minutos en una RTX 5070 Ti, el codigo y el lockfile estan publicados, y la licencia MIT permite reutilizacion sin restricciones. No es un modelo de proposito general, sino una pieza de investigacion sobre variabilidad de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con embedding de tokens y embedding posicional aprendido, seguido de mean pooling sobre la secuencia y una capa lineal de dos salidas. Usa pre-LayerNorm, activacion GELU y dropout de 0,1. El tokenizador es un WordPiece sin cased procedente de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos preentrenados: solo se reutiliza el vocabulario.

El entrenamiento se realizo desde cero sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), split `train` para ajuste y `test` para evaluacion, con `max_length` 512, 10 epocas, batch 32, optimizador AdamW con lr 0,0005 y weight decay 0,01 (excluido en embeddings, biases y normas), 6% de warmup lineal seguido de decaimiento lineal, gradient clipping 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) fue 16. El entrenamiento duro 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con la misma GPU y stack de software.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre resenas de peliculas.
- Salida de logits por ejemplo, permitiendo umbral ajustable y analisis de calibracion.
- Procesamiento de secuencias de hasta 512 tokens con truncado.
- Reproducibilidad determinista bajo el mismo entorno de hardware y software.
- Analisis de multiplicidad predictiva: al existir 20 semillas, permite comparar predicciones entre ejecuciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No es multilingue: solo ingles.

## Casos de uso

- Clasificacion de resenas de peliculas en ingles: el modelo produce logits para dos clases con precision de 0,8572 en el split de test de IMDB, adecuado para prototipos de analisis de sentimiento en dominios similares.
- Estudio de multiplicidad predictiva: al disponer de 20 semillas con el mismo procedimiento, se pueden comparar predicciones y cuantificar la varianza entre modelos entrenados de forma identica salvo la semilla.
- Docencia y experimentacion en transformers: la arquitectura minima (9,5 M de parametros, 2 capas) y el entrenamiento de 3,3 minutos permiten reproducir el pipeline completo en una GPU de consumo.
- Baseline para comparativas: sirve como referencia rapida y barata frente a modelos preentrenados tipo BERT en tareas de clasificacion binaria de texto.
- Analisis de calibracion y umbrales: los logits por ejemplo (`eval_logits.npy`) permiten estudiar curvas ROC, precision-recall y ajuste de umbral sin reentrenar.
- Filtrado de contenido en pipelines de datos: puede usarse como clasificador ligero para separar textos positivos y negativos en ingles dentro de un flujo de preprocesado.
- Validacion de infraestructura de entrenamiento reproducible: el repo incluye codigo, config y `uv.lock`, util para verificar determinismo en distintos entornos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | stanfordnlp/imdb | test | 0.8572 |
| Macro F1 | stanfordnlp/imdb | test | 0.8572 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, aproximadamente 38 MB de pesos mas activaciones para secuencias de 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch con `transformers` (carga via `TinyTransformerClassifier.from_pretrained`); no se han publicado conversiones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_16-imdb | 9,5 M | 512 | 0,8572 | MIT | Hugging Face |
| BERT-base (referencia) | 110 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| DistilBERT-base (referencia) | 66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmark de los modelos comparables en la informacion proporcionada; la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos; al entrenarse solo con resenas de peliculas de IMDB, el modelo puede heredar sesgos del dataset.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en textos fuera de dominio o con sarcasmo y negaciones complejas.
- Limitaciones de contexto: secuencias truncadas a 512 tokens; textos mas largos pierden informacion.
- Limitaciones de idioma: solo ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera bajo.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones; no obstante, el modelo es un artefacto de investigacion sin garantias de rendimiento en produccion.
- Caveats para produccion: no hubo seleccion de modelo (se publica el estado de la ultima epoca), la evaluacion no esta verificada por terceros y la reproducibilidad bit a bit solo se garantiza con la misma GPU y stack de software.
- El modelo no es de proposito general: no genera texto ni soporta tool calling, agentes o vision.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_16-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
