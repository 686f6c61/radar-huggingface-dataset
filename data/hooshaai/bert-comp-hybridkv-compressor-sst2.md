# Hooshaai/bert-comp-hybridkv-compressor-sst2

## Resumen

`bert-comp-hybridkv-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificacion de sentimiento binaria en ingles) y comprimido fisicamente con el motor `HybridKVCompressor` de la libreria NeuralOps, desarrollada por el autor Hooshaai (repositorio `tahamajs/NeuralOps`). El checkpoint serializado corresponde al rango Pareto `k=128`, con 95.332.610 parametros frente a los 109.483.778 del BERT-base original, lo que supone una reduccion del 12,93 % y una ratio de compresion fisica de 1,148x.

El modelo resuelve un problema de eficiencia en inferencia: reducir el coste de memoria y computo de un transformer encoder sin reentrenar desde cero. Para ello, NeuralOps aplica compresion sobre las cabezas de proyeccion y la cache KV (`HybridKVCache` en las capas de atencion) y, cuando la caida de precision supera el 2,0 % en zero-shot, aplica un "LoRA healing" con `r=8`, 50 pasos y `lr=2e-4` (presupuesto de 45 s) para recuperar exactitud.

Es relevante ahora porque documenta de forma reproducible el compromiso entre ratio de compresion y precision en un modelo pequeno y muy extendido (BERT-base, 12 capas, `D=768`), con evaluacion multi-rango (`k=256, 128, 64, 32`) sobre el split de validacion de SST-2 (872 muestras). El resultado empaquetado alcanza 89,68 % de accuracy frente al 91,63 % del profesor original, una perdida de paridad de 1,95 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, `D=768`), con compresion HybridKV en cabezas de proyeccion y cache KV |
| Parametros totales | 95.332.610 (comprimido, `-12,93 %` respecto a 109.483.778 del BERT-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible (se mencionan buffers de cuantizacion en el state dict, sin especificar formatos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) y se le aplica el compresor `hybridkv_compressor`, registrado en `COMPRESSOR_REGISTRY` y perteneciente a la familia `kv_cache` de NeuralOps. Segun la ficha del autor, `HybridKVCompressor` clasifica las cabezas de proyeccion en tipos estaticos y dinamicos y adjunta instancias de `HybridKVCache` a las capas de atencion sin modificar los pesos del modelo base. La implementacion de referencia esta en `neuralops/compression/kv_cache/hybridkv_compressor.py`.

El afinado downstream se realiza sobre GLUE SST-2 (config `sst2`, split de validacion de 872 muestras, tarea de clasificacion de sentimiento con 2 etiquetas). Tras la compresion, se evalua en modo zero-shot y, si la caida de accuracy supera el 2,0 % junto con una reduccion superior a 1,10x, se aplica LoRA healing con rango `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y un presupuesto de 45 s. El checkpoint empaquetado corresponde a `k=128` con LoRA healing aplicado (`LoRA Recovery Applied: True`). No se detallan el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo RLHF/DPO (en un encoder de clasificacion no es el paradigma habitual).

## Capacidades

- Clasificacion de texto binaria de sentimiento en ingles (0 = negativo, 1 = positivo) mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia sobre texto en ingles con el tokenizer estandar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Compresion fisica del checkpoint con ratio 1,148x y reduccion de parametros del 12,93 %, orientada a reducir huella de memoria en inferencia.
- Recuperacion de precision mediante LoRA healing aplicado sobre el modelo comprimido.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; la tarea es exclusivamente `text-classification`.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve directamente la etiqueta 0/1 con un pipeline de `text-classification`, y su reduccion de parametros permite desplegarlo en entornos con VRAM limitada frente al BERT-base completo.
- Moderacion de contenido en pipelines de ingestion: al ser un encoder pequeno (95,3 M de parametros), puede ejecutarse en CPU o en GPU consumer para filtrar tono negativo en lotes de comentarios antes de pasarlos a un modelo generativo.
- Enrutado de tickets de soporte: usar la polaridad como senal auxiliar para priorizar colas de atencion (tickets negativos primero), integrándolo como paso previo en un sistema de triaje.
- Analisis de encuestas y NPS: clasificar respuestas abiertas en ingles a escala con throughput alto, aprovechando el menor coste de memoria del checkpoint comprimido.
- Investigacion en compresion de modelos: el repositorio sirve como referencia reproducible para comparar `hybridkv_compressor` en `k=256, 128, 64, 32` frente al profesor `bert-base-uncased` (91,63 % en SST-2) y medir el efecto del LoRA healing.
- Baseline de destilacion o compresion en proyectos propios: el checkpoint y `compression_summary.json` permiten reproducir la evaluacion multi-rango en una RTX 3090 (24 GB) y usar el resultado como punto de partida para experimentos de pruning o cuantizacion adicional.
- Clasificacion en entornos edge o de bajo presupuesto: con 182,9 MB de pesos, es viable empaquetarlo en contenedores pequenos o servicios serverless con arranque rapido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint empaquetado, `k=128`, con LoRA) | 89,68 % |
| Teacher baseline (`bert-base-uncased` fine-tuned SST-2) | 91,63 % |
| Parity delta frente al teacher | -1,95 % |
| Zero-shot accuracy (`k=128`, sin LoRA) | 84,40 % |

