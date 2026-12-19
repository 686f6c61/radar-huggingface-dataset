# jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd

## Resumen
`microduck-tug-cup7-rocm-5a2c67fd` es una política de control para robótica publicada por el usuario `jrubiosainz` en Hugging Face, orientada a la competición "Tug of War" de Microduck Arena. No es un modelo de lenguaje: es un agente de control que combina una red neuronal pequeña (MLP de alexhegit, entrenada con PPO en MuJoCo sobre GPU AMD ROCm) con capas de búsqueda tabular ("lookup layers") que reproducen acciones exactas para observaciones concretas. La política completa ocupa 1.077.730 bytes y se distribuye como fichero ONNX con SHA-256 `5a2c67fd238208bfa6922ae86b09d1ccf7a35c6e96c46b56e7c382b174086cc8`.

El interés actual del modelo es competitivo y de ingeniería de sistemas: es una entrada de "rung" (escalón) que defiende el primer puesto del tablero Tug con una mejora de 8,344650268554688e-06 puntos sobre la entrada publicada `r19-limpia` (168,9998710155487), localizada íntegramente en la semilla 4. El modelo es de simulación únicamente y su uso previsto es la evaluación en el evaluador oficial de la Arena.

La relevancia técnica reside en la arquitectura híbrida red + tabla: cuando una observación coincide exactamente con una fila de la tabla, la fila determina la acción; en caso contrario, actúa la red `tug-rocm` como respaldo. En 4096 observaciones aleatorias el fichero produjo las mismas acciones que `tug-rocm` y que `r17a-limpia`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: MLP (red de alexhegit `tug-rocm`) + capas de búsqueda tabular (lookup layers) |
| Parametros totales | no disponible (tamaño del fichero de política: 1.077.730 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control por observación) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | no disponible (no aplica: modelo de robótica) |
| Licencia | no disponible en la ficha; la red subyacente `alexhegit/microduck-tug-rocm` se declara Apache-2.0 |
| Formato de pesos | ONNX (fichero de política de 1.077.730 bytes) |

## Arquitectura y entrenamiento
La política es una combinación de dos componentes. El primero es la red `alexhegit/microduck-tug-rocm` (commit `61b1cf3cd543334060fa133d1bbe546c13c1df02`, política `345586f84f47cfac9d0b8cd467dfbf875fe95981de94137b39824aac147c516c`, 806.189 bytes), un MLP con tensores `mlp.0/2/4/6` más un normalizador de observaciones. Según su model card, se entrenó con PPO en MuJoCo mediante `microduck_rl_unilab` (Apache-2.0) sobre una GPU AMD ROCm, y añade un remapeo de comandos y guardas frente a NaN. Sus tensores de red son idénticos a los de `alexhegit/microduck-sprint-race-straight` @ `7e2ea1f2`. En esta entrada la red se incluye sin cambios: solo se le añadió el prefijo `rocm_` a nodos y tensores y se renombró su salida a `actions__fallback`.

El segundo componente son las capas de búsqueda tabular, con 895 filas vivas en total: tabla 347, search 337, lk 139 y search2 72. Respecto a `r17a-limpia` (`tug-cup7-rocm-9190ecbf`), solo cambiaron los dos tensores de `search2`: las 10 filas que reproducían la semilla 4 desde la cinta de `alinalabaz/microduck-tug-tape-v2` (filas 60-69) se sustituyeron por 24 filas que reproducen la semilla 4 desde la cinta propia (filas 46-69), halladas en búsqueda local el 2026-12-12 sobre la cinta de alinalabaz. Todo lo demás es idéntico byte a byte a `r17a-limpia`. No contiene nada de `GinDuck/microduck-tug-norris-t13`.

