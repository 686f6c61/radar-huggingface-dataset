# finetunes/tiny_transformer-seed_10-imdb

## Resumen

`tiny_transformer-seed_10-imdb` es un clasificador de texto binario entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `stanfordnlp/imdb` (resenas de peliculas en ingles, 2 clases). El modelo emplea una arquitectura transformer minima: embeddings de tokens y posicionales aprendidos, 2 capas de encoder, mean pooling y una cabeza lineal, con 9.525.250 parametros totales.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva (predictive multiplicity). El checkpoint publicado corresponde a la semilla 10 y alcanza una exactitud de 0,8627 y un macro F1 de 0,8627 en el split de test.

Su relevancia es metodologica mas que de producto: es un modelo reproducible de bajo coste (3,5 minutos de entrenamiento en una RTX 5070 Ti) que sirve como referencia para analisis de variabilidad entre inicializaciones y para experimentos controlados de clasificacion de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch; safetensors (tags del Hub) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder clasica pero reducida: `d_model` de 256, 4 cabezas de atencion, FFN de 1024, normalizacion previa a cada subcapa (pre-LayerNorm), activacion GELU y dropout de 0,1. La representacion de secuencia se agrega mediante mean pooling y se pasa a una capa lineal de clasificacion binaria.

El tokenizador es un WordPiece sin distincion de mayusculas tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos), en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`. El entrenamiento usa `stanfordnlp/imdb` en el commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`, con `max_length` de 512 y truncado, 10 epocas, batch de 32, AdamW con learning rate 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo dura 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion binaria de texto (sentimiento positivo/negativo) en ingles.
- Generacion de logits por ejemplo, exportados en `eval_logits.npy` en el orden del split de test.
- Inferencia por lotes con `input_ids` y `attention_mask` hasta 512 tokens.
- Reproducibilidad determinista bajo semilla global 10.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni generacion de texto libre.

## Casos de uso

- Analisis de sentimiento en resenas de productos o peliculas: el modelo clasifica textos en ingles de hasta 512 tokens, adecuado para resenas cortas y medias con un coste de inferencia minimo.
- Estudio de multiplicidad predictiva: al existir 20 semillas con la misma receta, permite medir la dispersion de predicciones y la incertidumbre entre inicializaciones sobre el mismo conjunto de test.
- Linea base en experimentos de NLP: sirve como referencia rapida (9,5 M de parametros, 3,5 minutos de entrenamiento) frente a modelos preentrenados tipo BERT en tareas de clasificacion binaria.
- Validacion de pipelines de entrenamiento reproducibles: el repositorio incluye codigo, configuracion y `uv.lock`, util para comprobar determinismo y trazabilidad de versiones.
- Filtrado de comentarios en herramientas internas: con 0,8627 de exactitud en IMDB, puede usarse como primer filtro de polaridad en flujos donde no se requiera precision maxima.
- Docencia y prototipado de transformers: su tamano reducido y su implementacion explicita (embeddings, 2 capas, pooling, cabeza lineal) facilitan explicar el funcionamiento interno de un encoder.
- Analisis de calibracion y umbrales: los logits exportados por ejemplo permiten ajustar umbrales de decision y estudiar curvas ROC sin reejecutar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Split | Dataset |
|---|---|---|---|
| Accuracy | 0,8627 | test | stanfordnlp/imdb |
| Macro F1 | 0,8627 | test | stanfordnlp/imdb |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, unos 38 MB de pesos mas activaciones para secuencias de 512 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` segun el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el unico dato temporal es el entrenamiento de 3,5 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_10-imdb | 9,5 M | 512 tokens | Accuracy 0,8627; macro F1 0,8627 | MIT | Hugging Face |
| Otras semillas de la serie (0-19) | 9,5 M | 512 tokens | no disponible en la informacion proporcionada | MIT | Hugging Face |
| Modelos preentrenados tipo BERT en IMDB | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

La comparativa con alternativas externas no esta respaldada por datos en la informacion proporcionada; solo se conocen los resultados de esta ejecucion concreta.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Entrenado exclusivamente en resenas de peliculas de IMDB, por lo que su dominio es muy estrecho y puede degradarse fuera de ese tipo de texto.
- Ventana de contexto limitada a 512 tokens con truncado, lo que descarta informacion en textos largos.
- Riesgo de alucinacion no aplica como generador, pero si hay riesgo de clasificaciones erroneas por sesgo del dominio; no se han publicado analisis de sesgo.
- No se realizo seleccion de modelo: se publica el estado de la ultima epoca, sin garantia de ser el mejor checkpoint.
- La reproducibilidad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero no se ofrecen garantias de idoneidad para produccion.
- No dispone de cuantizaciones publicadas ni de integracion con servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_10-imdb
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
