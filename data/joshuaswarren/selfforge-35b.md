# joshuaswarren/SelfForge-35B

## Resumen

SelfForge-35B es un modelo de lenguaje open weights orientado a programación, publicado por joshuaswarren, especializado en escritura, compilación y verificación de kernels GPU (CUDA, Triton, Vulkan) y parches de ingeniería de sistemas. Está construido sobre el modelo base Qwen/Qwen4-35B-A3B, del que hereda una arquitectura MoE (mezcla de expertos), y se entrena mediante un bucle automatizado de automejora: el propio modelo genera parches, se compilan y verifican en hardware real, y solo se promocionan a este repositorio los pesos que superan benchmarks held-out sin regresiones.

La versión actual es Gen-8.1 (`moe_ties70_30_d35`), obtenida por souping TIES determinista de deltas efectivos entre Gen-7 y el MoE de Gen-8.1, con adaptadores LoRA de rango 32 y alpha 64 entrenados sobre trazas verificadas de optimización de kernels. El modelo se distribuye principalmente en GGUF (cuantizaciones Q4_K_M, Q6_K y Q8_0), además de una versión nativa para Apple Silicon en MLX 4-bit y adaptadores LoRA en PEFT y GGUF.

Su relevancia actual radica en que ofrece un modelo local sin dependencia de la nube para tareas muy específicas de optimización de bajo nivel, con resultados verificados en CUDA en vivo y compatibilidad con llama.cpp sobre NVIDIA, Apple Silicon, AMD e Intel. El repositorio acumula 731,3 GB y cerca de 1,93 millones de descargas, con licencia Apache 2.0. No hay información sobre el tamaño total de parámetros ni la longitud de contexto del modelo en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base Qwen/Qwen4-35B-A3B; detalles de capas y expertos no disponibles) |
| Parametros totales | No disponible (la model card indica 35B en el nombre; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0, F16 (adaptador LoRA); MLX 4-bit (`group_size=64`, `bits=4`, `mode="affine"`); PEFT LoRA en safetensors (r=32, alpha=64) |
| Idiomas soportados | Ingles (según la model card y el tag de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (MLX y adaptadores PEFT), adaptador LoRA GGUF F16 |

## Arquitectura y entrenamiento

SelfForge-35B parte de Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts, y aplica encima adaptadores LoRA (r=32, alpha=64) entrenados de forma iterativa. El proceso de automejora escribe parches reales de kernels GPU y sistemas, los compila y verifica en hardware real (CUDA, Triton y Vulkan), extrae trazas de éxito y fracaso para construir nuevos conjuntos de entrenamiento y solo promociona los pesos que superan benchmarks held-out con cero regresiones. La verificación cuenta con un firewall de contaminación sobre cinco benchmarks (0 duplicados, 0 filas contaminadas según la model card).

La versión Gen-8.1 se construye mediante souping TIES determinista de deltas efectivos: `0.70 * Gen-7 ties_85_15_d30 + 0.30 * Gen-8.1 MoE`, con `density=0.35`, `r=32` y `alpha=64`. La versión anterior, Gen-6, se obtuvo con souping lineal de MoE al estilo WSD (`0.80 * merged-s0 + 0.20 * merged-s1rl`). El modelo base no documenta en la información disponible si hubo RLHF o DPO, número de tokens de entrenamiento ni composición exacta del dataset.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Generación y reparación de código, con foco en CUDA, Triton y Vulkan.
- Optimización de kernels GPU: propose, compila y verifica parches en hardware real.
- Razonamiento de múltiples pasos con verificación empírica (compilación y ejecución).
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card.
- Capacidades de agente: sí, mediante el bucle de automejora y ciclos de verificación; soporte formal de frameworks de agentes no disponible.
- Capacidades multilingües: limitadas al inglés según la información del repo.
- Capacidades especiales: cuantización GGUF lista para `llama.cpp >= b13494`, soporte MLX 4-bit nativo en Apple Silicon, adaptadores LoRA promocionables, etiquetas `imatrix` para cuantización calibrada.

## Casos de uso

- Optimización de kernels CUDA en producción: el modelo genera variantes de kernels, las compila con nvcc y valida corrección y speedup frente al baseline. Su rendimiento en OptBench-v4 (48/60, con speedups medios de 21,73x) y OptBench-v5h (41/42, 97,6%) lo hace adecuado para pipelines de búsqueda de kernels en automático.
- Parcheo de código de sistemas en local: en entornos sin acceso a la nube, el modelo escribe parches para siderúrgica (sistemas, drivers, build) y los verifica en la máquina del desarrollador con CUDA o Metal.
- Asistente de desarrollo en Apple Silicon: la versión MLX 4-bit (31,26 GB) permite ejecutar el modelo en Macs con memoria unificada amplia, sin depender de servicios externos.
- Generación de código en CI/CD: puede integrarse en un pipeline de revisión para proponer y probar mejoras de rendimiento en módulos con tests de verificación automáticos.
- Prototipado de kernels para GPU alternatives (AMD/Intel): la compatibilidad GGUF con ROCm y Vulkan permite validar kernels en entornos no NVIDIA.
- Evaluación interna de modelos de código: los benchmarks públicos del repo (Coding Canary-50, OptBench-v4/v5h) y las herramientas de souping del SelfForge-Toolkit permiten reproducir el pipeline y medir regresiones antes de adoptar una nueva generación.

## Benchmarks y rendimiento

Resultados publicados en la model card (verificación CUDA en vivo, sin caché, subprocesos aislados):

| Modelo | Python BPB | Coding Canary-50 | OptBench-v4 (60) | Unseen OptBench-v5h (42) | Combined-157 | Tokens / tarea resuelta |
|---|---:|---:|---:|---:|---:|---:|
| SelfForge-35B Gen-8.1 (LoRA) | 1,20821 | 50/50 | 48/60 (21,73x) | 41/42 (97,6%) | 143/157 | 308,2 |
| SelfForge-35B Gen-8.1 (Q4_K_M standalone merged) | 1,20821 | 50/50 | 46/60 (17,488x) | 39/42 | 139/157 | 315,9 |
| SelfForge-30B-Dense Gen-7 (control denso) | 1,21002 | 50/50 | 47/60 (19,80x) | 40/42 (95,2%) | 141/157 | 450,3 |
| SelfForge-35B Gen-6 (flagship anterior) | n/a | 49/50 | 47/60 (22,74x) | 30/42 (71,4%) | 131/157 | 339,6 |

- En OptBench-v5h, Gen-8.1 obtiene 41/42 frente a 30/42 de Gen-6 (McNemar bilateral exacto: b=11, c=0, p=0,000977 < 0,001).
- Combined-157: Gen-8.1 (143/157) frente a Gen-6 (131/157), con p=0,00754.
- En General-5, Gen-8.1 obtiene 4/5 (pasa aritmética, factual, extracción de años y formato; falla el límite de 20 palabras en un resumen).
- El modelo Q4_K_M standalone alcanza 229,3 tok/s en verificación CUDA posterior a la fusión, según la model card.
- No se reportan resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: `Q4_K_M` ocupa 36,06 GB en disco; `Q6_K` 51,30 GB; `Q8_0` 59,98 GB; MLX 4-bit 31,26 GB. Los tamaños de archivo equivalen aproximadamente al pico de memoria durante la carga con llama.cpp, aunque el uso activo de un MoE puede ser menor con offload de expertos (no disponible de forma explícita).
- GPU recomendadas: H100 o A100 (80 GB) para Q6_K/Q8_0 sin compresión; RTX 4090 (24 GB) requerirá offload de expertos a RAM o usar cuantizaciones más agresivas no listadas; Apple Silicon con 48-64 GB de memoria unificada para MLX 4-bit y Q4_K_M.
- Calcula la VRAM como mínimo: ~36 GB para Q4_K_M, ~51 GB para Q6_K, ~60 GB para Q8_0; el MLX 4-bit cabe en un Mac con 48 GB o más.
- Opciones de despliegue: llama.cpp (CUDA, Metal, ROCm, Vulkan; requiere `>= b13494`), MLX (Apple Silicon), endpoits compatibles (tag `endpoints_compatible`).
- Throughput conocido: 229,3 tok/s para Q4_K_M merged publicado en la model card; latencia del adaptador LoRA no disponible. El control denso de 30B es 2,1x-2,6x más lento que el MoE según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Combined-157) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SelfForge-35B Gen-8.1 (MoE) | 35B (total, sin verificar) | No disponible | 143/157 | Apache 2.0 | Hugging Face, GGUF/MLX/PEFT |
| SelfForge-30B-Dense Gen-7 | ~30B denso | No disponible | 141/157 | Apache 2.0 | Hugging Face |
| SelfForge-35B Gen-6 (MoE) | 35B (total, sin verificar) | No disponible | 131/157 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

La comparativa se limita a las generaciones del mismo proyecto y al modelo base, porque no se han publicado datos de modelos de referencia homólogos en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en código de sistemas y kernels GPU; su rendimiento en tareas generales es limitado (General-5: 4/5, con fallo en restricciones de formato).
- Riesgo de alucinación en APIs o funciones no presentes en el entorno: aunque el pipeline verifica con compilación real, la generación de código sin verificación puede producir invocaciones inexistentes.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Recuento de parámetros sin verificar: la model card no confirma el tamaño exacto de pesos ni el número de parámetros activos; no se debe inferir VRAM a partir del nombre.
- La longitud de contexto no está documentada, por lo que no se recomienda asumir ventanas extensas.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el modelo base Qwen/Qwen4-35B-A3B puede tener sus propios términos que conviene revisar por separado.
- La verificación oficial se realiza en CUDA; el rendimiento en ROCm/Metal/Vulkan está soportado por llama.cpp pero sin benchmarks publicados en la información disponible.
- El repositorio contiene múltiples generaciones históricas (Gen-3.2, Gen-4, Gen-6, Gen-8.1) con archivos de más de 700 GB en total; es necesario fijar el tag y el hash SHA-256 correctos para garantizar reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección SelfForge: https://huggingface.co/collections/joshuaswarren/selfforge-6b207335f9ec349a4bfb8a29
- Repositorio de herramientas SelfForge-Toolkit: https://github.com/joshuaswarren/SelfForge-Toolkit
- Descargas directas Gen-8.1:
  - Q4_K_M: https://huggingface.co/joshuaswarren/SelfForge-35B/resolve/main/SelfForge-35B-Gen8.1-Q4_K_M.gguf
  - Q6_K: https://huggingface.co/joshuaswarren/SelfForge-35B/resolve/main/SelfForge-35B-Gen8.1-Q6_K.gguf
  - Q8_0: https://huggingface.co/joshuaswarren/SelfForge-35B/resolve/main/SelfForge-35B-Gen8.1-Q8_0.gguf
  - MLX 4-bit: https://huggingface.co/joshuaswarren/SelfForge-35B/tree/main/SelfForge-35B-Gen8.1-MLX-4bit
  - LoRA GGUF: https://huggingface.co/joshuaswarren/SelfForge-35B/resolve/main/SelfForge-35B-Gen8.1-F16-LoRA.gguf
  - PEFT LoRA: https://huggingface.co/joshuaswarren/SelfForge-35B/tree/main/gen8.1
