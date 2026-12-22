# hugo74130/Qwen4-35B-A3B-Uncensored-miFP4v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-miFP4v2-GGUF es una cuantizacion comunitaria en formato miFP4 v2 (4,25 bits por peso) del modelo Qwen4-35B-A3B en su variante "Uncensored-Heretic-v3", un derivado al que se le han eliminado la mayoria de los rechazos mediante tecnicas de abliteration. El modelo original es un transformer de mezcla de expertos (MoE) de Qwen con 56.376.690.561 parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), disenado para generacion de texto conversacional.

El trabajo lo firma el usuario hugo74130 y esta optimizado especificamente para la tarjeta AMD Instinct MI50 de 32 GB (arquitectura gfx906), aunque tambien funciona en NVIDIA CUDA y CPU. La cuantizacion combina imatrix y correccion de errores GPTQ sobre los expertos enrutados, mantiene atencion, experto compartido, embeddings y capa de salida en Q8_0, y anade una tabla de n-gramas en FP8 de 19,5 GB que puede residir en RAM del sistema. Incluye la capa MTP para decodificacion especulativa y no incorpora vision: es un modelo solo de texto.

Su relevancia radica en que permite ejecutar un MoE de 56 mil millones de parametros en una GPU de 32 GB con velocidades de 54-65 tokens por segundo, algo poco habitual en hardware de gama profesional antigua, a costa de requerir parches propios sobre llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con capa MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.561 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | miFP4 v2 (4,25 bits/peso) en expertos enrutados con imatrix + GPTQ; Q8_0 en atencion, experto compartido, embeddings y salida; F32 en router y normas; FP8 en tabla de n-gramas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante propietaria miFP4 v2, requiere parches) |
| Tamano del repositorio | 41,2 GB (19,5 GB corresponden a la tabla de n-gramas) |
| Modelo base | OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 |
| Modelo original | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de Qwen con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La variante Heretic v3 modifica unicamente 44 tensores del modelo original: las proyecciones de salida de atencion y las proyecciones descendentes del experto compartido de las capas 18 a 39, sin tocar los expertos enrutados. Esta modificacion es la que elimina la mayoria de los rechazos del modelo.

La cuantizacion de hugo74130 reutiliza la receta miFP4 v2 + GPTQ del cuant estandar y sustituye esos 44 tensores por versiones cuantizadas directamente desde los pesos BF16 de Heretic v3 a Q8_0. El resto de tensores es identico al cuant estandar; como verificacion, el mismo procedimiento aplicado a los pesos originales de Qwen reproduce byte a byte los 44 tensores del cuant estandar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo, segun los benchmarks reportados por el autor de Heretic v3 (HumanEval pass@1 de 92,48%).
- Conocimiento general medido con MMLU (81,51% en Heretic v3).
- Decodificacion especulativa mediante la capa MTP incluida en el archivo, con `--spec-type draft-mtp`.
- Ejecucion con mezcla de expertos repartidos entre GPU y CPU (`--n-cpu-moe`).
- Comportamiento "uncensored": se han eliminado la mayoria de los rechazos, lo que amplia el rango de respuestas pero elimina salvaguardas.
- No incluye vision: es un modelo solo de texto.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el Qwen4-35B-A3B original, ya que Heretic v3 reduce los rechazos de 206 a 2 sobre 208 prompts daninos.
- Generacion de codigo en local: con un HumanEval pass@1 de 92,48% en Heretic v3, puede usarse como asistente de programacion en estaciones de trabajo con una MI50 de 32 GB a 54-65 tokens por segundo.
- Despliegue en hardware AMD antiguo: es una de las pocas opciones para ejecutar un MoE de 56 mil millones de parametros en una Instinct MI50 (gfx906) mediante los parches HIP incluidos.
- Prototipado de chatbots sin filtros: util para experimentar con personajes o dominios donde los rechazos del modelo base resultan limitantes, siempre con salvaguardas propias antes de exponerlo a usuarios finales.
- Evaluacion de cuantizaciones: el repositorio documenta KLD de 0,0405 frente a los pesos FP8 originales, lo que lo convierte en referencia para medir el impacto de miFP4 v2 + GPTQ.
- Generacion de texto por lotes en CPU+GPU: con `--n-cpu-moe` los expertos pueden residir en RAM y la tabla de n-gramas (19,5 GB) tambien puede quedarse en memoria del sistema, permitiendo ejecucion en tarjetas de 12 GB como la RTX 5070 a 59 tokens por segundo.
- Servidor de inferencia local: `llama-server` con `--jinja` y `-np 1` permite exponer el modelo como endpoint compatible con la API de chat.

## Benchmarks y rendimiento

