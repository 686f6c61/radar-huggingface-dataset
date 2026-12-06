# mhrddmmz/r1pro-book-shelf-pi05

## Resumen

`mhrddmmz/r1pro-book-shelf-pi05` es una colección de diez fine-tunes completos del modelo base `lerobot/pi05_base` (revision `22c30e5b`) para la tarea robótica "Place the book on the upper/lower shelf" sobre el robot Galaxea R1 Pro. El objetivo del repositorio no es distribuir un modelo de propósito general, sino documentar un experimento controlado de sim-to-real: cada brazo (arm A-E y los cinco brazos v35) se entrena de forma independiente desde el mismo base, con la misma receta, variando únicamente los datos de entrenamiento (y, en un caso, la semilla). El resultado es un banco de comparación reproducible sobre si las demostraciones simuladas ayudan y si añadir "miradas" visuales aleatorias en los renders simulados mejora la transferencia.

Cada checkpoint es un modelo de política visuomotora π0.5 empaquetado en formato LeRobot, con 16,6 GB por brazo y un total de repositorio de 165,8 GB. La entrada combina RGB de cabeza y de muñeca derecha (640×480), un estado medido de 20 dimensiones y una instrucción textual; la salida es un chunk de 50×20 acciones a 20 Hz con consignas articulares absolutas y peticiones de pinza. El interés actual reside en que expone, con hashes y manifiestos, una comparación cerrada entre datos reales, datos simulados y aumentación visual, algo poco habitual en repositorios de robótica.

