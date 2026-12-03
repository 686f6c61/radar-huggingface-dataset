# FermionResearch/QwenLinux-0.8B

## Resumen

QwenLinux-0.8B es un artefacto de investigación publicado por Fermion Research que compila una computadora RISC-V de 32 bits dentro de los pesos de Qwen3.5-0.8B. No es un modelo de lenguaje entrenado para una tarea nueva: es un checkpoint `Qwen3_5ForCausalLM` cuyos pesos han sido fijados por un compilador (sin entrenamiento) para que las primeras 22 capas emulen una CPU RV32IMA con Zicsr, traps en modo máquina, temporizador CLINT de 64 bits, consola y 10,0 MB de RAM, mientras las 22 capas restantes conservan el modelo original.

El checkpoint ensanchado tiene 46 capas, hidden size 2.304 y `rms_norm_eps` de 1,25e-7. El resultado son 8,87B parámetros (17,75 GB en bfloat16), de los cuales más de un 90% son exactamente cero. La CPU ocupa 13.134 neuronas y 102.431 pesos distintos de cero (1,06 MB), y su RAM vive en los estados recurrentes de las capas Gated DeltaNet L1 a L10, un estado fp32 de 640 MiB de tamaño constante.

Su relevancia es conceptual más que práctica: demuestra que un transformer con atención y capas recurrentes puede alojar un sistema operativo completo y ejecutarlo de forma determinista, y que el mismo checkpoint sigue conversando como Qwen3.5-0.8B con una divergencia KL de 0,0005 a 0,0021 respecto al modelo original. Se publica bajo Apache 2.0 para los pesos compilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5 (atención + capas Gated DeltaNet), modificado con un computador RISC-V compilado en las capas L0-L21 |
| Parametros totales | 8,87B (más del 90% exactamente cero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint de referencia se distribuye en bfloat16; los ficheros auxiliares son binarios crudos, no cuantizaciones del modelo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 para los pesos compilados; las imágenes RAM incluyen software de terceros (Linux kernel, BusyBox) bajo GPL-2.0 |
| Formato de pesos | Pesos compilados en binario propio (`qwen_linux_weights.bin`, 1,06 MB) e imágenes RAM (`ram_10mb.bin`, `ram_inception_10mb.bin`); el checkpoint completo `Qwen3_5ForCausalLM` en bfloat16 (17,75 GB) se regenera localmente con el compilador |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer de 46 capas con hidden size 2.304 que combina atención con capas Gated DeltaNet (estado recurrente). Sobre esa base, el compilador de Fermion Research fija los pesos de las capas L0 a L21 para implementar una CPU RISC-V de 32 bits (RV32IMA + Zicsr) con traps en modo máquina, temporizador CLINT de 64 bits, consola y 10,0 MB de RAM. Las capas L22 a L45 son las 24 capas originales de Qwen3.5-0.8B sin modificar.

No hubo entrenamiento: todos los pesos fueron asignados por el compilador. La RAM de 10,0 MB se almacena en los estados recurrentes de las capas Gated DeltaNet L1 a L10, un estado fp32 de 640 MiB que mantiene el mismo tamaño del primer al último token. Las puertas de escritura no utilizadas tienen un sesgo de -32 o inferior, de modo que la memoria almacenada no se degrada por larga que sea la ejecución. La innovación técnica principal es precisamente esta: usar el estado recurrente de un transformer como memoria persistente direccionable y las capas densas como lógica combinacional de una CPU.

## Capacidades

- Ejecución de un Linux mainline 6.1.14 sin modificar dentro de los pesos, hasta obtener un shell.
- Ejecución de comandos en ese Linux: `uname -a` y `ls /` completados sin errores en una ejecución de 287.990.241 forward passes.
- Arranque de un segundo modelo (Llama-2 de 5 capas, 4 bits, 260K parámetros) dentro del Linux emulado, en una ejecución de 427.500.002 forward passes.
- Conversación: el mismo checkpoint responde como Qwen3.5-0.8B, con divergencia KL de 0,0005 a 0,0021 frente al modelo original.
- Ejecución determinista verificable: 3.800 de 3.800 tokens correctos en el modelo completo de 46 capas en bfloat16; los ejecutores CUDA y C++ coinciden con la referencia en 2.000 de 2.000 tokens.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso orientado a agentes: no disponible como capacidad del modelo; la capacidad multi-paso aquí es la ejecución de un SO.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: emulación de CPU RISC-V, RAM persistente en estado recurrente y arranque de sistemas operativos.

## Casos de uso

- Investigación en computación neuronal: reproducir el experimento completo con el compilador del repositorio y estudiar cómo se codifica una CPU y su memoria en pesos de transformer, usando `qwen_linux_cpu --verify-ref` contra la traza de referencia de 2.000 tokens.
- Verificación de determinismo en inferencia: usar el checkpoint como banco de pruebas para comparar ejecutores (CUDA a 21.654 tokens/s en una L4, C++ a 27.061 tokens/s en un núcleo de CPU de MacBook) contra la referencia PyTorch, ya que ambos coinciden en 2.000 de 2.000 tokens.
- Docencia sobre arquitecturas híbridas: ilustrar en un curso cómo las capas Gated DeltaNet mantienen un estado de 640 MiB constante y cómo se aprovecha como memoria direccionable, con un caso tangible de 10,0 MB de RAM.
- Estudio de compilación de programas en redes neuronales: analizar el uso de puertas de escritura con sesgo de -32 o inferior para evitar la deriva de memoria en ejecuciones largas (cientos de millones de forward passes).
- Pruebas de robustez de ejecución prolongada: lanzar arranques de Linux de 287 a 427 millones de forward passes para medir estabilidad y errores en pipelines de inferencia de larga duración.
- Demostración de "inception" de modelos: ejecutar el modelo de 260K parámetros dentro del Linux emulado como ejemplo reproducible de anidamiento de modelos, útil en divulgación técnica.
- Evaluación de preservación de capacidades: medir la divergencia KL (0,0005-0,0021) del checkpoint modificado frente a Qwen3.5-0.8B para estudiar cuánto se degrada un modelo al reutilizar sus primeras capas para otro fin.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión de tokens, modelo completo 46 capas en bfloat16 | 3.800 / 3.800 tokens correctos |
| Coincidencia del ejecutor CUDA con la referencia | 2.000 / 2.000 tokens |
| Coincidencia del ejecutor C++ con la referencia | 2.000 / 2.000 tokens |
| Throughput ejecutor CUDA (NVIDIA L4) | 21.654 tokens/s |
| Throughput ejecutor C++ (un núcleo de CPU de MacBook) | 27.061 tokens/s |
| Divergencia KL frente a Qwen3.5-0.8B | 0,0005 - 0,0021 |
| Forward passes para arrancar Linux y ejecutar `uname -a` y `ls /` | 287.990.241 |
| Forward passes para arrancar Linux y ejecutar el modelo Llama-2 de 260K parámetros | 427.500.002 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El checkpoint completo en bfloat16 ocupa 17,75 GB, por lo que la inferencia con el modelo entero requiere al menos esa cantidad de VRAM o de memoria unificada; más del 90% de los pesos son cero, pero el checkpoint no se distribuye comprimido.
- Los ejecutores ligeros no necesitan cargar el checkpoint completo: `qwen_linux_cpu` trabaja con `qwen_linux_weights.bin` (1,06 MB) y las imágenes RAM (10,0 MB), lo que permite ejecutar en un solo núcleo de CPU.
- GPU recomendadas para el ejecutor CUDA: se reporta una NVIDIA L4 a 21.654 tokens/s; no se especifican otros modelos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no disponible como dato explícito; el ejecutor C++ funciona en CPU sin GPU.
- Opciones de despliegue: ejecutor C++ propio (`qwen_linux_cpu.cpp`, compilado con clang++ -O3), ejecutor CUDA propio y el checkpoint `Qwen3_5ForCausalLM` regenerado para HuggingFace PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27.061 tokens/s en un núcleo de CPU de MacBook y 21.654 tokens/s en una L4; el arranque completo de Linux requiere del orden de 2,9e8 a 4,3e8 forward passes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwenLinux-0.8B | 8,87B (más del 90% cero) | No disponible | Computador RISC-V compilado en los pesos + chat residual | Apache 2.0 (pesos); GPL-2.0 en imágenes RAM | Hugging Face + GitHub |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Modelo de lenguaje base | No disponible en la información | Hugging Face (modelo base) |
| Llama-2 de 5 capas y 260K parámetros | 260K | No disponible | Modelo de juguete ejecutado dentro del Linux emulado | No disponible | Incluido en la imagen `ram_inception_10mb.bin` |

No se dispone de otros modelos comparables de la misma categoría (computación neuronal embebida en pesos) en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara inglés como idioma; no hay evidencia de capacidades multilingües.
- El checkpoint ensanchado tiene 8,87B parámetros y 17,75 GB en bfloat16, con más del 90% de pesos a cero: el almacenamiento y la memoria necesarios no se corresponden con el tamaño útil del modelo.
- La longitud de contexto no está documentada; no debe asumirse la del modelo base.
- El arranque de Linux exige cientos de millones de forward passes (287.990.241 y 427.500.002 en los dos experimentos), lo que lo hace inviable para uso interactivo.
- La licencia Apache 2.0 cubre los pesos compilados, pero las imágenes RAM contienen Linux kernel y BusyBox bajo GPL-2.0; es obligatorio revisar `THIRD_PARTY_NOTICES.md` antes de redistribuir.
- Es un artefacto de investigación sin pipeline declarado, con 0 descargas en el momento de la consulta; no hay garantías de mantenimiento ni de soporte en producción.
- El modelo conserva el comportamiento conversacional de Qwen3.5-0.8B, por lo que hereda sus sesgos y su riesgo de alucinación; no se documentan evaluaciones de sesgo ni de seguridad.
- La ficha no documenta el impacto de las modificaciones en tareas distintas del chat (código, matemáticas, tool calling), por lo que no debe asumirse paridad funcional con el modelo base más allá de la divergencia KL reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/QwenLinux-0.8B
- Blog del proyecto: https://fermionresearch.com/research/qwenlinux
- Código y compilador: https://github.com/fermionresearch/qwenlinux
- Sitio de Fermion Research: https://fermionresearch.com
- Empleo en Fermion Research: https://fermionresearch.com/careers/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
