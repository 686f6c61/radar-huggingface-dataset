# Hooshaai/bert-comp-fp8-sst2

## Resumen

`Hooshaai/bert-comp-fp8-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased`, ajustado sobre GLUE SST-2 y procesado con el compresor `fp8` (`FP8Compressor`) de la libreria NeuralOps. El modelo se publica como ejemplo de la "Compressor Zoo" del proyecto: una instantanea cuantizada en FP8 con recuperacion LoRA opcional, serializada en un unico `pytorch_model.bin` de 208,9 MB.

La arquitectura subyacente es un transformer encoder BERT-base de 12 capas, dimension oculta 768 y 109.483.778 parametros. El checkpoint se selecciono en el rango Pareto `k=32`, aunque la propia model card indica que la compresion fisica efectiva es de 1,00x (0,0 % de reduccion de parametros), es decir, no hay poda estructural: el beneficio declarado se limita a la representacion FP8 de los pesos.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible de un pipeline de cuantizacion FP8 con evaluacion multi-rango sobre SST-2, no como un modelo de proposito general. El autor declara una precision del 91,86 % en la particion de validacion de GLUE SST-2, frente al 91,63 % del profesor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased; no se explicita en la model card) |
| Tipos de cuantizacion | FP8 post-training quantization (`per_tensor` o `per_channel`, formatos `e4m3` y `e5m2`) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); assets de tokenizer en formato `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder bidireccional de 12 capas y 768 dimensiones ocultas con 109.483.778 parametros, preentrenado por Google y ajustado posteriormente para clasificacion binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre esa base, NeuralOps aplica su compresor `fp8`, que realiza cuantizacion post-entrenamiento a 8 bits en coma flotante usando `torch.float8_e4m3fn` o `torch.float8_e5m2` en GPU con SM >= 8.9 (por ejemplo, RTX 4070) y emulacion en CPU o GPUs anteriores.

El pipeline evalua cuatro rangos Pareto (`k=256, 128, 64, 32`) sobre las 872 muestras de validacion de SST-2 en una RTX 3090 de 24 GB. La regla de activacion de LoRA healing (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) solo se dispara si la cuantizacion zero-shot degrada la precision mas de 2,0 puntos con una reduccion fisica superior a 1,10x; en este checkpoint no se cumplio esa condicion, por lo que `LoRA Recovery Applied: False` y el ratio fisico queda en 1,00x. En la practica, el checkpoint no reduce el numero de parametros: solo cambia la representacion numerica de los pesos.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre texto corto o de hasta 512 tokens.
- Inferencia zero-shot con el checkpoint comprimido, sin necesidad de reentrenamiento.
- Compatible con el flujo de reconstruccion de NeuralOps: se instancia `BertForSequenceClassification`, se aplica `compress_model` con `method: fp8` y `rank: 32`, y se carga el state dict con `strict=False`.
- Carga directa mediante la API `load_surgeried_model` de `neuralops.hub`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador discriminativo.
- Capacidad multilingue limitada al ingles, heredada del tokenizador `bert-base-uncased`.

## Casos de uso

- Analisis de opiniones en productos o resenas: el modelo clasifica polaridad positiva o negativa en fragmentos de hasta 512 tokens, adecuado para volumenes altos donde no se requiere generacion.
- Moderacion de comentarios y deteccion de tono negativo: como primera etapa de un pipeline de filtrado, marcando textos hostiles antes de un modelo mayor.
- Enrutamiento de tickets de soporte: clasificar el sentimiento de un mensaje entrante para priorizar colas o escalar a agentes humanos.
- Monitorizacion de redes sociales: procesar menciones de marca en ingles y agregar la polaridad por ventana temporal.
- Etiquetado automatico de datasets: preanotar corpus en ingles para entrenar o validar otros clasificadores.
- Evaluacion de tecnicas de compresion: usar el checkpoint como referencia reproducible para comparar FP8 frente a INT8, poda o distillation en tareas GLUE.
- Benchmark interno de infraestructura: medir latencia y throughput de inferencia FP8 en GPUs con SM >= 8.9 frente a la version en FP32 del modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy | 91,86 |
| Teacher baseline (bert-base-uncased ajustado) | 91,63 |
| Parity delta frente al teacher | +0,23 |

Evaluacion multi-rango publicada por el autor (mismas 872 muestras de validacion, RTX 3090):

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot acc | Healed acc | Parity vs teacher |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,86 | 91,86 | +0,23 |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,86 | 91,86 | +0,23 |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,86 | 91,86 | +0,23 |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,86 | 91,86 | +0,23 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,5 GB en FP32 (modelo de 109 M de parametros mas activaciones), aproximadamente 0,2 GB en FP8 con buffers de cuantizacion. El repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB). Para aceleracion nativa FP8 se necesita SM >= 8.9, por ejemplo RTX 4070 o superior, o GPUs de datacenter como H100.
- Cabe holgadamente en GPUs consumer de gama media y baja (GTX 1660, RTX 3060, RTX 4060) y en CPU mediante emulacion FP8.
- Opciones de despliegue: la model card documenta carga via `transformers` + `neuralops` y la API `neuralops.hub.load_surgeried_model`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/bert-comp-fp8-sst2 | 109,5 M | 512 (heredado) | 91,86 (autor) | MIT | Hugging Face, libreria `neuralops` |
| google-bert/bert-base-uncased (fine-tuned SST-2) | 109,5 M | 512 | 91,63 (teacher declarado) | Apache 2.0 | Hugging Face, `transformers` |
| DistilBERT-base-uncased fine-tuned SST-2 | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` |
| RoBERTa-base fine-tuned SST-2 | 125 M | 512 | no disponible en esta ficha | MIT | Hugging Face, `transformers` |

La comparativa se limita a modelos de la misma familia y tarea; los valores de DistilBERT y RoBERTa no se han incluido porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no reduce parametros (ratio fisico 1,00x): el beneficio de compresion es exclusivamente de precision numerica, no de tamano efectivo del modelo en terminos de pesos eliminados.
- La aceleracion FP8 real solo se materializa en GPUs con SM >= 8.9; en CPU o GPUs anteriores se emula, con la sobrecarga correspondiente.
- La carga requiere reconstruir la topologia NeuralOps con `compress_model` antes de aplicar el state dict; no es un checkpoint estandar cargable directamente con `AutoModelForSequenceClassification.from_pretrained`.
- Solo ingles: el tokenizador `bert-base-uncased` y el ajuste en SST-2 estan orientados a texto en ingles.
- Riesgo de alucinacion no aplicable como generador, pero si hay riesgo de clasificaciones erroneas en dominios alejados de resenas (por ejemplo, sarcasmo, negaciones complejas o texto tecnico).
- La metrica de 91,86 % esta declarada por el autor y marcada como `verified: false` en el `model-index`.
- El ID del repositorio en la model card aparece como `tahamajs/bert-comp-fp8-sst2`, mientras que el ID de Hugging Face es `Hooshaai/bert-comp-fp8-sst2`; conviene verificar cual es la ruta activa antes de integrarlo en produccion.
- La licencia MIT se aplica al checkpoint, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- Repositorio con 64 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-fp8-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor FP8: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/fp8_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
