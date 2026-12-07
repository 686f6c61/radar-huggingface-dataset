# maxgfr/s6-cast-pico

## Resumen

s6-cast-pico es un modelo de predicción de series temporales probabilística publicado por el autor independiente maxgfr dentro del proyecto skycmd. Se trata de un encoder s6 con pesos ternarios y 369.792 parámetros que, a partir de hasta 2.048 puntos históricos, devuelve nueve cuantiles (los deciles) para cada uno de los siguientes 64 pasos, y horizontes mayores mediante roll-out iterativo con salida temprana. Su implementación es 100 % en Rust y se distribuye en formato GGUF, con un tamaño de fichero de 143 KB.

El modelo es relevante no por su rendimiento, sino por su transparencia metodológica: el autor lo publica explícitamente como un resultado negativo. La puerta de validación pre-registrada exigía superar a FLAIR sin entrenamiento en GIFT-Eval (nGMASE ≤ 0,838 y nWQL ≤ 0,587); s6-cast-pico obtuvo 0,9471 y 0,6646, fallando ambas métricas. Tampoco alcanza el objetivo de superar a TinyCast (0,774 / 0,545). La model card indica de forma literal que no está recomendado para uso.

La segunda versión de la línea, s6-cast2-pico, también falló su puerta (0,8847 / 0,6190), por lo que el proyecto declara cerrada esta vía y ofrece como predictor operativo el port de TinyCast. El interés técnico reside en la arquitectura compacta con pesos ternarios, el mecanismo de salida temprana calibrado y la reproducibilidad completa del pipeline de evaluación sobre GIFT-Eval.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder s6 sobre parches de 32 puntos, 2 bloques con pesos compartidos ejecutados en bucle dos veces, salida temprana tras cada bucle, d=96, 2 cabezas |
| Parámetros totales | 369.792 (el campo safetensors del repo indica 103.584, discrepancia no aclarada en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 parches = 2.048 puntos de histórico |
| Tipos de cuantización | Pesos ternarios (formato nativo del modelo); no se detallan otras variantes |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tag `skycmd-cast`) |

## Arquitectura y entrenamiento

El modelo es un encoder s6 que opera sobre parches de 32 puntos. Consta de dos bloques con pesos compartidos que se ejecutan en bucle dos veces, con una salida (exit) tras cada iteración; la dimensión interna es 96 con 2 cabezas de atención. El contexto cubre 64 parches (2.048 puntos) y el decodificador produce 2 parches de horizonte (64 puntos) con nueve salidas de cuantil. Los pesos son ternarios, lo que explica el reducido tamaño de 143 KB.

El mecanismo de salida temprana detiene una pasada cuando la mediana de un exit se desplaza menos de `exit_tolerance` respecto al exit anterior; el fichero almacena el valor 0,012839192, elegido mediante calibración sobre 2.000 ventanas sintéticas (α 0,05, δ 0,02). El modelo se entrenó sobre el dataset skycmd-series y sobre generadores sintéticos (muestra fija en skycmd-cast-synth). No incorpora Parallax ni XSA, que la receta pre-registrada no adoptó, lo que resulta en 369.792 parámetros frente a los 388.320 de la pre-registración. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO (poco probable en un modelo de forecasting).

## Capacidades

- Predicción probabilística de series temporales: devuelve nueve cuantiles (deciles) por paso.
- Horizonte directo de 64 pasos y horizontes mayores mediante roll-out iterativo.
- Entrada de hasta 2.048 puntos históricos por ventana.
- Salida temprana adaptativa por pasada, con umbral calibrado.
- Ejecución nativa en Rust y compilación a WASM para inferencia en navegador.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo puramente numérico.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Evaluación comparativa de métodos de forecasting: sirve como referencia reproducible de un resultado negativo en GIFT-Eval, útil para investigadores que quieran verificar la puerta pre-registrada y el harness de evaluación.
- Estudio de arquitecturas ternarias: su reducido tamaño (143 KB) y sus pesos ternarios lo hacen adecuado para analizar el impacto de la cuantización extrema en tareas de regresión secuencial.
- Investigación sobre salida temprana: el umbral calibrado y el esquema de exits permiten estudiar el compromiso entre coste computacional y calidad de predicción en modelos iterativos.
- Despliegue en navegador con WASM: la demo pública y la latencia medida (1.545 µs en WASM para 64 pasos sobre una serie sintética de 2.048 puntos) permiten prototipar forecasting en cliente sin backend.
- Series con comportamiento sanitario: es el único dominio donde su WQL (0,614) supera al del port de TinyCast (0,639), por lo que podría explorarse en ese nicho con cautela.
- Docencia y divulgación: ejemplo compacto y auditable de pipeline completo (entrenamiento, calibración, evaluación con gluonts) en Rust.

## Benchmarks y rendimiento

Evaluación sobre GIFT-Eval: 97 configuraciones, 371.330 ventanas, protocolo oficial (gluonts `evaluate_model`, 9 deciles); métricas normalizadas respecto al seasonal naive y promediadas geométricamente.

