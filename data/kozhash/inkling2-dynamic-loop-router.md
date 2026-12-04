# kozhash/inkling2-dynamic-loop-router

## Resumen

Dynamic Loop Router for Inkling 2 es un router de salida temprana (early-exit) por token, de 3,02 millones de parametros (6,04 MB en FP16), entrenado sobre los estados ocultos congelados del modelo base `thinkingmachines/TML-d24-varloop-research`. Lo desarrolla el usuario kozhash y se publica bajo licencia Apache 2.0. Su funcion no es generar texto por si mismo, sino decidir, para cada token y en cada pasada de bucle, si conviene detener el calculo o continuar, permitiendo un ahorro adaptativo de computo en un transformer con bucles (looped transformer).

El interes practico esta en que convierte un modelo de profundidad fija en un sistema de computo adaptativo: los tokens faciles salen tras una o dos pasadas y los dificiles reciben mas. Segun los resultados publicados en la model card, en una NVIDIA B200 el modo `dynamic_balanced` alcanza una puntuacion media del 53,33% en 7 benchmarks oficiales (frente al 53,81% de la linea base de 3 pasadas) con 1,81 pasadas de media, un 22,0% menos de FLOPs y un 27,8% menos de energia, manteniendo una velocidad 1,46x superior.

El paquete incluye el motor de decodificacion Pass-Forward Cache-Copy, que sincroniza las dos cachas KV y los cuatro estados de convolucion corta entre las ranuras de pasada, ademas de cinco puntos de operacion calibrados (`ultra_fast`, `fast`, `balanced`, `quality`, `ultra_quality`). Es relevante ahora porque demuestra que el enrutamiento dinamico por token puede reducir coste energetico y latencia en inferencia de modelos con bucles sin degradar de forma apreciable la calidad, un area activa de investigacion en eficiencia de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router MLP de salida temprana sobre transformer con bucles (looped transformer); motor de decodificacion Pass-Forward Cache-Copy |
| Parametros totales | 3.019.266 (router); modelo base: no disponible con precision, ~3,40B activos con 1 pasada y 5,40B con 3 pasadas segun la tabla de resultados |
| Parametros activos | 3,40B (1 pasada) a 7,40B (5 pasadas) en el modelo base; router: 3,02M siempre activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `router_bundle.pt` (PyTorch, incluye `state_dict` y puntos de operacion); modelo base en formato transformers |

## Arquitectura y entrenamiento

El router es una red MLP de 3.019.266 parametros que recibe los estados ocultos del modelo base congelado y produce, por token, una decision de continuar o salir del bucle. Se entrena en dos etapas documentadas en el repositorio: `stage2_extract_b200.py` extrae estados ocultos y `stage3_train_router.py` entrena el router. El modelo base `TML-d24-varloop-research` es un transformer con bucles de 24 capas logicas que puede ejecutar entre 1 y 5 pasadas, con lo que la profundidad efectiva varia de 24 a 120 capas logicas (48 a 72 en los modos evaluados). La innovacion clave es el motor Pass-Forward Cache-Copy, que sincroniza las dos cachas KV y los cuatro estados de convolucion corta entre ranuras de pasada, algo necesario para que la decodificacion autoregresiva sea correcta al reutilizar estado entre pasadas.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento del router ni la composicion del dataset, mas alla de que se usan los estados ocultos del modelo base. Los cinco puntos de operacion (`ultra_fast`, `fast`, `balanced`, `quality`, `ultra_quality`) se calibran como umbrales `tau1` y `tau2` sobre la distribucion de decisiones del router. El modelo base emplea un parametro `reasoning_effort` que en las evaluaciones se fija a `"none"`.

## Capacidades

