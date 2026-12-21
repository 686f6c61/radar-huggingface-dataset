# Hooshaai/bert-comp-bonsai-pruner-sst2

## Resumen

`bert-comp-bonsai-pruner-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased`, afinado sobre GLUE SST-2 y publicado por el usuario Hooshaai dentro del zoo de modelos comprimidos de NeuralOps. El modelo aplica el compresor `bonsai_pruner` (familia `bonsai_factory`) del proyecto NeuralOps, una libreria de compresion de modelos que combina poda progresiva con curacion mediante LoRA.

La relevancia de esta ficha es que documenta un caso de compresion sin reduccion efectiva: en el rank de exhibicion `k=32`, el checkpoint conserva los 109.483.778 parametros del BERT-base original (`1.00x` de ratio de compresion, `-0.0%` de reduccion) y obtiene un 86,81% de accuracy en la particion de validacion de SST-2, frente al 91,63% del profesor de referencia. Es, por tanto, un artefacto de investigacion util para evaluar el comportamiento del motor de poda y la metodologia de evaluacion Pareto de NeuralOps, no un modelo comprimido en sentido estricto.

La arquitectura subyacente es un transformer encoder BERT-base de 12 capas y dimension oculta 768, con 109,5 millones de parametros y una ventana de contexto de 512 tokens. La licencia es MIT y el modelo esta orientado exclusivamente a clasificacion binaria de sentimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `google-bert/bert-base-uncased`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas con 109.483.778 parametros, afinado para clasificacion de secuencias con dos etiquetas (sentimiento negativo y positivo) sobre GLUE SST-2. Sobre ese punto de partida se aplica el compresor `bonsai_pruner` de NeuralOps, descrito por el autor como un motor de poda con esparsidad progresiva (`bonsai_factory`). En la configuracion publicada, el rank de exhibicion es `k=32` y la telemetria indica que no se aplico recuperacion LoRA (`LoRA Recovery Applied: False`), con un recuento de parametros comprimidos identico al original.

La evaluacion Pareto del autor cubre los ranks `k=256`, `128`, `64` y `32`, todos ellos con ratio fisico `1.00x` y 109.483.778 parametros, y todos con la misma accuracy de 86,81%. El procedimiento de curacion descrito consiste en aplicar LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos cuando la compresion zero-shot cae mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x; en este checkpoint esa condicion no se cumplio porque no hubo reduccion de parametros. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre los 872 ejemplos de validacion de SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de hasta 512 tokens.
- Inferencia de encoder bidireccional con representaciones contextuales de 768 dimensiones, aprovechables para extraccion de caracteristicas si se reutiliza el backbone.
- No dispone de generacion de texto, razonamiento multi-paso, matematicas ni codigo: es un modelo discriminativo, no generativo.
- No soporta tool calling, function calling ni orquestacion de agentes.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- Multilingue: no; el vocabulario y el afinado son exclusivamente en ingles.
- No incluye capacidades de vision, audio ni multimodalidad.
- Compatible con el cargador `load_surgeried_model` de `neuralops.hub` y con la reconstruccion manual mediante `compress_model` y `BertForSequenceClassification`.

## Casos de uso

- Analisis de resenas de producto en ingles: el modelo clasifica polaridad positiva o negativa en fragmentos de hasta 512 tokens, adecuado para pipelines de moderacion o agregacion de opiniones donde no se requiere generacion.
- Monitorizacion de redes sociales: clasificacion por lotes de menciones y comentarios en ingles para calcular indices de sentimiento por marca o campana, con la ventaja de que un BERT-base cabe en GPU de consumo.
- Enrutado de tickets de soporte: uso de la polaridad como senal auxiliar para priorizar quejas negativas frente a consultas neutras o positivas antes de pasarlas a un agente humano.
- Filtrado de resenas en plataformas de comercio electronico: deteccion automatica de resenas negativas para activar revisiones de calidad o respuestas del vendedor.
- Investigacion sobre compresion de modelos: el checkpoint sirve como referencia reproducible para comparar el efecto de `bonsai_pruner` frente al profesor de 91,63% en SST-2, dado que publica telemetria de cuatro ranks y un resumen legible por maquina en `compression_summary.json`.
- Evaluacion de la metodologia Pareto de NeuralOps: util para validar el criterio de disparo de LoRA healing (caida mayor de 2,0 puntos con reduccion mayor de 1,10x) en un caso donde la condicion no se activa.
- Clasificacion de encuestas abiertas: procesamiento de respuestas de texto libre en ingles para obtener una etiqueta de polaridad por respuesta en estudios de satisfaccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| `bert-comp-bonsai-pruner-sst2` (k=32) | GLUE SST-2, validacion | Accuracy | 86,81% |
| Profesor BERT-base SST-2 (referencia del autor) | GLUE SST-2, validacion | Accuracy | 91,63% |
| Delta frente al profesor | GLUE SST-2, validacion | Accuracy | -4,82 puntos |

Evaluacion multi-rank declarada por el autor:

| Rank (k) | Ratio fisico | Parametros comprimidos | Accuracy zero-shot | Accuracy curada | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0%) | 86,81% | 86,81% | -4,82% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 86,81% | 86,81% | -4,82% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 86,81% | 86,81% | -4,82% |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0%) | 86,81% | 86,81% | -4,82% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,45 GB en fp32 para los pesos (370,9 MB segun el autor) mas activaciones; con lotes pequenos y secuencias de 128-512 tokens, el consumo total se situa aproximadamente entre 1 y 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo queda muy por debajo de esa capacidad.
- Cabe en GPU de consumo: si, incluidas GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: el flujo documentado usa PyTorch con `transformers` (`BertForSequenceClassification`) y la libreria `neuralops` para reconstruir la topologia comprimida y cargar el state dict con `strict=False`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor menciona un presupuesto de 45 segundos para el paso de curacion LoRA, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-bonsai-pruner-sst2` | 109.483.778 | 512 | 86,81% (declarado) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor segun el autor) | 109.483.778 | 512 | 91,63% (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` |
| Alternativas de la misma categoria (DistilBERT, RoBERTa-base) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al profesor declarado por el propio autor; no se han encontrado en la informacion disponible datos de modelos comparables de terceros para esta ficha.

## Limitaciones y advertencias

- El checkpoint no reduce parametros: mantiene los 109.483.778 del BERT-base original con ratio `1.00x`, por lo que no aporta ahorro de memoria ni de computo frente al modelo base.
- La accuracy declarada (86,81%) es 4,82 puntos inferior a la del profesor (91,63%) segun el propio autor, y el resultado figura como no verificado (`verified: false`) en el `model-index`.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en textos ironicos, sarcasticos, de dominio especializado o con negaciones complejas, propio de un clasificador de sentimiento de dos clases.
- Limitacion de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Limitacion de contexto: 512 tokens; textos mas largos requieren truncado o segmentacion, lo que puede degradar la clasificacion.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) debe respetarse igualmente.
- Caveat de produccion: la carga requiere reconstruir la topologia con `neuralops` antes de aplicar el state dict con `strict=False`; no es un checkpoint cargable directamente con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- El identificador del repositorio en el ejemplo de la model card (`tahamajs/bert-comp-bonsai-pruner-sst2`) no coincide con el ID de Hugging Face (`Hooshaai/bert-comp-bonsai-pruner-sst2`), lo que puede provocar errores al copiar el codigo de ejemplo.
- El modelo tiene 61 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-bonsai-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/bonsai_pruner.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
