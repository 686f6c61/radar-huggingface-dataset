# ahrazzle/aletheia-homing-cx

## Resumen

`aletheia-homing-cx` es un micro-modelo especializado desarrollado por Moissanite Labs / Foundation-0 (publicado bajo el perfil de Hugging Face `ahrazzle`) para la deteccion temprana de fallos y deriva de trayectoria en logs de ejecucion de agentes y workers en streaming. Con solo 20.481 parametros, es un modelo de una sola capa GRU de 64 unidades que procesa ventanas causales de hasta 20 pasos sobre 19 caracteristicas de log, y produce una probabilidad de fallo o estancamiento (`p_fail_or_stall`) junto con un estado de "homing" calibrado.

Su relevancia radica en que se ejecuta integramente en CPU con la biblioteca estandar de Python 3 (`python3 -I -S -B`), sin PyTorch, sin NumPy y sin GPU, con un artefacto de pesos INT8 de 86,57 KiB y una latencia de 0,20 ms para trayectorias completas de 20 pasos. Esto lo hace adecuado para monitorizacion en produccion de bajo coste, entornos air-gapped y pipelines donde un modelo grande seria inviable por latencia o dependencias.

La arquitectura es una GRU de una capa con concatenacion de estado medio y final (`128 -> 32 -> 1`), cuantizada a INT8 por fila de salida simetrica. El modelo esta entrenado y evaluado con protocolo cronologico estricto sobre 8.382 trayectorias anonimizadas, con seleccion de arquitectura exclusivamente en validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de 1 capa (`hidden=64`, `readout=32`, `n_features=19`, `t_bins=20`, `seed=2026`) |
| Parametros totales | 20.481 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20 pasos causales (ventana de prefijo) |
| Tipos de cuantizacion | INT8 simetrico por fila de salida; sesgos y escalares en FP32 |
| Idiomas soportados | ingles (features de log) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`homing_cx_int8.json`), con kernel opcional en C11 (`homing_cx.c`) |
| Huella de pesos INT8 | 88.651 B (86,57 KiB / 0,0845 MiB) |
| Dependencias de runtime | Biblioteca estandar de Python 3; kernel C11 opcional |
| SHA-256 del artefacto verificado | `1bcfc3b47e791d02380849a121733a57ccde6310c9a57b0ef807d70713e96b10` |

## Arquitectura y entrenamiento

El modelo ingesta hasta `T = 20` ventanas de prefijo causal sobre 19 caracteristicas de log en streaming: `cum_bytes_log1p`, deltas de bytes, eventos de herramienta/escritura/lectura/shell, unicidad de lineas, repeticion de bigramas, entropia de bytes, conteo de tokens de error, velocidad y burstiness. Cada caracteristica se estandariza con media y desviacion tipica calculadas solo en train y recortadas a `[-6.0, +6.0]`. El prefijo se codifica mediante una GRU de una capa y 64 unidades, con concatenacion de estado medio y final, seguida de una cabeza `128 -> 32 -> 1` que produce la probabilidad `p_fail_or_stall` y una puntuacion con signo `1 - 2p`, mapeadas a cuatro estados calibrados en validacion: `CONVERGING`, `ORBITING`, `DRIFTING` y `UNCERTAIN`.

El entrenamiento uso 8.382 trayectorias anonimizadas divididas en 5.448 / 1.257 / 1.677 (train/val/test) en orden cronologico estricto (`train_max < val_min`, `val_max < test_min`), con los pies de estado terminal eliminados antes de la extraccion de prefijos causales de 20 bins. La seleccion de arquitectura se hizo solo en validacion: la GRU de 64 unidades (AUROC medio en validacion de 0,7259) se eligio frente a un integrador de fase en anillo `SO(2)` inspirado en el complejo central de insectos (6.370 parametros), sin consultar el test. La innovacion tecnica destacable es el runtime puro de biblioteca estandar con aceleracion opcional en C11 mediante `ctypes`, con verificacion `SHA256SUMS` previa al parseo y `O_NOFOLLOW`, y paridad bit a bit entre C11 y Python (diferencia maxima de 2,22e-16).

## Capacidades

- Deteccion causal temprana de fallo o estancamiento en trayectorias de ejecucion de agentes y workers, con senal disponible desde prefijos cortos (t=4, t=8).
- Clasificacion en cuatro estados de homing (`CONVERGING`, `ORBITING`, `DRIFTING`, `UNCERTAIN`) con bandas de abstencion calibradas.
- Deteccion de deriva de trayectoria (trajectory drift) sobre logs en streaming.
- Inferencia en CPU pura sin PyTorch ni NumPy, apta para entornos aislados.
- Aceleracion opcional con kernel C11 portable para latencias sub-0,25 ms.
- Verificacion de integridad del artefacto mediante SHA-256 y `O_NOFOLLOW`.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue: no disponible (entrenado sobre features de log en ingles).

## Casos de uso

