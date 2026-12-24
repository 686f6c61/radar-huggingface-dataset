# 0xMagnus/Looped-DeepSeek-V4.1-Flash-1214

## Resumen

Looped-DeepSeek-V4.1-Flash-1214 es un sidecar recurrente de 35,4 millones de parametros (135 MiB en disco en FP32, 70,8 MB en BF16) que se acopla sobre el modelo base DeepSeek-V4.1-Flash-1214 para anadir profundidad adaptativa mediante un transformer en bucle (looped transformer) con phase-gating y halting adaptativo. Lo publica el usuario 0xMagnus bajo licencia MIT y se distribuye como reemplazo directo (drop-in replacement): los pesos FP8 y MXFP4 del modelo base no se modifican y el sidecar solo aporta un pequeno conjunto adicional de parametros que se ejecuta de forma iterativa.

El problema que aborda es el coste computacional del razonamiento recurrente en modelos de gran tamano: en lugar de ejecutar siempre el mismo numero de pasos, el sidecar decide dinamicamente cuantos bucles aplicar segun la dificultad de la tarea, con un umbral de parada (`HALT_TAU=0.50`) y un mecanismo de phase-gating que separa la fase de razonamiento de la de generacion directa. Segun los datos del autor, esto mejora el total combinado de cuatro suites de evaluacion de 307/333 (92,19 %) a 314/333 (94,29 %), con un 3,3 % menos de tokens totales, y mantiene velocidades de decodificacion cercanas al modelo sin bucle.

Su relevancia actual radica en que demuestra que se puede incrementar la capacidad de razonamiento de un modelo frontera con un adaptador de apenas 135 MiB entrenado y evaluado localmente sobre 4 GPU NVIDIA DGX Spark GB10, sin reentrenar el modelo base ni cambiar su formato de pesos FP8/MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer recurrente (sidecar) sobre DeepSeek-V4.1-Flash-1214; phase-gating y halting adaptativo (HALT_TAU=0,50) |
| Parametros totales | 35,4M (solo el sidecar); parametros del modelo base: no disponible |
| Parametros activos | no disponible (no se indica que el sidecar sea MoE) |
| Longitud de contexto | 1M tokens durante las evaluaciones locales; contexto nativo del base: no disponible |
| Tipos de cuantizacion | FP32 (141,5 MB en disco), BF16 (70,8 MB); pesos del base en FP8 y MXFP4 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | No especificado en la informacion disponible (el base usa FP8 y MXFP4) |

## Arquitectura y entrenamiento

El modelo es un sidecar recurrente de tipo looped transformer que se ejecuta de forma iterativa sobre las representaciones del modelo base DeepSeek-V4.1-Flash-1214. Incorpora phase-gating, que permite separar la fase de razonamiento (etiquetas think) de la fase de generacion directa, y un mecanismo de halting adaptativo controlado por el umbral HALT_TAU=0,50, que decide cuando detener el bucle. El autor describe el sidecar como un drop-in replacement: los pesos FP8 y MXFP4 del modelo base permanecen intactos y solo se anaden los 35,4M de parametros del adaptador.

Los datos de entrenamiento no se detallan en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. El autor publica un registro experimental completo (RESEARCH_LOG.md) con digests SHA-256 y logs de entrenamiento, y la evaluacion se realizo con harnesses congelados sobre 4 GPU NVIDIA DGX Spark GB10 (TP=4, contexto de 1M, 0 errores) y contenedores Docker aislados para las tareas DeepSWE. El checkpoint de la release corresponde al paso step-000450 con HALT_TAU=0,50.

## Capacidades

- Generacion de texto y razonamiento en profundidad adaptativa: el bucle recurrente se ejecuta un numero variable de pasos segun la dificultad de la tarea.
- Razonamiento matematico de nivel olimpiada (evaluado en AIME 25 y HMMT con 30/30 y 31/33 respectivamente en la release).
- Generacion de codigo y resolucion de tareas de programacion competitiva (LiveCodeBench) y de ingenieria de software agentica (DeepSWE).
- Capacidad multimodal de entrada: el pipeline declarado es image-text-to-text.
- Uso agentico de largo horizonte con llamadas a herramientas (evaluado en Agentic19 y DeepSWE con hasta 1M de contexto).
- Decodificacion con phase split: la fase think se decodifica con T=1 rapido y la generacion posterior puede usar cache de prefijo.
- Halting adaptativo: control explicito del numero de iteraciones mediante HALT_TAU.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Razonamiento matematico asistido: el sidecar aumenta la profundidad de computo en problemas de competicion; en las pruebas del autor alcanza 61/63 en el conjunto de olimpiada con 30/30 en AIME 25, adecuado para tutores o verificadores de soluciones.
- Generacion de codigo competitivo: en LiveCodeBench 53 obtiene 50/53 (94,3 %) y 18/20 en el subconjunto hard20_disjoint, por lo que sirve para pipelines de resolucion de problemas con validacion automatica.
- Agentes de ingenieria de software: ejecutado sobre DeepSWE con contexto de 1M y c=2, el modelo completo resuelve tareas de 50 a 150 pasos en contenedores Docker; el sidecar reduce un 6,1 % de tokens en Agentic19 respecto al modelo sin bucle.
- Asistente de razonamiento con control de coste: el halting adaptativo con HALT_TAU=0,50 permite fijar el presupuesto de iteraciones, reduciendo un 5,7 % los tokens en GPQA Diamond y un 3,3 % en el global de las cuatro suites.
- Despliegue en hardware limitado de memoria: el sidecar ocupa 135 MiB en FP32 y 70,8 MB en BF16, de modo que se puede anadir a un despliegue del base en 4 GPU DGX Spark GB10 sin reentrenar ni reformatear los pesos FP8.
- Servicios de generacion de codigo de baja latencia: la decodificacion con phase split alcanza 154,88 tok/s tras la fase think y 189,16 tok/s con cache de prefijo post-think, cifras cercanas al modelo sin bucle (188,8 tok/s directos), aptas para autocompletado.
- Filtrado y moderacion con paridad de rechazo: el autor reporta 238/240 en HarmBench-240, comparable a la base (237/240), para clasificacion de seguridad en un despliegue MIT.

