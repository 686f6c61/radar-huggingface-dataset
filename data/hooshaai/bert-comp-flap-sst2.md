# Hooshaai/bert-comp-flap-sst2

## Resumen

`bert-comp-flap-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado en la tarea de clasificacion de sentimiento GLUE SST-2 y sometido a un proceso de compresion estructurada mediante el motor `FLAPCompressor` (Fluctuation-based Adaptive Structured Pruning) de la libreria NeuralOps. Lo publica el usuario Hooshaai bajo el identificador `Hooshaai/bert-comp-flap-sst2`, con licencia MIT.

El interes del modelo no esta en la tarea en si (SST-2 es un benchmark clasico y saturado) sino en que sirve como caso de estudio de compresion de modelos: la model card documenta una evaluacion Pareto multi-rango (k=256, 128, 64 y 32) con una ratio de compresion fisica de 1,00x, es decir, sin reduccion efectiva de parametros en el checkpoint serializado. El rango destacado es k=32, con 109.483.778 parametros y una precision de validacion de 91,63%, identica a la del profesor original.

Es relevante como referencia para quienes evaluan pipelines de poda y "healing" con LoRA sobre modelos transformer pequenos, aunque sus resultados de compresion son nulos y la evaluacion se declara no verificada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimension oculta 768) |
| Parametros totales | 109.483.778 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (BERT-Base soporta hasta 512 tokens en general) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch serializado (`pytorch_model.bin`), junto con `config.json`, `compression_summary.json` y ficheros de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

BERT-Base es un encoder transformer con 12 capas, 12 cabezas de atencion y 768 dimensiones ocultas, preentrenado por Google con objetivo de modelado de lenguaje enmascarado (MLM) y prediccion de siguiente frase. Sobre esta base se ha hecho fine-tuning para clasificacion binaria de sentimiento en GLUE SST-2 (conjunto de validacion de 872 muestras).

Sobre el modelo afinado se aplica `FLAPCompressor` de NeuralOps, una tecnica de poda estructurada adaptativa basada en fluctuaciones, con soporte para `LoRALinear` y `Conv1D` (transposicion y preservacion de adaptadores), restriccion opcional a proyecciones de atencion (`target_attention_only`) y validacion del error de reconstruccion de Frobenius relativo con umbral configurable (`max_error`) y fallback seguro al modulo original si se supera. El proceso evalua los rangos k=256, 128, 64 y 32 en una RTX 3090 de 24 GB; si la compresion zero-shot reduce la precision mas de un 2,0% con una reduccion superior a 1,10x, se activa un "healing" con LoRA de rango r=8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 s.

En el checkpoint publicado (k=32), el ratio de compresion fisica es 1,00x (0,0% de ahorro de parametros) y "LoRA Recovery Applied: False". Los rangos k=256 y k=128 muestran caidas severas de precision zero-shot (61,70% y 51,15% respectivamente), lo que indica que en esos rangos la poda degrada la tarea sin que se haya aplicado recuperacion efectiva.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles sobre frases cortas tipo SST-2.
- Generacion de logits por secuencia para dos clases (0 = negativo, 1 = positivo).
- Inferencia en CPU o GPU mediante PyTorch; requiere reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el `state_dict`.
- Carga mediante la API de NeuralOps Hub (`neuralops.hub.load_surgeried_model`) o manualmente con `huggingface_hub` y `transformers`.
- No dispone de tool calling, capacidades de agente, generacion de texto libre, razonamiento multi-paso, vision, audio ni modo "thinking".
- Soporte multilingue limitado al ingles; no se declaran capacidades en otros idiomas.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo emite una probabilidad por clase en una sola pasada, suficiente para clasificar grandes volumenes de texto corto con hardware modesto.
- Filtrado de feedback en encuestas: permite etiquetar respuestas abiertas como positivas o negativas para alimentar cuadros de mando, dado que el modelo se ajusta a frases de una o dos lineas similares a SST-2.
- Moderacion preliminar de menciones en redes sociales: una primera capa de tamizaje que marque contenido negativo o toxico antes de revision humana, aunque no esta entrenado especificamente para toxicidad.
- Referencia para benchmarking de compresion: sirve como base reproducible para comparar engines de poda (FLAP, Wanda, SparseGPT, entre otros) sobre un modelo pequeno y una tarea con precision conocida (91,63%).
- Docencia e investigacion en poda estructurada: el repositorio incluye `compression_summary.json` con telemetria por rango, util para reproducir experimentos y estudiar el comportamiento de la poda cuando la ratio fisica no se reduce.
- Integracion en pipelines ligeros de ML: al ser un BERT-Base de ~109 M de parametros con licencia MIT, puede desplegarse en servicios de clasificacion de baja latencia donde un modelo de mayor tamano no es viable.
- Extraccion de caracteristicas o embeddings en ingles: los estados ocultos de BERT-Base pueden reutilizarse como entrada para clasificadores posteriores o tareas de similitud semantica, aunque el checkpoint esta afinado para clasificacion binaria.

## Benchmarks y rendimiento

Resultados declarados en el model-index del autor (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| GLUE SST-2 | validation | Accuracy | 91,63% |

Evaluacion Pareto multi-rango del autor (RTX 3090, 872 muestras de validacion):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Acc zero-shot | Acc tras healing | Diferencia vs profesor (91,63%) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0%) | 61,70% | 61,70% | -29,93% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 51,15% | 51,15% | -40,48% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |

## Requisitos de hardware

- VRAM estimada: BERT-Base en FP32 ocupa aproximadamente 420-440 MB de pesos; en FP16 ronda los 200-220 MB. No se proporcionan requisitos concretos en la informacion disponible.
- GPU recomendadas: la model card indica evaluacion en NVIDIA GeForce RTX 3090 (24 GB). Por tamano, cualquier GPU con 1-2 GB libres es suficiente para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas de la gama GTX 1060 6 GB en adelante, RTX 3050/3060, RTX 4090, etc. Tambien en CPU.
- Opciones de despliegue: PyTorch con Hugging Face `transformers` y `neuralops` para reconstruccion; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/bert-comp-flap-sst2 | 109.483.778 | No disponible | 91,63% (autor, no verificado) | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | 110 M | 512 | 91,63% (linea base del autor) | Apache-2.0 | Hugging Face |
| BERT-Base fine-tuned en SST-2 (referencias habituales) | ~110 M | 512 | ~92-93% | Variable segun checkpoint | Hugging Face |

Nota: los datos de los modelos comparables proceden de la propia model card (linea base del profesor). No se ofrecen cifras de otros checkpoints en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint publicado no presenta reduccion fisica de parametros (ratio 1,00x, 0,0% de ahorro): el "modelo comprimido" tiene exactamente los mismos 109.483.778 parametros que el BERT-Base original.
- La metrica de precision (91,63%) esta declarada como no verificada en el model-index; coincide con la linea base del profesor, lo que sugiere que no se introduce mejora.
- Los rangos k=256 y k=128 muestran caidas grandes de precision (61,70% y 51,15%), lo que evidencia que el pipeline de poda no escala de forma fiable en este caso.
- Riesgo de alucinacion: al ser una tarea de clasificacion binaria, el modelo no genera texto, pero puede producir falsos positivos y negativos en frases fuera de la distribucion de SST-2 (dominio de resenas de peliculas).
- Solo soporta ingles; su rendimiento en castellano u otros idiomas no esta evaluado.
- La preparacion para produccion requiere ejecutar codigo de NeuralOps (`compress_model`) antes de cargar el `state_dict`, lo que introduce una dependencia adicional fuera de `transformers`.
- La model card muestra un `repo_id` de ejemplo como `tahamajs/bert-comp-flap-sst2`, distinto del ID de este repositorio (`Hooshaai/bert-comp-flap-sst2`), lo que puede generar confusion al adaptar los ejemplos de codigo.
- Aunque la licencia es MIT, debe revisarse la licencia de `bert-base-uncased` (Apache-2.0) y de NeuralOps para uso comercial combinado.
- El estado de mantenimiento del proyecto y de los tags (`compressor-zoo`, `lora-healing`) es bajo: 44 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hooshaai/bert-comp-flap-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion FLAPCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/flap.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
