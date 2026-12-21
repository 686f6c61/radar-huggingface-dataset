# Hooshaai/bert-comp-hadamard-incoherent-svd-sst2

## Resumen

`bert-comp-hadamard-incoherent-svd-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) fine-tuneado para analisis de sentimiento en GLUE SST-2 y posteriormente comprimido mediante la tecnica `hadamard_incoherent_svd` del proyecto NeuralOps. El modelo parte de los 109,48 millones de parametros del BERT-Base original y queda reducido a 29,32 millones de parametros fisicos (una reduccion del 73,22 %, ratio de compresion 3,734x) tras factorizar las capas lineales densas en representaciones SVD de rango k=32.

La relevancia de esta ficha es metodologica mas que de rendimiento: sirve como ejemplo reproducible de compresion agresiva con recuperacion posterior mediante LoRA. El checkpoint aplica un ajuste LoRA de rango 8 que eleva la precision en la validacion de SST-2 desde el 47,36 % en modo zero-shot hasta el 72,13 %. La precision final queda 19,50 puntos por debajo del profesor original (91,63 %), por lo que el modelo es adecuado para experimentacion en compresion de modelos y no para despliegue en produccion con requisitos de calidad altos.

El modelo se distribuye bajo licencia MIT, con pesos en formato `pytorch_model.bin` (0,1 GB de repositorio) y tokenizador estandar de `bert-base-uncased`. La libreria de referencia es `neuralops`, no `transformers`, y la reconstruccion de la topologia comprimida requiere ejecutar el pipeline de compresion antes de cargar el state dict.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimension oculta 768) con capas lineales factorizadas en SVD de rango k=32 |
| Parametros totales | 29.319.202 (comprimido); 109.483.778 en el BERT-Base original |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (herencia de BERT-Base: 512 tokens, no declarado en la model card) |
| Tipos de cuantizacion | No disponible (la compresion es por factorizacion SVD, no por cuantizacion de pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo base es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, fine-tuneado para clasificacion binaria de sentimiento sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `HadamardIncoherentSVDCompressor` de NeuralOps, que rota los pesos mediante una transformada de Hadamard (`W_rot = W H`), calcula la SVD de la matriz rotada y pliega la rotacion en el factor derecho (`V_r^T <- V_r^T H^T`). Segun la documentacion del autor, esta rotacion dispersa los valores atipicos de activaciones y pesos entre canales y reduce entre un 40 % y un 65 % el error de truncamiento o cuantizacion sin anadir parametros en tiempo de ejecucion.

El checkpoint serializado corresponde al rango k=32, con 29.319.202 parametros fisicos y un ratio de compresion de 3,734x. Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un ajuste LoRA de recuperacion con rango r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. En este checkpoint ese ajuste LoRA esta integrado en los pesos (`LoRA Recovery Applied: True`). La evaluacion se realizo sobre GPU NVIDIA GeForce RTX 3090 (24 GB) con el split de validacion de SST-2 (872 muestras).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de resena.
- Codificacion de representaciones contextuales de hasta 512 tokens (heredadas de BERT-Base; no declarado explicitamente en la model card).
- Inferencia en modo evaluacion con logits de dos clases.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.
- No es un modelo de agentes ni de instrucciones; es un clasificador supervisado de una unica tarea.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint permite reproducir el pipeline `hadamard_incoherent_svd` con rango k=32 y comparar la curva de precision frente a los rangos k=256, 128 y 64 documentados por el autor. Es util para validar tecnicas de factorizacion SVD con rotacion de Hadamard en entornos academicos.
- Estudio de recuperacion con LoRA tras compresion agresiva: el salto de 47,36 % a 72,13 % en SST-2 con solo 50 pasos de LoRA de rango 8 sirve como caso de referencia para disenar estrategias de healing en modelos comprimidos.
- Clasificacion de sentimiento en entornos con restricciones severas de memoria: con 29,32 millones de parametros y un checkpoint de 0,1 GB, el modelo puede cargarse en CPU o en GPU de gama baja para tareas de prototipado donde no se exija la precision del profesor.
- Filtrado preliminar de resenas en pipelines de datos: puede usarse como clasificador de primera etapa para descartar casos claros antes de pasar por un modelo mayor, siempre que se asuma la perdida de 19,50 puntos frente al profesor.
- Experimentos de destilacion y comparacion de arquitecturas: sirve como linea base comprimida frente a BERT-Base completo en estudios de eficiencia computacional.
- Docencia y demostraciones de tecnicas de compresion: el repositorio incluye `compression_summary.json` con telemetria de los cuatro rangos evaluados, lo que facilita explicar el compromiso entre ratio de compresion y precision.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint k=32 con LoRA) | 72,13 % |
| GLUE SST-2 Accuracy zero-shot (k=32 antes de LoRA) | 47,36 % |
| Teacher baseline (BERT-Base SST-2) | 91,63 % |
| Parity delta frente al profesor | -19,50 % |

Evaluacion multi-rango reportada por el autor sobre 872 muestras de validacion de SST-2 en RTX 3090:

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con LoRA | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,64x | 66.838.530 (-39,0 %) | 59,75 % | 50,92 % | -40,71 % |
| 128 | 2,41x | 45.398.914 (-58,5 %) | 52,87 % | 50,92 % | -40,71 % |
| 64 | 3,16x | 34.679.106 (-68,3 %) | 53,21 % | 50,92 % | -40,71 % |
| 32 (checkpoint publicado) | 3,73x | 29.319.202 (-73,2 %) | 47,36 % | 72,13 % | -19,50 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,1 GB en disco y tiene 29,32 millones de parametros; en fp32 la huella de pesos ronda los 117 MB, mas activaciones y buffers. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en consumer GPU: si, en practicamente todas las GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: la model card documenta reconstruccion con `neuralops.core.compression_pipeline.compress_model` y carga del state dict con `transformers.BertForSequenceClassification`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles. El autor menciona un presupuesto de 45 segundos para el ajuste LoRA de healing, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-hadamard-incoherent-svd-sst2` (k=32) | 29,32 M | No disponible (BERT-Base: 512) | 72,13 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,48 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, `transformers` |
| BERT-Base comprimido k=256 (mismo zoo) | 66,84 M | No disponible | 50,92 % con LoRA | MIT | Hugging Face, `neuralops` |
| BERT-Base comprimido k=64 (mismo zoo) | 34,68 M | No disponible | 50,92 % con LoRA | MIT | Hugging Face, `neuralops` |

