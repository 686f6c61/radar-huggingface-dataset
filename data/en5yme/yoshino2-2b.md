# en5yme/Yoshino2-2B

## Resumen

Yoshino2 2B es un ajuste fino (fine-tune) del modelo Qwen3.5 2B de Alibaba Cloud, desarrollado por el autor independiente en5yme. El objetivo declarado es mejorar la capacidad de razonamiento del modelo base y trasladar parte de la "inteligencia" de modelos de mayor escala a modelos ligeros aptos para despliegue en el borde (edge). Para ello se ha aplicado destilación de conocimiento desde Nemotron 3.5 Lightning 30B A3B, un modelo MoE de 30B parametros totales con 3B activos.

El modelo cuenta con 2.274.069.824 parametros en formato safetensors, lo que lo situa en la categoria de modelos pequenos (2B). El repositorio ocupa 4,6 GB. Se distribuye bajo licencia MIT, aunque el autor aclara que al derivar de Qwen3.5 2B conserva la licencia Apache 2.0 del modelo base, incluida en el fichero BASE_LICENSE del repositorio.

La relevancia de este modelo es experimental: se trata de una prueba de concepto de destilacion de razonamiento sobre una arquitectura compacta, no de un modelo listo para produccion. El propio autor lo describe como un experimento a pequena escala destinado a uso personal y experimental. Existe una version GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5 2B) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA durante entrenamiento; version GGUF disponible en repositorio aparte (tipos concretos no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT declarada; conserva Apache 2.0 del modelo base Qwen3.5 2B |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5 2B, un transformer decoder-only de 2.274 millones de parametros. El ajuste se realizo mediante SFT (supervised fine-tuning) con Unsloth sobre un dataset sintetico de 10.817 pares pregunta/respuesta (aproximadamente 135 MB), generado con un mecanismo de auto-prompt y un framework de destilacion propio del autor. El dataset incluye tanto muestras de un solo paso (one shot) como muestras de contexto profundo con 4 prompts encadenados. El entrenamiento consistio en 3 epocas de QLoRA.

La innovacion principal es la destilacion del estilo de razonamiento y respuesta de Nemotron 3.5 Lightning 30B A3B (un MoE de 30B totales y 3B activos) hacia la arquitectura de Qwen3.5 2B. Segun el autor, el modelo resultante ha adoptado el estilo de razonamiento del profesor. No se especifican en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general en multiples dominios, con estilo de razonamiento destilado del modelo profesor.
- Razonamiento multi-paso orientado a tareas experimentales.
- Capacidad de respuesta en contexto profundo (entrenado con muestras de 4 prompts encadenados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion en destilacion de razonamiento: sirve como referencia para investigadores que quieran replicar el proceso de destilar un modelo MoE grande (Nemotron 3.5 Lightning 30B A3B) hacia un modelo denso de 2B mediante QLoRA y datasets sinteticos.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 2B en safetensors (4,6 GB), puede cargarse en GPUs de consumo para validar ideas de razonamiento antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de fine-tuning: util para medir el impacto de 3 epocas de QLoRA con Unsloth sobre un modelo base Qwen3.5 2B usando benchmarks ligeros (tinyArc, tinyHellaswag, tinyMMLU, tinyTruthfulQA).
- Educacion y demos de razonamiento: adecuado para talleres o articulos que ilustren como un modelo pequeno puede adoptar estilos de razonamiento de un profesor de mayor escala, sin pretension de calidad de produccion.
- Despliegue en el borde con cuantizacion GGUF: la version GGUF permite probar inferencia en CPU o GPUs modestas para tareas de generacion de texto en ingles no criticas.
- Base para futuros fine-tunes: al estar bajo licencia MIT/Apache 2.0, puede servir como punto de partida para ajustes especificos en ingles dentro de proyectos personales o de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (metricas tiny*):

| Tarea | Metrica | Yoshino2 2B | Qwen3.5 2B |
|---|---|---|---|
| tinyArc | acc_norm | 0.5726 | 0.5684 |
| tinyHellaswag | acc_norm | 0.6552 | 0.6294 |
| tinyMMLU | acc_norm | 0.6063 | 0.5468 |
| tinyTruthfulQA | acc | 0.4797 | 0.4356 |

Las mejoras son moderadas y se miden sobre benchmarks ligeros (tiny*), no sobre las versiones completas de ARC, HellaSwag, MMLU o TruthfulQA. No se han publicado resultados en benchmarks estandar completos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no disponible).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,3-3 GB; en 4 bits: alrededor de 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090) para fp16; GPUs de datacenter (A100, H100) no necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas en fp16, y en GPUs con 4-6 GB usando cuantizacion GGUF.
- Opciones de despliegue: transformers (safetensors), llama.cpp / Ollama mediante la version GGUF; vLLM y TGI no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yoshino2 2B | 2,27B | no disponible | MIT (Apache 2.0 del base) | Hugging Face (safetensors + GGUF) | Fine-tune por destilacion de Nemotron 3.5 Lightning 30B A3B |
| Qwen3.5 2B | 2B (aprox.) | no disponible | Apache 2.0 | Hugging Face | Modelo base; Yoshino2 mejora ligeramente en benchmarks tiny* |
| Nemotron 3.5 Lightning 30B A3B | 30B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Modelo profesor usado para generar el dataset sintetico |

No se dispone de datos de rendimiento en benchmarks estandar para establecer una comparacion cuantitativa mas alla de los resultados tiny* frente al modelo base.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no es un modelo frontera listo para produccion: es un experimento a pequena escala para uso experimental y personal.
- Solo soporta ingles segun los metadatos; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion inherente a modelos de 2B y a la destilacion de un dataset sintetico de 10.817 pares, sin verificacion humana documentada.
- Posibles sesgos heredados del modelo base Qwen3.5 2B y del modelo profesor Nemotron 3.5 Lightning 30B A3B, no evaluados en la informacion disponible.
- Longitud de contexto no documentada; el entrenamiento incluyo muestras de contexto profundo (4 prompts) pero no se especifica la ventana maxima.
- Licencia: aunque la model card declara MIT, el autor reconoce que el modelo conserva la licencia Apache 2.0 del base Qwen3.5 2B; conviene revisar el fichero BASE_LICENSE antes de uso comercial.
- Las mejoras en benchmarks se limitan a variantes tiny* y son de magnitud moderada (por ejemplo, +0,0595 en tinyMMLU), por lo que no debe extrapolarse un salto de calidad general.
- Sin datos publicados sobre tool calling, agentes o despliegue en vLLM/TGI, lo que limita su uso en pipelines de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/en5yme/Yoshino2-2B
- Version GGUF: https://huggingface.co/en5yme/Yoshino2-2B-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
