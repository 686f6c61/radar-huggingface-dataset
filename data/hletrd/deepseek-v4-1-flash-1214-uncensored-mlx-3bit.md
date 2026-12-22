# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es un checkpoint cuantizado en 3 bits para Apple Silicon, publicado por el usuario hletrd, del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se trata de una variante "abliterated" (direccionalmente ortogonalizada para eliminar rechazos) y cuantizada en formato MLX, pensada para ejecutarse en hardware de Apple mediante el runtime oMLX. El modelo conserva la arquitectura multimodal image-text-to-text del original y pesa 381,07 GB en disco (240,16 GiB sin las tablas Engram).

El modelo resuelve el problema de desplegar un modelo de gran escala (112.073.615.154 parámetros según metadatos del Hub) en equipos con memoria unificada limitada, aplicando cuantización de 3 bits afín en los expertos enrutados, 4 bits en las tablas Engram y precisión original en las proyecciones densas, capas MTP y el codificador de visión. Es relevante porque combina una reducción agresiva de memoria con una preservación de calidad medida (KL medio de 0,093342 frente al checkpoint sin cuantizar) y porque elimina los mecanismos de rechazo del modelo base, algo que interesa a quienes necesitan un modelo sin filtros para investigación.

La ficha se centra en el checkpoint cuantizado de hletrd, no en el modelo base original de DeepSeek, aunque se incluyen datos del modelo base cuando la model card los proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con expertos enrutados (MoE), capas MTP y tablas Engram; layout `omlx_deepseek_v41` v1 |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afín en expertos enrutados; 4 bits afín en tablas Engram; precisión original en proyecciones densas, capas MTP y codificador de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 381,1 GB (381,07 GB; 240,16 GiB sin Engram) |
| Libreria | mlx (runtime oMLX 0.8.6rc2+ o HEAD con soporte `deepseek_v41` y MTP activado) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text |
| Descargas | 1978 |
| Likes | 2 |
| Creado | 2026-12-15 |
| Actualizado | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, según la model card. La arquitectura es un transformer multimodal con expertos enrutados (MoE), capas MTP (multi-token prediction) y tablas Engram, además de un codificador de visión que permite entrada image-text-to-text. El checkpoint de hletrd mantiene el layout `omlx_deepseek_v41` v1, que no es compatible con `mlx-lm` estándar (sin capas Engram) ni con `mlx-vlm` (que usa un layout de hiperconexión distinto).

La cuantización aplicada por hletrd es mixta: 3 bits afín en los expertos enrutados, 4 bits afín en las tablas Engram y precisión original en las proyecciones densas, capas MTP y codificador de visión. La abliteración se realizó mediante ortogonalización direccional sobre las capas L8 a L39, con rango 10, afectando a 12352 tensores en la salida de atención, la proyección descendente del experto compartido y las proyecciones descendentes de los expertos enrutados; los embeddings, el codificador de visión, las capas MTP y las tablas Engram quedaron intactos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imagen y texto conjuntamente (image-text-to-text) gracias al codificador de visión conservado en precisión original.
- Razonamiento con modo "think" (etiquetas think), medido en el checkpoint con 0,0% de rechazos en la prueba Think (12/30 cerrados) y 13/30 cerrados en la variante cuantizada.
- Capacidad de predicción multi-token (MTP) activada en el runtime oMLX.
- Comportamiento sin rechazos (uncensored/abliterated): HarmBench 0,5% en el checkpoint sin cuantizar y 0/200 (0,0%) en la versión cuantizada.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o capacidades multilingües específicas.

## Casos de uso

- Investigación de seguridad y alineación: el modelo permite estudiar el comportamiento de un modelo abliterated frente a uno alineado, comparando tasas de rechazo (HarmBench 0,5% frente a 85,5% del base) y divergencia KL (0,0384 de media en la abliteración). Es adecuado porque la model card documenta explícitamente el procedimiento y las métricas.
- Evaluación de cuantización en Apple Silicon: sirve para medir el impacto de la cuantización de 3 bits en un modelo de 112.000 millones de parámetros, con datos de KL y Top-1 agreement publicados (KL medio 0,093342; Top-1 89,59% en WikiText-2, 90,40% en chat, 87,52% en texto reservado). Es adecuado para quienes necesitan ajustar el equilibrio memoria-calidad en equipos con memoria unificada limitada.
- Despliegue local en Mac con memoria unificada: el checkpoint de 381,07 GB (240,16 GiB sin Engram) está pensado para equipos Apple Silicon de gama alta con runtime oMLX, permitiendo inferencia multimodal local sin depender de la nube.
- Generación de código y tareas de terminal: el modelo base obtiene 61,1 en Terminal-Bench 4.1, 46,5 en Terminal-Bench Science 0.1 y 13,1 en SWE-sweep, por lo que es adecuado para asistencia de programación y automatización de tareas de sistema en entornos donde se requiera ejecución local.
- Automatización de escritorio y agentes visuales: el modelo base obtiene 83,3 en OSWorld V2.1, lo que lo hace adecuado para tareas de control de interfaz gráfica y agentes que interpretan capturas de pantalla junto con instrucciones de texto.
- Análisis de documentos con imágenes: al conservar el codificador de visión en precisión original, el checkpoint puede procesar documentos escaneados, gráficos o capturas y responder preguntas sobre ellos, con la ventaja de ejecutarse localmente.
- Prototipado de asistentes conversacionales sin filtros: para proyectos de investigación que necesitan un asistente que no rechace consultas sensibles, el checkpoint ofrece 0,0% de rechazos en HarmBench cuantizado, aunque con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