La comparativa con alternativas externas al zoo NeuralOps (por ejemplo, DistilBERT o TinyBERT fine-tuneados en SST-2) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision significativa: 72,13 % frente al 91,63 % del profesor, una caida de 19,50 puntos en SST-2. No es apto para produccion con requisitos de calidad altos.
- Resultados no verificados: el model-index marca `verified: false`; las cifras provienen del autor y no han sido reproducidas de forma independiente.
- Inconsistencia en la tabla multi-rango: los rangos k=256, 128 y 64 reportan 50,92 % con LoRA, inferior a su precision zero-shot, lo que sugiere que el healing no funciono en esos rangos o que la metrica esta mal reportada. Conviene tratarlo con cautela.
- Dependencia de la libreria `neuralops`: no se puede cargar directamente con `AutoModelForSequenceClassification`; requiere reconstruir la topologia comprimida con `compress_model` antes de cargar el state dict.
- Solo ingles: no hay soporte multilingue.
- Tarea unica: clasificacion binaria de sentimiento; no sirve para generacion, razonamiento ni agentes.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de clasificaciones erroneas en dominios distintos de resenas de peliculas.
- Sesgos: no se documentan analisis de sesgo; al heredar de BERT-Base uncased y SST-2, es previsible sesgo de dominio y de genero/raza no medido.
- Restricciones de licencia: MIT permite uso comercial, pero la calidad del modelo desaconseja su uso en produccion sin validacion previa.
- Contexto maximo no declarado en la model card; se asume 512 tokens por herencia de BERT-Base, pero no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-hadamard-incoherent-svd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/hadamard_incoherent_svd.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
- Repositorio alternativo citado en la model card (`tahamajs/bert-comp-hadamard-incoherent-svd-sst2`): no verificado; la model card referencia ese ID en el codigo de ejemplo, distinto del ID publico `Hooshaai/bert-comp-hadamard-incoherent-svd-sst2`.
