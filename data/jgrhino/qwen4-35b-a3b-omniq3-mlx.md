# JGrhino/Qwen4-35B-A3B-OmniQ3-MLX

## Resumen

Qwen4-35B-A3B-OmniQ3-MLX es una cuantizacion de 3 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollada por el equipo teamJupiter (Juyoung Song, Eun Heo y Junggeun Park) mediante su motor de cuantizacion propietario OmniGPTQ. El modelo parte del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 y esta disenado para ejecutarse en Apple Silicon, con un nucleo de texto residente de 14,89 GiB cuando se usa el runtime propietario de teamJupiter.

El checkpoint incluye una tabla N-gram de 20,48B parametros (Engram) y una cabeza MTP para decodificacion especulativa. El peso total en disco es de 30,18 GB (28,11 GiB), pero la tabla N-gram puede mantenerse en SSD NVMe con el runtime propietario, reduciendo la huella en memoria a unos 16 GB. Con `mlx-lm` estandar, todo se carga en memoria unificada (unos 31 GB), lo que requiere un Mac con 48 GB o mas.

La relevancia de esta publicacion radica en que demuestra que un modelo MoE de 35B parametros totales puede ejecutarse en un Mac de 32 GB con cuantizacion agresiva de 3 bits y offloading de la tabla N-gram a SSD, manteniendo una perplejidad comparable (o ligeramente inferior) a la de cuantizaciones de 4 bits de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con tabla N-gram Engram y cabeza MTP |
| Parametros totales | 35B (segun nombre del modelo); tabla N-gram Engram de 20,48B adicionales |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX), cuantizacion directa desde FP8 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (MLX), config.json |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 3 bits del checkpoint Qwen4-35B-A3B-FP8, que emplea una arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos. La cuantizacion se realizo con el motor OmniGPTQ de teamJupiter, que produce pesos de 3 bits en formato MLX directamente desde el checkpoint FP8 oficial.

El checkpoint cuantizado incluye componentes adicionales mas alla del nucleo de atencion y expertos MoE: una tabla N-gram Engram de 20,48B parametros (12,82 GB en disco) que actua como tabla de consulta de solo lectura, un codificador de vision de 0,89 GB para entrada de imagenes, y una cabeza MTP (multi-token prediction) de 0,48 GB para decodificacion especulativa. La tabla N-gram puede residir en SSD NVMe si se usa el runtime propietario de teamJupiter, lo que reduce la huella en memoria unificada a unos 16 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo chat y completado, con soporte de modo thinking (desactivable).
- Razonamiento y matematicas: el modelo base Qwen4-35B-A3B esta orientado a tareas de razonamiento; en las pruebas internas de teamJupiter sobre GSM8K (subconjuntos de 100 preguntas) el modelo 4-bit de la comunidad obtuvo 96/100 y el modelo de investigacion TJ-Mix3-Math obtuvo 92/100.
- Generacion de codigo: el benchmark de perplejidad multi-lenguaje y codigo muestra un valor de 9,0812 para OmniQ3 frente a 9,4815 del modelo 4-bit de la comunidad.
- Capacidades multilingues: el modelo card menciona evaluaciones con texto en coreano y un conjunto "Multi-Lang + Code", pero no se detalla la lista de idiomas soportados.
- Vision: incluye un codificador de vision de 0,89 GB para entrada de imagenes, aunque no se detallan las capacidades especificas de comprension visual.
- Decodificacion especulativa: la cabeza MTP de 0,48 GB permite generar tokens draft para acelerar la decodificacion.
- Tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 32 GB con runtime propietario: el modelo puede ejecutarse en un Mac mini M6 de 32 GB manteniendo la tabla N-gram en SSD NVMe, con una huella residente de unos 16 GB y velocidades de decodificacion de 53 a 102 tok/s segun el tipo de texto. Es adecuado para desarrolladores que quieren un modelo MoE de 35B en hardware Apple Silicon sin GPU dedicada.
- Generacion de codigo asistida en local: con velocidades de 53,2 tok/s en generacion de codigo y una perplejidad de 9,0812 en el conjunto multi-lenguaje y codigo, el modelo es util para autocompletado y generacion de codigo en entornos de desarrollo locales con privacidad de datos.
- Razonamiento matematico en local: el modelo base esta orientado a tareas de razonamiento; en subconjuntos de GSM8K el modelo 4-bit de la comunidad alcanza 96/100, lo que sugiere capacidad para resolver problemas matematicos de nivel escolar en entornos sin conexion.
- Experimentacion con cuantizacion de 3 bits: investigadores que estudian el impacto de la cuantizacion agresiva en modelos MoE pueden usar este checkpoint como referencia, comparando su perplejidad (2,6550 en WikiText-2) con cuantizaciones de 4 bits (2,6593).
- Despliegue en entornos con memoria limitada: la posibilidad de mantener la tabla N-gram en SSD permite ejecutar un modelo de 35B en un Mac de 32 GB, escenario inviable con `mlx-lm` estandar (que requiere 48 GB o mas).
- Evaluacion de decodificacion especulativa: la cabeza MTP incluida permite medir el impacto de la decodificacion especulativa en throughput, con velocidades que varian de 53,2 tok/s (codigo) a 102,1 tok/s (texto repetitivo).
- Procesamiento de imagenes en local: el codificador de vision de 0,89 GB permite entrada de imagenes, adecuado para tareas de descripcion o analisis visual en entornos Apple Silicon.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint OmniQ3-MLX y a un modelo de investigacion separado (TJ-Mix3-Math). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completos) para el checkpoint OmniQ3-MLX en la informacion disponible.

