# Hooshaai/bert-comp-svd-llm-compressor-sst2

## Resumen

`bert-comp-svd-llm-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768) afinado para analisis de sentimiento en GLUE SST-2 y comprimido fisicamente mediante el motor `svd_llm_compressor` (`SVDLLMCompressor`) de la libreria NeuralOps, que implementa la tecnica SVD-LLM (ICLR 2025) con blanqueado de activaciones mediante Cholesky. El checkpoint publicado corresponde al rango de truncamiento `k=32`, con 32,59 M de parametros resultantes, una reduccion del 70,24 % y un ratio de compresion fisico de 3,36x, lo que deja un fichero de pesos de aproximadamente 62,3 MB (repositorio de 0,1 GB).

El problema que aborda es la evaluacion de la compresion de bajo rango en modelos encoder pequenos: el autor publica una curva Pareto completa para `k=256, 128, 64, 32` y aplica "LoRA healing" (LoRA con `r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresion zero-shot degrada mas de 2,0 puntos porcentuales la exactitud. El resultado es desigual: el checkpoint `k=32` alcanza 68,81 % de exactitud en la validacion de SST-2 (872 muestras) frente al 91,63 % del modelo profesor, mientras que los rangos mayores publicados en la misma tabla quedan por debajo del 54 %, por lo que el checkpoint publicado es el mejor de los cuatro evaluados pese a ser el mas agresivo en compresion.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion reproducible para estudiar el compromiso entre ratio de compresion y exactitud en clasificacion de texto, y para validar el flujo de reconstruccion de topologias comprimidas de NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), con capas lineales sustituidas por factores de bajo rango |
| Parametros totales | 32.585.474 en el checkpoint comprimido (modelo base: 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32 por defecto en PyTorch) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); no se publican safetensors ni GGUF |
| Rango de compresion (`k`) | 32 (ratio fisico 3,36x, -70,24 % de parametros) |
| Tarea / pipeline | `text-classification` (analisis de sentimiento, 2 clases) |
| Libreria | `neuralops` |
| Dataset de evaluacion | `nyu-mll/glue`, configuracion `sst2`, split `validation` (872 muestras) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, preentrenado por Google y afinado para clasificacion de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese modelo se aplica `SVDLLMCompressor`, un compresor de bajo rango que factoriza las matrices de pesos mediante descomposicion en valores singulares con blanqueado de activaciones por Cholesky (metodo SVD-LLM, ICLR 2025) y ratios de rango fijos. El resultado es una topologia fisicamente reducida a 32.585.474 parametros, no un simple enmascarado.