Evaluacion multi-rango declarada por el autor (RTX 3090, 24 GB, 872 muestras de validacion SST-2):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot | Con LoRA healing | Paridad vs teacher (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,15x | 95.332.610 (-12,9 %) | 84,40 % | 89,68 % | -1,95 % |
| 128 (empaquetado) | 1,15x | 95.332.610 (-12,9 %) | 84,40 % | 89,68 % | -1,95 % |
| 64 | 1,19x | 91.791.362 (-16,2 %) | 72,59 % | 85,09 % | -6,54 % |
| 32 | 1,22x | 90.020.738 (-17,8 %) | 56,31 % | 79,93 % | -11,70 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 95,3 M de parametros y pesos de 182,9 MB, la inferencia en fp32 ronda los 0,4-0,5 GB de memoria incluyendo activaciones, y en fp16 aproximadamente la mitad.
- GPU recomendadas: el autor evalua en NVIDIA GeForce RTX 3090 (24 GB); el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequenos.
- Cabe en consumer GPU: si, con amplio margen.
- Opciones de despliegue: la carga oficial requiere la libreria `neuralops` (reconstruccion del topologia comprimida con `compress_model` y `hybridkv_compressor` antes de cargar el state dict) o la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de clasificacion, el despliegue tipico es via PyTorch/Transformers con el wrapper de NeuralOps.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El presupuesto de LoRA healing es de 45 s, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-hybridkv-compressor-sst2` | 95,3 M (comprimido) | no disponible | 89,68 % (autor, no verificado) | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (teacher fine-tuned SST-2) | 109,5 M | 512 tokens (estandar BERT) | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens (estandar DistilBERT) | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers |
| `roberta-base` fine-tuned SST-2 | ~125 M | 512 tokens (estandar RoBERTa) | no disponible en la informacion proporcionada | MIT | Hugging Face, Transformers |

La comparativa se limita a los datos aportados por el autor; no se dispone de cifras verificadas de los modelos alternativos en esta informacion.

## Limitaciones y advertencias

- La accuracy de 89,68 % esta declarada por el autor con `verified: false`; no hay evaluacion independiente.
- Perdida de paridad de 1,95 puntos frente al teacher (91,63 %), que puede ser relevante en aplicaciones sensibles a la exactitud.
- Solo soporta ingles (`en`); no hay capacidades multilingues declaradas.
- Tarea unica: clasificacion binaria de sentimiento; no es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso.
- El checkpoint no se carga con `from_pretrained` estandar: requiere reconstruir la topologia con `neuralops` (`compress_model` con `hybridkv_compressor` y `rank=128`) y cargar el state dict con `strict=False`, lo que anade una dependencia externa y riesgo de desalineacion de claves.
- Los rangos `k=64` y `k=32` muestran caidas notables (85,09 % y 79,93 % tras LoRA), por lo que no se recomienda bajar de `k=128` sin reevaluar.
- Licencia MIT, permisiva para uso comercial, pero la implementacion de referencia vive en el repositorio `tahamajs/NeuralOps` y conviene revisar su licencia y mantenimiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de clasificaciones erroneas en textos ambiguos o fuera de dominio (el modelo se ha afinado solo en SST-2).
- No se documentan sesgos conocidos ni evaluaciones de robustez; el modelo base `bert-base-uncased` puede heredar sesgos de su corpus de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-hybridkv-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/hybridkv_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