## Capacidades
- Control robótico en simulación para la tarea Tug of War de Microduck Arena.
- Selección de acción por observación: coincidencia exacta en tabla o respaldo de la red MLP.
- Reproducción determinista de episodios: la reproducción local en x86 con el evaluador oficial se ejecutó dos veces en procesos separados y dio resultado idéntico bit a bit (168,99987936019897, `0x1.51fff03000000p+7`, con cinco `pit_won`).
- Reproducción por semilla: semillas 1, 2, 3 y 5 replican los valores de `r17a-limpia` bit a bit; la semilla 4 replica la cinta propia (169,46223378181458).
- Equivalencia funcional con la red base en 4096 observaciones aleatorias.
- No dispone de generación de texto, razonamiento simbólico, código, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso
- Evaluación en el tablero Tug de Microduck Arena: la política se somete al evaluador oficial para obtener la puntuación por semilla y defender la primera posición del tablero.
- Reproducción determinista de resultados: al ser un fichero ONNX con SHA-256 fijo y reproducción bit a bit en x86, sirve para auditar que una puntuación publicada es reproducible en otro entorno.
- Comparación de linajes de políticas: permite contrastar `r17a-limpia`, `r19-limpia` y `tug-norris-t13` semilla a semilla, ya que solo difieren en la semilla 4.
- Control de respaldo en robótica simulada: la red `tug-rocm` actúa como política general cuando la observación no está en la tabla, por lo que el agente no queda sin acción fuera de las trayectorias memorizadas.
- Integración en pipelines de evaluación ONNX: el formato ONNX permite cargar la política en runtimes estándar (ONNX Runtime) para ejecutar lotes de episodios en CI.
- Estudio de memorización versus generalización: la estructura tabla + red permite medir cuántas observaciones caen en coincidencia exacta y cuántas dependen del MLP.
- Base para búsqueda local de cintas: el mecanismo de sustitución de filas de `search2` es replicable para mejorar semillas concretas sobre cintas públicas de otros participantes.

## Benchmarks y rendimiento
Resultados publicados en la model card para las cinco semillas oficiales:

| seed | esta entrada | r17a-limpia (no publicada) | r19-limpia (publicada) | GinDuck tug-norris-t13 | r16 tug-cup7-d53m3 |
|---|---|---|---|---|---|
| 1 | 169,04529333114624 | 169,04529333114624 | 169,04529333114624 | 169,04528737068176 | 169,04528737068176 |
| 2 | 169,12528276443481 | 169,12528276443481 | 169,12528276443481 | 169,12527680397034 | 169,12528276443481 |
| 3 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 |
| 4 | 169,46223378181458 | 169,46210861206055 | 169,46219205856323 | 169,46219205856323 | 169,46210861206055 |
| 5 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 |

