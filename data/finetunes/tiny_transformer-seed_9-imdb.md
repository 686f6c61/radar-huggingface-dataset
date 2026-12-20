# finetunes/tiny_transformer-seed_9-imdb

## Resumen

`tiny_transformer-seed_9-imdb` es un clasificador de texto binario (analisis de sentimiento) entrenado **desde cero** sobre el dataset `stanfordnlp/imdb`. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (seeds 0-19) que solo difieren en la semilla aleatoria, disenadas para estudiar **multiplicidad predictiva** (predictive multiplicity), es decir, como pequenas variaciones en la inicializacion producen predicciones distintas en los mismos ejemplos.

El modelo tiene 9.525.250 parametros y una arquitectura transformer elemental: embeddings de tokens y posiciones aprendidas, 2 capas de encoder, mean pooling y una cabeza lineal de clasificacion. No es un modelo generativo ni de proposito general: es una pieza de investigacion reproducible, no un asistente conversacional.

Su relevancia es metodologica: incluye `eval_logits.npy` con los logits de cada ejemplo del split de test, codigo de entrenamiento completo, `uv.lock` y semillas fijadas, lo que permite reproducir el entrenamiento y analizar la dispersion de predicciones entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length=512`) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Transformer encoder minimo con `d_model=256`, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout 0.1. El tokenizador es uncased WordPiece tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos del modelo base. La salida es una clasificacion binaria (2 clases) sobre el dataset IMDB.

Entrenamiento: dataset `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), split `train` para entrenar y `test` para evaluar; 10 epochs, batch 32, AdamW con `lr=0.0005`, weight decay 0.01 (no aplicado a embeddings, biases ni norms), warmup lineal del 6% seguido de decaimiento lineal, gradient clipping 1.0 y precision fp32. No hay seleccion de modelo: se publica el estado tras la ultima epoch. El entrenamiento completo llevo 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y stack de software.

## Capacidades

- Clasificacion binaria de texto en ingles (positivo/negativo) sobre resenas de tipo IMDB.
- Inferencia con `input_ids` y `attention_mask` hasta 512 tokens.
- Reproducibilidad completa: seed global fijado a 9 (python/numpy/torch, inicializacion, dropout, orden de datos), commit del repo y versiones de dependencias documentadas.
- Publicacion de logits de evaluacion (`eval_logits.npy`) para todos los ejemplos de `test` en orden del dataset, util para analisis de multiplicidad predictiva.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- No es multilingue: solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de productos o peliculas en ingles: el modelo clasifica polaridad positiva/negativa con un F1 macro de 0,8589 en IMDB, suficiente para prototipos y pipelines de etiquetado rapido.
- Estudio de multiplicidad predictiva: al disponer de 20 seeds y los logits de test de cada uno, se puede medir la tasa de desacuerdo entre ejecuciones sobre los mismos ejemplos y cuantificar la incertidumbre del pipeline.
- Baseline de referencia en experimentos de NLP: con 9,5 M de parametros y 3,3 minutos de entrenamiento, sirve como punto de comparacion barato frente a modelos preentrenados.
- Docencia y formacion: el codigo de entrenamiento es autocontenido y reproducible, ideal para explicar el ciclo completo de un transformer encoder desde cero.
- Filtrado de contenido en tiempo real en entornos con recursos muy limitados: al ser pequeno y en fp32, puede ejecutarse en CPU para descartar o priorizar textos antes de un modelo mayor.
- Auditoria de reproducibilidad: el `uv.lock`, las versiones exactas y el commit permiten verificar que un reentrenamiento en el mismo hardware produce los mismos pesos y logits.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,8589 |
| Macro F1 | stanfordnlp/imdb, test | 0,8589 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, unos 38 MB de pesos mas activaciones para batch pequeno).
- GPU recomendadas: cualquier GPU consumer moderna; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 3,3 minutos.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU para inferencia.
- Opciones de despliegue: PyTorch nativo con `transformers` (`AutoTokenizer` + clase `TinyTransformerClassifier` del repo de entrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_9-imdb | 9,5 M | 512 | 0,8589 | MIT | Hugging Face |
| Otras seeds de la misma serie (0-19) | 9,5 M | 512 | no disponible | MIT | Hugging Face (mismo autor) |
| Modelos preentrenados tipo BERT-base ajustados a IMDB | ~110 M | 512 | no disponible | MIT/Apache-2.0 segun variante | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con IMDB hereda los sesgos del dominio de resenas de peliculas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar alta confianza a textos fuera de dominio; no hay calibracion documentada.
- Limitaciones de contexto e idioma: ventana maxima de 512 tokens con truncado; solo ingles.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; sin restricciones adicionales documentadas.
- Caveats para produccion: no es un modelo de proposito general; no hay seleccion de modelo (se publica el estado de la ultima epoch), no se documenta calibracion ni umbral de decision, y la reproducibilidad bit a bit solo se garantiza en el mismo hardware y stack de software.
- El repo pesa 0,0 GB segun metadatos del Hub, lo que sugiere que los pesos y `eval_logits.npy` pueden no estar completos o son muy pequenos; conviene verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_9-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
