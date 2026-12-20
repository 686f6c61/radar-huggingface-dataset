# finetunes/tiny_transformer-seed_1-imdb

## Resumen

`tiny_transformer-seed_1-imdb` es un clasificador de texto binario (analisis de sentimiento) entrenado desde cero sobre el dataset `stanfordnlp/imdb` por el usuario `finetunes`. Se trata de un transformer encoder minimo de 9,5 millones de parametros con dos capas, `d_model` de 256 y cuatro cabezas de atencion, disenado explicitamente como pieza de un estudio de multiplicidad predictiva: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que solo difieren en la semilla aleatoria.

Su relevancia no es de rendimiento competitivo, sino metodologica: el repositorio publica los logits de test de cada semilla (`eval_logits.npy`), el codigo de entrenamiento completo y las versiones exactas de dependencias, lo que permite reproducir el experimento y analizar la variabilidad entre modelos entrenados con identicos datos e hiperparametros. El entrenamiento completo dura 3,3 minutos en una RTX 5070 Ti, lo que lo convierte en un banco de pruebas barato para investigacion sobre incertidumbre, ensembles y consistencia de predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0,1) con mean pooling y cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

Detalles adicionales de configuracion: `d_model` 256, 4 cabezas de atencion, FFN de 1024, embedding de tokens y embedding posicional aprendido. Tokenizador WordPiece sin cased derivado de `google/multiberts-seed_0` (solo tokenizador, sin pesos).

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental implementado desde cero: embedding de tokens, embedding posicional aprendido, dos capas de encoder con pre-LayerNorm, activacion GELU y dropout de 0,1, seguido de mean pooling sobre la secuencia y una capa lineal de clasificacion con dos clases. No emplea pesos preentrenados en ninguna parte del cuerpo del modelo; unicamente el tokenizador proviene de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento se realizo sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluo en `test`. Hiperparametros: `max_length` 512 con truncado, 10 epocas, batch 32, AdamW con learning rate 0,0005, weight decay 0,01 (no aplicado a embeddings, sesgos ni normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. No se menciona RLHF, DPO ni ajuste por instrucciones, algo coherente con una tarea de clasificacion supervisada. La reproducibilidad se documenta con semilla global 1, commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, hardware (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801) y versiones fijadas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y stack de software.

## Capacidades

- Clasificacion binaria de texto en ingles (sentimiento positivo/negativo) sobre resenas de pelicula.
- Salida en forma de logits por ejemplo, lo que permite obtener probabilidades mediante softmax y analizar calibracion o incertidumbre.
- Procesamiento de secuencias de hasta 512 tokens con truncado.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue limitada al ingles: el tokenizador WordPiece uncased esta entrenado para ingles.

## Casos de uso

- Analisis de sentimiento en resenas de productos o peliculas: el modelo clasifica cada resena en positiva o negativa en una unica pasada, con un coste computacional minimo gracias a sus 9,5 M de parametros y su contexto de 512 tokens.
- Estudio de multiplicidad predictiva: al existir cinco semillas con los mismos datos e hiperparametros y logits de test publicados, se puede medir el desacuerdo entre modelos, construir ensembles y analizar que ejemplos son inestables.
- Linea base de investigacion en clasificacion de texto: sirve como referencia rapida y reproducible frente a modelos preentrenados como BERT o DistilBERT, con entrenamiento en menos de cuatro minutos.
- Docencia y aprendizaje: el codigo de entrenamiento completo, el `uv.lock` y la configuracion permiten reproducir un pipeline de transformers desde cero con fines formativos.
- Filtrado de contenido en pipelines de datos: puede usarse para descartar o priorizar documentos segun polaridad en conjuntos de resenas en ingles, aunque con la precision limitada del modelo.
- Deteccion de deriva en produccion: comparar los logits de este modelo con los de otras semillas permite marcar entradas cercanas a la frontera de decision para revision humana.
- Prototipado en entornos sin GPU: al ser un modelo de 9,5 M de parametros, la inferencia en CPU es viable para lotes pequenos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,861 |
| Macro F1 | stanfordnlp/imdb, test | 0,861 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, aproximadamente 38 MB solo de pesos, mas activaciones y tokenizador); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti en 3,3 minutos.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo se carga con `transformers` y una clase propia `TinyTransformerClassifier` definida en `model.py` del repositorio de entrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no estar en formato GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia conceptual de la misma tarea y dataset, cabria comparar con clasificadores basados en BERT o DistilBERT ajustados sobre IMDB, pero no se dispone de datos de rendimiento de esos modelos en la informacion proporcionada, por lo que no se incluye tabla comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con resenas de pelicula en ingles, el modelo puede comportarse de forma degradada en otros dominios o registros.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza; los logits publicados permiten analizar la calibracion.
- Limitaciones de contexto e idioma: ventana maxima de 512 tokens con truncado, lo que descarta informacion en resenas largas; soporte exclusivo de ingles.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificacion, con obligacion de incluir el aviso de copyright.
- Caveats para produccion: es un modelo de investigacion entrenado desde cero sin preentrenamiento, con accuracy de 0,861 en test, inferior a la de transformers preentrenados ajustados en la misma tarea; no hubo seleccion de modelo (se publica la ultima epoca), no se documenta cuantizacion y la carga requiere codigo externo (`model.py`) para instanciar la arquitectura.
- La reproducibilidad bit a bit solo esta garantizada en el mismo modelo de GPU y stack de software documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_1-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
