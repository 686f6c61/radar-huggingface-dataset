# Hooshaai/bert-comp-awq-sst2

## Resumen

`bert-comp-awq-sst2` es un checkpoint de clasificacion de sentimiento binaria (positivo/negativo) obtenido a partir de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 y procesado con el compresor `AWQCompressor` de la libreria NeuralOps. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps (repositorio `tahamajs/NeuralOps`), un zoo de modelos comprimidos con seleccion de rango por Pareto y "LoRA healing" opcional.

El modelo conserva la arquitectura BERT-base completa: 12 capas de transformer encoder, dimension oculta 768 y 109.483.778 parametros. Aunque la ficha tecnica lo etiqueta como cuantizacion AWQ, la propia model card declara una ratio de compresion fisica de 1.00x y una reduccion de parametros del 0,0 %, es decir, el checkpoint serializado no reduce el numero de parametros respecto al modelo base. El interes practico esta en que el autor reporta un 92,09 % de accuracy en la particion de validacion de SST-2 (872 muestras), frente a un 91,63 % de referencia del modelo profesor, con un delta de paridad de +0,46 puntos.

Es relevante ahora como ejemplo reproducible de un pipeline de compresion y evaluacion multi-rango (k=256, 128, 64, 32) sobre un modelo pequeno de clasificacion, y como caso de estudio de como se documentan artefactos de compresion en Hugging Face con telemetria (`compression_summary.json`) y metricas declaradas en el model-index. El uso previsto es la inferencia de clasificacion de sentimiento en ingles, no la generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (BERT-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | AWQ (`AWQCompressor`, wrapper de BaseCompressor con soporte de compressed-tensors); rango de compresion seleccionado k=32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se distribuye GGUF ni safetensors |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | Hooshaai/bert-comp-awq-sst2 |
| Libreria | neuralops |
| Pipeline | text-classification |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de evaluacion | nyu-mll/glue, configuracion sst2, split validation |
| Tamano del repo | 0,6 GB |
| Descargas / likes | 41 / 0 |
| Fecha de creacion | 2026-11-10 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT-base, con 12 capas, 768 dimensiones ocultas y 109.483.778 parametros, afinado para clasificacion de secuencias con dos etiquetas (0 = negativo, 1 = positivo). El checkpoint parte de `google-bert/bert-base-uncased` ya afinado sobre GLUE SST-2 y se pasa por el motor `awq` de NeuralOps, que segun la model card es un wrapper unificado de `BaseCompressor` para cuantizacion AWQ con soporte de `compressed-tensors`.

El autor evalua cuatro rangos de compresion (k=256, 128, 64 y 32) sobre la particion de validacion de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. En los cuatro rangos el resultado reportado es identico: ratio fisico 1.00x, 109.483.778 parametros (reduccion del 0,0 %), accuracy zero-shot de 92,09 % y accuracy tras "healing" de 92,09 %. La model card indica que el "LoRA healing" (adaptadores LoRA con r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) solo se aplica cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1.10x; en este caso no se activo (`LoRA Recovery Applied: False`). El checkpoint serializado corresponde al rango k=32.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de clasificacion). Tampoco se detalla el esquema de cuantizacion por capa (bits, granularidad de grupo) mas alla de la etiqueta AWQ.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (positivo/negativo) sobre texto corto y medio.
- Inferencia de una sola pasada con cabezal de clasificacion de dos clases (`BertForSequenceClassification`, `num_labels=2`).
- Evaluacion reproducible sobre GLUE SST-2 con metricas declaradas en el model-index.
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstruyendo la topologia con `compress_model` y cargando el state dict.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo "thinking".
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al ingles: el vocabulario es el de `bert-base-uncased`.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica cada resena en positiva o negativa con un cabezal de dos clases; su tamano (109 M de parametros) permite procesar lotes grandes en CPU o en una GPU consumer con baja latencia.
- Moderacion de comentarios en foros y redes: se usa como filtro de primera pasada para marcar contenido negativo o toxico antes de una revision humana, aprovechando que la inferencia es de una sola pasada y no requiere generacion.
- Enrutamiento de tickets de soporte: clasificar el tono del mensaje entrante (cliente satisfecho frente a cliente molesto) para priorizar colas de atencion; el modelo es adecuado porque la tarea es de clasificacion corta y el coste por inferencia es minimo.
- Monitorizacion de marca en redes sociales: puntuar menciones en ingles a escala con un pipeline de `text-classification` de Hugging Face, desplegando el checkpoint en un servicio de inferencia por lotes.
- Linea base de investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas de cuantizacion (AWQ frente a otras) sobre un modelo pequeno con una metrica estandar (accuracy en SST-2).
- Evaluacion de pipelines de "LoRA healing": el checkpoint documenta el caso en que el healing no se activa porque la compresion no degrada la accuracy, lo que lo convierte en un control util para validar el criterio de disparo del pipeline.
- Clasificacion en entornos con recursos limitados: al ser un BERT-base de 0,6 GB de repositorio, puede ejecutarse en una unica GPU consumer o incluso en CPU para volumenes moderados de trafico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (nyu-mll/glue, config sst2) | validation | Accuracy | 92,09 % |

