# Gamb3/Qwen4-35B-Coder-Reasoning-IQ4_XS

## Resumen

Qwen4-35B-Coder-Reasoning-IQ4_XS es una cuantización GGUF del modelo Qwen4-35B-A3B, publicada por el usuario Gamb3 en Hugging Face. El modelo base lo desarrolla el equipo Qwen (Alibaba) y emplea una arquitectura Mixture of Experts (MoE) con 56.376 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica la nomenclatura A3B. Está orientado a generación de código y razonamiento, e incluye capacidad multimodal de entrada imagen-texto mediante un proyector de visión opcional.

La relevancia de esta ficha radica en la receta de cuantización: el autor comprime un modelo bf16 de 113 GB a un único archivo de 29,96 GB (4,25 bits por peso) que cabe en una GPU de 16 GB de VRAM cuando se descargan parte de los expertos a la RAM del sistema con `--n-cpu-moe`. La matriz de importancia (imatrix) se construyó con 1,15 millones de tokens de conversaciones de código y razonamiento del propio modelo, incluyendo trazas de pensamiento, lo que preserva el rendimiento en tareas de programación y matemáticas.

Según las mediciones del autor, la cuantización mantiene una divergencia KL de 0,048 respecto a bf16 en código reservado, coincide con el token superior de bf16 el 93,5 % de las veces y obtiene 83,5 frente a 86,3 en HumanEval, diferencias dentro del ruido estadístico. La licencia Apache 2.0 y el formato GGUF para llama.cpp facilitan su despliegue en entornos de desarrollo con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con cabecera MTP y proyector de visión opcional |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuración medida por el autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF IQ4_XS con receta per-tensor "Q4-code" (4,25 bpw); proyector de visión en f16; imatrix incluida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 29,96 GB), más mmproj f16 de 0,90 GB e imatrix de 0,40 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 56,38 mil millones de parámetros totales, solo unos 3 mil millones se activan por token, lo que reduce el coste computacional de la inferencia a cambio de un mayor requisito de memoria. Incluye una cabecera MTP (multi-token prediction), incorporada en la actualización oficial de Qwen del 7 de diciembre de 2026, y un proyector de visión que habilita la entrada de imágenes. El modelo base está entrenado con datos de código, razonamiento y matemáticas, e incorpora trazas de pensamiento con etiquetas think y control de esfuerzo de razonamiento (`reasoning_effort`: high por defecto, low para tareas simples).

Esta publicación no entrena el modelo, sino que lo cuantiza. El autor generó una matriz de importancia a partir de 1,15 millones de tokens de conversaciones propias del modelo sobre código y razonamiento, incluidas las trazas de pensamiento, y aplicó una mezcla por tensor que denomina Q4-code: el archivo lleva la etiqueta IQ4_XS porque su tamaño (4,25 bpw) coincide con esa receta estándar, pero no es la receta IQ4_XS de serie. El resultado es un único archivo GGUF sin fragmentos, compatible con compilaciones de llama.cpp que soporten Qwen4 (medido en el commit `b3dceab`). No se dispone de información sobre la composición exacta del dataset de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de código: completado y generación de funciones, con un 83,5 de pass@1 en HumanEval en estilo completion sin pensamiento.
- Razonamiento matemático: 96,6 en MATH-500 y 86,0 en GSM8K 5-shot estricto según las mediciones del autor sobre este GGUF.
- Razonamiento de nivel graduado: 86,9 en GPQA según los datos publicados por Qwen para el modelo bf16.
- Modo de pensamiento con etiquetas think y esfuerzo de razonamiento configurable (high por defecto, low para respuestas rápidas).
- Entrada multimodal imagen-texto mediante el proyector de visión opcional (`mmproj-Qwen4-35B-A3B-f16.gguf`).
- Capacidades de agente: tareas de terminal (Terminal Bench 4.1: 21,2), tareas profesionales de agente (APEX Agents v1.1: 59,0) e ingeniería de software (DeepSWE v1.1: 61,8), según datos de Qwen para bf16.
- Desarrollo de repositorios: 51,7 en NL2Repo según Qwen.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; el modelo base se distribuye con plantilla de chat compatible con `--jinja`, pero no se detalla el soporte de herramientas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de programación en local: el modelo puede completar funciones y resolver tareas de HumanEval en una GPU de 16 GB con `--n-cpu-moe 16`, lo que permite integrarlo en el flujo de trabajo de un desarrollador sin depender de APIs externas.
- Razonamiento matemático asistido: con 96,6 en MATH-500 y salida en formato `\boxed{}`, es adecuado para resolver problemas de matemáticas paso a paso y verificar resultados en entornos educativos o de investigación.
- Agente de terminal y automatización de tareas: los resultados en Terminal Bench 4.1 (21,2) y APEX Agents v1.1 (59,0) lo sitúan como candidato para pipelines de agentes que ejecutan comandos y completan tareas de varios pasos.
- Ingeniería de software asistida: con 61,8 en DeepSWE v1.1 y 51,7 en NL2Repo, puede emplearse para generar parches, navegar repositorios y proponer cambios de código en proyectos reales.
- Análisis de capturas y diagramas: gracias al proyector de visión, puede recibir imágenes junto con texto, por ejemplo para interpretar diagramas de arquitectura o capturas de errores en una herramienta de soporte técnico.
- Despliegue en estaciones de trabajo modestas: con todos los expertos en RAM necesita solo 5,3 GiB de VRAM, lo que permite ejecutarlo en tarjetas de gama media o en portátiles con 32 GB de RAM, a costa de menor velocidad de generación.
- Prototipado de razonamiento con control de esfuerzo: el parámetro `reasoning_effort` permite alternar entre respuestas rápidas para consultas simples y cadenas de pensamiento largas para problemas complejos, útil en sistemas de atención al cliente o asistentes internos.

