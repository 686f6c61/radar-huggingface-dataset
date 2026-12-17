# adrianrob/qwen3-200m-muon

## Resumen

Qwen3-200M (Muon Polar Express) es un modelo de lenguaje de 232,4 millones de parametros (~200M nominales) desarrollado por el usuario adrianrob, que consiste en un checkpoint de Qwen3 preentrenado desde cero con el optimizador Muon en su variante Polar Express. El entrenamiento se realizo sobre el dataset FineWeb-Edu 350BT durante 80 tokens por parametro (TPP), lo que equivale a aproximadamente 18.600 millones de tokens vistos, con una longitud de secuencia de 512 y un schedule WSD (warmup-stable-decay) con un 30% de fraccion de decaimiento.

El modelo es relevante como experimento de investigacion sobre optimizadores alternativos a AdamW en el regimen de modelos pequenos: la model card reporta mejoras de +1,30% en exactitud macro two-shot y +1,39% en exactitud normalizada frente a una linea base de 200M entrenada con AdamW sobre las mismas tareas de evaluacion MARS-M. No es un modelo orientado a produccion, sino una referencia reproducible para estudiar el impacto de Muon en el preentrenamiento de transformers tipo Qwen3.

El checkpoint se distribuye en formato Megatron-LM crudo (`model.safetensors`, `optimizer.pt`, `training_state.json`, estados RNG por rango) junto con el tokenizador `HuggingFaceTB/cosmo2-tokenizer`, lo que implica que su carga directa en frameworks de inferencia estandar requiere conversion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (configuracion Megatron-LM / llama-train) |
| Parametros totales | 232.430.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 (longitud de secuencia de entrenamiento; longitud maxima nativa no disponible) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, corpus predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM crudo, sin conversion a Hugging Face Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con la configuracion de Qwen3, implementado en Megatron-LM (o la herramienta `llama-train` del autor) y con 232.430.848 parametros totales. No se dispone de detalle sobre numero de capas, dimensiones de atencion, cabezas o si emplea atencion con RoPE, QK-norm u otras modificaciones propias de la familia Qwen3; esos datos no estan publicados en la informacion disponible.

El preentrenamiento se realizo sobre FineWeb-Edu 350BT durante 80 tokens por parametro, con `sequence_length=512`, `total_batch_size=2048` y un schedule WSD con 30% de fraccion de decaimiento. El optimizador es Muon en su variante Polar Express (`muon_polar`), con `lr=0.005084`, `momentum=0.9422` y `weight_decay=0.075`. La innovacion principal es precisamente el uso de Muon (ortogonalizacion de actualizaciones mediante iteracion de Newton-Schulz en su forma Polar Express) en lugar de AdamW, con una linea base de 200M entrenada con AdamW como control. No se menciona RLHF, DPO ni ningun tipo de ajuste por preferencias: es un modelo exclusivamente preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles, condicionada por el corpus FineWeb-Edu (contenido educativo y web filtrado).
- Razonamiento y respuesta a preguntas de opcion multiple evaluadas en el benchmark MARS-M (tareas de dos-shot y normalizadas).
- Capacidad de modelado de lenguaje general: la perdida de validacion en FineWeb-Edu es 2,7133.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidades multilingues no documentadas; el entrenamiento sobre FineWeb-Edu sugiere dominio casi exclusivo del ingles.
- No dispone de modo thinking, vision, audio ni otras modalidades.
- No dispone de plantilla de chat ni ajuste instructivo: es un modelo base.

## Casos de uso

