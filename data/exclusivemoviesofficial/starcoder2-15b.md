# ExclusiveMoviesOfficial/starcoder2-15b

## Resumen

StarCoder2-15B es un modelo de lenguaje especializado en código, desarrollado por el proyecto BigCode (colaboración entre Hugging Face y ServiceNow) y publicado originalmente en 2024. Este repositorio concreto es una republicación de los pesos originales por parte de ExclusiveMoviesOfficial, sin ningún tipo de entrenamiento, ajuste fino ni modificación: los 22 archivos compartidos con el repositorio fuente son idénticos byte a byte según verificación sha256. Se trata, por tanto, de una copia espejo del modelo oficial.

El modelo resuelve el problema de la generación y completado de código en más de 600 lenguajes de programación, con un enfoque particular en tareas de fill-in-the-middle (FIM) que lo hacen adecuado para integración en editores e IDE. Cuenta con 15.957.889.024 parámetros (aproximadamente 16B) y fue entrenado sobre más de 4 billones de tokens del dataset The Stack v2, excluyendo las solicitudes de opt-out de los autores del código.

Arquitectónicamente emplea un transformer decoder-only con Grouped Query Attention, una ventana de contexto de 16.384 tokens y sliding window attention de 4.096 tokens. Es relevante ahora porque sigue siendo una referencia abierta para tareas de código con licencia permisiva condicionada (BigCode OpenRAIL-M) y porque su disponibilidad en múltiples formatos cuantizados permite desplegarlo en hardware de consumo, aunque conviene tener en cuenta que no es un modelo instruido y requiere ajuste fino para tareas conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) |
| Parámetros totales | 15.957.889.024 (~16B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (sliding window attention de 4.096 tokens) |
| Tipos de cuantización | No especificados en la información disponible; la model card menciona 8-bit y 4-bit mediante bitsandbytes |
| Idiomas soportados | 600+ lenguajes de programación; lenguajes naturales no especificados |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StarCoder2-15B es un transformer decoder-only que incorpora Grouped Query Attention para reducir el coste de memoria del KV cache, una ventana de contexto de 16.384 tokens con sliding window attention de 4.096 tokens, y un tokenizador entrenado específicamente para código. El entrenamiento se realizó con el objetivo de Fill-in-the-Middle (FIM), lo que permite al modelo completar fragmentos de código insertando texto en posiciones intermedias, no solo al final. Este objetivo es el que habilita casos de uso como autocompletado en IDE y refactorización asistida.

El modelo fue entrenado sobre más de 4 billones de tokens procedentes de The Stack v2 (más de 600 lenguajes de programación, con solicitudes de opt-out excluidas), complementado con fuentes seleccionadas como Arxiv y Wikipedia. El entrenamiento se llevó a cabo con el framework NVIDIA NeMo sobre el supercomputador NVIDIA Eos, construido con sistemas DGX H100. No se menciona en la información disponible el uso de RLHF, DPO ni ningún proceso de alineación por preferencias; de hecho, la model card indica explícitamente que no es un modelo instruido.

## Capacidades

- Generación y completado de código en más de 600 lenguajes de programación.
- Fill-in-the-middle (FIM): inserción de código en posiciones intermedias, útil para autocompletado en editores.
- Razonamiento sobre código y comprensión de repositorios (evaluado en RepoBench-v1.1).
- Generación de código para tareas de ciencia de datos y librerías (evaluado en DS-1000).
- Razonamiento matemático asistido por código (evaluado en GSM8K con enfoque PAL, program-aided language).
- Ejecución de tareas de razonamiento de código sobre entradas y salidas (evaluado en CruxEval-I).
- No soporta tool calling ni function calling de forma nativa (no es un modelo instruido).
- No soporta modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de visión ni audio.
- Capacidades multilingües en lenguajes de programación, no en lenguajes naturales.

## Casos de uso

- Autocompletado de código en IDE: el modelo puede completar fragmentos de código en la posición del cursor gracias a su objetivo de entrenamiento FIM y a su ventana de contexto de 16K tokens, integrándose en extensiones de editor mediante la API de transformers o TGI.
- Generación de tests unitarios: dado un fragmento de función, el modelo puede generar casos de prueba en el mismo lenguaje, aprovechando su entrenamiento sobre repositorios reales de GitHub.
- Documentación automática de código: puede generar docstrings y comentarios a partir de firmas de funciones y bloques de código, útil en pipelines de documentación.
- Migración y traducción entre lenguajes: permite traducir fragmentos de un lenguaje a otro (por ejemplo, Python a Java) manteniendo la lógica, aunque requiere validación posterior.
- Análisis y completado de repositorios: con 16K tokens de contexto puede procesar archivos completos o fragmentos de repositorio para tareas de completado y comprensión (RepoBench-v1.1).
- Generación de código para ciencia de datos: puede producir scripts de manipulación de datos con pandas, NumPy y librerías similares, evaluado en DS-1000.
- Base para ajuste fino especializado: al ser un modelo base no instruido, es un punto de partida habitual para fine-tuning en dominios concretos (SQL, infraestructura, lenguajes internos) mediante LoRA o ajuste completo.
- Asistencia en tareas matemáticas programáticas: mediante el enfoque PAL (program-aided language), puede generar código que resuelve problemas aritméticos, evaluado en GSM8K.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| HumanEval+ | pass@1 | 37,8 |
| HumanEval | pass@1 | 46,3 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

## Requisitos de hardware

- VRAM estimada en precisión completa (fp32): aproximadamente 64 GB (el modelo ocupa unos 63,8 GB en el repositorio).
- VRAM estimada en bfloat16: aproximadamente 32 GB (la model card reporta un footprint de 32.251,33 MB).
- VRAM estimada en 8-bit (bitsandbytes): aproximadamente 16 GB.
- VRAM estimada en 4-bit (bitsandbytes): aproximadamente 8-10 GB.
- GPU recomendadas para bf16: A100 40GB/80GB, H100 80GB, o dos RTX 4090 de 24 GB con `device_map="auto"`.
- Cabe en GPU de consumo: sí, en cuantización 4-bit u 8-bit en una RTX 3090/4090 de 24 GB; en bf16 requiere múltiples GPU o una GPU de 40 GB o superior.
- Opciones de despliegue: transformers (con accelerate para multi-GPU), bitsandbytes para cuantización, text-generation-inference (TGI, etiqueta `text-generation-inference` en el repositorio), y compatibilidad con endpoints. No se confirma soporte de llama.cpp, GGUF u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarCoder2-15B (este repo) | ~16B | 16.384 | 46,3 | bigcode-openrail-m | Hugging Face |
| StarCoder2-7B | ~7B | 16.384 | no disponible en esta ficha | bigcode-openrail-m | Hugging Face |
| StarCoder2-3B | ~3B | 16.384 | no disponible en esta ficha | bigcode-openrail-m | Hugging Face |
| CodeLlama-13B | ~13B | 16.384 | no disponible en esta ficha | Llama 2 custom | Hugging Face |

Nota: los datos de los modelos comparativos no se han verificado en la información proporcionada; solo se incluyen como referencia de categoría. No se dispone de resultados de benchmarks de los modelos alternativos en esta ficha.

## Limitaciones y advertencias

- No es un modelo instruido: las instrucciones en lenguaje natural como "escribe una función que calcule la raíz cuadrada" no funcionan bien; requiere prompts de código o ajuste fino.
- Riesgo de alucinación: puede generar APIs, funciones o librerías inexistentes, especialmente en lenguajes poco representados.
- Sesgos: al entrenarse sobre código de GitHub, puede reproducir sesgos presentes en el corpus, incluyendo código inseguro o prácticas obsoletas.
- Limitaciones de contexto: la ventana efectiva es de 16.384 tokens con sliding window de 4.096, lo que limita el razonamiento sobre repositorios muy grandes.
- Idiomas naturales: la model card no especifica soporte de lenguajes naturales; el modelo está orientado a código.
- Restricciones de licencia: BigCode OpenRAIL-M incluye cláusulas de uso restringido (uso aceptable) que deben revisarse antes de uso comercial; no es una licencia puramente permisiva.
- Repositorio espejo: este repositorio no ha sido entrenado, evaluado ni modificado por su publicador; los benchmarks son del autor original y no están verificados de forma independiente.
- Seguridad: el código generado debe revisarse antes de ejecutarse en producción; el modelo no incluye salvaguardas de alineación.

## Enlaces

- Repositorio de Hugging Face (este espejo): https://huggingface.co/ExclusiveMoviesOfficial/starcoder2-15b
- Repositorio original: https://huggingface.co/bigcode/starcoder2-15b
- Paper: https://huggingface.co/papers/2402.19173
- Proyecto BigCode: https://www.bigcode-project.org
- Repositorio GitHub de StarCoder2: https://github.com/bigcode-project/starcoder2
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Paper Grouped Query Attention: https://arxiv.org/abs/2305.13245
- Paper contexto largo: https://arxiv.org/abs/2205.14135
- Paper sliding window attention: https://arxiv.org/abs/2004.05150v2
- Paper Fill-in-the-Middle: https://arxiv.org/abs/2207.14255
- NVIDIA NeMo Framework: https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/
- NVIDIA Eos Supercomputer: https://blogs.nvidia.com/blog/eos/
- NVIDIA DGX H100: https://www.nvidia.com/en-us/data-center/dgx-h100/