- Enrutamiento dinamico por token: decide el numero de pasadas de computo en funcion de la dificultad del token.
- Salida temprana adaptativa: reduce FLOPs y energia en tokens faciles sin reentrenar el modelo base.
- Puntos de operacion calibrados: cinco perfiles que trazan una frontera de Pareto entre calidad, latencia y energia.
- Decodificacion con Pass-Forward Cache-Copy: mantiene coherencia de cachas KV y estados de convolucion entre pasadas.
- Generacion de texto autoregresiva a traves del motor `DynamicInkling2Engine` (metodo `generate_greedy`).
- Soporte de plantilla de chat del modelo base (`apply_chat_template`).
- Metricas de instrumentacion: `avg_passes`, `tok_per_s` y medicion de tiempo opcional.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia con presupuesto energetico ajustado: usar el modo `dynamic_fast` o `ultra_fast` para reducir el consumo por token hasta un 44,9% frente a la linea base de 3 pasadas, util en despliegues con coste electrico o termico limitado.
- Servicio de chat de baja latencia: el modo `dynamic_fast` alcanza 10,12 tok/s y 101,4 ms de TPOT en B200, adecuado para aplicaciones interactivas donde la latencia percibida es critica.
- Procesamiento por lotes de alta calidad: el modo `dynamic_quality` mantiene un 96,88% de acuerdo top-1 con la linea base de 3 pasadas y una perplejidad de 8,729 en WikiText-2, apropiado para generacion offline donde prima la fidelidad.
- Investigacion en computo adaptativo: el repositorio incluye scripts reproducibles (`stage2`, `stage3`, `stage4`) para replicar la extraccion de estados, el entrenamiento del router y la evaluacion, util para estudiar politicas de early-exit.
- Despliegue en GPUs de gama anterior: los resultados incluyen ejecuciones en T4 ademas de B200, lo que permite validar el enrutador en hardware mas modesto (aunque sin cifras detalladas en la informacion disponible).
- Optimizacion de pipelines existentes sobre el modelo base: al ser un router independiente que se carga sobre el modelo congelado, se puede integrar sin reentrenar `TML-d24-varloop-research`.
- Analisis de frontera calidad-coste: los cinco puntos de operacion permiten seleccionar el compromiso adecuado por caso de uso sin modificar el modelo.

## Benchmarks y rendimiento

Resultados agregados en 11 benchmarks oficiales de Thinking Machines, NVIDIA B200, BF16, batch_size=1:

| Modo | Media (7 activos / 11) | Pasadas medias | Capas logicas | Parametros activos | FLOPs ahorrados vs 3p / 5p | Tiempo total | Aceleracion vs 3p / 5p | Energia GPU total | Energia ahorrada vs 3p / 5p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `fixed_1` | 49,14% / 31,27% | 1,00 | 24,0 | 3,40B | 37,0% / 54,1% | 200,4 s | 2,07x / 3,33x | 60,15 kJ | 51,9% / 69,7% |
| `fixed_2` | 52,48% / 33,39% | 2,00 | 36,0 | 4,40B | 18,5% / 40,5% | 285,7 s | 1,46x / 2,34x | 87,17 kJ | 30,3% / 56,2% |
| `fixed_3` (base) | 53,81% / 34,24% | 3,00 | 48,0 | 5,40B | 0,0% / 27,0% | 415,7 s | 1,00x / 1,61x | 125,09 kJ | 0,0% / 37,1% |
| `fixed_4` | 53,43% / 34,00% | 4,00 | 60,0 | 6,40B | -18,5% / 13,5% | 545,9 s | 0,76x / 1,22x | 163,17 kJ | -30,4% / 17,9% |
| `fixed_5` | 52,86% / 33,64% | 5,00 | 72,0 | 7,40B | -37,0% / 0,0% | 667,4 s | 0,62x / 1,00x | 198,84 kJ | -59,0% / 0,0% |
| `dynamic_balanced` | 53,33% / 33,94% | 1,81 | 33,7 | 4,21B | 22,0% / 43,1% | 284,6 s | 1,46x / 2,35x | 90,32 kJ | 27,8% / 54,6% |
| `dynamic_fast` | 53,07% / 33,77% | 1,55 | 30,6 | 3,95B | 26,8% / 46,6% | 254,6 s | 1,63x / 2,62x | 82,50 kJ | 34,0% / 58,5% |

Frontera de Pareto en decodificacion causal (WikiText-2 + generacion mixta, B200):

| Modo | PPL WikiText-2 | Acuerdo top-1 vs 3p | Throughput | TPOT | Aceleracion vs 3p / 5p | Pasadas medias | Energia (J/tok) | Energia ahorrada vs 3p / 5p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `fixed_3` (base) | 8,638 | 100,00% | 5,39 tok/s | 190,4 ms | 1,00x / 1,57x | 3,00 | 51,57 | 0,0% / 36,6% |
| `fixed_5` | 8,828 | 96,88% | 3,43 tok/s | 300,6 ms | 0,64x / 1,00x | 5,00 | 81,30 | -57,6% / 0,0% |
| `random_matched` | 8,983 | 91,15% | 7,85 tok/s | 130,6 ms | 1,46x / 2,29x | 1,88 | 36,11 | 30,0% / 55,6% |
| `heuristic_matched` | 9,059 | 91,67% | 6,48 tok/s | 158,8 ms | 1,20x / 1,89x | 2,33 | 42,52 | 17,5% / 47,7% |
| `dynamic_fast` | 9,000 | 92,71% | 10,12 tok/s | 101,4 ms | 1,88x / 2,95x | 1,28 | 28,42 | 44,9% / 65,0% |
| `dynamic_balanced` | 8,795 | 94,79% | 8,37 tok/s | 122,6 ms | 1,55x / 2,44x | 1,70 | 34,08 | 33,9% / 58,1% |
| `dynamic_quality` | 8,729 | 96,88% | 7,06 tok/s | 145,8 ms | 1,31x / 2,06x | 2,14 | 40,31 | 21,8% / 50,4% |