**Comparativa 1:1 frente a cuantizacion 3-bit de la comunidad (2026-12-12, Apple M6 Mac mini, 32 GB, top_k=8, runtime teamJupiter):**

| Modelo | Pesos de texto residentes | WikiText-2 PPL (↓) | Multi-Lang + Code PPL (↓) |
|---|---:|---:|---:|
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 16,68 GB | 2,6593 | 9,4815 |
| JGrhino/Qwen4-35B-A3B-OmniQ3-MLX | 16,01 GB | 2,6550 | 9,0812 |

La diferencia en WikiText-2 (-0,004) esta dentro del ruido; la diferencia en multi-lenguaje y codigo (-0,40) es mayor. Los textos de evaluacion son cortos (~2,8K y ~0,6K caracteres), por lo que los resultados son indicativos.

**Velocidad de decodificacion (Apple M6 base, 32 GB, runtime teamJupiter, top_k=8, un usuario):**

| Tipo de prompt | Velocidad de decodificacion |
|---|---:|
| Generacion de codigo | 53,2 tok/s |
| Explicacion larga en coreano | 61,7 tok/s |
| Respuesta corta de chat | 77,2 tok/s |
| Texto repetitivo | 102,1 tok/s |

**Modelo de investigacion TJ-Mix3-Math (checkpoint separado, 2026-12-13, 100 preguntas GSM8K):**

| Metrica | TJ-Mix3-Math | MLX 4-bit de la comunidad |
|---|---:|---:|
| Pesos de texto (2.930 tensores) | 20,78 GB | 31,24 GB |
| Prefill | 360,63 tok/s | 330,37 tok/s |
| Decode (incluyendo primer token) | 84,54 tok/s | 78,24 tok/s |
| Decode (excluyendo primer token) | 83,53 tok/s | 77,32 tok/s |
| Respuestas correctas | 92/100 | 96/100 |

Dos ejecuciones posteriores con muestras distintas de 100 preguntas dieron 89 vs 90 y 82 vs 71 (TJ-Mix3-Math vs comunidad). Estos resultados no establecen paridad de precision ni una puntuacion completa del dataset.

## Requisitos de hardware

