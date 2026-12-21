# Hooshaai/bert-comp-rotational-slicegpt-int4-sst2

## Resumen

`bert-comp-rotational-slicegpt-int4-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased` (109,5 M de parametros, 12 capas, dimension oculta 768) y ajustado sobre GLUE SST-2. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps, una libreria de compresion de modelos que agrupa un "compressor zoo". El checkpoint aplica el motor `rotational_slicegpt_int4` (`RotationalSliceGPTINT4Compressor`), una combinacion de rotacion ortogonal tipo SliceGPT y cuantizacion INT4, con un rango de compresion seleccionado `k=256`.

El resultado fisico es un modelo de 24.549.122 parametros, es decir, una reduccion del 77,58 % y una ratio de compresion de 4,46x respecto al BERT-base original. Tras la compresion se aplico un "LoRA healing" (adaptadores de rango 8, 50 pasos, `lr=2e-4`, presupuesto de 45 s) para recuperar parte de la precision perdida.

Es relevante ahora como ejemplo reproducible de compresion agresiva con recuperacion mediante LoRA en un modelo pequeno de produccion: el repositorio incluye telemetria de evaluacion multi-rango (k=256, 128, 64 y 32) y los artefactos necesarios para reconstruir la topologia comprimida. Conviene advertir que la precision final en SST-2 es de 56,08 %, muy por debajo del 91,63 % del profesor sin comprimir, por lo que el checkpoint tiene interes metodologico mas que valor como clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), comprimido con Rotational-SliceGPT + INT4 |
| Parametros totales | 24.549.122 en el checkpoint comprimido (base sin comprimir: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de BERT-base: 512 tokens) |
| Tipos de cuantizacion | INT4 combinada con rotacion y reduccion de rango (rango `k=256`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango, buffers de cuantizacion y adaptadores LoRA integrados) |

Datos adicionales del repositorio: tamano del repo 0,1 GB (108,3 MB de pesos), libreria `neuralops`, pipeline `text-classification`, 42 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura base es un transformer encoder BERT-base-uncased con 12 capas y dimension oculta 768. Sobre ese modelo ya ajustado en GLUE SST-2 se aplica el compresor `RotationalSliceGPTINT4Compressor`, que combina dos tecnicas: por un lado, una rotacion ortogonal del espacio de activaciones seguida de eliminacion de componentes principales al estilo SliceGPT, parametrizada por el rango `k`; por otro, cuantizacion a 4 bits (INT4). El checkpoint serializado corresponde al rango `k=256`, que segun la model card es el punto seleccionado en la frontera de Pareto entre ratio de compresion y precision.

El proceso de recuperacion ("LoRA healing") se dispara cuando la compresion en zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x. En ese caso se entrenan adaptadores LoRA de rango 8 durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos, evaluados sobre el split de validacion de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el ajuste original de SST-2 corresponde al modelo base de Google, no a este repositorio.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (0 = negativo, 1 = positivo) sobre textos de SST-2.
- Inferencia de texto corto a media longitud con el tokenizador estandar `bert-base-uncased`.
- Reconstruccion programatica de la topologia comprimida mediante la API de NeuralOps (`compress_model` con `rotational_slicegpt_int4` y `rank=256`).
- Carga mediante `load_surgeried_model` de `neuralops.hub` para obtener modelo y tokenizador en una sola llamada.
- Telemetria reproducible: el repositorio incluye `compression_summary.json` con resultados de los rangos 256, 128, 64 y 32.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido; es un clasificador puro.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios en ingles: el modelo clasifica polaridad binaria con un coste de inferencia muy bajo gracias a sus 24,5 M de parametros comprimidos, adecuado para procesar volumen alto en CPU.
- Filtrado previo en pipelines de moderacion: como primera etapa para descartar o priorizar textos negativos antes de enviarlos a un modelo mayor, reduciendo el coste total del sistema.
- Investigacion en compresion de modelos: sirve como referencia reproducible para comparar Rotational-SliceGPT-INT4 frente a otras tecnicas (destilacion, pruning estructurado, cuantizacion GPTQ) sobre un mismo modelo base y dataset.
- Docencia y experimentacion: el repositorio incluye scripts de reconstruccion y telemetria multi-rango, util para ilustrar el compromiso entre ratio de compresion y precision en un entorno de 24 GB de VRAM.
- Despliegue en entornos con memoria muy limitada: los 108,3 MB de pesos permiten incluirlo en contenedores pequenos o dispositivos edge donde BERT-base completo no cabe.
- Evaluacion de "LoRA healing": permite medir cuanto recupera un adaptador de rango 8 tras una compresion agresiva, con datos de los cuatro rangos evaluados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint empaquetado, k=256, con LoRA) | 56,08 % |
| GLUE SST-2, validacion, accuracy zero-shot (k=256, sin LoRA) | 50,92 % |
| GLUE SST-2, validacion, accuracy del profesor (BERT-base sin comprimir) | 91,63 % |
| Diferencia frente al profesor (parity delta) | -35,55 % |

