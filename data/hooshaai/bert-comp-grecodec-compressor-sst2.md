# Hooshaai/bert-comp-grecodec-compressor-sst2

## Resumen

`bert-comp-grecodec-compressor-sst2` es un checkpoint de clasificacion de sentimiento en ingles publicado por Hooshaai, derivado de `google-bert/bert-base-uncased` y afinado sobre GLUE SST-2. Su particularidad no es la tarea, sino el proceso: el modelo original (109,48 M de parametros, 12 capas, dimension 768) se ha comprimido fisicamente con el compresor `grecodec_compressor` de la libreria NeuralOps en un rango bajo de rango `k=64`, reduciendo el recuento de parametros a 35.165.954 (una reduccion del 67,88 % y una ratio de compresion fisica de 3,113x). Sobre ese modelo comprimido se aplico un ajuste LoRA de recuperacion (`r=8`, 50 pasos, `lr=2e-4`) para recuperar parte de la precision perdida.

El resultado es una pieza de investigacion sobre compresion de modelos, mas que un clasificador listo para produccion: la precision declarada en la particion de validacion de SST-2 es del 75,57 %, frente al 91,63 % del modelo profesor sin comprimir, una brecha de 16,06 puntos. El modelo se distribuye con licencia MIT, pesa 67,2 MB en disco, usa la libreria `neuralops` para reconstruir la topologia comprimida y esta pensado para evaluar tecnicas de compresion low-rank con recuperacion LoRA, no para desplegarse como clasificador de sentimiento de alta precision.

Por su tamano y su enfoque, interesa a quien investiga la relacion entre ratio de compresion y degradacion de tarea en modelos BERT pequenos, y sirve como referencia reproducible de la metodologia Pareto multi-rango (k=256, 128, 64, 32) que documenta el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), comprimido en rango bajo (`grecodec_compressor`, rango k=64) con adaptadores LoRA de recuperacion |
| Parametros totales | 35.165.954 tras compresion (original: 109.483.778; reduccion del 67,88 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base usa 512 tokens) |
| Tipos de cuantizacion | No especificada; el checkpoint incluye factores low-rank y buffers de cuantizacion del motor grecodec |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizador en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (arquitectura transformer encoder de 12 capas, dimension oculta 768, 109.483.778 parametros) y se comprime con el motor `grecodec_compressor` (`grecodec_compressor_factory`, familia `low_rank`) de la libreria NeuralOps. La compresion se realiza en el rango `k=64`, lo que reduce fisicamente el numero de parametros a 35.165.954 y produce una ratio de compresion de 3,113x. Segun la model card, cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, el pipeline aplica un ajuste LoRA especifico (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos) para recuperar precision; en este checkpoint el ajuste LoRA esta aplicado (`LoRA Recovery Applied: True`).

La evaluacion se hizo fisicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) con la particion de validacion de GLUE SST-2 (872 muestras). La model card documenta un barrido Pareto en cuatro rangos (k=256, 128, 64 y 32) que mide ratio fisico, parametros comprimidos, precision zero-shot y precision tras LoRA healing. El repo incluye `compression_summary.json` con la telemetria completa de todos los rangos evaluados, util para reproducir la curva ratio-degradacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de GLUE SST-2 ni si hubo RLHF/DPO.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Inferencia estandar de BERT-base con `BertForSequenceClassification` una vez reconstruida la topologia comprimida mediante `compress_model` de NeuralOps.
- Carga simplificada a traves de la API `neuralops.hub.load_surgeried_model` desde Hugging Face Hub.
- Soporte de evaluacion multi-rango: el checkpoint de k=64 convive con telemetria de k=256, 128, 64 y 32 en `compression_summary.json`.
- Capacidad de recuperacion LoRA integrada en los pesos (adaptadores horneados en el state dict).
- No se documentan capacidades de generacion, codigo, matematicas, vision, tool calling ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.

## Casos de uso