- Monitorizacion en produccion de agentes autonomos: el modelo consume prefijos de hasta 20 pasos de log y emite `p_fail_or_stall` para disparar alertas o abortar ejecuciones antes de que terminen en fallo, con latencia de 0,20 ms por trayectoria completa.
- Guardrail de bajo coste en pipelines CI/CD: al ejecutarse con la biblioteca estandar de Python y sin GPU, puede integrarse como paso de validacion que detecta ejecuciones de worker que derivan hacia estancamiento.
- Deteccion de bucles y estancamientos en orquestadores de tareas: el estado `DRIFTING` mostro un 96,30% de fallo en test (n=27), lo que permite cortar ejecuciones atascadas de forma temprana.
- Despliegue en entornos air-gapped o embebidos: el artefacto de 86,57 KiB con verificacion SHA-256 y runtime sin dependencias externas encaja en sistemas con restricciones severas de red y software.
- Triaje de logs a gran escala: con 0,0174 ms por paso individual (p50), puede puntuar flujos de eventos en tiempo real a alto volumen en una sola CPU.
- Sistema de alertas con abstencion: la banda de abstencion calibrada (15,43% en validacion) permite derivar casos `UNCERTAIN` a revision humana y automatizar solo los `CONVERGING` (92,08% OK en test).
- Aceleracion opcional en C11: el kernel `homing_cx.c` permite integrar la inferencia en servicios nativos mediante `ctypes` con paridad bit a bit respecto a la implementacion Python.

## Benchmarks y rendimiento

Evaluacion sobre el split de test cronologico reservado (n = 1.677 ejecuciones; 414 fallos; n = 20 en la rebanada no vista `STALL_TIMEOUT`). Escaladores, calibracion Platt y bandas de abstencion ajustados solo en train/val.

| Modelo | Parametros | AUROC t=4 | AUROC t=8 | PR-AUC t=8 | F1 t=8 | Brier t=8 | AUROC t=20 | PR-AUC t=20 | F1 t=20 | Brier t=20 | Recall@t20 stall (n=20) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline heuristico (Platt en val) | 4 | 0,3507 | 0,3410 | 0,1840 | 0,3821 | 0,1886 | 0,7304 | 0,4151 | 0,5109 | 0,1866 | **0,850** |
| Regresion logistica | 232 | 0,5724 | 0,6211 | 0,3668 | 0,3775 | 0,1794 | 0,6741 | 0,4283 | 0,4494 | 0,1750 | 0,650 |
| **`aletheia-homing-cx` (GRU, promocionado)** | **20.481** | 0,6751 | **0,7288** | **0,5243** | **0,5115** | **0,1582** | **0,7918** | **0,5831** | **0,5469** | **0,1470** | 0,000 |
| Anillo `SO(2)` complejo central (ablacionado) | 6.370 | **0,6766** | 0,7135 | 0,4979 | 0,4463 | 0,1623 | 0,7592 | 0,5500 | 0,4261 | 0,1561 | 0,050 |
| Control nulo con etiquetas permutadas (GRU) | 20.481 | 0,4851 | 0,4655 | — | — | — | — | — | — | — | — |

Desglose en test por estado calibrado: `CONVERGING` (n=619, 92,08% OK), `ORBITING` (n=683, 79,50% OK), `DRIFTING` (n=27, 96,30% fallo) y `UNCERTAIN` (n=348, 57,18% fallo). La tasa de abstencion en validacion fue del 15,43%, con una precision fuera de banda del 88,81%.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU consumer: medido en Intel Core i9-11900H con latencia p50 de 0,2021 ms (p95 0,2059 ms, p99 0,2096 ms) para trayectoria completa de 20 pasos, y p50 de 0,0174 ms (p99 0,0193 ms) por paso individual con el kernel C11 compilado.
- Despliegue: Python 3 con biblioteca estandar (`python3 -I -S -B`); kernel C11 opcional via `ctypes`. No requiere vLLM, llama.cpp, Ollama ni TGI.
- Huella en disco: 86,57 KiB de pesos INT8.
- Throughput: no disponible de forma controlada; las mediciones de energia y potencia se publican como telemetria provisional no controlada (`provenance_tag = UNCONTROLLED_LAPTOP_NOT_CLAIMED`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC t=20 | Licencia | Disponibilidad |
| :--- | ---: | ---: | ---: | :--- | :--- |
| `aletheia-homing-cx` | 20.481 | 20 pasos | 0,7918 | Apache 2.0 | Hugging Face |
| Regresion logistica (baseline del autor) | 232 | 20 pasos | 0,6741 | no disponible | no disponible |
| Anillo `SO(2)` complejo central (ablacionado) | 6.370 | 20 pasos | 0,7592 | no disponible | no disponible |
| Baseline heuristico (Platt en val) | 4 | 20 pasos | 0,7304 | no disponible | no disponible |

No se dispone de comparacion con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en deteccion de fallo o deriva de trayectoria sobre logs; no es un modelo de lenguaje general y no genera texto.
- El recall de estancamiento (`STALL_TIMEOUT`) es 0,000 en la rebanada de test de n=20, muy por debajo del baseline heuristico (0,850); esta clase no esta cubierta de forma fiable.
- El estado `DRIFTING` se apoya en una muestra pequena (n=27) y su rendimiento puede no generalizar.
- El estado `UNCERTAIN` concentra solo el 57,18% de fallos en test, por lo que la banda de abstencion no separa limpiamente.
- Las features estan disenadas para logs en ingles; el soporte multilingue no esta disponible.
- El modelo depende del esquema de 19 caracteristicas y del formato de log concreto; cambios en el formato pueden degradar el rendimiento.
- La calibracion (escaladores, Platt, bandas de abstencion) se ajusto en train/val y debe revalidarse para dominios distintos.
- Las mediciones de consumo energetico son telemetria provisional no controlada y no deben citarse como afirmacion de eficiencia.
- Licencia Apache 2.0: permite uso comercial, pero no se han publicado garantias ni auditorias de sesgo; el modelo se distribuye tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-homing-cx
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-homing-cx/blob/main/LICENSE
