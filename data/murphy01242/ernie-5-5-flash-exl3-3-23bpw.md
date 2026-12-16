# murphy01242/ERNIE-5.5-Flash-EXL3-3.23bpw

## Resumen

ERNIE-5.5-Flash-EXL3-3.23bpw es una cuantización híbrida EXL3 de aproximadamente 3,23 bits por peso (3,0919 bpw sobre los pesos cuantizados) del modelo baidu/ERNIE-5.5-Flash-Preview-FP8, publicada por el usuario murphy01242. El modelo base es un MoE de 280.000 millones de parámetros totales con 14.000 millones activos, al que se añade un modelo borrador especulativo DSpark de 20.000 millones de parámetros en tres etapas. La cuantización está pre-fragmentada para tensor parallelism TP=2 sobre dos nodos NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada cada uno) y reserva un pool de caché KV FP8 de 1.048.576 tokens.

El interés de esta ficha radica en que documenta, con mediciones reales y registros adjuntos, el comportamiento de un MoE de gran escala comprimido a ~3,2 bpw en hardware de escritorio de gama alta. El autor declara explícitamente que se trata de un proyecto de aprendizaje personal, su primera subida de cuantización, y que no dispone de una línea base FP8 local sin cuantizar para comparar la pérdida de calidad.

La relevancia actual viene de la combinación de contexto de 1M tokens, decodificación especulativa integrada y un formato (EXL3) pensado para ejecución local con ExLlamaV3, lo que permite explorar cargas de trabajo de contexto largo en dos nodos compactos en lugar de un clúster de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base ERNIE-5.5-Flash-Preview-FP8) con modelo borrador especulativo DSpark de 3 etapas |
| Parametros totales | 280B (modelo base) + 20B (borrador DSpark) |
| Parametros activos | 14B (modelo base MoE) |
| Longitud de contexto | 1.048.576 tokens (pool de caché KV FP8 de 1M) |
| Tipos de cuantizacion | EXL3 híbrida, ~3,23 bpw activos / 3,0919 bpw sobre pesos cuantizados |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3), pre-fragmentado en rank0/ y rank1/ para TP=2 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 280.000 millones de parámetros totales y 14.000 millones activos por token, publicado por Baidu en versión FP8. Sobre él se ha aplicado una cuantización EXL3 híbrida que reduce el peso medio a 3,0919 bits por peso en los tensores cuantizados, con un coste efectivo de ~3,23 bpw en tiempo de ejecución. La cuantización se acompaña de un modelo borrador DSpark de 20.000 millones de parámetros y tres etapas para decodificación especulativa, lo que permite generar varios tokens candidatos por paso de verificación del modelo principal.

Los pesos están pre-fragmentados en dos rangos (rank0/ y rank1/) para ejecutarse con tensor parallelism TP=2 en dos nodos DGX Spark (GB10, SM 12.1) de 128 GiB cada uno. El despliegue requiere un parche de SGLang incluido en el repositorio (sglang_overlay/) y una compilación de ExLlamaV3 (exllamav3_ext). El autor no documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de Baidu y no se han proporcionado aquí.

## Capacidades

- Generación de texto en chino e inglés con modo de razonamiento activable (thinking) y desactivable.
- Razonamiento matemático de varios pasos, con evaluación específica en MATH-500 en modo thinking.
- Generación de código y resolución de problemas de programación en Python (evaluado con HumanEval en subproceso aislado).
- Seguimiento de instrucciones verificables (evaluado con IFEval en modo prompt-level estricto).
- Contexto largo de hasta 1.048.576 tokens con recuperación exacta en pruebas de needle-in-a-haystack.
- Decodificación especulativa integrada mediante el borrador DSpark de tres etapas.
- Conocimiento de dominio chino amplio, evaluado con CMMLU sobre 67 asignaturas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Análisis de documentos extensos: el modelo mantiene recuperación exacta de información en ventanas de hasta 1M tokens, lo que permite procesar contratos, informes o expedientes completos sin troceado previo, con TTFT medido de 2.319 s para un prompt de 1.007.259 tokens.
- Generación de código en pipelines de integración: con un 97,56% en HumanEval sobre el conjunto oficial completo, puede emplearse como generador de parches o tests en flujos de revisión automática, ejecutando el código en subprocesos aislados para validar antes de fusionar.
- Asistencia matemática y tutoría técnica: el modo thinking con 71% en MATH-500 bajo un límite de 3.072 tokens de salida lo hace adecuado para resolver problemas de nivel universitario en un entorno interactivo donde el usuario puede ampliar el presupuesto de razonamiento.
- Atención al cliente en chino e inglés: el 85,57% en CMMLU y el 91,67% en IFEval indican buen seguimiento de instrucciones y conocimiento del dominio chino, útil para asistentes multi-turno con restricciones de formato estrictas.
- Evaluación de modelos y reproducibilidad: al incluir bench_results.json y conversion-report.json con mediciones sin editar, el repositorio sirve como referencia para comparar cuantizaciones EXL3 de MoE grandes en hardware de escritorio.
- Despliegue local en dos nodos DGX Spark: la pre-fragmentación TP=2 y el parche de SGLang permiten montar un servidor de inferencia de 280B en dos equipos de 128 GiB, útil para laboratorios con presupuesto limitado de centro de datos.
- Investigación sobre decodificación especulativa: el borrador DSpark de 20B y tres etapas permite medir el impacto de la especulación en throughput (83-86 tok/s en HumanEval y GSM8K con batch size 4) frente a decodificación estándar.

## Benchmarks y rendimiento