El proceso de recuperacion combina dos fases: primero se evalua la exactitud zero-shot del modelo comprimido y, si la caida supera 2,0 puntos con una reduccion mayor de 1,10x, se aplica un ajuste LoRA de recuperacion con `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos. En el rango `k=32` la exactitud zero-shot fue del 50,00 % (equivalente a azar en una tarea binaria) y tras el healing subio a 68,81 %. Toda la evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento del afinado original, la composicion del dataset ni el uso de RLHF o DPO, que no aplican a un encoder de clasificacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, con salida de logits de 2 clases.
- Inferencia sobre texto corto y medio en el rango de contexto propio de BERT-base (hasta 512 tokens; el dato exacto no se detalla en la informacion proporcionada).
- Integracion con el flujo de reconstruccion de NeuralOps: es necesario reconstruir la topologia comprimida con `compress_model` antes de cargar el state dict con `strict=False`.
- Carga mediante la API universal `load_surgeried_model` de `neuralops.hub`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles, heredada de `bert-base-uncased`.

## Casos de uso

- Clasificacion de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve logits de 2 clases y puede desplegarse con un coste de memoria muy bajo (62,3 MB de pesos), adecuado para entornos con recursos limitados.
- Filtrado previo de resenas en pipelines de moderacion: al ocupar tan poco espacio, puede ejecutarse en CPU o en GPU de gama baja para descartar o priorizar contenido antes de pasarlo a un modelo mayor.
- Etiquetado masivo de corpus en investigacion: util para generar etiquetas de sentimiento a gran escala en conjuntos en ingles donde no se requiere la precision de un modelo completo.
- Validacion de tecnicas de compresion: el repositorio incluye `compression_summary.json` con telemetria de los rangos `k=256, 128, 64, 32`, por lo que sirve como referencia reproducible para comparar metodos de compresion de bajo rango.
- Pruebas de integracion de la libreria NeuralOps: el flujo de reconstruccion de topologia comprimida y carga con `strict=False` permite verificar el correcto funcionamiento del pipeline de compresion en entornos de CI.
- Docencia y experimentacion sobre el compromiso compresion-exactitud: la curva Pareto publicada (de 91,63 % del profesor a 68,81 % en `k=32`) es un ejemplo concreto para ilustrar la perdida de rendimiento asociada a la reduccion de parametros.
- Prototipado rapido de clasificadores de sentimiento en entornos sin GPU: al ser un modelo pequeno y con pesos en un unico fichero, se puede cargar en un portatil para pruebas de concepto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados por terceros):

| Modelo / configuracion | Ratio fisico | Parametros comprimidos | Exactitud zero-shot | Exactitud tras LoRA healing | Diferencia vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-base SST-2 | 1,00x | 109.483.778 | no disponible | 91,63 % | 0,00 |
| `k=256` | 1,56x | 70.260.482 (-35,8 %) | 59,52 % | 53,56 % | -38,07 |
| `k=128` | 2,25x | 48.731.906 (-55,5 %) | 52,41 % | 50,92 % | -40,71 |
| `k=64` | 2,88x | 37.967.618 (-65,3 %) | 51,38 % | 50,92 % | -40,71 |
| `k=32` (checkpoint publicado) | 3,36x | 32.585.474 (-70,2 %) | 50,00 % | 68,81 % | -22,82 |

La metrica reportada en el model-index es `accuracy` sobre GLUE SST-2, split `validation` (872 muestras), con valor 68,81 para el checkpoint publicado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para los pesos (62,3 MB) mas activaciones y tokenizador; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo la compresion en una NVIDIA GeForce RTX 3090 (24 GB), pero la inferencia no requiere esa capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: el flujo documentado usa `transformers` (`BertForSequenceClassification`) junto con la libreria `neuralops` para reconstruir la topologia comprimida; tambien existe `load_surgeried_model` de `neuralops.hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-svd-llm-compressor-sst2` (k=32) | 32,59 M | no disponible (BERT-base: 512) | 68,81 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 (modelo base) | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |

La comparativa se limita a los datos disponibles: el checkpoint comprimido reduce el numero de parametros por debajo de DistilBERT (32,59 M frente a 66,96 M) pero con una exactitud declarada de 68,81 %, muy por debajo del profesor. No se dispone de datos de benchmarks de DistilBERT en la informacion proporcionada para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Caida de exactitud severa: 68,81 % frente al 91,63 % del modelo profesor, una diferencia de 22,82 puntos porcentuales; no es apto para produccion donde se espere un rendimiento cercano al de BERT-base.
- Los resultados son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- La curva Pareto es no monotona: los rangos `k=256`, `128` y `64` rinden peor tras el healing que el rango `k=32`, lo que sugiere inestabilidad en el procedimiento de recuperacion LoRA y aconseja precaucion al reutilizar la configuracion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de `bert-base-uncased` y entrenarse solo en SST-2, hereda los sesgos del corpus de resenas de peliculas en ingles.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios distintos al de resenas de peliculas.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera pobre.
- Restricciones de licencia: MIT para el checkpoint; el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse en la redistribucion.
- Caveat de produccion: la carga requiere reconstruir la topologia comprimida con `neuralops` antes de aplicar el state dict con `strict=False`; no es un checkpoint cargable directamente con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- El enlace de la model card apunta a un repositorio de GitHub (`tahamajs/NeuralOps`) distinto del autor del espacio de Hugging Face (`Hooshaai`), lo que conviene verificar antes de confiar en la procedencia de los artefactos.
- No se publican pesos en safetensors ni GGUF, lo que limita las opciones de despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-svd-llm-compressor-sst2
- Repositorio NeuralOps (citado en la model card): https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/svd_llm_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
