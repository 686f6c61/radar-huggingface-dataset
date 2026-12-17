# kozhash/inkling2-dynamic-loop-router

## Resumen

`kozhash/inkling2-dynamic-loop-router` es un router de salida temprana (early-exit) por token de 3,02 millones de parametros (6,04 MB en FP16) entrenado sobre los estados ocultos congelados del modelo `thinkingmachines/TML-d24-varloop-research`, un transformer con bucles ("looped transformer") de la familia Inkling 2. El router decide, para cada token generado, cuantas pasadas por el bloque de capas necesita, permitiendo un calculo adaptativo en lugar de un numero fijo de pasadas.

El paquete incluye tambien un motor de decodificacion denominado Pass-Forward Cache-Copy, que sincroniza las dos caches KV y los cuatro estados de convolucion corta entre las distintas ranuras de pasada del bucle. El resultado es una mejora de latencia y consumo energetico medible: en una NVIDIA B200, el modo `dynamic_balanced` reduce el tiempo total de evaluacion de 415,7 s (linea base `fixed_3`) a 284,6 s (1,46x de aceleracion) con una puntuacion media de 53,33 % frente a 53,81 %, y ahorra un 22,0 % de FLOPs y un 27,8 % de energia.

Es relevante porque demuestra que el enrutamiento dinamico de profundidad en modelos con bucles puede reducir el coste computacional sin degradar de forma apreciable la calidad, con puntos operativos calibrados (Pareto) que permiten elegir entre velocidad y precision. El modelo base y el router se publican bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router MLP sobre transformer con bucles (looped transformer); el router es un modulo independiente de salida temprana por token |
| Parametros totales | 3.019.266 (router); el modelo base `TML-d24-varloop-research` tiene 3,40B-7,40B de parametros activos segun el numero de pasadas |
| Parametros activos | No aplica al router (no es MoE). Modelo base: 3,40B (1 pasada) a 7,40B (5 pasadas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el router se distribuye en FP16/BF16; el modelo base en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `router_bundle.pt` (PyTorch); modelo base en safetensors via Transformers |

## Arquitectura y entrenamiento

El router es un MLP de 3,02 M de parametros que recibe los estados ocultos del modelo base congelado y predice, token a token, si continuar el bucle o salir. Se entrena en dos fases documentadas en el repositorio: `stage2_extract_b200.py` extrae los estados ocultos y `stage3_train_router.py` entrena el router. El bundle incluye cinco puntos operativos calibrados en la frontera de Pareto: `ultra_fast`, `fast`, `balanced`, `quality` y `ultra_quality`, definidos por los umbrales `tau1` y `tau2`.

El modelo base `TML-d24-varloop-research` es un transformer con bucles de 24 capas logicas por pasada; cada pasada adicional anade 12 capas logicas (24 con 1 pasada, 36 con 2, 48 con 3, 60 con 4, 72 con 5). El motor de decodificacion Pass-Forward Cache-Copy sincroniza las dos caches KV y los cuatro estados de convolucion corta entre las ranuras de pasada, lo que permite reutilizar el estado entre pasadas sin recomputar desde cero. No se detalla en la informacion disponible el numero de tokens de entrenamiento del router ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con profundidad de computo adaptativa por token.
- Enrutamiento dinamico de pasadas (early-exit) con cinco puntos operativos calibrados.
- Decodificacion con cache-copy que sincroniza caches KV y estados de convolucion corta.
- Soporte de modo `reasoning_effort="none"` en la plantilla de chat del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- **Inferencia de bajo coste en produccion**: el modo `dynamic_fast` reduce el tiempo de generacion a 254,6 s frente a 415,7 s de la linea base `fixed_3` (1,63x de aceleracion) con una puntuacion media de 53,07 % frente a 53,81 %, adecuado para servicios donde la latencia importa mas que el ultimo punto de precision.
- **Despliegue con restricciones energeticas**: el modo `dynamic_balanced` ahorra un 27,8 % de energia frente a `fixed_3` y un 54,6 % frente a `fixed_5` en B200, util en entornos con presupuesto termico o electrico limitado.
- **Evaluacion comparativa de profundidad adaptativa**: los scripts `stage4_official_b200.py` y los JSON en `results/` permiten reproducir los 11 benchmarks oficiales de Thinking Machines y comparar modos fijos frente a dinamicos.
- **Investigacion en transformers con bucles**: el router sirve como base para estudiar el compromiso entre numero de pasadas, calidad y coste en arquitecturas looped, con puntos de operacion ya calibrados.
- **Generacion causal con control de calidad**: el modo `dynamic_quality` mantiene una perplejidad de 8,729 en WikiText-2 (frente a 8,638 de `fixed_3`) con un 21,8 % de ahorro energetico, adecuado para tareas donde la fidelidad del texto es prioritaria.
- **Prototipado en GPU consumer**: el router ocupa 6,04 MB en FP16 y el modelo base cabe en GPUs de gama alta; el repositorio incluye resultados de ejecuciones en T4, lo que facilita pruebas en entornos de menor presupuesto.

## Benchmarks y rendimiento

Resultados agregados en 11 benchmarks oficiales de Thinking Machines (NVIDIA B200, BF16, `batch_size=1`, `reasoning_effort="none"`):

| Modo | Puntuacion media (7 activos / 11) | Pasadas medias | Capas logicas | Parametros activos | FLOPs ahorrados vs 3p / 5p | Tiempo total | Aceleracion vs 3p / 5p | Energia GPU | Energia ahorrada vs 3p / 5p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `fixed_1` | 49,14 % / 31,27 % | 1,00 | 24,0 | 3,40B | 37,0 % / 54,1 % | 200,4 s | 2,07x / 3,33x | 60,15 kJ | 51,9 % / 69,7 % |
| `fixed_2` | 52,48 % / 33,39 % | 2,00 | 36,0 | 4,40B | 18,5 % / 40,5 % | 285,7 s | 1,46x / 2,34x | 87,17 kJ | 30,3 % / 56,2 % |
| `fixed_3` (linea base) | 53,81 % / 34,24 % | 3,00 | 48,0 | 5,40B | 0,0 % / 27,0 % | 415,7 s | 1,00x / 1,61x | 125,09 kJ | 0,0 % / 37,1 % |
| `fixed_4` | 53,43 % / 34,00 % | 4,00 | 60,0 | 6,40B | -18,5 % / 13,5 % | 545,9 s | 0,76x / 1,22x | 163,17 kJ | -30,4 % / 17,9 % |
| `fixed_5` | 52,86 % / 33,64 % | 5,00 | 72,0 | 7,40B | -37,0 % / 0,0 % | 667,4 s | 0,62x / 1,00x | 198,84 kJ | -59,0 % / 0,0 % |
| `dynamic_balanced` | 53,33 % / 33,94 % | 1,81 | 33,7 | 4,21B | 22,0 % / 43,1 % | 284,6 s | 1,46x / 2,35x | 90,32 kJ | 27,8 % / 54,6 % |
| `dynamic_fast` | 53,07 % / 33,77 % | 1,55 | 30,6 | 3,95B | 26,8 % / 46,6 % | 254,6 s | 1,63x / 2,62x | 82,50 kJ | 34,0 % / 58,5 % |

Frontera de Pareto en decodificacion causal en vivo (WikiText-2 + generacion mixta, B200):

| Modo | PPL WikiText-2 | Acuerdo top-1 vs 3p | Throughput | TPOT | Aceleracion vs 3p / 5p | Pasadas medias | Energia (J/tok) | Energia ahorrada vs 3p / 5p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `fixed_3` (linea base) | 8,638 | 100,00 % | 5,39 tok/s | 190,4 ms | 1,00x / 1,57x | 3,00 | 51,57 | 0,0 % / 36,6 % |
| `fixed_5` | 8,828 | 96,88 % | 3,43 tok/s | 300,6 ms | 0,64x / 1,00x | 5,00 | 81,30 | -57,6 % / 0,0 % |
| `random_matched` | 8,983 | 91,15 % | 7,85 tok/s | 130,6 ms | 1,46x / 2,29x | 1,88 | 36,11 | 30,0 % / 55,6 % |
| `heuristic_matched` | 9,059 | 91,67 % | 6,48 tok/s | 158,8 ms | 1,20x / 1,89x | 2,33 | 42,52 | 17,5 % / 47,7 % |
| `dynamic_fast` | 9,000 | 92,71 % | 10,12 tok/s | 101,4 ms | 1,88x / 2,95x | 1,28 | 28,42 | 44,9 % / 65,0 % |
| `dynamic_balanced` | 8,795 | 94,79 % | 8,37 tok/s | 122,6 ms | 1,55x / 2,44x | 1,70 | 34,08 | 33,9 % / 58,1 % |
| `dynamic_quality` | 8,729 | 96,88 % | 7,06 tok/s | 145,8 ms | 1,31x / 2,06x | 2,14 | 40,31 | 21,8 % / 50,4 % |

## Requisitos de hardware

- VRAM estimada para el router: 6,04 MB en FP16; el modelo base `TML-d24-varloop-research` requiere VRAM proporcional a su tamano (3,40B-7,40B de parametros activos segun pasadas) en BF16.
- GPU recomendadas: NVIDIA B200 (191,5 GB HBM3e) para las mediciones publicadas; el repositorio incluye resultados de ejecuciones en T4.
- GPU consumer: no se especifica en la informacion disponible; el modelo base es grande para GPUs consumer de gama media.
- Opciones de despliegue: `transformers` 5.26.0 con el motor `DynamicInkling2Engine` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en B200, `dynamic_fast` alcanza 10,12 tok/s con TPOT de 101,4 ms; `dynamic_balanced` 8,37 tok/s con TPOT de 122,6 ms; `fixed_3` 5,39 tok/s con TPOT de 190,4 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kozhash/inkling2-dynamic-loop-router` | 3,02M (router) + base 3,40B-7,40B activos | No disponible | 53,33 % medio (dynamic_balanced) | Apache 2.0 | Hugging Face, codigo en GitHub |
| `thinkingmachines/TML-d24-varloop-research` | Base looped transformer | No disponible | Linea base `fixed_3`: 53,81 % | No disponible | Hugging Face |
| Modelos de salida temprana comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada otros routers de salida temprana directamente comparables; la comparativa principal es frente al propio modelo base en modo de pasadas fijas (`fixed_1` a `fixed_5`).

## Limitaciones y advertencias

- El router se entrena sobre los estados ocultos congelados de un modelo base concreto (`TML-d24-varloop-research`); no es transferible a otras arquitecturas sin reentrenamiento.
- La puntuacion media del modo `dynamic_balanced` (53,33 %) es ligeramente inferior a la linea base `fixed_3` (53,81 %), por lo que existe una perdida pequena de calidad a cambio de velocidad.
- En decodificacion causal, `dynamic_fast` presenta una perplejidad de 9,000 frente a 8,638 de `fixed_3` y un acuerdo top-1 del 92,71 %, lo que implica divergencia respecto a la linea base.
- El acuerdo top-1 de `dynamic_quality` (96,88 %) es identico al de `fixed_5`, pero con menor coste; aun asi, no alcanza el 100 %.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del router.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `TML-d24-varloop-research` tiene licencia no disponible en la informacion proporcionada, lo que debe verificarse antes de produccion.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; es un proyecto de investigacion reciente (creado en diciembre de 2026) sin validacion externa extensa.
- El articulo de investigacion completo esta en ruso (`article_dynamic_looping_ru.md`), lo que puede limitar la revision por parte de equipos no rusohablantes.

## Enlaces

- Hugging Face: https://huggingface.co/kozhash/inkling2-dynamic-loop-router
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio GitHub: https://github.com/kozhash/inkling2-dynamic-loop-router
- Articulo de investigacion (ruso): `article_dynamic_looping_ru.md` en el repositorio
