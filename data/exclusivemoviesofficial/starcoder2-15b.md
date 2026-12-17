# ExclusiveMoviesOfficial/starcoder2-15b

## Resumen

StarCoder2-15B es un modelo de lenguaje de 15.957.889.024 parámetros (aproximadamente 16.000 millones) especializado en generación de código, desarrollado por el proyecto BigCode (colaboración entre Hugging Face y ServiceNow) y publicado originalmente en el repositorio `bigcode/starcoder2-15b`. La ficha analizada corresponde a una réplica de esos pesos publicada por el usuario ExclusiveMoviesOfficial, byte a byte idéntica al original según la propia model card, sin entrenamiento ni ajuste adicional por parte de ese publicador.

El modelo se entrenó sobre más de 600 lenguajes de programación procedentes de The Stack v2, con más de 4 billones de tokens, y emplea una arquitectura transformer con Grouped Query Attention, ventana de contexto de 16.384 tokens y atención de ventana deslizante de 4.096 tokens. Utiliza el objetivo Fill-in-the-Middle (FIM), lo que lo hace especialmente adecuado para autocompletado de código en entornos de desarrollo.

Su relevancia actual radica en que es una referencia abierta de tamaño medio (15B) para tareas de código, con licencia BigCode OpenRAIL-M que permite uso comercial bajo condiciones, y con resultados publicados en benchmarks como HumanEval (46,3 % pass@1), HumanEval+ (37,8 %), CruxEval-I (48,1 %), DS-1000 (33,8 %), GSM8K con PAL (65,1 %) y RepoBench-v1.1 (74,08 de similitud de edición). No es un modelo de instrucciones: está pensado para completar código, no para seguir órdenes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) y sliding window attention |
| Parametros totales | 15.957.889.024 (~16B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (ventana deslizante de 4.096 tokens) |
| Tipos de cuantizacion | int8 y 4-bit mediante bitsandbytes; bfloat16 y float16 en precisión completa; no se documentan GGUF/AWQ/GPTQ en la información disponible |
| Idiomas soportados | 600+ lenguajes de programación; lenguajes naturales no especificados (la model card menciona datos de Arxiv y Wikipedia como fuentes adicionales) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (repositorio de 63,8 GB, 22 archivos verificados por sha256) |

## Arquitectura y entrenamiento

StarCoder2-15B es un transformer decoder-only con Grouped Query Attention (GQA), que reduce el coste de memoria de la caché KV frente a la atención multi-cabeza tradicional. Soporta una ventana de contexto de 16.384 tokens con atención de ventana deslizante de 4.096 tokens, lo que permite manejar contextos largos de código manteniendo un coste computacional acotado. Se entrenó con el objetivo Fill-in-the-Middle (FIM), además de la modelización autoregresiva estándar, lo que habilita tareas de infilling de código.

El entrenamiento se realizó sobre más de 4 billones de tokens de The Stack v2 (con solicitudes de exclusión de titulares de derechos respetadas), cubriendo más de 600 lenguajes de programación, más datos seleccionados de Arxiv y Wikipedia. Se utilizó el framework NVIDIA NeMo sobre el supercomputador NVIDIA Eos, construido con sistemas DGX H100. La model card no detalla si hubo fases de RLHF o DPO; el modelo no es un modelo de instrucciones y no está alineado para seguir órdenes en lenguaje natural.

## Capacidades

- Generación y autocompletado de código en más de 600 lenguajes de programación.
- Relleno de código (Fill-in-the-Middle): completar fragmentos entre un prefijo y un sufijo, útil para editores e IDE.
- Razonamiento sobre código y resolución de problemas de programación (HumanEval, CruxEval-I, DS-1000).
- Razonamiento matemático asistido por código mediante PAL (Program-Aided Language models), con 65,1 % de precisión en GSM8K (PAL).
- Comprensión de repositorios y contexto de archivos gracias a la ventana de 16.384 tokens (RepoBench-v1.1).
- No es un modelo de instrucciones: no soporta de forma fiable tool calling, function calling ni razonamiento agéntico multi-paso sin ajuste adicional.
- Capacidades multilingües en lenguajes de programación; el soporte de lenguajes naturales no está documentado.
- Sin capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) documentadas.

## Casos de uso