Todas las mediciones se realizaron contra el servidor SGLang TP=2 con temperatura 0,0, caché KV FP8 de 1.048.576 tokens y borrador DSpark greedy, sin reintentos.

| Benchmark | Protocolo | Modo | Aciertos / Total | Puntuación | Velocidad agregada (bs=4) |
|---|---|---|---|---|---|
| OpenAI HumanEval | Split oficial completo 164/164 | thinking=False | 160/164 | 97,56% | 83,17 tok/s |
| OpenAI GSM8K | Primeros 200 ítems deterministas | thinking=False | 190/200 | 95,0% | 86,19 tok/s |
| HF MATH-500 | 100 ítems estratificados, max_tokens=3072 | thinking=True | 71/100 | 71,0% | 72,47 tok/s |
| CMMLU | 201 ítems estratificados, 0-shot | thinking=False | 172/201 | 85,57% | no disponible |
| Google IFEval | 120 prompts verificables, prompt-level estricto | thinking=False | 110/120 | 91,67% | 63,34 tok/s |
| Wiki Perplexity | wiki.utf8, 10.395 tokens | SGLang input_token_logprobs | no aplica | PPL 4,9693 | NLL 1,60328 |

Prueba de needle-in-a-haystack (thinking=False, temperatura 0,0, aguja al 50% de profundidad, prefijo único por profundidad para forzar cold prefill):

| Profundidad | Tokens reales | Resultado | TTFT | Throughput de prefill | Throughput de decode |
|---|---|---|---|---|---|
| 32K | 31.694 | PASS (exact match) | 48,33 s | 655,7 tok/s | 36,36 tok/s |
| 128K | 126.463 | PASS (exact match) | 150,05 s | 842,8 tok/s | 32,52 tok/s |
| 256K | 252.879 | PASS (exact match) | 331,02 s | 763,9 tok/s | 34,26 tok/s |
| 512K | 505.652 | PASS (exact match) | 836,89 s | 604,2 tok/s | 34,17 tok/s |
| 1M | 1.007.259 | PASS (exact match) | 2.319,01 s | 434,3 tok/s | 20,91 tok/s |

Notas del autor: en HumanEval, dos de los cuatro fallos (HumanEval/38 y HumanEval/50) fueron NameError del arnés porque el modelo omitió reemitir helpers predefinidos en el prompt; los otros dos fallaron aserciones. En MATH-500, varios problemas agotaron el límite de 3.072 tokens antes de emitir la respuesta final.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 127 GB en disco; el despliegue se validó en 2 × 128 GiB de memoria unificada (DGX Spark, GB10), con pool de caché KV FP8 de 1.048.576 tokens.
- GPUs recomendadas: NVIDIA DGX Spark (GB10, SM 12.1); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU de consumo individual; requiere los dos nodos TP=2 documentados.
- Opciones de despliegue: SGLang con el parche sglang_overlay/ incluido y ExLlamaV3 compilado (exllamav3_ext). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 48,33 s a 32K y 2.319,01 s a 1M en cold prefill; decode de 36,36 tok/s a 32K y 20,91 tok/s a 1M; 83-86 tok/s agregados con bs=4 en HumanEval y GSM8K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-EXL3-3.23bpw (esta ficha) | 280B totales / 14B activos + 20B borrador | 1.048.576 tokens | Apache 2.0 | Hugging Face, EXL3, TP=2 pre-fragmentado | Cuantización EXL3 de ~3,23 bpw; validada en 2 × DGX Spark |
| baidu/ERNIE-5.5-Flash-Preview-FP8 | 280B totales / 14B activos | 1.048.576 tokens (según la ficha) | Apache 2.0 | Hugging Face, FP8 | Modelo base sin cuantizar; no cabe en 2 × 128 GiB según el autor |
| Otras cuantizaciones EXL3 de MoE grandes | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparables en la información disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se ofrece comparación numérica de rendimiento.

## Limitaciones y advertencias

- No existe línea base FP8 local sin cuantizar: el modelo completo de 280B en FP8 no cabe en 2 × 128 GiB, por lo que no se han medido ΔPPL ni ΔKLD frente al original; las cifras son referencias independientes, no una garantía de pérdida nula.
- Subconjuntos muestreados: solo HumanEval (164/164) usa el split oficial completo; GSM8K (N=200), CMMLU (N=201), IFEval (N=120) y MATH-500 (N=100, con tope de 3.072 tokens) son subconjuntos deterministas.
- Disposición TP=2 específica de hardware: los pesos están pre-fragmentados en rank0/ y rank1/ y requieren el parche sglang_overlay/ y una compilación de ExLlamaV3; no es un checkpoint portable a otras configuraciones sin reconversión.
- Proyecto de aprendizaje personal: el autor advierte de posibles asperezas y pide informes de errores; no hay garantía de mantenimiento.
- Idiomas limitados a chino e inglés; no se documenta soporte de español ni de otras lenguas.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking con presupuesto de tokens limitado puede truncar el razonamiento en problemas matemáticos difíciles.
- En HumanEval se observaron fallos por omisión de helpers predefinidos en el prompt, lo que sugiere sensibilidad al contexto de la tarea en generación de código.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/murphy01242/ERNIE-5.5-Flash-EXL3-3.23bpw
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8
- Registros de evaluación: bench_results.json (incluido en el repositorio)
- Informe de conversión: conversion-report.json (incluido en el repositorio)
- Parche de SGLang: ./sglang_overlay/ (incluido en el repositorio)
- Gráficas de benchmarks: ./assets/benchmark_scores.png y ./assets/throughput_and_niah.png (incluidas en el repositorio)