- VRAM/unified memory para inferencia con `mlx-lm` estandar: aproximadamente 31 GB (todo el checkpoint en memoria unificada). Requiere Mac con 48 GB o mas de memoria unificada.
- VRAM/unified memory con runtime propietario de teamJupiter: unos 16 GB residentes (nucleo de texto de 14,89 GiB), con la tabla N-gram Engram (12,82 GB) en SSD NVMe.
- GPU recomendadas: Apple Silicon (M6 Mac mini de 32 GB probado en los benchmarks). No se proporcionan datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato MLX es especifico de Apple Silicon.
- En consumer GPU: cabe en Mac de 32 GB solo con el runtime propietario; en Mac de 48 GB o mas con `mlx-lm` estandar. En un Mac de 32 GB con `mlx-lm` estandar, el modelo carga pero falla con error de memoria Metal (limite de GPU wired ~25,6 GB).
- Opciones de despliegue: `mlx-lm` (estandar, requiere ~31 GB); runtime propietario de teamJupiter (no incluido en el repositorio, necesario para el modo de ~16 GB con SSD). Existe un formato GGUF en progreso (JGrhino/Qwen4-35B-A3B-OmniQ3-GGUF) para llama.cpp, LM Studio y Ollama, pero solo se publicara si supera a los GGUF existentes de 16 GB.
- Latencia y throughput estimados: 53,2 tok/s (codigo), 61,7 tok/s (explicacion larga en coreano), 77,2 tok/s (chat corto), 102,1 tok/s (texto repetitivo) en Apple M6 de 32 GB con runtime teamJupiter. Con `mlx-lm` estandar la velocidad sera diferente (no medida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Pesos residentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JGrhino/Qwen4-35B-A3B-OmniQ3-MLX | 35B totales, 3B activos | no disponible | 2,6550 | 16,01 GB (runtime propietario) | AGPL-3.0 | Hugging Face (MLX) |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 35B totales, 3B activos | no disponible | 2,6593 | 16,68 GB | no disponible | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B totales, 3B activos | no disponible | no disponible | no disponible | no disponible | Hugging Face (FP8) |

La comparativa se limita a variantes del mismo modelo base Qwen4-35B-A3B. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; es necesario revisar las implicaciones para uso comercial y distribucion.
- El modo de ~16 GB residentes requiere el runtime propietario de teamJupiter, que no esta incluido en el repositorio. Con `mlx-lm` estandar se necesita un Mac de 48 GB o mas.
- En un Mac de 32 GB con `mlx-lm` estandar, el modelo carga pero la generacion falla con error de memoria Metal (limite de GPU wired ~25,6 GB).
- Los benchmarks publicados se basan en textos cortos (~2,8K y ~0,6K caracteres) y subconjuntos internos de GSM8K (100 preguntas), no en datasets completos; los resultados son indicativos, no concluyentes.
- Los resultados de TJ-Mix3-Math corresponden a un checkpoint de investigacion separado, no al checkpoint OmniQ3-MLX descargable; no deben atribuirse a este ultimo.
- La cuantizacion de 3 bits puede degradar la precision en tareas complejas: en GSM8K, el modelo de investigacion de 3 bits obtuvo 92/100 frente a 96/100 del 4-bit de la comunidad.
- La velocidad de decodificacion depende de la tasa de aceptacion de los drafts especulativos; el texto repetitivo es el caso mas rapido (102,1 tok/s) y el codigo el mas lento (53,2 tok/s).
- No se detallan los idiomas soportados ni la longitud de contexto en la informacion disponible.
- El modelo card esta parcialmente en coreano; parte de la documentacion tecnica puede no estar traducida.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Formato GGUF en progreso: JGrhino/Qwen4-35B-A3B-OmniQ3-GGUF (referenciado en el model card, sin URL directa proporcionada)
- Repositorio GSM8K: https://github.com/openai/grade-school-math
