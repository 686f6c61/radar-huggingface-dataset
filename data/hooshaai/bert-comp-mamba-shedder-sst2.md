# Hooshaai/bert-comp-mamba-shedder-sst2

## Resumen

`Hooshaai/bert-comp-mamba-shedder-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `google-bert/bert-base-uncased` tras aplicar una compresión estructural con el motor `mamba_shedder` de la librería NeuralOps y un posterior ajuste con LoRA. El modelo resultante conserva 92.445.206 parámetros frente a los 109.483.778 del BERT-base original, lo que supone una reducción del 15,56 % y una ratio de compresión física de 1,184x. Se distribuye como checkpoint de `BertForSequenceClassification` con dos etiquetas (negativo/positivo) para la tarea GLUE SST-2.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de compresión de un transformer encoder clásico mediante poda estructurada guiada por información de Fisher y eliminación de capas de bajo residuo; por otro, sirve como referencia para evaluar el compromiso entre reducción de parámetros y precisión downstream. El autor declara una precisión de 83,03 % en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del modelo profesor, lo que implica una pérdida de paridad de 8,60 puntos porcentuales.

El repositorio ocupa 0,2 GB, se publica bajo licencia MIT y está etiquetado con `pipeline_tag: text-classification` y el idioma inglés. No es un modelo generativo ni un modelo de propósito general: es un clasificador binario de sentimiento, y así debe tratarse en cualquier evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) con poda estructurada `mamba_shedder` y adaptadores LoRA de recuperación |
| Parametros totales | 92.445.206 (comprimido); 109.483.778 en el modelo base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` sin cuantizacion declarada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch), `config.json`, `compression_summary.json` y activos de tokenizador (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimensión oculta D=768 con 109.483.778 parámetros, ajustado previamente en GLUE SST-2. Sobre ese punto de partida se aplica el compresor `mamba_shedder` (`mamba_shedder_factory`), registrado en `COMPRESSOR_REGISTRY` de NeuralOps y clasificado en la familia `pruning`. Según la model card, el método identifica canales lineales no críticos mediante información de Fisher empírica y elimina capas de bajo residuo, lo que da lugar a una poda estructurada con reducción física de parámetros del 15,56 % (ratio 1,184x).

El proceso de recuperación combina dos fases. Primero se evalúa la compresión en modo zero-shot, que arroja un 79,93 % de precisión en SST-2. Cuando la caída de precisión supera el 2,0 % junto con una reducción superior a 1,10x, NeuralOps aplica un ajuste LoRA dirigido con r=8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, lo que eleva la precisión hasta el 83,03 %. La evaluación multi-rango del autor (k=256, 128, 64 y 32) reporta resultados idénticos en todos los rangos (92.445.206 parámetros, 79,93 % zero-shot y 83,03 % tras LoRA), y el checkpoint serializado en el repositorio corresponde al rango k=32. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, que no aplican a un clasificador de este tipo.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0=negativo, 1=positivo) sobre textos de entrada.
- Inferencia con `BertForSequenceClassification` estándar de Transformers tras reconstruir la topología comprimida con `compress_model` de NeuralOps.
- Carga en una línea mediante la API de hub de NeuralOps (`load_surgeried_model`).
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni visión.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés, coherente con el tokenizador `bert-base-uncased`.
- No se declara modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Análisis de opiniones en reseñas de producto: el modelo clasifica cada reseña como positiva o negativa en una sola pasada, con un coste de inferencia reducido al operar sobre un BERT-base comprimido de 92,4 M de parámetros. Es adecuado para volúmenes altos donde el ahorro de memoria y cómputo importa más que una precisión cercana al estado del arte.
- Moderación de comentarios en foros y redes: filtrado previo de mensajes con polaridad negativa marcada para revisión humana, usando el clasificador como primera etapa de un pipeline de moderación.
- Monitorización de satisfacción de clientes: clasificación por lotes de encuestas NPS o tickets de soporte en inglés para agregar métricas de sentimiento por periodo y segmento.
- Enrutado de tickets en atención al cliente: uso de la etiqueta de sentimiento como señal auxiliar para priorizar colas (por ejemplo, escalar tickets negativos a agentes senior).
- Investigación sobre compresión de modelos: el checkpoint sirve como referencia reproducible para comparar técnicas de poda estructurada, dado que el repositorio incluye `compression_summary.json` con la telemetría de los rangos evaluados (256, 128, 64 y 32).
- Docencia y experimentación en despliegue ligero: por su tamaño (0,2 GB de repositorio) y su dependencia de PyTorch, es un candidato cómodo para practicar carga de checkpoints comprimidos, reconstrucción de topología y evaluación en CPU.
- Clasificación de sentimiento en pipelines de análisis de mercado: procesamiento de titulares o notas de prensa en inglés para generar series temporales de sentimiento a bajo coste.

