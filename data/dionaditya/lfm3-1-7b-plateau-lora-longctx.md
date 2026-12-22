# dionaditya/lfm3-1.7b-plateau-lora-longctx

## Resumen

`dionaditya/lfm3-1.7b-plateau-lora-longctx` es un adaptador LoRA más una rama recurrente "plateau" injertada sobre el modelo base `summerAIO/Diffusion-LFM3-1.7B-pre` (familia LFM3, arquitectura Lfm3ForCausalLM con 1.899,9 millones de parámetros). El adaptador se entrenó con contexto de 4096 tokens sobre una mezcla de datos de código, cadena de pensamiento y escritura creativa de formato largo, con el objetivo de ampliar la ventana efectiva de contexto y mejorar la generación creativa y de código.

La propuesta técnica más destacable es el injerto de un mezclador recurrente con compuerta "plateau" sobre las 13 capas de convolución corta del modelo base, implementado con un scan de Triton en forward y backward que reduce el coste de la recurrencia secuencial y permite entrenar en una única NVIDIA V100 SXM2 de 16 GB a 1770 tokens por segundo con secuencias de 4096 tokens.

Es relevante ahora porque demuestra una ruta de bajo coste (una GPU de 16 GB, 400 pasos, 177,21 M de parámetros entrenables) para extender el contexto de un modelo de ~1,9B mediante adaptadores PEFT combinados con módulos recurrentes, un patrón cada vez más habitual frente al reentrenamiento completo. El repositorio tiene 16 descargas y 0 likes, y se publicó el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (modelo base) con 13 capas de convolución corta sustituidas por un mezclador recurrente con compuerta plateau; adaptador LoRA sobre q/k/v/o_proj y w1/w2/w3 |
| Parametros totales | 1.899,9 M en el modelo base; 177,21 M entrenables en el adaptador y la rama plateau |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; `plateau_state.pt` en fp32; inferencia de referencia en fp16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (adaptador LoRA) + `plateau_state.pt` (PyTorch, fp32) |
| Libreria | peft |
| Tamano del repositorio | 0,7 GB |
| Modelo base | summerAIO/Diffusion-LFM3-1.7B-pre |

## Arquitectura y entrenamiento