El autor del cuant indica que este archivo concreto solo se ha probado a mano en chat, sin medir tasa de rechazos, KLD ni benchmarks. Los datos disponibles provienen del autor de Heretic v3 (sobre su cuant UD-Q4_K_XL) y del cuant estandar miFP4 v2 + GPTQ:

| Metrica | Original | Heretic v3 |
|---|---:|---:|
| Rechazos en 208 prompts daninos | 206 | 2 |
| MMLU | 81,58% | 81,51% |
| HumanEval pass@1 | 90,04% | 92,48% |

KLD medio del cuant estandar miFP4 v2 + GPTQ frente a los pesos FP8 originales: 0,0405.

Rendimiento medido sobre el cuant estandar (mismo tamano y tipos de tensor):

| Hardware | Configuracion | Velocidad |
|---|---|---:|
| 1x MI50 32 GB | sin decodificacion especulativa | 54 t/s |
| 1x MI50 32 GB | MTP, 1 token de borrador | 65 t/s |
| RTX 5070 12 GB + EPYC 7302 | algunos expertos en CPU | 59 t/s |

## Requisitos de hardware

- VRAM estimada: en una tarjeta de 32 GB cabe todo excepto la tabla de n-gramas (19,5 GB), que puede residir en RAM del sistema. En tarjetas menores se usa `--n-cpu-moe 99` para mantener los expertos en RAM y se reduce el numero hasta llenar la VRAM.
- GPU recomendadas: AMD Instinct MI50 32 GB (objetivo principal, gfx906 con ROCm); NVIDIA con CUDA (RTX 5070 12 GB probada con expertos en CPU).
- Cabe en GPU de consumo: si, en una RTX 5070 de 12 GB con parte de los expertos en CPU, a 59 t/s.
- Opciones de despliegue: llama.cpp parcheado en el commit `80d05b1e6` con los parches `0002-mifp4-type.patch`, `0003-mifp4v2-aligned.patch` y, opcionalmente, `0009-mifp4v2-cpu-avx2.patch`; backend `llama-server`. No carga en llama.cpp estandar ni en aplicaciones construidas sobre el.
- Backends soportados: CUDA, HIP y CPU. Vulkan, Metal y SYCL no estan soportados.
- Latencia y throughput: 54 t/s sin decodificacion especulativa y 65 t/s con MTP (1 token de borrador) en una MI50 32 GB; 59 t/s en RTX 5070 12 GB con expertos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-miFP4v2-GGUF (este) | 56,4B totales, ~3B activos | No disponible | MMLU 81,51%, HumanEval 92,48% (heredados de Heretic v3) | Apache 2.0 | GGUF miFP4 v2, requiere parches |
| Qwen4-35B-A3B-miFP4v2-GGUF (cuant estandar) | 56,4B totales, ~3B activos | No disponible | KLD 0,0405 frente a FP8 | Apache 2.0 | GGUF miFP4 v2, requiere parches |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 | 56,4B totales, ~3B activos | No disponible | MMLU 81,51%, HumanEval 92,48% | Apache 2.0 | BF16 y cuantizaciones UD-Q4_K_XL |
| Qwen4-35B-A3B (original) | 56,4B totales, ~3B activos | No disponible | MMLU 81,58%, HumanEval 90,04% | Apache 2.0 | Pesos originales de Qwen |

## Limitaciones y advertencias

- Se han eliminado la mayoria de los rechazos: el modelo puede producir contenido danino, falso u ofensivo. El autor advierte explicitamente de no exponerlo a usuarios finales sin salvaguardas propias.
- No carga en llama.cpp estandar ni en aplicaciones derivadas: requiere compilar el commit `80d05b1e6` con los parches del repositorio.
- Solo estan parcheados los backends CUDA, HIP y CPU; Vulkan, Metal y SYCL no funcionan.
- No incluye vision: es un modelo solo de texto.
- Este archivo concreto no tiene mediciones propias de tasa de rechazos, KLD ni benchmarks; los datos de calidad son los del cuant estandar y los de Heretic v3.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, igual que el modelo original; es un cuant comunitario no afiliado ni respaldado por Qwen ni por OS-Software.
- El repositorio ocupa 41,2 GB, de los cuales 19,5 GB son la tabla de n-gramas, que conviene mantener en RAM del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/hugo74130/Qwen4-35B-A3B-Uncensored-miFP4v2-GGUF
- Cuant estandar: https://huggingface.co/hugo74130/Qwen4-35B-A3B-miFP4v2-GGUF
- Modelo base (Heretic v3): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion Qwen: https://huggingface.co/Qwen
- Organizacion OS-Software: https://huggingface.co/OS-Software
- Repositorio Heretic: https://github.com/p-e-w
- llama.cpp: https://github.com/ggml-org/llama.cpp
