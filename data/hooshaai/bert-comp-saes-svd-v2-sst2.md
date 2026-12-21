# Hooshaai/bert-comp-saes-svd-v2-sst2

## Resumen

`Hooshaai/bert-comp-saes-svd-v2-sst2` es un checkpoint de clasificacion de sentimiento derivado de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) y ajustado sobre GLUE SST-2. El modelo ha sido comprimido fisicamente mediante el motor `saes_svd_v2` (Spectrum-Aware Error-Suppressed Singular Value Decomposition) de la libreria NeuralOps, en el rango Pareto `k=128`, y posteriormente reparado con LoRA de rango 8. El resultado es un modelo de 45.792.002 parametros (reduccion del 58,17 %, ratio de compresion fisica de 2,391x) empaquetado en un repositorio de 0,1 GB.

El modelo resuelve la tarea de clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos cortos tipo resena. Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible de un pipeline de compresion agresiva con recuperacion de precision mediante LoRA, documentado con telemetria por rango (`k=256, 128, 64, 32`) y evaluado sobre las 872 muestras de validacion de GLUE SST-2 en una RTX 3090.

El punto de partida era un profesor con 91,63 % de exactitud en SST-2; tras la compresion en `k=128` la exactitud en cero-shot cae a 52,41 % y, tras el ajuste LoRA de 50 pasos, se recupera hasta el 73,51 %, lo que supone una perdida de paridad de -18,12 puntos frente al profesor. Es, por tanto, un modelo de investigacion sobre compresion, no un clasificador de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional, 12 capas, D=768) con topologia comprimida SAES-SVD v2 y adaptadores LoRA integrados |
| Parametros totales | 45.792.002 (modelo comprimido); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con atencion bidireccional completa y dimension oculta 768, adaptado a clasificacion de secuencias con `num_labels=2`. Sobre esa base se aplica el compresor `SAESSVDCompressorV2` (registrado en `COMPRESSOR_REGISTRY` como `saes_svd_v2` y `saes`), que factoriza las matrices de peso mediante descomposicion en valores singulares con supresion de error consciente del espectro. El rango seleccionado en la evaluacion Pareto es `k=128`, que reduce el conteo de parametros de 109.483.778 a 45.792.002 (-58,17 %) y produce un ratio de compresion fisica de 2,391x.

El proceso de recuperacion combina dos fases. Primero se mide la exactitud en cero-shot del modelo comprimido; cuando la caida supera el 2,0 % con una reduccion superior a 1,10x, NeuralOps aplica un ajuste LoRA de rango `r=8` durante 50 pasos con tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos. En `k=128` esa reparacion eleva la exactitud de 52,41 % a 73,51 %. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB sobre el split de validacion de GLUE SST-2 (872 muestras). En `k=32` el proceso falla con `FAIL_CRASH`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre textos cortos (resenas), con salida de dos logits (0 = negativo, 1 = positivo).
- Inferencia de una sola pasada (encoder bidireccional), sin generacion autoregresiva.
- Tokenizacion WordPiece estandar de `bert-base-uncased` (vocabulario `vocab.txt`).
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstruyendo la topologia con `compress_model` y cargando el `state_dict` con `strict=False`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Clasificacion de resenas de producto en un pipeline de analisis de opinion en ingles: el modelo asigna una etiqueta binaria de sentimiento a cada resena, aunque su exactitud de 73,51 % en SST-2 limita su uso a escenarios donde se tolera un error elevado o se combina con otros clasificadores.
- Filtrado previo de grandes volumenes de texto en entornos con restricciones de memoria: al ocupar 45,8 M de parametros y un repositorio de 0,1 GB, puede desplegarse en CPU o en GPU de gama baja para descartar candidatos antes de pasar a un modelo mayor.
- Banco de pruebas de tecnicas de compresion: el repositorio incluye `compression_summary.json` con telemetria de los rangos `k=256, 128, 64, 32`, lo que permite reproducir y comparar curvas de paridad frente al profesor de 91,63 %.
- Validacion de pipelines de reconstruccion NeuralOps: sirve para verificar que `compress_model` con `saes_svd_v2` y `rank=128` reconstruye correctamente la topologia y carga pesos con `strict=False`.
- Investigacion sobre recuperacion LoRA tras compresion SVD: el caso documenta el salto de 52,41 % a 73,51 % con 50 pasos de LoRA `r=8`, util como linea base en estudios de reparacion de modelos comprimidos.
- Clasificacion de sentimiento en entornos educativos o de prototipado rapido en ingles, donde la licencia MIT y el tamano reducido facilitan la experimentacion sin infraestructura dedicada.
- Etiquetado debil de datos para entrenar o calibrar clasificadores mayores: sus predicciones pueden usarse como pseudoetiquetas con umbral de confianza alto, dado el sesgo hacia el rendimiento moderado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 73,51 |

Evaluacion multi-rango declarada por el autor (RTX 3090, 24 GB):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy cero-shot | Accuracy con LoRA | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 72,94 % | -18,69 |
| 128 (checkpoint publicado) | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 73,51 % | -18,12 |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 68,81 % | -22,82 |
| 32 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `pytorch_model.bin` ocupa aproximadamente 0,1 GB (87,5 MB de pesos segun la model card); en FP32 los 45,8 M de parametros rondan los 183 MB, por lo que la inferencia cabe comodamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB), muy por encima de lo necesario.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3050, RTX 4090), y tambien en CPU.
- Opciones de despliegue: inferencia nativa con PyTorch y `transformers` (`BertForSequenceClassification`), reconstruyendo la topologia con `neuralops.core.compression_pipeline.compress_model`; carga directa mediante `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato no es GGUF ni safetensors estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ajuste LoRA de recuperacion se ejecuto con un presupuesto de 45 segundos y 50 pasos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-saes-svd-v2-sst2` (este) | 45,8 M (comprimido) | no disponible | 73,51 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor fine-tuned SST-2) | 109,5 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados: el checkpoint comprimido sacrifica 18,12 puntos de exactitud frente a su profesor a cambio de una reduccion del 58,17 % de parametros. No se han proporcionado resultados de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Perdida de paridad de -18,12 puntos frente al profesor (73,51 % frente a 91,63 % en SST-2): el modelo no es apto para produccion sin validacion adicional.
- El resultado de 73,51 % esta marcado como no verificado (`verified: false`) en el `model-index`; procede del propio autor.
- En cero-shot la exactitud cae a 52,41 %, apenas por encima del azar en una tarea binaria; el checkpoint publicado depende del ajuste LoRA integrado.
- El rango `k=32` falla con `FAIL_CRASH`, lo que indica que la compresion agresiva no es estable en todo el espacio de rangos.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generativo ni multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus de resenas de peliculas en ingles.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas con confianza alta en dominios distintos de resenas de peliculas.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero la licencia enlazada apunta al repositorio `tahamajs/NeuralOps` y el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse.
- Caveat de produccion: el checkpoint requiere reconstruir la topologia comprimida con la libreria NeuralOps antes de cargar el `state_dict` con `strict=False`; no es un `AutoModel` estandar de `transformers`.
- El identificador del repositorio en los ejemplos de la model card (`tahamajs/bert-comp-saes-svd-v2-sst2`) difiere del ID publicado (`Hooshaai/bert-comp-saes-svd-v2-sst2`), lo que puede provocar errores de descarga si se copian literalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-saes-svd-v2-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `saes_svd_v2`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/saes_svd_v2.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
