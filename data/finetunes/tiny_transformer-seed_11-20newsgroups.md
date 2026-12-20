# finetunes/tiny_transformer-seed_11-20newsgroups

## Resumen

`tiny_transformer-seed_11-20newsgroups` es un clasificador de texto basado en un transformer muy pequeno (9,5 millones de parametros) entrenado desde cero sobre el conjunto de datos `SetFit/20_newsgroups`, que agrupa noticias en 20 categorias tematicas. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (seeds 0 a 19) que difieren unicamente en la semilla aleatoria, con el objetivo declarado de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de clasificacion.

El modelo no reutiliza pesos preentrenados: parte de una inicializacion aleatoria y emplea unicamente el tokenizador WordPiece sin mayusculas de `google/multiberts-seed_0`. La arquitectura es un transformer encoder de 2 capas con dimension de modelo 256, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1, seguido de mean pooling y una capa lineal de clasificacion de 20 clases.

Su relevancia es metodologica mas que de rendimiento: al tratarse de una serie reproducible con entrenamiento determinista, permite analizar la varianza entre semillas en un mismo pipeline y comparar logits por ejemplo de test (el repositorio incluye `eval_logits.npy`). El entrenamiento completo dura 2,7 minutos en una RTX 5070 Ti, lo que lo convierte en un banco de pruebas barato para experimentos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) con mean pooling y capa lineal de clasificacion |
| Parametros totales | 9.529.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (libreria `pytorch`, tags `pytorch` y `safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La entrada pasa por una capa de embedding de tokens y una capa de embedding posicional aprendida; a continuacion se aplican 2 capas de encoder con 4 cabezas de atencion, dimension interna de 256 y red feed-forward de 1024, con pre-LayerNorm, activacion GELU y dropout de 0,1. La representacion de secuencia se reduce mediante mean pooling y se proyecta con una capa lineal a las 20 clases del dataset.

El tokenizador proviene de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), WordPiece sin mayusculas, y solo se usa el tokenizador, no sus pesos. El conjunto de datos es `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), con particiones `train` y `test`. El entrenamiento usa `max_length` 512 con truncado, 20 epocas, batch de 32, optimizador AdamW con lr 0,0005, weight decay 0,01 (no aplicado a embeddings, sesgos ni normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca.

La reproducibilidad es un rasgo central: la semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 11, se habilitan algoritmos deterministas y se documentan las versiones exactas de las dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5, `huggingface-hub` 2.8.0). La igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, en 2,7 minutos.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias (tarea `text-classification`).
- Generacion de logits por ejemplo, exportados en `eval_logits.npy` en el orden del split de test.
- Uso como encoder de secuencia con mean pooling, reutilizable para extraccion de representaciones a nivel de documento.
- Procesamiento de textos en ingles con truncado a 512 tokens.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles (tokenizador WordPiece en ingles).

## Casos de uso

- Estudio de multiplicidad predictiva: la serie de 20 seeds permite medir la dispersion de predicciones y logits entre ejecuciones identicas salvo la semilla, usando `eval_logits.npy` para comparar ejemplo a ejemplo.
- Validacion de pipelines deterministas: sirve como referencia reproducible para comprobar que un entorno de entrenamiento (versiones de librerias, GPU, flags de determinismo) produce resultados equivalentes.
- Docencia y formacion en transformers: con 9,5 millones de parametros y 2,7 minutos de entrenamiento, es adecuado para explicar paso a paso embedding, atencion, pooling y clasificacion lineal.
- Prototipado rapido de clasificacion de documentos: como linea base para tareas de categorizacion de noticias o textos cortos en ingles antes de invertir en modelos preentrenados mayores.
- Benchmark de infraestructura: su coste minimo permite comparar rendimiento de GPU, drivers CUDA y versiones de PyTorch sin la variabilidad de modelos grandes.
- Analisis de calibracion y confianza: los logits por ejemplo de test permiten estudiar temperaturas, umbrales y curvas de fiabilidad en un clasificador de bajo coste.
- Filtrado previo en pipelines de datos: puede usarse como clasificador rapido de primera etapa para descartar o etiquetar documentos en ingles antes de un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.5559 |
| Macro F1 | 0.5474 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 9,5 millones de parametros, mas el coste de activaciones segun longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU consumer o integrada es suficiente; el entrenamiento de referencia se hizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante la clase `TinyTransformerClassifier` definida en `model.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no estar en formato GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles; el unico dato temporal publicado es el entrenamiento completo en 2,7 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo pertenece a la categoria de clasificadores transformer pequenos entrenados desde cero; no se dispone de datos de rendimiento de alternativas comparables en el material proporcionado.

| Modelo | Parametros | Contexto | Accuracy (20newsgroups test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_11-20newsgroups | 9,5 M | 512 | 0.5559 | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El accuracy de 0,5559 y el macro F1 de 0,5474 indican un rendimiento moderado: el modelo comete errores en aproximadamente el 44 % de los ejemplos de test.
- No se realizo seleccion de modelo; se publica el estado de la ultima epoca, lo que puede no ser el punto optimo de generalizacion.
- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento sobre 20newsgroups puede heredar los sesgos tematicos y de vocabulario del corpus original.
- Riesgo de alucinacion: no aplica a generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Limitaciones de contexto e idioma: ventana maxima de 512 tokens con truncado (los documentos mas largos pierden informacion) y soporte exclusivo de ingles.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de conservar el aviso de copyright y la licencia.
- Caveats para produccion: la reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software; el modelo depende de codigo externo (`model.py` en `training/models/tiny_transformer_text_classification/`) para cargarse, no de una clase estandar de `transformers`.
- El repositorio tiene 0 descargas y 0 likes, y no consta validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_11-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
