# Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF

## Resumen
Nemotron-Labs-Dory2.0-4B (formato GGUF) es una cuantización de 4 bits del modelo base de NVIDIA `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, distribuida por el usuario Me-Daniel. El modelo original es un modelo de razonamiento de 4B de parámetros orientado a matemáticas, generación de código y uso de herramientas, con la particularidad de ser un modelo con bucles internos configurables (los bloques intermedios se ejecutan repetidamente, de 1 a 4 veces) para regular el coste computacional por respuesta.

Los ficheros publicados (2,7 GB y 3,0 GB) están optimizados con cuantización assisted por `imatrix` y un proceso de calibración específico, y el autor reporta una deriva de 0,0036 frente a 0,0124 de un Q4_K_M estándar (71 % menor). La relevancia práctica radica en que cabe en tarjetas gráficas de 4 GB o en Mac con 8 GB de memoria unificada, manteniendo una calidad cercana al BF16 en tareas de tool calling y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle interno configurable en capas intermedias (modelo base NVIDIA Dory2.0) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32768; configuración recomendada `-c 8192` en Q4_K_M, `-c 16384` para tareas largas |
| Tipos de cuantizacion | GGUF Q4_K_M (2,7 GB), Q5_K_M (3,0 GB), con calibración imatrix propia del autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | openmdw-1.1 (`other` heredado del modelo base NVIDIA) |
| Formato de pesos | GGUF (safetensors/BF16 en el modelo base) |

## Arquitectura y entrenamiento
El modelo base Dory2.0 4B es un transformer de 4.116.202.816 parámetros con una innovación estructural clave: un tramo de capas intermedias puede repetirse un número configurable de veces por paso (`dory2.num_loops`, valores 1 a 4; por defecto 4). Dos bucles es un buen ajuste de partida y cuatro añaden cómputo extra para tareas difíciles. El modelo tiene modo de razonamiento (think) activable o desactivable por plantilla de chat mediante `enable_thinking`.

La ficha no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Sí se sabe que está entrenado para tool calling y matemáticas, y que existe un paper NVIDIA (arXiv:2612.47240) que documenta su comportamiento, incluido que las respuestas con cuatro bucles son, en media, un 15 % más cortas que con dos.

La cuantización de esta ficha (Q4_K_M y Q5_K_M) se ha generado con el proceso propio de `imatrix` del autor, buscando una deriva mínima frente al BF16 original a igual tamaño que un Q4_K_M estándar de llama.cpp.

## Capacidades
- Generación de texto en inglés y razonamiento multi-paso con mode de pensamiento explícito.
- Matemáticas: resolución de problemas con hasta 8K tokens de razonamiento.
- Generación y comprensión de código, probablemente orientada a tareas de programación.
- Tool calling y function calling; soporta instrucciones exactas y múltiples llamadas encadenadas (con la limitación de que a menudo solo ejecuta una llamada por paso).
- Modo de razonamiento desactivable (`enable_thinking: false`) para respuestas rápidas de "vistazo".
- Ejecución con un número configurable de bucles (1-4) para escalar cómputo según dificultad.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- No dispone de visión, audio ni síntesis de voz.

## Casos de uso
- Aplicaciones de razonamiento matemático en el borde: resolver problemas aritméticos o algebraicos en un Mac de 8 GB usando el fichero de 2,7 GB con `-c 16384` para dejar espacio al razonamiento largo, aprovechando las ventajas del modo pensamiento y la calidad cercana al BF16 en problemas de hasta 8K tokens.
- Agentes de tool calling locales: integración como motor de function calling en un asistente de escritorio que invoque APIs de calendario, correo o búsqueda; el modelo cumple 299/400 (74,8 %) frente a 298/400 (74,5 %) del original en la batería de tool calls.
- Asistentes de código ligeros en entornos sin GPU: ejecutando en llama.cpp con `--jinja` y plantilla de chat en un portátil con 8 GB de RAM, para autocompletar, explicar código o generar pequeños scripts.
- Automatización de extracción de instrucciones exactas: tareas de sistema que requieren obedecer literalmente prompts con formato estricto; la métrica del autor registra 134/200 (67,0 %) tanto en el cuantizado como en el original.
- Chat conversacional de bajo coste en producción: desactivando el pensamiento (`enable_thinking: false`) se obtienen respuestas rápidas con aproximadamente 1.294 tokens/s de lectura y 80 tokens/s de escritura en M5 Pro con un bucle, útil para soporte o consultas simples.
- Prototipado reproducible en GPUs de 4 GB: experimentar con el número de bucles (1 a 4) para medir el compromiso latencia/calidad en aplicaciones de agentes antes de escalar a infraestructura mayor.
- Análisis de documentos con recuperación: aprovechando los 32768 tokens de contexto (configuración `-c 32768`, ~0,9 GB extra a dos bucles) para resumir o responder preguntas sobre textos largos.

## Benchmarks y rendimiento

Datos medidos por el autor y su comparativa frente al BF16 original:

| Tarea | 2,7 GB Q4_K_M | Original BF16 |
|---|---:|---:|
| Tool calls resueltos | 74,8 % (299/400) | 74,5 % (298/400) |
| Instrucciones exactas | 67,0 % (134/200) | 67,0 % (134/200) |
| Matemáticas hasta 8K tokens | 94,5 % | 94,5 % |
| Matemáticas hasta 4K tokens | 85,5 % | 88,5 % |
| Deriva frente al original | 0,0036 | — |
| Deriva de Q4_K_M estándar comparable | 0,0124 | — |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

Velocidad y memoria en Apple M5 Pro (48 GB, prompt de 1.176 tokens):

| Fichero | Bucles | Memoria 8K | Memoria 32K | Lectura (tok/s) | Escritura (tok/s) |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 1 | 3,0 GB | 3,6 GB | 1.294 | 80 |
| Q4_K_M | 2 | 3,1 GB | 4,0 GB | 874 | 55 |
| Q4_K_M | 3 | 3,2 GB | 4,4 GB | 659 | 42 |
| Q4_K_M | 4 | 3,3 GB | 4,9 GB | 529 | 34 |
| Q5_K_M | 1 | 3,3 GB | 3,9 GB | 1.283 | 70 |
| Q5_K_M | 2 | 3,4 GB | 4,3 GB | 871 | 49 |
| Q5_K_M | 3 | 3,5 GB | 4,7 GB | 649 | 36 |
| Q5_K_M | 4 | 3,6 GB | 5,1 GB | 533 | 30 |

## Requisitos de hardware
- VRAM estimada: 2,7 GB (Q4_K_M) y 3,0 GB (Q5_K_M) solo para los pesos; el total con contexto de 8K ronda 3,1-3,3 GB (Q4_K_M, 2 bucles) y 3,4-3,6 GB (Q5_K_M, 2 bucles).
- Contexto largo: `-c 32768` añade unos 0,9 GB a dos bucles; `-c 16384` con dos bucles calcula ~3,4 GB de memoria de GPU en Q4_K_M.
- GPU recomendadas: el autor solo ha medido en Apple Silicon (M5 Pro, 48 GB). No hay datos publicados de rendimiento en GPUs NVIDIA o AMD.
- Cabe en consumer GPU: sí, en tarjetas de 4 GB o más (Q4_K_M); 6 GB o más o Mac de 16 GB recomendados para Q5_K_M. Mac de 8 GB con memoria unificada (~5,7 GB disponibles si macOS permite dos tercios).
- Despliegue: llama.cpp (rama `nemotron-academia` del repositorio de shan18, commit `c7a2009584dce855eb7dece379010e89f1ceb521`; el soporte en release está pendiente en PR #32766). Se puede lanzar con `llama-server -hf ... --jinja`. No consta soporte en vLLM, Ollama ni TGI.
- Latencia/throughput: 55 tok/s en escritura y 874 tok/s en lectura en M5 Pro con Q4_K_M y 2 bucles (34 tok/s / 529 tok/s con 4 bucles). Con 1 bucle sube a 80 tok/s escritura. El autor no ha medido en GPU.

## Comparativa con modelos similares

| Aspecto | Dory2.0 4B Q4_K_M (2,7 GB) | Dory2.0 4B BF16 original | Q4_K_M estándar de llama.cpp (4B) |
|---|---:|---:|---:|
| Parámetros | 4,12 B | 4,12 B | ~4 B |
| Contexto | hasta 32768 | dependiente de la config. | hasta 32768 |
| Tool calls | 299/400 (74,8 %) | 298/400 (74,5 %) | no disponible |
| Instrucciones exactas | 134/200 (67,0 %) | 134/200 (67,0 %) | no disponible |
| Matemáticas 4K tokens | 85,5 % | 88,5 % | no disponible |
| Deriva (drift) | 0,0036 | 0 | 0,0124 |
| Licencia | openmdw-1.1 | openmdw-1.1 | — |
| Disponibilidad | GGUF en Hub | BF16 en Hub (NVIDIA) | múltiples repositorios |

No se dispone de datos de modelos de la misma categoría (p. ej. otros razonadores 4B como Qwen2.5-3B, Llama-3.2-3B o Phi-3.5-mini) en la información proporcionada; por tanto no se incluye comparación numérica con ellos.

## Limitaciones y advertencias
- Licencia openmdw-1.1 del modelo base; hay que revisar sus restricciones antes de uso comercial. El campo `license` de la ficha aparece como `other` heredado.
- Idioma: solo soporta inglés según los metadatos; no está verificado su rendimiento en castellano.
- Alucinaciones: el modelo tiene un modo de razonamiento con respuestas que pueden superar los 10.000 tokens si se activa en consultas simples; en tareas de matemáticas con poco presupuesto de razonamiento (4K tokens) empeora a 85,5 % frente al 88,5 % original.
- Tool calling: cuando una petición necesita varias llamadas a herramientas simultáneas, tiende a ejecutar solo una (limitación heredada del original).
- Rendimiento en GPU: los datos de memoria y velocidad están medidos solo en Apple Silicon; la memoria en CUDA puede ser ligeramente superior.
- Compatibilidad: llama.cpp no soporta Dory en release oficial; es necesario compilar la rama `nemotron-academia`. El formato de fichero puede cambiar cuando se integre el soporte oficial.
- Contexto limitado en máquinas justas: en 4 GB con `-c 8192` el contexto es corto; un contexto largo (32768) exige más memoria.
- Timeout de respuestas: si la aplicación fija `max_tokens` bajo y el modo pensamiento está activo, la respuesta puede cortarse.
- Modo multilingüe: no disponible más allá del inglés.
- Sesgos: no se documentan sesgos específicos en la información proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper NVIDIA (arXiv:2612.47240): https://arxiv.org/abs/2612.47240
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama `nemotron-academia` de llama.cpp: https://github.com/shan18/llama.cpp/tree/nemotron-academia
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