Reproducción local en x86 con el evaluador oficial: 168,99987936019897 (`0x1.51fff03000000p+7`), cinco `pit_won`, idéntica bit a bit en dos procesos separados. Mejora sobre `r19-limpia` (168,9998710155487): 8,344650268554688e-06, íntegramente en la semilla 4. Las comprobaciones head-to-head de `r17a-limpia` (el pato de referencia de la Arena y 38 entradas públicas fijadas) no se repitieron para este fichero; constan en `R17AC-x86-replay-receipt.json`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el fichero de política ocupa 1.077.730 bytes, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; la red subyacente se entrenó en una GPU AMD con ROCm, y la reproducción publicada se hizo en un runner x86 (runner-5).
- Cabe en cualquier GPU de consumo, y previsiblemente también en CPU, dado el tamaño del fichero; no hay cifras publicadas de latencia ni throughput.
- Opciones de despliegue: carga como modelo ONNX en un runtime compatible (por ejemplo, ONNX Runtime) y ejecución con el evaluador oficial de Microduck Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Puntuacion (media oficial) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd` (esta entrada) | Híbrida MLP + tabla ONNX | 1.077.730 bytes | 168,99987936019897 | no disponible (red base Apache-2.0) | Publicada en HF |
| `jrubiosainz` r19-limpia (`tug-cup7-rocm-2c9884b2`) | Híbrida MLP + tabla ONNX | no disponible | 168,9998710155487 | no disponible | Publicada en HF |
| `GinDuck/microduck-tug-norris-t13` | Política Tug | no disponible | no disponible (semilla 4: 169,46219205856323) | no disponible | Publicada en HF |
| `alexhegit/microduck-tug-rocm` | MLP PPO (red base) | 806.189 bytes | no disponible | Apache-2.0 | Publicada en HF |

La diferencia entre esta entrada y `r19-limpia` es de 8,344650268554688e-06 en la media oficial, toda en la semilla 4; en las semillas 1, 2, 3 y 5 las puntuaciones coinciden.

## Limitaciones y advertencias
- Solo simulación: la model card indica explícitamente "Simulation only"; no hay validación en hardware real.
- Licencia no disponible en la ficha del modelo. La red subyacente `alexhegit/microduck-tug-rocm` se declara Apache-2.0 en su card, pero su repositorio no tiene fichero LICENSE; el texto estándar se conserva como `UPSTREAM-ALEXHEGIT-TUG-ROCM-LICENSE-apache-2.0.txt`.
- Origen probable de la red: los pesos correlacionan con las políticas de referencia del organizador (`pollen-robotics/microduck-sprint-2m-reference` y `pollen-robotics/microduck-hill-climb-1m5-reference`, con correlaciones de 0,4678/0,1317/0,1249 y 0,4715/0,1461/0,1247 en mlp.0/mlp.2/mlp.4, frente a menos de 0,01 en mlp.0 para redes no relacionadas). Esos repositorios no declaran licencia en Hugging Face; no se afirma ni concede licencia alguna sobre ese trabajo.
- Cintas de otros participantes: las cintas de acción de `GinDuck/microduck-tug-norris-t12` (semilla 2) y `alinalabaz/microduck-tug-tape-v2` (semilla 4) son trabajo de sus autores, reproducido con crédito; no se relicencia nada de ellos.
- Riesgo de sobreajuste a las cinco semillas oficiales: la mejora se concentra en la semilla 4 mediante filas de tabla, por lo que la generalización a semillas no vistas depende únicamente de la red de respaldo.
- Las comprobaciones head-to-head de `r17a-limpia` no se repitieron para este fichero; hay que remitirse a `R17AC-x86-replay-receipt.json`.
- Reproducibilidad ligada al entorno: la reproducción bit a bit publicada corresponde a un runner x86 concreto (runner-5) y al evaluador oficial; otros entornos podrían no dar el mismo resultado.
- Sin datos de sesgo, alucinación o idioma: no aplican a una política de control, pero tampoco hay evaluación de robustez fuera de las condiciones de la Arena.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Red base: https://huggingface.co/alexhegit/microduck-tug-rocm
- Red base alternativa (tensores idénticos): https://huggingface.co/alexhegit/microduck-sprint-race-straight
- Entrada relacionada: https://huggingface.co/jrubiosainz/microduck-tug-cup7-d53m3-bd1c0e87
- Entrada relacionada: https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0
- Entrada relacionada: https://huggingface.co/jrubiosainz/microduck-tug-cup3-p10g-3a94031b
- Entrada relacionada: https://huggingface.co/jrubiosainz/microduck-tug-cup3-h9-29a9ef4a
- Cinta de referencia: https://huggingface.co/alinalabaz/microduck-tug-tape-v2
- Entrada de referencia: https://huggingface.co/GinDuck/microduck-tug-norris-t12
- Entrada de referencia: https://huggingface.co/GinDuck/microduck-tug-norris-t07
- Entrada de referencia: https://huggingface.co/GinDuck/microduck-tug-norris-p10c
- Herramienta de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
- Política de referencia del organizador: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Política de referencia del organizador: https://huggingface.co/pollen-robotics/microduck-hill-climb-1m5-reference