La relevancia es metodológica: el autor separa explícitamente el error articular offline del éxito en bucle cerrado y demuestra que dos brazos con error offline idéntico (A y B, 0,04316 frente a 0,04317 rad) difieren en 0 frente a 13 éxitos sobre 24 arranques simulados congelados. Esa discrepancia es el núcleo del material publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (policy visuomotora, fine-tune de `lerobot/pi05_base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: 2×RGB 640×480 + estado 20-D + instruccion) |
| Tipos de cuantizacion | no disponible (pesos en float32 con autocast bf16 durante entrenamiento) |
| Idiomas soportados | no disponible (instrucciones en ingles: "Place the book on the upper/lower shelf.") |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot de 16,6 GB por brazo) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de la política π0.5 distribuida como `lerobot/pi05_base` en la revision `22c30e5b`. La receta es idéntica en los diez brazos: semilla 0 (semilla 1 solo en `arm_Ca_s1`), 5.000 updates con batch 16, AdamW a 2,5e-5 con decaimiento coseno, LeRobot 0.6.1, pesos en float32 con autocast bf16. El checkpoint primario de cada brazo es el update 5.000. Cada carpeta `arm_X/` contiene configuración, pesos, ficheros de pre/postprocesado (normalización por cuantiles q01/q99 ajustada solo sobre `real_train`, idéntica en todos los brazos), `selection.json` y `train_config.json`.

Los datos varían por brazo. El brazo A usa 80 demostraciones reales. El brazo B usa 80 reales más 100 simuladas (87 superiores / 13 inferiores) con muestreo 50/50. El brazo C usa 80 reales más 100 simuladas balanceadas (50/50). El brazo D usa solo las 100 simuladas balanceadas y el brazo E solo 180 simuladas balanceadas (90/90, que contienen las 100 de D). Los brazos v35 (`Dp`, `Da`, `Cp`, `Ca_s0`, `Ca_s1`) parten del dataset `Roboresearch/r1pro-sim-demonstrations` en `81e6bcb`, carpeta `book_to_shelf_v35_looks_200`: 100 trayectorias (50 superiores / 50 inferiores) donde los episodios pares son planos y los impares son la misma trayectoria con una mirada aleatoria. `Dp`/`Da` y `Cp`/`Ca_s0` dibujan los mismos frames, de modo que dentro de cada par solo cambia el render.

La innovación experimental es el control de variables: hashes SHA-256 por checkpoint, manifiestos versionados y verificación en GPU (`code/verify_arm_gpu.py`) con comprobación de paridad, salida 50×20, identidad y memoria pico. El error articular offline se mide sobre 10 grabaciones reales retenidas con chunk de 50 pasos; no equivale a éxito de tarea.

## Capacidades

- Generación de acciones visuomotoras: produce chunks de 50×20 a 20 Hz con torso (1-4), brazo izquierdo (1-7) y brazo derecho (1-7) como consignas absolutas en radianes, más peticiones de pinza izquierda y derecha (1 = abrir).
- Condicionamiento por instrucción en lenguaje natural: distingue "upper shelf" y "lower shelf" como dos tareas dentro del mismo checkpoint.
- Percepción multimodal: consume RGB de cabeza y RGB de muñeca derecha a 640×480 en uint8, más un estado medido de 20 dimensiones.
- Control de bucle cerrado: los resultados reportados se midieron en Isaac sobre 24 arranques simulados congelados, lo que implica operación cerrada con realimentación de estado.
- Transferencia sim-to-real: los brazos D, E, Dp y Da nunca vieron datos reales y aun así logran error articular de 0,197-0,200 rad, frente a 0,043 rad de los brazos con datos reales.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento textual: es una política robótica especializada, no un LLM conversacional.

## Casos de uso

- Manipulación de picking and placing en estanterías: el modelo ejecuta la tarea "Place the book on the upper/lower shelf" sobre el Galaxea R1 Pro con consignas articulares absolutas, adecuado para evaluar políticas de inserción en altura con dos niveles.
- Estudio de sim-to-real con datos escasos: comparar `arm_A` (solo real) con `arm_B` (real + sim) permite cuantificar cuántas demostraciones simuladas hacen falta para pasar de 0/24 a 13/24 en bucle cerrado, un caso directo para equipos que no pueden recoger cientos de demostraciones reales.
- Aumentación visual en simulación: los pares `Dp`/`Da` y `Cp`/`Ca_s0` aíslan el efecto de una mirada aleatoria por trayectoria manteniendo los frames, útil para diseñar pipelines de domain randomization baratos.
- Validación de pipelines LeRobot: cada carpeta es un checkpoint listo para inferencia con pre/postprocesado incluido, lo que sirve para probar integraciones de `lerobot` con normalización por cuantiles y salida de chunk fija.
- Reproducibilidad de experimentos: los manifiestos SHA-256 y los scripts `verify_handoff_v35.py` y `verify_arm_gpu.py` permiten auditar que los pesos descargados coinciden con los publicados, adecuado para revisión por pares o replicación interna.
- Formación y docencia en robótica de imitación: el conjunto de diez brazos con receta idéntica y resultados documentados por estante constituye un material didáctico para explicar la diferencia entre error offline y éxito cerrado.
- Selección de checkpoint para despliegue real: el error articular de 0,043 rad en los brazos con datos reales (A, B, C, Cp, Ca_s0, Ca_s1) frente a 0,197-0,200 rad en los puramente simulados orienta qué variante usar si se prioriza precisión articular.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a una política robótica).

| Brazo | Datos de entrenamiento | Bucle cerrado (24 arranques sim) | Error articular real (rad) |
|---|---|---|---|
| `arm_A` | 80 reales | 0/24 (sup. 0/12, inf. 0/12) | 0,04316 |
| `arm_B` | 80 reales + 100 sim (87/13), 50/50 | 13/24 (sup. 9/12, inf. 4/12) | 0,04317 |
| `arm_C` | 80 reales + 100 sim balanceadas, 50/50 | 9/24 (reportado por el autor) | 0,04317 |
| `arm_D` | 100 sim balanceadas | 9/24 (reportado por el autor) | 0,19738 |
| `arm_E` | 180 sim balanceadas (90/90) | 13/24 (reportado por el autor) | 0,20043 |
| `arm_Dp` | 100 sim v35 planas | no medido | 0,19658 |
| `arm_Da` | 100 sim v35 con miradas | no medido | 0,19951 |
| `arm_Cp` | 80 reales + 100 sim v35 planas, 50/50 | no medido | 0,04362 |
| `arm_Ca_s0` | 80 reales + 100 sim v35 con miradas, 50/50, semilla 0 | no medido | 0,04370 |
| `arm_Ca_s1` | igual que `Ca_s0` con semilla 1 | no medido | 0,04395 |

Observación clave del autor: A y B tienen error articular prácticamente idéntico (0,04316 frente a 0,04317) pero difieren en 0 frente a 13 éxitos en bucle cerrado, lo que invalida el error offline como proxy de éxito. Los recuentos de C, D y E fueron reportados por el autor el 2026-12-02 y no están almacenados en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa 16,6 GB en float32, por lo que la carga en precisión completa requiere al menos ~17 GB más overhead de activaciones y buffers de imagen.
- GPU recomendadas: no especificadas por el autor; por tamaño de pesos, una A100 40 GB, H100 o L40S son opciones holgadas. Una RTX 4090 de 24 GB podría alojar los pesos en float32 ajustadamente, sin margen confirmado para activaciones.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) si se reduce precisión, aunque el autor no publica requisitos ni perfiles de cuantización.
- Opciones de despliegue: LeRobot 0.6.1 es la vía documentada; el repositorio incluye `code/verify_arm_gpu.py` para validar paridad, salida 50×20, identidad y memoria pico por brazo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La salida es un chunk de 50×20 a 20 Hz, lo que implica una frecuencia de control de 20 Hz por diseño, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mhrddmmz/r1pro-book-shelf-pi05` | no disponible (16,6 GB por brazo) | 2×RGB 640×480 + estado 20-D + instruccion | 0-13/24 en bucle cerrado segun brazo | no disponible | Hugging Face, 10 brazos |
| `lerobot/pi05_base` | no disponible | politica π0.5 base | no disponible | no disponible | Hugging Face |
| `Roboresearch/r1pro-sim-demonstrations` | dataset, no modelo | 200 trayectorias simuladas v35 | no aplica | no disponible | Hugging Face |

No se dispone de datos publicados de otros fine-tunes comparables de π0.5 sobre el mismo robot o la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ejecuta la tarea "Place the book on the upper/lower shelf" sobre el Galaxea R1 Pro; no es reutilizable para otras tareas, robots ni dominios sin reentrenamiento.
- Licencia no declarada: la model card no especifica licencia, por lo que el uso comercial queda sin autorización explícita y requiere contacto con el autor.
- Idiomas no declarados: las instrucciones están en inglés y no hay evidencia de soporte multilingüe.
- Error offline no predictivo: el propio autor advierte que el error articular en las 10 grabaciones retenidas no es éxito de tarea y que A y B empatan en él pese a diferir en 13 éxitos cerrados.
- Resultados de bucle cerrado no reproducibles desde el repositorio: se midieron en la estación de trabajo del autor en Isaac y no se almacenan; los recuentos de C, D y E son reportados por el autor, no verificables.
- Brazos v35 sin medir: `Dp`, `Da`, `Cp`, `Ca_s0` y `Ca_s1` no tienen resultados de bucle cerrado, solo error articular offline.
- Riesgo de sobreajuste a la escena: los brazos con datos reales usan 80 demostraciones y normalización ajustada solo sobre `real_train`; cambios de iluminación, fondo o geometría de estantería no están cubiertos.
- Tamaño de descarga elevado: 165,8 GB el repositorio completo y ~83 GB los cinco brazos v35, lo que exige planificación de almacenamiento y descarga por revisión fijada.
- Sin garantías de seguridad física: no se documentan procedimientos de parada de emergencia, límites de par ni validación en hardware real más allá del error articular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhrddmmz/r1pro-book-shelf-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de demostraciones simuladas: https://huggingface.co/datasets/Roboresearch/r1pro-sim-demonstrations
- Resultados A-E: `offline_results_AE/RESULTS_AE.md` (dentro del repositorio)
- Resultados v35: `offline_results_v35/RESULTS_v35.md` (dentro del repositorio)
- Informe de interpretación C/D/E: `offline_results_AE/REPORT_CDE.md`
- Informe v35: `offline_results_v35/REPORT_V35.md`
- Informe A/B: `offline_results/REPORT.md`
- Índice de modelos y procedencia: `MODEL_INDEX.md`
- Guías de traspaso: `HANDOFF_V35.md`, `HANDOFF_CDE.md`, `HANDOFF.md`
- Scripts de verificación: `code/verify_handoff_v35.py`, `code/verify_arm_gpu.py`, `code/verify_handoff.py`, `code/verify_handoff_cde.py`