- Investigacion sobre compresion low-rank: usar el checkpoint y `compression_summary.json` para reproducir la curva de precision frente a ratio de compresion en BERT-base y validar el compresor `grecodec_compressor` frente a alternativas.
- Benchmark de LoRA healing: comparar la precision zero-shot (51,38 %) con la precision recuperada tras LoRA (75,57 %) para medir la eficacia del ajuste de 50 pasos a `r=8`.
- Clasificacion de sentimiento de baja latencia en dispositivos con poca VRAM: al pesar 67,2 MB y tener 35,17 M de parametros, el modelo cabe holgadamente en GPUs de consumo (por ejemplo, RTX 3060 8 GB o GTX 1650 4 GB) y puede servir de linea base experimental en pipelines ligeros.
- Analisis de tweets o resenas cortas en ingles en entornos de prototipado, aceptando la precision moderada del 75,57 % como compromiso por el ahorro de recursos.
- Estudio de robustez de clasificadores comprimidos: evaluar en que tipo de ejemplos SST-2 el modelo comprimido falla respecto al profesor de 91,63 % para guiar futuras iteraciones de recuperacion.
- Integracion en pipelines CI de investigacion de modelos: el checkpoint se puede cargar con la API de NeuralOps y servir como artefacto de pruebas de regresion de compresion en cada cambio de la libreria.
- Comparativa de compressores: servir como referencia del compresor `grecodec_compressor` dentro del `compressor-zoo` de NeuralOps frente a otros metodos del catalogo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (GLUE SST-2, particion de validacion, 872 muestras):

| Configuracion | Ratio fisico | Parametros comprimidos | Precision zero-shot | Precision con LoRA healing | Brecha frente al profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| k=256 | 1,63x | 67.016.450 (-38,8 %) | 59,40 % | 50,92 % | -40,71 pp |
| k=128 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 68,12 % | -23,51 pp |
| k=64 (checkpoint publicado) | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 75,57 % | -16,06 pp |
| k=32 | 3,67x | 29.857.538 (-72,7 %) | 49,89 % | 72,36 % | -19,27 pp |

Precision declarada para el checkpoint de este repositorio (k=64) en GLUE SST-2 validacion: 75,57 % (accuracy, `verified: false`). El profesor sin comprimir marca 91,63 % segun la model card. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,2 MB en pesos serializados; en entrenamiento/evaluacion con la topologia completa reconstruida, el consumo tipico de un BERT-base en FP32 ronda los 1-2 GB, muy por debajo de cualquier GPU moderna. No se da cifra de VRAM medida en la informacion proporcionada.
- GPU recomendadas: la evaluacion del autor se hizo en NVIDIA GeForce RTX 3090 (24 GB); para inferencia basta cualquier GPU consumer.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: la model card documenta carga via libreria `neuralops` (`compress_model` + `load_surgeried_model`) sobre `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` con topologia comprimida no es compatible directo con servidores genericos sin aplicar el paso de reconstruccion previo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| bert-comp-grecodec-compressor-sst2 (k=64) | 35.165.954 | no disponible | 75,57 % | MIT | Hugging Face + NeuralOps |
| google-bert/bert-base-uncased (profesor, tras SST-2) | 109.483.778 | 512 tokens | 91,63 % | Apache-2.0 segun el autor original | Hugging Face |
| BERT-base en rango k=128 de esta misma serie | 45.782.786 | no disponible | 68,12 % | MIT | no empaquetado en este repo |
| BERT-tiny o variantes destiladas pequenas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es frente al modelo profesor original: el comprimido pierde 16,06 puntos de precision a cambio de un 67,9 % menos de parametros y un 3,11x de ratio fisico. Los rangos k=128 y k=32 de la misma serie ofrecen peor precision segun la tabla del autor.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 75,57 % frente a 91,63 % en SST-2, lo que limita su uso como clasificador de sentimiento real sin revisar el umbral de aceptacion.
- El resultado de k=256 con LoRA (50,92 %) es inferior al zero-shot (59,40 %), lo que sugiere que el ajuste LoRA no es monotono y puede empeorar segun el rango; no conviene asumir que el healing siempre mejora.
- Idioma unico: solo ingles; el tokenizador es `bert-base-uncased` y no hay entrenamiento multilingue documentado.
- Tarea unica: es un clasificador binario de sentimiento, no soporta generacion, razonamiento, codigo ni tool calling.
- Formato no estandar: `pytorch_model.bin` contiene un state dict comprimido que requiere reconstruir la topologia con `compress_model` de NeuralOps antes de cargarlo; no es un `safetensors` plug-and-play con pipelines de `transformers`.
- Riesgo de alucinacion no aplica en la clasificacion binaria, pero si el sesgo del dataset SST-2 (dominio de resenas de peliculas, vocabulario de 2013) que no se generaliza a otros dominios.
- Licencia MIT permisiva, sin restricciones de uso comercial conocidas segun la informacion disponible, aunque el autor remite al fichero LICENSE de NeuralOps en GitHub.
- El repo tiene 34 descargas y 0 me gusta: proyecto de investigacion con poca validacion externa; conviene replicar la evaluacion antes de fiarse del numero 75,57 %.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-grecodec-compressor-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor (`grecodec_compressor.py`): https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/grecodec_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/glue (configuracion `sst2`)
