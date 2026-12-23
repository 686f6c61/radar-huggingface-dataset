# Hooshaai/bert-comp-salr-sst2

## Resumen

`bert-comp-salr-sst2` es un checkpoint de clasificacion de sentimiento derivado de `google-bert/bert-base-uncased`, comprimido fisicamente mediante el motor `SALRCompressor` de la libreria NeuralOps y ajustado sobre el split de validacion de GLUE SST-2. El modelo aplica una compresion de bajo rango con poda de cuellos de botella (SVD mas bottleneck pruning) en rango `k=64`, reduciendo los parametros de 109.483.778 a 35.165.954, lo que supone una reduccion del 67,88 % y un ratio de compresion fisico de 3,113x. Sobre el checkpoint comprimido se aplico un proceso de recuperacion con LoRA (`r=8`, 50 pasos, `lr=2e-4`) denominado "LoRA healing".

El modelo esta pensado como pieza de un zoo de compresion experimental (NeuralOps Compressor Zoo) para estudiar el compromiso entre ratio de compresion y precision en tareas de clasificacion de texto. Su relevancia actual es metodologica: documenta de forma reproducible el coste en precision de una compresion agresiva de BERT-Base en SST-2, con telemetria completa por rango (`k=256, 128, 64, 32`) y artefactos serializados.

No obstante, el rendimiento declarado es muy bajo: 49,08 % de accuracy en la validacion de SST-2 frente al 91,63 % del modelo docente, una perdida de paridad de 42,55 puntos. Los rangos `k=256`, `k=128` y `k=32` fallaron con `FAIL_CRASH` durante la evaluacion. Se trata, por tanto, de un artefacto de investigacion, no de un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder), 12 capas, dimension oculta D=768; checkpoint comprimido con SALRCompressor (bajo rango + poda de cuellos de botella) |
| Parametros totales | 35.165.954 en el checkpoint comprimido (modelo base: 109.483.778; reduccion del 67,88 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 109.483.778 parametros, afinado previamente en GLUE SST-2 (clasificacion binaria de sentimiento). Sobre esa base se aplica `SALRCompressor` (registrado en `COMPRESSOR_REGISTRY` como `salr`, familia `low_rank`), que combina descomposicion SVD con poda de cuellos de botella para reducir el rango de las matrices de pesos. El rango seleccionado es `k=64`, con un ratio de compresion fisico de 3,113x.

Tras la compresion se evaluo el modelo en el split de validacion de GLUE SST-2 (872 muestras) sobre una NVIDIA GeForce RTX 3090 de 24 GB. La politica de recuperacion de NeuralOps aplica LoRA `r=8` (50 pasos, `lr=2e-4`, presupuesto de 45 segundos) cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x. En este caso, la accuracy zero-shot fue del 49,89 % y la accuracy tras LoRA healing del 49,08 %, ligeramente inferior. Los rangos `k=256`, `k=128` y `k=32` registraron `FAIL_CRASH` y no produjeron checkpoint. No se documentan detalles sobre datos de entrenamiento adicionales, regimen de RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre el esquema de GLUE SST-2.
- Inferencia de texto corto orientada a frases y resenas, heredada de la tarea SST-2.
- Integracion con la API universal de NeuralOps (`load_surgeried_model`) y con el flujo de reconstruccion manual mediante `compress_model`.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-turno.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint sirve como referencia reproducible para medir la perdida de precision de SALR a `k=64` frente al docente de 91,63 %, con telemetria completa en `compression_summary.json`.
- Estudio de politicas de recuperacion LoRA: permite comparar la accuracy zero-shot (49,89 %) con la accuracy tras LoRA healing (49,08 %) y analizar por que el ajuste no recupera paridad en este regimen de compresion.
- Benchmarking de infraestructura de compresion: al pesar 67,2 MB y requerir reconstruccion previa con `compress_model`, es util para validar pipelines de carga y serializacion de pesos comprimidos en entornos de investigacion.
- Pruebas de humo de la libreria NeuralOps: el ejemplo de `load_surgeried_model` permite verificar la integracion con el Hub y el registro de compresores en un caso real.
- Analisis de fallos por rango: los resultados `FAIL_CRASH` en `k=256`, `k=128` y `k=32` documentan los limites operativos del compresor y sirven para disenar experimentos de robustez.
- Docencia y divulgacion: ilustra de forma tangible el compromiso entre ratio de compresion y accuracy en un transformer encoder estandar, con numeros verificables y artefactos descargables.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint final, tras LoRA) | 49,08 % |
| GLUE SST-2, validacion, accuracy (zero-shot tras compresion) | 49,89 % |
| GLUE SST-2, validacion, accuracy (modelo docente) | 91,63 % |
| Paridad frente al docente | -42,55 % |
| Ratio de compresion fisico (`k=64`) | 3,113x |
| Reduccion de parametros | 67,88 % |
| Tamano de pesos | 67,2 MB |

Evaluacion multi-rango sobre GLUE SST-2 (872 muestras, RTX 3090):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras LoRA | Paridad vs docente (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | No disponible | No disponible | FAIL_CRASH | No disponible | No disponible |
| 128 | No disponible | No disponible | FAIL_CRASH | No disponible | No disponible |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,89 % | 49,08 % | -42,55 % |
| 32 | No disponible | No disponible | FAIL_CRASH | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,1 M de parametros y pesos en `pytorch_model.bin` de 67,2 MB, la huella en FP32 ronda los 140 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 de 24 GB, muy por encima de lo necesario para este tamano.
- GPU consumer: si, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: la model card documenta carga mediante `neuralops.hub.load_surgeried_model` y reconstruccion manual con `compress_model` mas `BertForSequenceClassification`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-salr-sst2` | 35,2 M (comprimido) | No disponible | 49,08 % (declarado) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (docente) | 109,5 M | No disponible en esta ficha | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, transformers |
| Alternativas comprimidas de BERT-Base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comprimidos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy degradado: 49,08 % de accuracy en SST-2 equivale practicamente a clasificacion aleatoria en una tarea binaria; no es apto para uso en produccion.
- Los rangos `k=256`, `k=128` y `k=32` fallaron con `FAIL_CRASH`, lo que indica inestabilidad del compresor en esos regimenes.
- El LoRA healing no solo no recupera paridad, sino que reduce ligeramente la accuracy respecto al zero-shot (49,08 % frente a 49,89 %).
- Solo soporta ingles y la tarea concreta de clasificacion binaria de sentimiento; no es un modelo generalista.
- Riesgo de alucinacion no aplica como tal, pero si el de predicciones poco fiables dado el bajo rendimiento.
- La carga requiere la libreria NeuralOps y un paso previo de reconstruccion de topologia con `compress_model`; no es un checkpoint cargable directamente con `AutoModel.from_pretrained` sin ese flujo.
- Los resultados del model-index estan marcados como `verified: false`; conviene reproducirlos antes de citarlos.
- La identificacion del repositorio en la model card (`tahamajs/bert-comp-salr-sst2`) difiere del ID del Hub (`Hooshaai/bert-comp-salr-sst2`), lo que puede causar errores en los ejemplos de codigo.
- Licencia MIT declarada, con enlace a la licencia del repositorio NeuralOps; revisar terminos del proyecto base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-salr-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor SALR: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/salr.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