El modelo base es un Lfm3ForCausalLM de 1.899,9 M de parámetros con 13 capas de convolución corta. Sobre esas capas se injerta una rama recurrente con compuerta plateau: un scan secuencial sobre tokens que actúa como mezclador de contexto largo. El adaptador LoRA usa rango r=16 y alpha=32 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj` y las capas `w1`, `w2`, `w3`, mientras que la rama plateau se entrena en fp32 completo. En total, 177,21 M de parámetros entrenables: 13,6 M de LoRA más aproximadamente 163,6 M de `plateau_proj` y `h_scale`.

El entrenamiento se realizó en una NVIDIA V100 SXM2 de 16 GB, con secuencias empaquetadas de 4096 tokens, gradient checkpointing, batch 1 con acumulación de gradiente de 8, optimizador AdamW con learning rate 2e-4, schedule coseno, 20 pasos de warmup y clipping de gradiente de 1,0, durante 400 pasos. Los datos son 13.098 ejemplos convertidos en 8.350 secuencias empaquetadas: una mezcla original de 18 conjuntos de código y cadena de pensamiento, más adiciones de formato largo como `zai-org/LongWriter-6k` y `euclaise/writingprompts`. El conjunto de roleplay multiturno `agentlans/combined-roleplay` se omitió por falta del códec zstd, y 17 de los conjuntos se convirtieron correctamente (fallaron dos repositorios `angrygiraffe/` y `commitpackft` con la versión actual de `datasets`).

La innovación técnica principal es la implementación en Triton del scan forward y backward de la recurrencia (`code/lfm3_plateau_graft.py`), que reproduce los gradientes de la referencia en Python con un error menor que 1e-6 y reduce el coste de la recurrencia, que en el bucle de referencia consumía aproximadamente el 99% del tiempo de reloj (11,7 s de forward y 31,3 s de backward por microbatche de 2048 tokens). El resultado es un throughput de entrenamiento de 1770 tokens por segundo a secuencia 4096 y un pico de VRAM de 14,4 GB de 16 GB. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con contexto de hasta 4096 tokens.
- Escritura creativa de formato largo: el modelo se entrenó con instrucciones de escritura extensa (`LongWriter-6k`) y relatos cortos (`writingprompts`).
- Generación de código, al partir de una mezcla de 18 conjuntos de código y cadena de pensamiento.
- Razonamiento de tipo cadena de pensamiento, presente en la mezcla de datos de entrenamiento.
- Plantilla de chat incluida (`chat_template.jinja`) con roles de usuario y asistente.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Generación de ficción y narrativa larga: el adaptador se entrenó específicamente con `LongWriter-6k` y `writingprompts`, de modo que puede producir aperturas de novelas, capítulos o relatos coherentes a lo largo de varios miles de tokens sin perder el hilo argumental, aprovechando la ventana de 4096 tokens.
- Asistencia a la escritura de guiones y diálogos: la plantilla de chat y el entrenamiento con datos de escritura creativa permiten mantener el registro de un personaje a lo largo de una conversación multi-turno, útil para borradores de guion o desarrollo de personajes.
- Generación de código en proyectos pequeños: al haberse entrenado sobre conjuntos de código y cadena de pensamiento, puede completar funciones, explicar fragmentos o proponer refactorizaciones en un contexto de hasta 4096 tokens, suficiente para archivos de tamaño moderado.
- Prototipado de asistentes conversacionales en inglés: el modelo cabe en una GPU de consumo de 16 GB en fp16 y ofrece una plantilla de chat lista para usar, lo que permite montar un asistente de demostración sin infraestructura de gran escala.
- Investigación sobre extensión de contexto con PEFT: el repositorio incluye el código de entrenamiento y el injerto (`code/`), por lo que sirve como referencia reproducible para experimentar con mezcladores recurrentes sobre capas convolucionales en modelos de ~2B.
- Evaluación de técnicas de scan eficiente en Triton: la implementación del scan forward/backward con error menor que 1e-6 frente a la referencia en Python es reutilizable para otros modelos que requieran recurrencias secuenciales sobre tokens.
- Generación de texto con restricciones de memoria: el adaptador pesa 0,7 GB y la rama plateau unos 655 MB en fp32, por lo que puede cargarse junto al modelo base en entornos con VRAM limitada usando fp16 y el fallback a CPU que documenta la model card.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son métricas de entrenamiento, no benchmarks de evaluación estándar:

| Metrica | Valor |
|---|---|
| Pérdida de validación final | 0,9026 |
| Último paso | 400/400 |
| Última pérdida registrada | 0,8453 |
| Throughput de entrenamiento | 1770 tok/s |
| VRAM pico | 14,4 GB de 16 GB |
| Última línea de log | `step 400/400 loss=0.8453 lr=0.00e+00 hold=0.982 h_scale=0.073 tok/s=1770 peak=14.4GB` |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.899,9 M de parámetros; en fp16 ocupa aproximadamente 3,8 GB, más el adaptador LoRA (13,6 M de parámetros, unos 27 MB en fp16) y la rama plateau en fp32 (aproximadamente 655 MB). En total, alrededor de 4,5 GB de pesos, más la caché KV para 4096 tokens.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA V100 SXM2 de 16 GB con un pico de 14,4 GB. Para inferencia, cualquier GPU con 8 GB o más de VRAM es suficiente en fp16.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores). La model card menciona un fallback compatible con CPU.
- Opciones de despliegue: la carga de referencia usa `transformers` con `AutoModelForCausalLM`, `peft.PeftModel`, `graft_plateau` y `load_plateau_state` desde `lfm3_plateau_graft`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la dependencia de `graft_plateau` y de `plateau_state.pt` complica el uso con servidores de inferencia estándar.
- Latencia y throughput estimados: no se publican métricas de inferencia. Solo se conoce el throughput de entrenamiento de 1770 tok/s en V100 SXM2 16 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparación se limita a características estructurales frente a alternativas de tamaño comparable de la familia LFM y adaptadores LoRA de contexto largo.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dionaditya/lfm3-1.7b-plateau-lora-longctx | 1.899,9 M (base) + 177,21 M entrenables | 4096 | lfm-open-license-v1.0 | safetensors + plateau_state.pt | Adaptador LoRA con rama recurrente plateau; solo inglés |
| summerAIO/Diffusion-LFM3-1.7B-pre (modelo base) | 1.899,9 M | no disponible | no disponible | no disponible | Modelo base sobre el que se injerta el adaptador |
| Adaptadores LoRA de contexto largo sobre modelos de ~2B | variable | variable | variable | safetensors | No se dispone de datos concretos en la información proporcionada |

No hay información suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El adaptador no funciona de forma aislada: la model card advierte explícitamente de que cargarlo sin `graft_plateau` y `plateau_state.pt` elimina el mezclador recurrente y cambia el modelo. Cualquier despliegue debe incluir ambos pasos.
- Solo soporta inglés (`en`); no hay datos de capacidades multilingües.
- La longitud de contexto documentada es de 4096 tokens, correspondiente al entrenamiento; no se garantiza un comportamiento correcto más allá de esa ventana.
- La licencia es `lfm-open-license-v1.0`, etiquetada como `other` en Hugging Face; las condiciones de uso comercial no están detalladas en la información disponible y deben revisarse antes de producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de conocimiento, por lo que no hay evidencia cuantitativa sobre la tasa de alucinación.
- Sesgos conocidos: no se documentan análisis de sesgo en la model card.
- El entrenamiento se realizó con solo 400 pasos y una pérdida de validación final de 0,9026; no hay datos de convergencia más allá de ese punto.
- Dos repositorios de datos (`angrygiraffe/`) y `commitpackft` fallaron en la conversión, y `agentlans/combined-roleplay` se omitió por falta del códec zstd, por lo que las capacidades de roleplay multiturno no están cubiertas en este adaptador.
- El repositorio tiene 16 descargas y 0 likes, sin pipeline declarado; no hay evidencia de validación por parte de la comunidad.
- La inferencia depende de código personalizado (`code/lfm3_plateau_graft.py`) con un scan en Triton, lo que añade una dependencia no estándar y posiblemente específica de GPU NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/dionaditya/lfm3-1.7b-plateau-lora-longctx
- Modelo base: https://huggingface.co/summerAIO/Diffusion-LFM3-1.7B-pre
- Demo en vivo: https://lfm3.qilion.web.id
- Conjunto de datos LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Conjunto de datos writingprompts: https://huggingface.co/datasets/euclaise/writingprompts
- Conjunto de datos combined-roleplay: https://huggingface.co/datasets/agentlans/combined-roleplay