- Autocompletado en IDE: integrar el modelo como backend de un plugin de editor (estilo Copilot) usando el objetivo FIM para completar código entre el prefijo y el sufijo del cursor, aprovechando la ventana de 16.384 tokens para incluir el archivo actual y archivos relacionados.
- Generación de funciones a partir de firmas y docstrings: el modelo completa implementaciones de funciones en Python, Java, C++ y otros lenguajes; adecuado para scaffolds y prototipado rápido en pipelines de desarrollo.
- Relleno de código en refactorizaciones masivas: usar FIM para insertar bloques coherentes en archivos existentes sin reescribir todo el fichero, reduciendo el riesgo de regresiones en revisiones de código.
- Asistente de documentación técnica: generar comentarios y documentación a partir del código fuente, ya que el modelo ha visto datos de Arxiv y Wikipedia además de código.
- Evaluación de repositorios y generación de parches: con 16.384 tokens de contexto puede procesar archivos completos y varios módulos, útil para tareas de RepoBench (similitud de edición de 74,08) y para proponer cambios localizados.
- Enseñanza de programación: generar ejemplos y soluciones en múltiples lenguajes para plataformas educativas, con la cautela de que no es un modelo conversacional y requiere prompts bien estructurados.
- Base para fine-tuning especializado: al ser un modelo denso de 15B con licencia OpenRAIL-M, sirve como punto de partida para ajuste con datos propios (por ejemplo, código interno de una empresa) mediante LoRA o fine-tuning completo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index de la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| HumanEval | pass@1 | 46,3 |
| HumanEval+ | pass@1 | 37,8 |
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32,25 GB en precisión completa (bfloat16/float16), según el footprint de memoria reportado en la model card (32.251,33 MB).
- Con cuantización int8 (bitsandbytes): aproximadamente 16 GB de VRAM.
- Con cuantización 4-bit (bitsandbytes): aproximadamente 8-10 GB de VRAM.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, o varias GPU consumer en paralelo con `device_map="auto"` y accelerate.
- En GPU consumer: cabe en una RTX 4090 (24 GB) en int8 o 4-bit; en bfloat16 requiere al menos dos GPU de 24 GB o una GPU profesional de 40 GB o más.
- Opciones de despliegue: transformers (con accelerate para multi-GPU), bitsandbytes para cuantización, text-generation-inference (TGI), endpoints compatibles según los tags del Hub. No se documenta soporte GGUF/llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados en la información proporcionada. Como referencia de categoría, el propio StarCoder2-15B compite con otros modelos de código de tamaño similar (por ejemplo, CodeLlama-13B o Qwen2.5-Coder-14B), pero no se han incluido en esta información sus especificaciones ni resultados, por lo que no se ofrece una tabla comparativa con cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| StarCoder2-15B (esta ficha) | ~16B | 16.384 | bigcode-openrail-m | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de instrucciones: las órdenes en lenguaje natural como "escribe una función que calcule la raíz cuadrada" no funcionan bien; requiere prompts en formato de código o fine-tuning de instrucciones.
- Riesgo de alucinación de APIs, funciones y librerías inexistentes, especialmente en lenguajes poco representados en The Stack v2.
- Sesgos heredados del código de GitHub: posible reproducción de código con vulnerabilidades, licencias incompatibles o malas prácticas.
- La ventana de contexto efectiva está limitada por la atención de ventana deslizante de 4.096 tokens, aunque el contexto total sea de 16.384.
- Restricciones de licencia: bigcode-openrail-m impone condiciones de uso (uso comercial permitido con obligaciones de atribución y restricciones de uso responsable); conviene revisar el texto completo antes de producción.
- Esta ficha corresponde a una réplica publicada por ExclusiveMoviesOfficial, no al repositorio oficial; aunque los pesos son byte a byte idénticos según la model card, la trazabilidad y el soporte dependen del repositorio original `bigcode/starcoder2-15b`.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse su funcionamiento en flujos agénticos sin validación previa.
- El soporte de lenguajes naturales no está documentado; el modelo está orientado a código.

## Enlaces

- Repositorio analizado: https://huggingface.co/ExclusiveMoviesOfficial/starcoder2-15b
- Repositorio oficial: https://huggingface.co/bigcode/starcoder2-15b
- Paper: https://huggingface.co/papers/2402.19173
- Proyecto BigCode: https://www.bigcode-project.org
- Repositorio GitHub de StarCoder2: https://github.com/bigcode-project/starcoder2
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Paper GQA: https://arxiv.org/abs/2305.13245
- Paper de contexto largo: https://arxiv.org/abs/2205.14135
- Paper de sliding window attention: https://arxiv.org/abs/2004.05150v2
- Paper Fill-in-the-Middle: https://arxiv.org/abs/2207.14255
- NVIDIA NeMo Framework: https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/
- NVIDIA Eos Supercomputer: https://blogs.nvidia.com/blog/eos/
- NVIDIA DGX H100: https://www.nvidia.com/en-us/data-center/dgx-h100/
