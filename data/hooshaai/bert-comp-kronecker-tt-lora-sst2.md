# Hooshaai/bert-comp-kronecker-tt-lora-sst2

## Resumen

`bert-comp-kronecker-tt-lora-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased` y ajustado sobre GLUE SST-2, publicado por el usuario Hooshaai dentro del proyecto NeuralOps (Compressor Zoo). No es un modelo nuevo: es una version fisicamente comprimida del BERT-Base de 109,5 millones de parametros, reducida a 38,74 millones mediante el compresor `kronecker_tt_lora` (descomposicion tensorial de Kronecker y Tensor-Train combinada con LoRA) en rango `k=256`, lo que supone una reduccion del 64,61 % y una ratio de compresion fisica de 2,826x.

El interes del artefacto es metodologico: documenta un flujo de compresion extrema seguido de "LoRA healing" (un ajuste LoRA de rango 8 durante 50 pasos) para recuperar parte de la precision perdida. El resultado es desigual: la exactitud en la particion de validacion de SST-2 (872 muestras) pasa de 50,11 % en zero-shot a 62,73 % tras el healing, pero sigue 28,90 puntos por debajo del profesor original (91,63 %). Los rangos 128 y 64 fallaron con `FAIL_CRASH` y el rango 32 apenas alcanza 50,92 %.

Se trata, por tanto, de un checkpoint de investigacion y demostracion de la libreria NeuralOps, no de un clasificador listo para produccion. Su valor esta en servir de referencia reproducible para estudiar el compromiso entre ratio de compresion y degradacion de tarea en arquitecturas transformer pequenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimension oculta 768), con topologia comprimida Kronecker-TT-LoRA y adaptadores LoRA de healing |
| Parametros totales | 38.741.762 (checkpoint comprimido); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` sin cuantizacion declarada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y tokenizador `bert-base-uncased`; el Hub declara tambien safetensors entre sus tags |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estandar de 12 capas y dimension 768, originalmente preentrenado por Google y despues ajustado en GLUE SST-2. Sobre ese modelo, NeuralOps aplica el compresor `kronecker_tt_lora` (familia `tensor_decomp`, implementado en `neuralops/compression/tensor_decomp/kronecker_tt_lora.py`), que factoriza los tensores de peso combinando descomposicion de Kronecker con Tensor-Train y anade factores de bajo rango. El checkpoint serializado corresponde al rango `k=256`, con 38.741.762 parametros frente a los 109.483.778 del profesor.

El procedimiento de recuperacion ("LoRA healing") se activa cuando la compresion zero-shot degrada la exactitud mas de 2,0 puntos con una reduccion superior a 1,10x: se aplica un adaptador LoRA de rango 8 durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, evaluado fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB. Los resultados por rango muestran que `k=128` y `k=64` terminaron en `FAIL_CRASH`, mientras que `k=256` y `k=32` reportan la misma ratio de compresion (2,83x) y el mismo recuento de parametros, lo que sugiere que la factorizacion efectiva no varia entre ambos rangos en la practica. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de GLUE SST-2, ni el uso de RLHF o DPO (no aplicables a una tarea de clasificacion).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos tipo resena, segun el pipeline `text-classification`.
- Inferencia sobre la particion de validacion de GLUE SST-2, con exactitud declarada de 62,73 %.
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o mediante reconstruccion manual de la topologia con `compress_model` y `BertForSequenceClassification`.
- No dispone de generacion de texto, razonamiento multi-paso, codigo ni matematicas: es un encoder de clasificacion.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de modos de razonamiento extendido.
- Capacidad multilingue limitada al ingles, heredada de `bert-base-uncased`.
- No se documentan capacidades de vision, audio ni modos especiales adicionales.

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint sirve como punto de referencia reproducible para medir la perdida de exactitud al aplicar Kronecker-TT-LoRA a un BERT-Base, comparando los rangos 256, 128, 64 y 32 documentados en `compression_summary.json`.
- Validacion de pipelines de "LoRA healing": permite reproducir el protocolo de recuperacion (rango 8, 50 pasos, lr 2e-4, presupuesto de 45 s) y evaluar si el ajuste compensa la degradacion introducida por la factorizacion.
- Docencia y formacion en tecnicas de descomposicion tensorial: al estar el codigo del compresor publicado en el repositorio NeuralOps, el artefacto sirve para ilustrar Kronecker y Tensor-Train sobre pesos reales de un transformer.
- Prototipado de clasificadores de bajo coste en entornos con VRAM reducida: con 38,7 millones de parametros y un repositorio de 0,2 GB, el modelo puede cargarse en GPUs de gama media o incluso en CPU para pruebas de concepto.
- Integracion en la libreria NeuralOps: el ejemplo de carga con `load_surgeried_model` permite verificar la compatibilidad del formato serializado dentro de la propia API del proyecto.
- Analisis comparativo de artefactos comprimidos: el checkpoint y su telemetria asociada permiten contrastar el compromiso entre ratio de compresion (2,83x) y paridad frente al profesor (-28,90 puntos) frente a otras tecnicas de cuantizacion o poda.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion (872 muestras), exactitud | 62,73 % |

Evaluacion multi-rango publicada en la model card (RTX 3090, 24 GB, split de validacion SST-2):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Exactitud zero-shot | Exactitud con healing | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 (checkpoint publicado) | 2,83x | 38.741.762 (-64,6 %) | 50,11 % | 62,73 % (LoRA) | -28,90 % |
| 128 | no disponible | no disponible | `FAIL_CRASH` | no disponible | no disponible |
| 64 | no disponible | no disponible | `FAIL_CRASH` | no disponible | no disponible |
| 32 | 2,83x | 38.741.762 (-64,6 %) | 50,11 % | 50,92 % (LoRA) | -40,71 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,2 GB en disco con 38,74 millones de parametros; en precision FP32 la carga en memoria ronda los 155 MB de pesos, mas activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), aunque el tamano del modelo no exige esa capacidad; es ejecutable en GPUs de gama media y baja.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la model card documenta carga mediante la libreria NeuralOps (`load_surgeried_model` o `compress_model` + `BertForSequenceClassification`); no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-kronecker-tt-lora-sst2` (este) | 38,74 M (comprimido) | no disponible (base: 512) | 62,73 % (validacion, no verificado) | MIT | Hugging Face, libreria NeuralOps |
| `google-bert/bert-base-uncased` (profesor ajustado en SST-2) | 109,48 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face, transformers |
| BERT-Base comprimido con cuantizacion o poda estandar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es frente a su propio profesor: el checkpoint reduce el 64,6 % de los parametros a cambio de 28,90 puntos de exactitud en SST-2. No se dispone en la informacion proporcionada de resultados de otros modelos comparables de la misma categoria (BERT comprimidos o clasificadores SST-2 alternativos).