Evaluacion multi-rango del autor sobre 872 muestras de validacion:

| Rango (k) | Ratio fisico | Parametros comprimidos | Zero-shot | Con LoRA | Parity vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 (empaquetado) | 4,46x | 24.549.122 (-77,6 %) | 50,92 % | 56,08 % | -35,55 % |
| 128 | 4,46x | 24.549.122 (-77,6 %) | 49,08 % | 50,92 % | -40,71 % |
| 64 | 4,46x | 24.549.122 (-77,6 %) | 49,08 % | 50,92 % | -40,71 % |
| 32 | 4,46x | 24.549.122 (-77,6 %) | 49,08 % | 50,92 % | -40,71 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 24,5 M de parametros (unos 98 MB de pesos mas activaciones de secuencia corta); el repositorio ocupa 108,3 MB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB) por comodidad, no por necesidad.
- Cabe en GPU consumer de gama baja (GTX 1650, RTX 3050) y tambien en CPU, dado el reducido numero de parametros.
- Opciones de despliegue: la carga documentada usa PyTorch con la libreria `neuralops` para reconstruir la topologia comprimida antes de cargar el state dict. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El presupuesto de healing de 45 s corresponde al entrenamiento de LoRA, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-rotational-slicegpt-int4-sst2 (este) | 24,5 M (comprimido) | No disponible (base: 512) | 56,08 % | MIT | Hugging Face, libreria `neuralops` |
| google-bert/bert-base-uncased (profesor SST-2) | 109,5 M | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, transformers |
| BERT-base fine-tuned en SST-2 (referencia estandar) | 109,5 M | 512 | En torno a 92-93 % en la literatura | Apache 2.0 | Hugging Face, transformers |
| DistilBERT-base fine-tuned en SST-2 | 66 M | 512 | En torno a 91 % en la literatura | Apache 2.0 | Hugging Face, transformers |

La comparativa muestra que la compresion a 4,46x con este motor y rango produce una perdida de precision muy superior a la que se obtiene con destilacion (DistilBERT mantiene precision cercana al profesor con un 40 % menos de parametros). El checkpoint es competitivo en tamano, no en calidad.

## Limitaciones y advertencias

- Precision muy degradada: 56,08 % en SST-2 frente al 91,63 % del profesor, apenas por encima del azar (50 %). No es adecuado para produccion sin un reentrenamiento o ajuste adicional.
- El resultado de 56,08 % esta marcado como no verificado (`verified: false`) en el model-index; procede del propio autor.
- La evaluacion multi-rango muestra que los rangos 128, 64 y 32 producen el mismo numero de parametros comprimidos (24.549.122) y precisiones identicas entre si, lo que sugiere que el rango efectivo no varia en esos puntos o que la metrica esta limitada por otro factor; conviene tratarlo con cautela.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generativo ni multilingue.
- La carga requiere reconstruir la topologia con `neuralops` antes de aplicar el state dict (`strict=False`); no es un checkpoint cargable directamente con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- La licencia MIT del repositorio remite al LICENSE del proyecto NeuralOps en GitHub; el modelo base `bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse igualmente.
- Sesgos y riesgo de alucinacion: al ser un clasificador, no genera texto, pero hereda los sesgos del corpus de SST-2 y de BERT-base-uncased (dominio de resenas de cine, vocabulario de 2018).
- El repositorio tiene un uso muy bajo (42 descargas, 0 likes) y no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-rotational-slicegpt-int4-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/rotational_slicegpt_int4.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