## Requisitos de hardware

- El router en si ocupa 6,04 MB en FP16, por lo que cabe en cualquier GPU con memoria libre suficiente para el modelo base.
- El modelo base requiere ejecutar entre 1 y 5 pasadas con 3,40B a 7,40B parametros activos; la VRAM estimada no se detalla en la informacion disponible, pero en BF16 exige decenas de GB.
- GPU recomendadas segun las pruebas publicadas: NVIDIA B200 (191,5 GB HBM3e) para las cifras completas; tambien se validó en T4 para el router.
- No se confirma que quepa en GPU de consumo tipo RTX 4090; el modelo base de 3,40B-7,40B activos en BF16 probablemente supere los 24 GB, aunque no hay dato explicito.
- Opciones de despliegue: `transformers` (version 5.26.0 en las pruebas) con `Inkling2LoopForConditionalGeneration`, mas `router_lib.py` con `DynamicInkling2Engine` y `DynamicLoopRouter`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en B200: de 5,39 tok/s (TPOT 190,4 ms) en `fixed_3` a 10,12 tok/s (TPOT 101,4 ms) en `dynamic_fast`.
- Medicion de energia directa via NVML (`pynvml`, muestreo a 40 Hz).

## Comparativa con modelos similares

No se dispone de modelos comparables de enrutamiento dinamico en la informacion proporcionada. La comparacion mas directa es interna, entre los modos del propio sistema:

| Sistema | Parametros activos | Pasadas | Calidad relativa | Energia (J/tok) | Licencia |
|---|---|---:|---|---:|---|
| `fixed_3` (linea base) | 5,40B | 3,00 | 100% (referencia) | 51,57 | Apache 2.0 |
| `fixed_5` | 7,40B | 5,00 | 96,88% acuerdo top-1 | 81,30 | Apache 2.0 |
| `random_matched` | no disponible | 1,88 | 91,15% acuerdo top-1 | 36,11 | Apache 2.0 |
| `heuristic_matched` | no disponible | 2,33 | 91,67% acuerdo top-1 | 42,52 | Apache 2.0 |
| `dynamic_fast` | 3,95B | 1,28 | 92,71% acuerdo top-1 | 28,42 | Apache 2.0 |
| `dynamic_balanced` | 4,21B | 1,70 | 94,79% acuerdo top-1 | 34,08 | Apache 2.0 |
| `dynamic_quality` | no disponible | 2,14 | 96,88% acuerdo top-1 | 40,31 | Apache 2.0 |

## Limitaciones y advertencias

- El router depende del modelo base `thinkingmachines/TML-d24-varloop-research`; no funciona de forma autonoma ni con otros modelos.
- El repositorio tiene 0,0 GB y 0 descargas en el momento de la consulta: no hay evidencia de validacion por terceros ni de mantenimiento a largo plazo.
- Los resultados proceden de una unica GPU (B200) y `batch_size=1`; el rendimiento en lotes mayores y en otras GPUs no esta documentado.
- El articulo de investigacion completo esta en ruso (`article_dynamic_looping_ru.md`), lo que puede limitar la revision por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad; el router hereda los del modelo base sin analisis adicional.
- En `fixed_4` y `fixed_5` el coste supera al de la linea base de 3 pasadas en FLOPs y energia, lo que muestra que mas pasadas no implican mejor calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse por separado.
- No hay informacion sobre idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en produccion multilingue o con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kozhash/inkling2-dynamic-loop-router
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Articulo de investigacion (ruso, en el repositorio): `article_dynamic_looping_ru.md`
- Scripts reproducibles en el repositorio: `stage2_extract_b200.py`, `stage3_train_router.py`, `stage4_official_b200.py`
- Graficas de resultados en el repositorio: `charts/pareto_b200.png`, `charts/official_benchmarks_b200.png`, `charts/total_resources_b200.png`
- Resultados en bruto: `results/` (JSON de B200 y T4)