## Limitaciones y advertencias

- Degradacion severa de precision: 62,73 % frente al 91,63 % del profesor, una paridad de -28,90 puntos; el resultado zero-shot (50,11 %) esta practicamente al nivel del azar en una tarea binaria.
- Resultados no verificados: el `model-index` marca la metrica como `verified: false` y procede del propio autor.
- Inestabilidad del compresor: los rangos `k=128` y `k=64` terminaron en `FAIL_CRASH` durante la evaluacion, lo que indica fragilidad del procedimiento de factorizacion en esos ajustes.
- Inconsistencia entre rangos: `k=256` y `k=32` reportan identica ratio de compresion (2,83x) y identico recuento de parametros, lo que sugiere que el rango solicitado no se traduce en una factorizacion efectiva distinta.
- Sesgos: no se documentan analisis de sesgo; al derivar de `bert-base-uncased` y de SST-2, hereda los sesgos del corpus de resenas de cine en ingles.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en dominios distintos al de SST-2.
- Limitacion de idioma: solo ingles; el tokenizador `bert-base-uncased` y el ajuste en SST-2 no garantizan un comportamiento correcto en castellano.
- Limitacion de dominio: el modelo esta ajustado exclusivamente a sentimiento binario de resenas; no es un clasificador general de texto.
- Restricciones de licencia: MIT, con enlace a la licencia del repositorio NeuralOps; permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- Caveat para produccion: el modelo requiere reconstruir la topologia comprimida con `compress_model` antes de cargar el `state_dict` con `strict=False`; no es un checkpoint estandar de `transformers` y no debe desplegarse en produccion con la precision actual.
- Dependencia de una libreria especifica: la carga depende de NeuralOps (`neuralops`), con una API no estandar y sin documentacion de compatibilidad con ecosistemas de inferencia habituales.
- Repositorio con actividad minima: 84 descargas y 1 like en el momento de la consulta, lo que reduce la probabilidad de soporte o mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-kronecker-tt-lora-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/kronecker_tt_lora.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