| Modelo | nGMASE | nWQL | nMSIS |
|---|---:|---:|---:|
| s6-cast-pico, sin flip (modelo reportado) | 0,9471 | 0,6646 | 0,7190 |
| s6-cast-pico, con flip | 0,9099 | 0,6417 | 0,6860 |
| Puerta: FLAIR sin entrenamiento (paper TinyCast) | 0,838 | 0,587 | no disponible |
| Objetivo: TinyCast publicado | 0,774 | 0,545 | no disponible |
| TinyCast, port del autor, con flip | 0,7856 | 0,5570 | 0,5781 |
| Seasonal naive, harness del autor | 0,9999 | 0,8876 | 2,6778 |

Desglose por término (MASE): 0,860 corto, 1,046 medio, 1,105 largo, frente a 0,756, 0,806 y 0,848 del port de TinyCast. Por dominio (MASE / WQL): Econ/Fin 1,018 / 0,901; Energy 1,080 / 0,800; Healthcare 0,760 / 0,614; Nature 0,862 / 0,467; Sales 0,753 / 0,457; Transport 0,833 / 0,644; Web/CloudOps 0,983 / 0,662. Peores configuraciones: `solar/10T/long` (MASE 2,729) y `solar/10T/medium` (2,282). 2.017 ventanas en 12 configuraciones sin observación en los últimos 2.048 puntos se predicen con seasonal naive en ambas pasadas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (143 KB en GGUF ternario); el cuello de botella es la ventana de entrada de 2.048 puntos, no el modelo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer sirve si se desea paralelizar lotes.
- Cabe en cualquier GPU consumer y en entornos sin GPU, incluido el navegador vía WASM.
- Opciones de despliegue: runtime propio del proyecto skycmd en Rust, compilación a WASM para navegador; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia medida: 799 µs en nativo y 1.545 µs en WASM, sobre una serie sintética con 2.048 puntos de histórico, un núcleo de Apple M5, mediana de 1.000 predicciones de 64 pasos a profundidad completa. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nGMASE / nWQL (GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s6-cast-pico | 369.792 | 2.048 puntos | 0,9471 / 0,6646 | Apache-2.0 | Hugging Face, GGUF |
| TinyCast (port del autor) | 146.505 | no disponible | 0,7856 / 0,5570 (con flip) | Apache-2.0 | Hugging Face |
| FLAIR (sin entrenamiento) | no disponible | no disponible | 0,838 / 0,587 | no disponible | referencia del paper TinyCast |
| Seasonal naive | 0 | no aplica | 0,9999 / 0,8876 | no aplica | baseline del harness |

El port de TinyCast supera a s6-cast-pico en MASE en 86 de las 97 configuraciones y en WQL en 87. Frente al seasonal naive, s6-cast-pico mejora en MASE en 52 de 97 configuraciones y en WQL en 84 de 97.

## Limitaciones y advertencias

- Falló su puerta pre-registrada en ambas métricas y también con flip; la model card lo declara explícitamente no recomendado para uso.
- Un solo entrenamiento y una sola semilla: no hay estimación de varianza entre ejecuciones.
- Los horizontes medio y largo empeoran respecto al seasonal naive (MASE 1,046 y 1,105).
- Es peor que el seasonal naive en predicción puntual en Econ/Fin y Energy.
- Desempeño muy deficiente en configuraciones solares de 10 minutos (`solar/10T/long` y `solar/10T/medium`).
- 2.017 ventanas quedan fuera de la ventana de contexto y se resuelven con seasonal naive, lo que limita su aplicabilidad a series con histórico corto.
- No se midieron la latencia original del run, el número medio de exits en GIFT-Eval ni la brecha frente a Timestral-5M.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de extrapolación errónea en series fuera de distribución.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor desaconseja su uso en producción.
- La discrepancia entre los parámetros declarados (369.792) y el campo safetensors del repo (103.584) no está aclarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-cast-pico
- Segunda versión fallida: https://huggingface.co/maxgfr/s6-cast2-pico
- Demo en Spaces: https://huggingface.co/spaces/maxgfr/s6-cast-pico
- Space general del proyecto: https://huggingface.co/spaces/maxgfr/skycmd
- Código (Rust): https://github.com/maxgfr/skycmd
- Especificación: https://github.com/maxgfr/skycmd/blob/main/docs/SPEC-S6-CAST.md
- Pre-registro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-cast-prereg.md
- Informe de la ejecución: https://github.com/maxgfr/skycmd/blob/main/docs/big-run-report.md
- Resultados (incluidos fallos): https://maxgfr.github.io/skycmd/results/#s6-cast-pico-failed
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Benchmarks: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-cast-pico-probabilistic-forecasting-pre-registered-gate-failed
- Dataset de entrenamiento: https://huggingface.co/datasets/maxgfr/skycmd-series
- Muestra sintética: https://huggingface.co/datasets/maxgfr/skycmd-cast-synth