## Benchmarks y rendimiento

Calidad frente al original bf16, medida por el autor con llama.cpp:

| Metrica | bf16 original | Este GGUF |
|---|---|---|
| Divergencia KL en código reservado (con trazas de pensamiento) | 0 | 0,048 |
| Mismo token superior que bf16 | 100 % | 93,5 % |
| Perplejidad en código reservado | 1,768 | +2,8 % |
| HumanEval pass@1 | 0,863 | 0,835 |
| MBPP pass@1, 3-shot | 0,577 | 0,576 |
| GSM8K 5-shot, estricto / flexible | 0,868 / 0,850 | 0,860 / 0,851 |
| Tareas de código difíciles, esfuerzo alto: respuesta alcanzada / finalizada en 12k tokens | 11/12 / 5/12 | 11/12 / 10/12 |

Otras pruebas ejecutadas sobre este GGUF por el autor:

| Benchmark | Resultado |
|---|---|
| MATH-500 | 96,6 (483/500) |
| MMLU-Pro (subconjunto de 560 preguntas) | 84,3 |
| HumanEval (estilo completion, sin pensamiento) | 83,5 |

Datos publicados por Qwen para el modelo bf16, no reejecutados sobre este GGUF:

| Benchmark | Qwen4-35B-A3B | Qwen3.8-27B |
|---|---|---|
| DeepSWE v1.1 | 61,8 | 42,2 |
| NL2Repo | 51,7 | 42,3 |
| Terminal Bench 4.1 | 21,2 | 5,6 |
| APEX Agents v1.1 | 59,0 | 47,5 |
| GPQA | 86,9 | 89,2 |

Los errores estándar indicados por el autor son de ±2,8 puntos en HumanEval, ±2,2 en MBPP y ±1,0 en GSM8K, de modo que las diferencias frente a bf16 quedan dentro del ruido. En el subconjunto de MMLU-Pro, el error estándar es de ±1,5 puntos y las materias más débiles fueron historia (25/40) y derecho (29/40).

## Requisitos de hardware

- VRAM estimada a 32k de contexto con proyector de visión cargado: 13,7 GiB con `--n-cpu-moe 16` (configuración recomendada para 16 GB); 15,1 GiB con `--n-cpu-moe 12`; 12,3 GiB con `--n-cpu-moe 20`; 5,3 GiB con todos los expertos en RAM (`--n-cpu-moe 40`).
- RAM del sistema: se recomienda al menos 32 GB para mantener con holgura los expertos descargados a CPU.
- GPU recomendadas: cualquier GPU con 16 GB de VRAM (por ejemplo, RTX 4080, RTX 4090, A4000) para la configuración recomendada; con todos los expertos en RAM cabe en tarjetas de 6-8 GB, con menor velocidad.
- Cabe en GPU de consumo: sí, en RTX 4080 y RTX 4090 con `--n-cpu-moe 16`, y en tarjetas de gama media con todos los expertos en RAM.
- Opciones de despliegue: llama.cpp con soporte de Qwen4 (medido en el commit `b3dceab`), mediante `llama-server`; también es compatible con `llama-cli` y con la descarga vía `huggingface_hub`. Otras herramientas (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput: la velocidad de generación depende de la GPU y del ancho de banda de la RAM del sistema, ya que los expertos en CPU se leen desde memoria; no se proporcionan cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bf16) | 56,38 mil millones totales, ~3 mil millones activos | No disponible | HumanEval 0,863; GSM8K 0,868; GPQA 86,9 | Apache 2.0 | Safetensors |
| Este GGUF (IQ4_XS, Q4-code) | 56,38 mil millones totales, ~3 mil millones activos | 32.768 en la configuración medida | HumanEval 0,835; GSM8K 0,860; MATH-500 96,6 | Apache 2.0 | GGUF |
| Qwen3.8-27B | No disponible | No disponible | DeepSWE 42,2; NL2Repo 42,3; Terminal Bench 5,6; GPQA 89,2 | No disponible | No disponible |

Frente a Qwen3.8-27B, el modelo base Qwen4-35B-A3B está por delante en 10 de 12 benchmarks publicados por Qwen, empata en uno (Chartography) y queda por detrás en GPQA. La comparación con otras cuantizaciones del mismo modelo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: divergencia KL de 0,048, coincidencia del token superior del 93,5 % y un aumento del 2,8 % en perplejidad sobre código reservado.
- El rendimiento en tareas de código difíciles depende del esfuerzo de razonamiento: con esfuerzo alto, 10 de 12 tareas se finalizaron dentro de 12k tokens, frente a 5 de 12 en bf16, lo que indica que las trazas de pensamiento pueden alargarse más que en el original.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de sesgos o tasas de alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe homogéneo.
- Contexto limitado a 32.768 tokens en la configuración medida; el contexto nativo del modelo base no se especifica.
- Rendimiento dependiente del hardware: con expertos en RAM, la velocidad de generación está limitada por el ancho de banda de la memoria del sistema.
- Requiere una compilación de llama.cpp con soporte de Qwen4; versiones anteriores pueden no cargar el archivo correctamente.
- La etiqueta IQ4_XS del nombre no corresponde a la receta estándar de llama.cpp, sino a una mezcla per-tensor propia del autor; conviene verificar el comportamiento al cambiar de herramienta de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B para confirmar que no añade restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gamb3/Qwen4-35B-Coder-Reasoning-IQ4_XS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de llama.cpp (compilación con soporte de Qwen4): https://github.com/ggml-org/llama.cpp
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/docs
- Herramienta de descarga: https://huggingface.co/docs/huggingface_hub
