# finetunes/tiny_transformer-seed_5-imdb

## Resumen

`tiny_transformer-seed_5-imdb` es un clasificador binario de texto entrenado desde cero sobre el corpus de resenas de peliculas IMDb (`stanfordnlp/imdb`). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla aleatoria, con el objetivo de estudiar multiplicidad predictiva: hasta que punto dos modelos equivalentes en entrenamiento discrepan en sus predicciones sobre los mismos ejemplos de test.

El modelo es un transformer encoder minimo de 9.525.250 parametros: embeddings de tokens, embeddings posicionales aprendidos, dos capas de encoder, mean pooling y una cabeza lineal de dos clases. Se entrena en 3,3 minutos sobre una unica GPU consumer (RTX 5070 Ti), lo que lo convierte en una pieza de laboratorio reproducible mas que en un modelo de produccion. Su interes no esta en el rendimiento absoluto (0,8556 de accuracy en test) sino en servir como unidad de medida controlada para analisis de varianza entre semillas, calibracion y ensembles.

El repositorio incluye los logits de test (`eval_logits.npy`) en el orden del dataset, lo que facilita reproducir analisis de desacuerdo entre las 20 semillas sin necesidad de reejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado con `max_length=512`) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de encoder tipo BERT reducido: `d_model` de 256, 4 cabezas de atencion, dimension de feed-forward de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. La representacion de secuencia se obtiene mediante mean pooling sobre las salidas del encoder y se pasa a una capa lineal de dos clases. El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin reutilizar pesos del modelo original.

El entrenamiento usa el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y evalua sobre `test`. Hiperparametros: 10 epocas, batch de 32, AdamW con learning rate 0,0005, weight decay 0,01 (excluido en embeddings, biases y normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hay seleccion de checkpoint: se publica el modelo tras la ultima epoca. La semilla global (Python, NumPy y PyTorch, inicializacion, dropout y orden de datos) es 5.

La reproducibilidad esta documentada de forma exhaustiva: commit del repositorio (`ed77409e8a17d8bbd0000a4fdbac315de17e131a`), versiones de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1, ademas de `uv.lock`. Se activaron algoritmos deterministas, con la advertencia de que la igualdad bit a bit solo cabe esperar en la misma GPU (RTX 5070 Ti) y el mismo stack de software.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles.
- Entrada de hasta 512 tokens WordPiece uncased, con truncado.
- Devuelve logits por clase, lo que permite umbralizar, calibrar o combinar con otras semillas.
- Inferencia en fp32 sobre CPU o GPU sin dependencias de kernels especializados.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multimodales.
- No es multilingue: el tokenizador y los datos de entrenamiento son exclusivamente en ingles.

## Casos de uso

- Analisis de multiplicidad predictiva: entrenar o cargar las 20 semillas y medir la tasa de desacuerdo en las predicciones sobre `test` usando los `eval_logits.npy` publicados, sin reejecutar inferencia.
- Construccion de ensembles de bajo coste: promediar logits de varias semillas para reducir varianza y comparar la ganancia frente a un modelo individual.
- Estudio de calibracion: al disponer de logits por ejemplo y de un split de test fijo, es posible ajustar temperatura o comparar metricas de calibracion entre semillas.
- Docencia y prototipado de transformers: el modelo cabe en 3,3 minutos de entrenamiento en una RTX 5070 Ti, lo que lo hace adecuado para practicas de fine-tuning, ablaciones de hiperparametros y ejercicios de reproducibilidad.
- Baseline en experimentos de NLP: referencia rapida y determinista para comparar tecnicas de regularizacion, pooling o tokenizacion sobre IMDb.
- Filtrado de resenas en pipelines internos de baja criticidad: con 0,8556 de accuracy y macro F1 de 0,8555 en test, sirve para preetiquetar o priorizar resenas antes de revision humana, nunca como unico criterio.
- Auditoria de sesgo entre semillas: analizar si las discrepancias entre modelos se concentran en ejemplos con lenguaje ambiguo o minoritario.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0,8556 |
| stanfordnlp/imdb | test | Macro F1 | 0,8555 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 38 MB solo para pesos (9,5 M de parametros), mas activaciones; en la practica cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquiera con soporte CUDA; el entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (incluso integradas) y en CPU.
- Opciones de despliegue: el codigo de ejemplo usa `transformers` con una clase `TinyTransformerClassifier` definida en `training/models/tiny_transformer_text_classification/model.py`; no hay conversion documentada a GGUF, ONNX ni integracion con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles. Como referencia indirecta, el entrenamiento completo (10 epocas sobre el split de train de IMDb, batch 32) tardo 3,3 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMDb test | Licencia | Notas |
|---|---|---|---|---|---|
| tiny_transformer-seed_5-imdb | 9,5 M | 512 tokens | Accuracy 0,8556 / F1 0,8555 | MIT | Entrenado desde cero, 20 semillas para multiplicidad predictiva |
| DistilBERT-base-uncased fine-tuned en IMDb | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Preentrenado en gran corpus y ajustado; mayor coste y rendimiento tipicamente superior |
| BERT-base-uncased fine-tuned en IMDb | 110 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Referencia habitual en clasificacion de sentimiento en ingles |
| Regresion logistica sobre TF-IDF (IMDb) | No aplica | No aplica | No disponible en esta ficha | No aplica | Baseline clasico, sin redes neuronales |

Los valores de los modelos comparables no se han tomado de la informacion proporcionada y se indican como no disponibles para no introducir cifras no verificadas.

## Limitaciones y advertencias

- Rendimiento modesto: 0,8556 de accuracy en IMDb queda por debajo de los modelos preentrenados ajustados, por lo que no es apto como solucion principal en produccion.
- Dominio estrecho: entrenado solo con resenas de peliculas en ingles; el comportamiento fuera de dominio o en otros idiomas no esta caracterizado.
- Truncado a 512 tokens: las resenas largas pierden informacion sin aviso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas confiadas; conviene calibrar o aplicar umbrales.
- Sesgos: no se documenta analisis de sesgo; al entrenar sobre IMDb hereda los sesgos de ese corpus (vocabulario, distribucion de opiniones, estilo de resenas).
- Sin seleccion de checkpoint: se publica el modelo de la ultima epoca, no el mejor en validacion.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software documentados.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y el autor no ofrece soporte.
- No hay variantes cuantizadas ni formatos alternativos publicados, lo que limita su uso en entornos con toolchains distintos de PyTorch/transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_5-imdb
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: carpeta `training/` incluida en el propio repositorio del modelo (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