## Benchmarks y rendimiento

Los datos proceden del `model-index` y de la model card del autor; la métrica de precisión no está marcada como verificada (`verified: false`).

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation (872 muestras) | 83,03 % |
| Accuracy zero-shot (sin LoRA) | GLUE SST-2 | validation | 79,93 % |
| Baseline del profesor (`bert-base-uncased` ajustado) | GLUE SST-2 | validation | 91,63 % |
| Paridad frente al profesor | — | — | -8,60 % |

Evaluación multi-rango declarada por el autor (RTX 3090, 24 GB):

| Rango k | Ratio fisico | Parametros comprimidos | Zero-shot | Tras LoRA | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,18x | 92.445.206 (-15,6 %) | 79,93 % | 83,03 % | -8,60 % |
| 128 | 1,18x | 92.445.206 (-15,6 %) | 79,93 % | 83,03 % | -8,60 % |
| 64 | 1,18x | 92.445.206 (-15,6 %) | 79,93 % | 83,03 % | -8,60 % |
| 32 (checkpoint publicado) | 1,18x | 92.445.206 (-15,6 %) | 79,93 % | 83,03 % | -8,60 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), lo cual es esperable en un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 370 MB solo para pesos (92,4 M de parámetros), más activaciones y overhead de PyTorch; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada en FP16: en torno a 185 MB de pesos; el checkpoint se distribuye en `pytorch_model.bin` sin cuantización declarada, por lo que la conversión a FP16 o a formatos cuantizados requeriría un paso adicional no documentado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga documentada es mediante `transformers` (`BertForSequenceClassification`) más `neuralops.core.compression_pipeline.compress_model` para reconstruir la topología, o mediante `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de clasificación y no un modelo generativo, esas herramientas no son la vía natural.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona un presupuesto de 45 segundos para el ajuste LoRA de 50 pasos, pero no reporta latencia de inferencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validation) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Hooshaai/bert-comp-mamba-shedder-sst2` (este) | 92,4 M (comprimido) | No disponible (base: 512) | 83,03 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` ajustado en SST-2 (profesor) | 109,5 M | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| `roberta-base` ajustado en SST-2 | 125 M | 512 | No disponible en la informacion proporcionada | MIT | Hugging Face, `transformers` |

La comparativa debe leerse con cautela: el checkpoint comprimido sacrifica 8,60 puntos de precisión frente a su propio profesor a cambio de un 15,56 % menos de parámetros, mientras que alternativas como DistilBERT ofrecen una reducción mayor (en torno al 40 % de parámetros) con un ecosistema de despliegue mucho más maduro. La ventaja específica de este modelo es la trazabilidad del proceso de compresión (telemetría multi-rango incluida en el repositorio), no una ventaja de rendimiento absoluto.

## Limitaciones y advertencias

- Precisión declarada no verificada: el `model-index` marca la métrica como `verified: false` y procede del propio autor; conviene reproducir la evaluación en SST-2 antes de usarla como referencia.
- Pérdida de paridad de 8,60 puntos frente al profesor (83,03 % frente a 91,63 %), una caída considerable para una tarea binaria de sentimiento.
- Sesgos conocidos: no se documentan análisis de sesgo; al heredar el tokenizador y los datos de `bert-base-uncased`, es previsible que arrastre los sesgos del corpus original y del conjunto SST-2 (reseñas de películas).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de entrenamiento (por ejemplo, texto técnico, jurídico o con sarcasmo).
- Limitación de idioma: solo inglés; el uso con textos en castellano no está soportado y produciría resultados poco fiables.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligación de conservar el aviso de copyright; el enlace de licencia apunta al repositorio de NeuralOps en GitHub.
- Dependencia de la librería `neuralops`: la carga no es directa con `transformers` sin reconstruir antes la topología comprimida mediante `compress_model`, lo que añade una dependencia externa y un paso de inicialización específico.
- Ambigüedad en la evaluación multi-rango: los cuatro rangos (256, 128, 64 y 32) reportan parámetros, precisión y ratio idénticos, lo que sugiere que la poda efectiva no varía entre rangos o que la telemetría no distingue configuraciones; conviene tratarlo como una limitación de la documentación.
- El repositorio de la model card referencia `tahamajs/bert-comp-mamba-shedder-sst2` en los ejemplos de código, mientras que el ID publicado es `Hooshaai/bert-comp-mamba-shedder-sst2`; hay que ajustar el `repo_id` en los scripts de carga.
- No se documenta compatibilidad con herramientas de despliegue estándar (vLLM, TGI, Ollama, llama.cpp), lo que puede complicar la puesta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-mamba-shedder-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación del compresor `mamba_shedder`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/mamba_shedder.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
