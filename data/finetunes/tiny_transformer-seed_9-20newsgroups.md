# finetunes/tiny_transformer-seed_9-20newsgroups

## Resumen

`tiny_transformer-seed_9-20newsgroups` es un clasificador de texto de 9,53 millones de parametros entrenado desde cero por el usuario `finetunes` sobre el conjunto `SetFit/20_newsgroups`, que reparte documentos en 20 categorias tematicas. No es un modelo de lenguaje generativo: su unica salida son logits de clasificacion sobre esas 20 clases, por lo que su uso esta acotado a tareas de clasificacion de texto en ingles.

Forma parte de una serie de 20 ejecuciones (seeds 0 a 19) que comparten arquitectura, datos e hiperparametros y solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva (predictive multiplicity), es decir, la variacion de predicciones entre modelos igualmente validos. Esta ficha corresponde a la semilla 9.

Su relevancia es metodologica mas que de rendimiento: con 2,7 minutos de entrenamiento en una RTX 5070 Ti y una accuracy de 0,5518 en test, sirve como referencia reproducible y ligera para experimentos sobre incertidumbre, ensembles y sensibilidad a la inicializacion, no como sustituto de un clasificador de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), token embedding + positional embedding aprendido, mean pooling y cabeza lineal |
| Parametros totales | 9.529.876 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`pytorch`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder elemental: embedding de tokens, embedding posicional aprendido, 2 capas de encoder con `d_model=256`, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. Tras el encoder se aplica mean pooling y una capa lineal que proyecta a las 20 clases del dataset. El tokenizador es un WordPiece sin mayusculas tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), usado solo como tokenizador, sin pesos preentrenados: el modelo se entrena integramente desde cero.

El entrenamiento usa `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), split `train` para ajuste y `test` para evaluacion, con 20 epocas, batch de 32, AdamW con lr 0,0005 y weight decay 0,01 (excluido en embeddings, sesgos y normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La reproducibilidad esta documentada con semilla global 9, commit del repo, versiones exactas de dependencias y `uv.lock`; se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificacion de texto en 20 categorias sobre documentos en ingles (dominio de 20newsgroups).
- Salida de logits por ejemplo, almacenados en `eval_logits.npy` en el orden del split de test, lo que facilita analisis de calibracion y ensembles.
- No es un modelo generativo: no produce texto libre ni respuestas conversacionales.
- No dispone de tool calling, function calling ni capacidades de agente.
- Sin modo de razonamiento explicito ni capacidades multimodales (vision, audio).
- Solo ingles; no hay soporte multilingue declarado.
- Pensado para experimentos de multiplicidad predictiva junto a las otras 19 semillas de la serie.

## Casos de uso

- Estudio de multiplicidad predictiva: cargar las 20 ejecuciones (seeds 0-19) y comparar sus logits sobre `eval_logits.npy` para medir cuantos ejemplos de test reciben predicciones distintas segun la semilla, sin reentrenar nada.
- Construccion de ensembles ligeros: combinar los logits de las 20 semillas mediante votacion o promedio de probabilidades y evaluar si la accuracy agregada supera el 0,5518 individual.
- Calibracion y estimacion de incertidumbre: usar los logits guardados para ajustar temperatura o medir la fiabilidad de las probabilidades en un clasificador de 20 clases.
- Docencia y prototipado de transformers: el modelo entrena en menos de 3 minutos en una GPU de consumo, lo que permite mostrar el ciclo completo de tokenizacion, encoder, pooling y clasificacion en un laboratorio.
- Baseline reproducible en investigacion de clasificacion de texto: referencia rapida y con licencia MIT para comparar tecnicas de regularizacion, pooling o inicializacion sobre 20newsgroups.
- Pruebas de infraestructura de inferencia: con 9,5 millones de parametros y pesos safetensors, sirve para validar pipelines de carga con `transformers`/PyTorch en entornos de desarrollo o CI sin coste de GPU relevante.
- Analisis de sensibilidad a datos e hiperparametros: al estar fijados datos, commits y semilla, cualquier desviacion en accuracy o macro F1 es atribuible a cambios controlados en el codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `SetFit/20_newsgroups`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5518 |
| Macro F1 | 0,5427 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB en fp32 para 9,5 millones de parametros; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con CUDA; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos).
- Cabe holgadamente en GPU de consumo, incluidas tarjetas de gama baja y media; tambien es viable en CPU para inferencia.
- Opciones de despliegue: carga directa con PyTorch y `transformers` (`AutoTokenizer` + clase `TinyTransformerClassifier` del repositorio `training/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. El unico dato temporal es el tiempo de entrenamiento (2,7 minutos).

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos. Como referencia estructural, el propio autor indica que el modelo es uno de 20 ejecuciones equivalentes que solo cambian en la semilla (seeds 0-19), por lo que la comparacion natural es entre esas 20 variantes y no frente a clasificadores externos.

| Modelo | Parametros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_9-20newsgroups | 9,53 M | 512 tokens | 0,5518 | MIT | Hugging Face |
| Otras semillas de la serie (0-19) | 9,53 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,5518 y macro F1 de 0,5427 sobre 20 clases, insuficiente para la mayoria de aplicaciones de produccion.
- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta conversacion.
- Solo ingles y dominio especifico de 20newsgroups; el comportamiento fuera de ese corpus no esta documentado y previsiblemente se degrada.
- Contexto limitado a 512 tokens con truncado, lo que descarta documentos largos.
- Riesgo de sobreajuste al split de entrenamiento: sin seleccion de modelo, se publica la ultima epoca.
- Sesgos: no se documentan analisis de sesgo; el dataset 20newsgroups contiene textos de grupos de noticias de los anos 90, con la distribucion tematica y estilistica de esa fuente.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, torch 2.16.0, transformers 5.27.1).
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias de calidad para produccion.
- Las metricas declaradas en la model card estan marcadas como no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_9-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` del repositorio del modelo (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
