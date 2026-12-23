# Hooshaai/bert-comp-coopq-quantizer-sst2

## Resumen

`bert-comp-coopq-quantizer-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y empaquetado por el autor `Hooshaai` dentro del zoo de modelos comprimidos de la libreria NeuralOps. El modelo se presenta como una variante comprimida mediante el motor `coopq_quantizer` (familia `coopq_factory`, modulo `neuralops/compression/quantization/coopq_quantizer.py`) en el rango Pareto `k=32`, con cuantizacion y, segun la model card, adaptadores LoRA de "healing" integrados en el state dict.

Su relevancia es fundamentalmente metodologica: sirve como caso de referencia para evaluar si tecnicas de compresion y cuantizacion de BERT preservan la precision en una tarea de clasificacion binaria de sentimiento. El checkpoint declara una precision de 91,63 % en la particion de validacion de GLUE SST-2, identica a la del modelo profesor, aunque el propio autor reporta una ratio de compresion fisica de 1,00x (0,0 % de parametros eliminados) en todos los rangos evaluados (256, 128, 64 y 32), lo que indica que la compresion aplicada no reduce el numero de parametros del checkpoint serializado.

El repositorio ocupa 0,2 GB, esta bajo licencia MIT y se distribuye con pesos en `pytorch_model.bin` (no safetensors), `config.json`, `compression_summary.json` y los activos del tokenizador `bert-base-uncased`. La libreria de carga es `neuralops`, no `transformers` estandar, por lo que la inferencia requiere reconstruir la topologia comprimida antes de cargar el state dict.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base `bert-base-uncased` admite 512 tokens) |
| Tipos de cuantizacion | `coopq_quantizer` (familia `coopq_factory`, modulo de cuantizacion de NeuralOps); rangos evaluados k=256, 128, 64, 32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); no se distribuye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones de modelo, afinado para clasificacion de secuencias con dos etiquetas (sentimiento negativo/positivo) sobre GLUE SST-2. Sobre esa base, NeuralOps aplica el compresor `coopq_quantizer` en el rango `k=32`, que segun la model card corresponde a un checkpoint con factores de bajo rango, buffers de cuantizacion y adaptadores LoRA de healing integrados en el state dict. El pipeline de evaluacion se ejecuto fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de SST-2 (872 muestras).

La model card describe una politica de "LoRA healing": cuando la compresion zero-shot degrada la precision mas de 2,0 puntos porcentuales junto con una reduccion superior a 1,10x, NeuralOps aplica LoRA con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. En este checkpoint, sin embargo, todos los rangos evaluados (256, 128, 64 y 32) reportan ratio fisica 1,00x, 109.483.778 parametros y delta de paridad +0,00 % frente al profesor, por lo que el healing no llego a activarse de forma efectiva y la compresion no produce ahorro de parametros. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de un afinado de clasificacion sobre SST-2, no se espera un post-entrenamiento de preferencias.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de resena.
- Generacion de logits por secuencia para integrar en pipelines de `text-classification` con `BertForSequenceClassification`.
- Inferencia zero-shot sobre el checkpoint comprimido con paridad declarada frente al profesor (91,63 % en SST-2 validation).
- Carga mediante la API `neuralops.hub.load_surgeried_model` o reconstruccion manual con `compress_model` y `load_state_dict`.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles, coherente con el vocabulario `bert-base-uncased`.

## Casos de uso

- Analisis de sentimiento de resenas de producto: el modelo clasifica resenas cortas en positivo/negativo con una precision declarada de 91,63 % en SST-2, adecuado para moderacion o agregacion de opiniones en catalogos en ingles.
- Monitorizacion de reputacion en redes sociales: procesamiento por lotes de menciones y comentarios en ingles para generar series temporales de polaridad, aprovechando que el coste de inferencia de un BERT-base es bajo.
- Filtrado previo en pipelines de atencion al cliente: clasificar tickets o mensajes entrantes como queja o satisfaccion antes de enrutarlos a un modelo generativo mayor, reduciendo coste por token.
- Baseline de investigacion en compresion de modelos: el checkpoint sirve como referencia reproducible para comparar tecnicas de cuantizacion y LoRA healing en tareas GLUE, dado que incluye `compression_summary.json` con telemetria de los rangos 256/128/64/32.
- Evaluacion de paridad profesor-alumno: util para validar que un pipeline de compresion de NeuralOps no degrada la precision en clasificacion binaria antes de aplicarlo a modelos mayores.
- Clasificacion de encuestas abiertas: analisis de respuestas de texto libre en ingles para segmentar feedback positivo y negativo en estudios de satisfaccion.
- Componente de ensemble o destilacion: al ser un BERT-base con precision conocida, puede usarse como profesor o como miembro de un ensemble en tareas de sentimiento en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| bert-comp-coopq-quantizer-sst2 | GLUE SST-2 (validation) | Accuracy | 91,63 % |

Evaluacion multi-rango reportada en la model card (RTX 3090, 872 muestras de validacion):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy healed | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un BERT-base de 109,5 M de parametros ocupa aproximadamente 0,4 GB en fp32 y unos 0,2 GB en fp16; con overhead de activaciones para secuencias de hasta 512 tokens, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la model card reporta evaluacion en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo no requiere esa capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas (RTX 3060, RTX 4090, incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: la carga nativa es via `neuralops` (`load_surgeried_model` o `compress_model` + `load_state_dict`). No se documenta exportacion a GGUF, ONNX ni soporte directo en vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint con topologia comprimida y state dict en `pytorch_model.bin`, el despliegue estandar con `transformers` requeriria reconstruir la topologia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card menciona un presupuesto de 45 segundos para el paso de LoRA healing (50 pasos, r=8, lr=2e-4), no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-coopq-quantizer-sst2 | 109.483.778 | No disponible | 91,63 % (declarado, no verificado) | MIT | Hugging Face (libreria `neuralops`) |
| google-bert/bert-base-uncased (base sin afinar) | 109.483.778 | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (`transformers`) |
| Modelos BERT-base afinados en SST-2 de la comunidad | ~109,5 M | 512 tokens | No disponible en la informacion proporcionada | Variable | Hugging Face |

La comparativa se limita a la arquitectura base porque la informacion proporcionada no incluye resultados de otros modelos afinados en SST-2. El checkpoint comprimido no reduce parametros frente al BERT-base original (ratio 1,00x), por lo que su ventaja frente a un BERT-base afinado convencional no es de tamano sino de integracion con el ecosistema NeuralOps y de trazabilidad de la evaluacion multi-rango.

## Limitaciones y advertencias

- La compresion declarada es de 1,00x (0,0 % de parametros eliminados) en todos los rangos, por lo que el checkpoint no ofrece ahorro de memoria ni de computo respecto al BERT-base original; el beneficio de compresion es nominal.
- La precision de 91,63 % esta marcada como `verified: false` en el model-index: es un dato declarado por el autor, no reproducido de forma independiente.
- El modelo solo soporta ingles; cualquier texto en otro idioma producira clasificaciones poco fiables.
- Es un clasificador binario de sentimiento: no genera texto, no razona y no admite tool calling ni uso como agente. No debe emplearse fuera de tareas de clasificacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios alejados de resenas (sarcasmo, jerga, dominios tecnicos) por el sesgo del dataset SST-2.
- La carga requiere la libreria `neuralops` y reconstruir la topologia comprimida antes de `load_state_dict`; no es un checkpoint plug-and-play con `AutoModelForSequenceClassification.from_pretrained` estandar.
- El repositorio usa `pytorch_model.bin` (pickle) en lugar de safetensors, lo que implica riesgos de seguridad habituales al cargar pesos pickle de terceros.
- La licencia MIT se aplica al empaquetado de NeuralOps; el modelo base `google-bert/bert-base-uncased` tiene su propia licencia Apache 2.0, que conviene revisar antes de uso comercial.
- El identificador del repositorio en la model card (`tahamajs/bert-comp-coopq-quantizer-sst2`) difiere del ID de Hugging Face listado (`Hooshaai/bert-comp-coopq-quantizer-sst2`); hay que verificar cual es el repositorio activo antes de integrarlo.
- El modelo se creo y actualizo en fechas de 2026 y tiene 49 descargas y 0 likes, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-coopq-quantizer-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/coopq_quantizer.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