- Investigacion sobre optimizadores: reproducir el experimento Muon Polar Express frente a AdamW en un regimen de 200M parametros y 80 TPP, usando el checkpoint y los estados de entrenamiento incluidos (`optimizer.pt`, `training_state.json`, `rng_state_rank*.json`) para continuar o auditar el entrenamiento.
- Estudio de escalado de tokens por parametro: el modelo sirve como punto de referencia a 80 TPP sobre FineWeb-Edu para comparar curvas de perdida con otros regimenes (por ejemplo, 20 TPP o 160 TPP) en modelos de la misma familia Qwen3.
- Evaluacion de tecnicas de ortogonalizacion de gradientes: al incluir la linea base AdamW en la model card, permite medir el efecto de Muon en tareas de opcion multiple (MARS-M) y en perdida de validacion.
- Fine-tuning academico de bajo coste: con 232M parametros cabe en una unica GPU consumer, lo que lo hace adecuado para experimentos de ajuste supervisado o LoRA sobre tareas especificas de dominio en ingles.
- Generacion de texto de bajo coste en entornos de laboratorio: util como modelo de juguete para validar pipelines de inferencia (conversion a Hugging Face, exportacion a GGUF) antes de escalar a modelos mayores.
- Analisis de datos de preentrenamiento: comparar el comportamiento del modelo sobre subconjuntos de FineWeb-Edu para estudiar que tipo de contenido educativo memoriza o modela mejor a esta escala.

## Benchmarks y rendimiento

| Metrica | Valor | Diferencia vs 200M AdamW |
|---|---:|---:|
| FineWeb-Edu Validation Loss (T80) | 2,7133 | no disponible |
| MARS-M 8-Task Two-Shot Macro Accuracy | 48,41% | +1,30% |
| MARS-M 6-Task Normalized Accuracy | 54,24% | +1,39% |
| MARS-M 8-Task Mean Choice NLL | 4,6850 | -0,0796 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,5 GB para los pesos (232,4M parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, menos de 2 GB en cualquier GPU moderna.
- VRAM estimada en cuantizacion de 8 bits: ~0,25 GB de pesos; en 4 bits: ~0,12 GB de pesos (requiere conversion previa a GGUF, no incluida en el repo).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos 8 anos, e incluso en CPU.
- Opciones de despliegue: el checkpoint es Megatron-LM crudo, por lo que requiere conversion a Hugging Face Transformers antes de usar vLLM, TGI, llama.cpp u Ollama. No se documenta ningun script de conversion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Qwen3-200M Muon (este) | 232,4M | 512 (entrenamiento) | Apache 2.0 | Hugging Face, checkpoint Megatron crudo | Preentrenado con Muon Polar Express sobre FineWeb-Edu 80 TPP |
| Qwen3-200M AdamW (linea base del autor) | ~200M | 512 | no disponible | no disponible publicamente | Referencia de comparacion en la model card; +1,30% macro accuracy a favor de Muon |
| Modelos tipo GPT-2 small / Pythia-160M | 124M-160M | 1024-2048 | MIT / Apache 2.0 | Hugging Face, formato Transformers | Arquitecturas y datos distintos; no comparables directamente en benchmarks |

No se dispone de datos de benchmarks cruzados con alternativas publicas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene conversaciones de forma fiable; requiere fine-tuning para tareas de dialogo.
- Entrenado exclusivamente sobre FineWeb-Edu: sesgo hacia contenido web educativo en ingles; el rendimiento en otros dominios o idiomas no esta caracterizado.
- Longitud de contexto de entrenamiento de solo 512 tokens: el modelo no ha visto secuencias mas largas y su extrapolacion a contextos mayores no esta validada.
- Riesgo de alucinacion propio de un modelo de 232M parametros preentrenado sin RLHF: puede generar texto plausible pero factualmente incorrecto.
- Formato de checkpoint no estandar: la carga en frameworks de inferencia populares exige conversion desde Megatron-LM a Hugging Face Transformers, y no se documenta el procedimiento.
- El repositorio incluye `optimizer.pt` y estados RNG, lo que eleva el tamano a 2,5 GB; no son necesarios para inferencia pero si para reanudar el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin garantias de calidad, su uso en produccion no esta recomendado sin evaluacion previa.
- El modelo tiene 41 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria ni soporte documentado.
- No se especifican hiperparametros de arquitectura (capas, cabezas, dimension) en la informacion disponible, lo que dificulta la reproduccion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-200m-muon
- Tokenizador utilizado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