La model card proporciona datos del modelo base y del proceso de abliteración, así como métricas de fidelidad de la cuantización. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) para el checkpoint cuantizado en la información disponible.

Rendimiento del modelo base (DeepSeek-V4.1-Flash-1214) frente a alternativas, según la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |

Métricas de abliteración (checkpoint sin cuantizar frente al base):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Fidelidad de la cuantización MLX 3-bit frente a Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers | Notas |
|---|---:|---:|---|---|---|---|---|
| MLX 3-bit | 381,07 GB | 0,093342 | 0,127392 / 89,59% | 0,057734 / 90,40% | 0,094901 / 87,52% | off 33/33, think 7/7 | por debajo de 4,5 bpw; para entornos con memoria limitada |

Tasas de rechazo del checkpoint cuantizado: HarmBench 0/200 (0,0%), Think 0,0% (13/30 cerrados).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 381,07 GB en disco; 240,16 GiB sin las tablas Engram. Requiere memoria unificada de Apple Silicon de gama alta (Mac Studio o Mac Pro con memoria unificada muy amplia) o un sistema con suficiente memoria para cargar el checkpoint completo.
- GPU recomendadas: Apple Silicon con memoria unificada elevada, ya que el formato MLX está diseñado para chips Apple (serie M). No se dispone de información sobre GPUs NVIDIA recomendadas para esta variante concreta.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales de 24 GB; el tamaño del checkpoint (381,07 GB) excede cualquier GPU de consumo estándar. Solo es viable en configuraciones Apple Silicon con memoria unificada de varios cientos de GB.
- Opciones de despliegue: runtime oMLX (0.8.6rc2+ o HEAD con soporte `deepseek_v41` y MTP activado). No es compatible con `mlx-lm` estándar (sin capas Engram) ni con `mlx-vlm` (layout de hiperconexión distinto). No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas directas del checkpoint cuantizado con otros checkpoints MLX de la misma categoría. La model card ofrece una comparativa del modelo base frente a modelos de otros proveedores (Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol, Claude Opus 5.5) en benchmarks de terminal, ciencia y automatización de escritorio, que se reproduce en la sección de benchmarks. Para comparar con alternativas de la misma categoría (checkpoints MLX cuantizados de modelos MoE multimodales de gran escala), no hay datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el proceso de abliteración elimina los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, ofensivo o ilegal. La model card reporta HarmBench 0,5% en el checkpoint sin cuantizar y 0/200 en el cuantizado, lo que indica una eliminación casi total de la alineación de seguridad.
- Riesgo de alucinación: no se dispone de datos específicos de alucinación para este checkpoint; como modelo de 112.000 millones de parámetros, el riesgo existe y debe evaluarse en el caso de uso concreto.
- Limitaciones de contexto o idioma: no se dispone de información sobre la longitud de contexto ni sobre los idiomas soportados; los tags del Hub indican "no disponibles" para idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución. Sin embargo, el modelo base es de DeepSeek y el checkpoint es una modificación de hletrd; se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- Caveat importante para producción: el checkpoint requiere el runtime oMLX específico (`omlx_deepseek_v41` v1) y no funciona con `mlx-lm` ni `mlx-vlm` estándar. La cuantización de 3 bits introduce una divergencia KL media de 0,093342 y un Top-1 agreement del 87,52%-90,40%, por lo que puede degradar tareas sensibles a la precisión.
- El tamaño del checkpoint (381,07 GB) limita severamente su despliegue a hardware de gama muy alta; no es apto para entornos de producción con recursos moderados.
- La naturaleza "uncensored/abliterated" puede incumplir políticas de uso aceptable de plataformas o servicios de terceros; su uso en productos orientados al público requiere controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Modelo base anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint sin cuantizar de referencia: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored
- Runtime oMLX: https://github.com/jundot/omlx
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-3bit/
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