## Benchmarks y rendimiento

Resultados publicados por el autor (Looped v2 step-000450 + HALT_TAU=0,50 frente a la version sin bucle T=1):

| Benchmark | Sin bucle (T=1) | Looped v2 + HALT_TAU=0,50 | Delta |
|---|---|---|---|
| Combinado 4 suites (n=333) | 307/333 (92,19 %) | 314/333 (94,29 %) | +7 tareas netas, -3,3 % tokens |
| GPQA Diamond (n=198, 32K) | 181/198 (91,41 %) | 185/198 (93,43 %) | +4,02 pp, -5,7 % tokens |
| LiveCodeBench 53 @ 64K | 47/53 (88,7 %) | 50/53 (94,3 %) | +5,6 pp (hard20_disjoint 18/20) |
| Olympiad Math (n=63, 64K) | 61/63 (96,83 %) | 61/63 (96,83 %) | empate, -7,5 % tokens |
| Agentic19 Solo (n=19) | 18/19 (94,7 %) | 18/19 (94,7 %) | empate, -6,1 % tokens |
| DeepSWE (n=10, 1M, c=2) | 8/10 (80,0 %) | 7/10 (70,0 %) | -1 tarea |
| Decodificacion directa de codigo (ITL) | 188,8 tok/s | 158,47 tok/s | +47,0 % frente a T=3 sin phase-gating |
| Phase split decode (think -> generacion) | no aplica | 99,22 -> 154,88 tok/s | +16,6 % en fase think |
| Decodificacion post-think con cache de prefijo | no aplica | 189,16 tok/s | nivel con T=1 |

## Requisitos de hardware

- VRAM del sidecar: 135 MiB en FP32 y 70,8 MB en BF16 adicionales sobre los requisitos del modelo base, cuyo consumo no se detalla.
- Hardware de las evaluaciones publicadas: 4 GPU NVIDIA DGX Spark GB10 con TP=4 y contexto de 1M; las tareas DeepSWE se ejecutaron en contenedores Docker mediante un endpoint local del cluster.
- GPU consumer: no se indica soporte ni requisitos minimos; el impacto del sidecar es pequeno en memoria, pero la viabilidad depende del modelo base.
- Opciones de despliegue: compatibilidad declarada con vLLM; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 158,47 tok/s directos (ITL de 6,310 ms, 133,60 tok/s end-to-end) y hasta 189,16 tok/s con cache de prefijo post-think; la fase think decodifica a 99,22 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-1214 (sidecar) | 35,4M adicionales | 1M (evaluado) | MIT | 314/333 en combinado; GPQA 93,43 % |
| DeepSeek-V4.1-Flash-1214 sin bucle | No disponible | 1M (evaluado) | MIT | 307/333 en combinado; GPQA 91,41 % |
| Looped v1 (Arm S1-A, T=3, PG) | No disponible | No disponible | No disponible | 310/333 en combinado |

No se disponen datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento depende del checkpoint del modelo base; la model card citada se refiere al de 0xMagnus y a la release step-000450 + HALT_TAU=0,50, no a versiones intermedias.
- En tareas de ingenieria agentica de largo horizonte el sidecar no mejora al base: DeepSWE obtiene 7/10 frente a 8/10, aunque con un error de reintento en `meriyah`; hay que tenerlo en cuenta en produccion.
- Los fallos en matematicas de olimpiada se concentran en casos concretos (hmmt_feb26_07 y hmmt_feb26_17); el autor documenta diferencias de hasta 1,94e-81 en soluciones equivalentes segun la evaluacion.
- Los benchmarks son autoinformados por el autor y no se dispone de validacion independiente.
- Idiomas limitados a ingles y chino; no hay indicacion de cobertura multilingue.
- Licencia MIT, sin restricciones de uso comercial identificadas en la informacion disponible.
- El sidecar no es autonomo: requiere el modelo base DeepSeek-V4.1-Flash-1214 y la instrumentacion de bucle (T, phase-gating, HALT_TAU) en el motor de inferencia; la reduccion de un 3,3 % de tokens no compensa la caida de velocidad directa (158,47 frente a 188,8 tok/s) en todas las cargas.
- El repositorio ocupa 0,1 GB y los pesos del base no incluidos; la distribucion no tiene verificado soporte en llama.cpp, Ollama ni TGI.
- Riesgo de alucinacion: no se aportan tasas de alucinacion; las metricas de rechazo (smoke20 y HarmBench-240) miden rechazos, no calidad de respuesta.

## Enlaces

- Hugging Face: https://huggingface.co/0xMagnus/Looped-DeepSeek-V4.1-Flash-1214
- Modelo base (autor): https://huggingface.co/0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Registro de investigacion: RESEARCH_LOG.md (en el repositorio de Hugging Face)
- Paper referenciado: arXiv:2610.02185
