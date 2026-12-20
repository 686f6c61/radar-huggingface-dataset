# finetunes/tiny_transformer-seed_13-20newsgroups

## Resumen

`tiny_transformer-seed_13-20newsgroups` es un clasificador de texto de arquitectura transformer muy pequeno (9,5 millones de parametros) entrenado desde cero sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene documentos de noticias en ingles distribuidos en 20 categorias. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva: como modelos con el mismo codigo y los mismos datos pueden discrepar en sus predicciones.

El modelo no es un modelo de proposito general ni un LLM: es una pieza de investigacion reproducible con licencia MIT, pensada para analizar variabilidad entre semillas, calibracion y desacuerdo entre clasificadores. Su relevancia actual es metodologica, no de rendimiento: sirve como banco de pruebas controlado para estudiar el comportamiento de clasificadores transformer pequenos.

La arquitectura es un transformer encoder minimo (embedding de tokens, embedding posicional aprendido, 2 capas de encoder, mean pooling y una capa lineal de clasificacion) con contexto maximo de 512 tokens y entrenamiento en 2,7 minutos sobre una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero: embedding de tokens, embedding posicional aprendido, dos capas de encoder con atencion multi-cabeza (4 cabezas, dimension 256), red feed-forward de 1024 unidades, pre-LayerNorm, activacion GELU y dropout de 0,1. La representacion de secuencia se obtiene con mean pooling y se pasa a una capa lineal de 20 salidas (una por clase de 20newsgroups).

El tokenizador es un WordPiece sin mayusculas tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos del modelo original. El entrenamiento usa el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), secuencias truncadas a 512 tokens, 20 epocas, batch 32, AdamW con learning rate 0,0005, weight decay 0,01 (sin aplicar a embeddings, sesgos ni normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es un objetivo explicito: la semilla global (python/numpy/torch, inicializacion, dropout y orden de datos) es 13, el commit del repositorio es `ed77409e8a17d8bbd0000a4fdbac315de17e131a` y se habilitaron algoritmos deterministas, si bien la igualdad bit a bit solo se garantiza con la misma GPU y pila de software. El repositorio incluye el archivo `eval_logits.npy` con los logits de todos los ejemplos de `test` en orden del dataset.

## Capacidades

- Clasificacion de texto multietiqueta restringida: asigna uno de 20 temas de 20newsgroups a documentos en ingles.
- Procesamiento de documentos de hasta 512 tokens (truncado por encima).
- Inferencia ligera y determinista en CPU o GPU de consumo.
- Salida de logits crudos por ejemplo, lo que permite analisis de calibracion, incertidumbre y desacuerdo entre semillas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (solo ingles).
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando o comparando las 20 variantes de semilla se puede medir la tasa de desacuerdo entre modelos identicos en arquitectura y datos, usando `eval_logits.npy` para analizar que ejemplos son inestables.
- Investigacion de calibracion y confianza: los logits por ejemplo permiten calcular entropia, temperatura y curvas de fiabilidad sin reentrenar.
- Clasificacion de noticias en prototipos: util como linea base rapida para categorizar articulos en ingles en 20 temas, con la advertencia de que la precision es limitada.
- Docencia y formacion en transformers: el codigo completo (model.py, config, uv.lock) cabe en un repositorio pequeno y se entrena en menos de 3 minutos, lo que lo hace adecuado para explicar el ciclo completo de un transformer encoder.
- Pruebas de pipelines de evaluacion: al ser determinista y reproducible, sirve como modelo de referencia para validar arneses de evaluacion, metricas macro F1 y scripts de inferencia.
- Generacion de conjuntos de datos etiquetados de baja calidad controlada: para experimentos de aprendizaje debil o destilacion donde se necesita un clasificador barato y trazable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `SetFit/20_newsgroups`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5656 |
| Macro F1 | 0,5572 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (9,5 millones de parametros, aproximadamente 38 MB de pesos, mas activaciones para secuencias de 512 tokens).
- GPU recomendadas: cualquier GPU moderna o incluso CPU; el entrenamiento se realizo en una RTX 5070 Ti en 2,7 minutos.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) y en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo con `transformers` (el autor carga `TinyTransformerClassifier` y `AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano de modelo se espera inferencia en milisegundos por lote en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_13-20newsgroups | 9,53 M | 512 | 0,5656 | MIT | Hugging Face |
| Otras semillas de la misma serie (0-19) | 9,53 M | 512 | no disponible en esta ficha | MIT | Hugging Face |
| Modelos de clasificacion tipo BERT base ajustados a 20newsgroups | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas externas no esta disponible en la informacion proporcionada; el unico punto de comparacion documentado son las otras 19 ejecuciones de la misma serie.

## Limitaciones y advertencias

- Rendimiento modesto: accuracy de 0,5656 y macro F1 de 0,5572 sobre 20 clases, muy por debajo de clasificadores basados en BERT o modelos de lenguaje; no debe usarse en produccion para tareas reales de clasificacion.
- Solo ingles: no procesa otros idiomas.
- Contexto limitado a 512 tokens con truncado, lo que descarta informacion en documentos largos.
- No hubo seleccion de modelo ni validacion: se publica el estado de la ultima epoca, por lo que no hay garantia de que sea el mejor punto de entrenamiento.
- Riesgo de alucinacion no aplica como generador, pero si hay riesgo de etiquetas erroneas con alta confianza en clases ambiguas.
- Sesgos: heredados del corpus 20newsgroups, que contiene textos de foros de los anos 90 con sesgos tematicos y de estilo; no se documenta analisis de sesgo.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias.
- Caveat de reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software documentada.
- El repositorio aparece con 0 descargas y 0 likes, y no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_13-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_13-20newsgroups/tree/main/training)