Evaluacion multi-rango reportada en la model card (RTX 3090, 872 muestras de validacion de SST-2):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras healing | Paridad frente al profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo de pesos (109,5 M de parametros x 4 bytes), mas activaciones; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En FP16/BF16: unos 0,22 GB de pesos; el checkpoint se distribuye como `pytorch_model.bin`, por lo que la carga en precision reducida requiere conversion explicita.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; el autor evaluo en una NVIDIA GeForce RTX 3090 de 24 GB, pero el modelo no necesita ese presupuesto de memoria.
- Cabe en GPU consumer y tambien en CPU para inferencia por lotes de volumen moderado.
- Opciones de despliegue: al ser un BERT-base estandar con state dict de PyTorch, es compatible con `transformers` (cargando la topologia con NeuralOps y el state dict), con servidores de inferencia tipo TGI o vLLM para clasificacion, y con exportacion a ONNX. No se distribuye GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card solo menciona un presupuesto de 45 s para el paso de LoRA healing, no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/bert-comp-awq-sst2 | 109.483.778 | No disponible (BERT-base: 512 tokens) | 92,09 % (declarado, no verificado) | MIT | Hugging Face, libreria neuralops |
| google-bert/bert-base-uncased (profesor de referencia) | 109.483.778 | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, transformers |
| BERT-base afinado estandar en SST-2 | ~109 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa se limita al modelo base y a su version afinada, ya que la informacion proporcionada no incluye resultados de otros modelos de clasificacion de sentimiento. El checkpoint comprimido no reduce parametros respecto al profesor, por lo que su ventaja declarada es la paridad de accuracy (+0,46 puntos) y la trazabilidad del pipeline de compresion, no una ganancia de eficiencia.

## Limitaciones y advertencias

- La compresion declarada es nominal: ratio fisico 1.00x y reduccion de parametros del 0,0 %, por lo que no hay ahorro de memoria ni de computo respecto al BERT-base original.
- Los resultados de accuracy (92,09 %) estan marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.
- El modelo solo soporta ingles; el rendimiento en otros idiomas no esta documentado y el vocabulario `uncased` no cubre idiomas distintos del ingles.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o de dominio muy distinto al de SST-2 (resenas de cine).
- La licencia es MIT, lo que permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` se distribuye bajo Apache 2.0; conviene revisar ambas condiciones al redistribuir.
- La carga requiere la libreria NeuralOps para reconstruir la topologia comprimida (`compress_model` con `method: awq`, `rank: 32`) antes de aplicar el state dict con `strict=False`; no es un checkpoint cargable directamente con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- El repositorio tiene 41 descargas y 0 likes, y la model card contiene referencias a un ID distinto (`tahamajs/bert-comp-awq-sst2`) en los ejemplos de codigo, lo que puede causar confusion al reproducir la carga.
- No se documentan sesgos especificos, pero al derivar de BERT-base y de SST-2 hereda los sesgos del corpus de resenas de cine en ingles.
- No hay informacion sobre el esquema exacto de cuantizacion (bits, granularidad) ni sobre el impacto de la cuantizacion en latencia real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-awq-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor AWQ: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/awq.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
