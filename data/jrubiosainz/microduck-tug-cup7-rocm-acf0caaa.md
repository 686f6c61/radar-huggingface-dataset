# jrubiosainz/microduck-tug-cup7-rocm-acf0caaa

## Resumen

`jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` es una entrada de la competición Microduck Arena Tug of War, un entorno de robótica simulada donde un agente debe tirar de una cuerda. El modelo pertenece al autor `jrubiosainz`, se publica con la librería `microduck` y el pipeline `robotics`, y se distribuye en formato ONNX. No es un modelo de lenguaje: es una política de control para un agente simulado.

Técnicamente es una política híbrida compuesta por una red neuronal MLP (heredada de `alexhegit/microduck-tug-rocm`, entrenada con PPO en MuJoCo sobre GPU AMD ROCm) más varias capas de búsqueda tabular ("lookup layers") que almacenan filas de observación-acción grabadas de cintas propias y de terceros. El archivo resultante pesa 1.084.930 bytes y su SHA-256 exacto es `acf0caaacfe2f690479971ed28fbac90a0f1edd533217eac14180449c7285158`.

Su relevancia es acotada: sirve para defender la primera posición en la tabla Tug de la Arena, con una puntuación de 169,00005459785461 en el evaluador oficial, superando por 0,00018358230590820312 a su entrada publicada anterior (`r19-limpia`). Es un artefacto de competición, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política híbrida: MLP (red de `alexhegit/microduck-tug-rocm`) + capas de búsqueda tabular (lookup) |
| Parámetros totales | No disponible (el archivo de política pesa 1.084.930 bytes; no se desglosa el número de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones del entorno) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible en la ficha del modelo; la red subyacente `alexhegit/microduck-tug-rocm` es Apache-2.0 |
| Formato de pesos | ONNX (tag `onnx`) |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repo | 0.0 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La política combina una red MLP entrenada con PPO en MuJoCo mediante `microduck_rl_unilab` (Apache-2.0) sobre GPU AMD ROCm, y un conjunto de capas de búsqueda tabular que actúan como memoria de acciones grabadas. La red procede de `alexhegit/microduck-tug-rocm` (commit `61b1cf3cd543334060fa133d1bbe546c13c1df02`, política `345586f84f47cfac9d0b8cd467dfbf875fe95981de94137b39824aac147c516c`, 806.189 bytes), cuyos tensores son idénticos a los de `alexhegit/microduck-sprint-race-straight` salvo por un remapeo de comandos y guardas NaN añadidas. El autor solo prefijó los nombres de nodos y tensores con `rocm_` y renombró la salida.

Las capas de búsqueda contienen 919 filas activas en total: tabla 347, búsqueda 337, `lk` 139 y `search2` 96. Esta entrada concreta añade 24 filas a la capa `search2` respecto a su rung `r20` (`tug-cup7-rocm-45c3ac3c`): las filas 72-95 reproducen los estados 45-68 de la cinta propia de la semilla 5, encontrada el 2026-12-12 sobre la cinta de la semilla 5 de `r13`. Las filas 0-71 de `search2` son las del rung `r20` byte a byte; solo cambiaron los dos tensores de `search2`. Cuando una fila coincide exactamente con la observación, la fila determina la acción; si ninguna coincide, actúa la red `tug-rocm`. Con la red de `tug-rocm` puesta a cero, el archivo reproduce los mismos cinco valores bit a bit, lo que indica que en los combates de rating todas las acciones provienen de filas de búsqueda y ninguna de la red.

## Capacidades

- Control de agente en el entorno simulado Microduck Arena Tug of War (tirar de la cuerda).
- Ejecución determinista: reproducción bit a bit verificada en dos procesos x86 independientes con el evaluador oficial.
- Memoria tabular de observación-acción con 919 filas activas en cuatro capas de búsqueda.
- Fallback a red MLP cuando ninguna fila de búsqueda coincide con la observación.
- Compatibilidad con el runner `runner-5` en x86.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Competición en Microduck Arena Tug of War: la política está optimizada para maximizar la puntuación del evaluador oficial (169,00005459785461) y defender la primera posición en la tabla Tug.
- Reproducción determinista de resultados: dos ejecuciones en procesos separados producen valores idénticos bit a bit, lo que permite auditar y verificar puntuaciones de competición.
- Análisis de linaje de políticas: las capas de búsqueda documentan qué cintas (propias y de terceros) contribuyen a cada semilla, útil para estudiar cómo se compone una política de competición.
- Evaluación de transferencia de políticas: el archivo reproduce las mismas acciones que `tug-rocm` y el rung `r20` en 4096 observaciones aleatorias, lo que sirve para comprobar equivalencia funcional.
- Investigación en robótica simulada: la red subyacente (PPO en MuJoCo) puede reutilizarse como base para experimentos de control en entornos similares.
- Benchmarking de runners: sirve como caso de prueba para validar runners x86 y el evaluador oficial de la Arena.

## Benchmarks y rendimiento

Resultados del evaluador oficial con `runner-5` en x86 (dos ejecuciones en procesos separados, idénticas bit a bit):

| Métrica | Valor |
|---|---|
| Puntuación global | 169,00005459785461 (`0x1.5200072800000p+7`) |
| `pit_won` | 5 |

Desglose por semilla:

| Semilla | Esta entrada | r20 `tug-cup7-rocm-45c3ac3c` (no publicada) | r19-limpia (publicada) | `GinDuck tug-norris-t13` |
|---|---|---|---|---|
| 1 | 169,04529333114624 | 169,04529333114624 | 169,04529333114624 | 169,04528737068176 |
| 2 | 169,12528276443481 | 169,12528276443481 | 169,12528276443481 | 169,12527680397034 |
| 3 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 |
| 4 | 169,46263909339905 | 169,46263909339905 | 169,46219205856323 | 169,46219205856323 |
| 5 | 168,5536503791809 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 |

La ganancia frente a `r19-limpia` (0,00018358230590820312) se obtiene en las semillas 4 y 5; frente al rung `r20` (0,00009417533874511719), íntegramente en la semilla 5. En 4096 observaciones aleatorias el archivo produce las mismas acciones que `tug-rocm` y que el rung `r20`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo de política pesa 1.084.930 bytes (aproximadamente 1 MB), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; la red subyacente se entrenó en GPU AMD ROCm. Para inferencia, cualquier GPU o CPU es suficiente.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: runtime ONNX (el archivo se publica en formato ONNX con librería `microduck`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación (evaluador oficial) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` (esta entrada) | Política híbrida MLP + lookup | 169,00005459785461 | No disponible | Publicada |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` (r19-limpia) | Política híbrida | 168,9998710155487 | No disponible | Publicada |
| `jrubiosainz/microduck-tug-cup7-rocm-45c3ac3c` (r20) | Política híbrida | 168,99996042251587 | No disponible | No publicada (staged) |
| `GinDuck/microduck-tug-norris-t13` | Política | No disponible (valores por semilla en la tabla anterior) | No disponible | Publicada |
| `alexhegit/microduck-tug-rocm` | Red MLP base | No disponible | Apache-2.0 | Publicada |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no está validada para uso en robots físicos.
- Dependencia de cintas grabadas: en los combates de rating todas las acciones provienen de filas de búsqueda (cintas grabadas), no de la red; con la red puesta a cero los resultados no cambian, lo que limita la generalización fuera de las observaciones cubiertas.
- Las comprobaciones head-to-head de `r17a-limpia` (el duck de referencia de la Arena y 38 entradas públicas fijadas) no se volvieron a ejecutar para esta entrada; constan en `R17AC-x86-replay-receipt.json`.
- Licencia del modelo no disponible en la ficha; la red subyacente es Apache-2.0 y el repositorio upstream no incluye archivo LICENSE (el texto estándar se conserva como `UPSTREAM-ALEXHEGIT-TUG-ROCM-LICENSE-apache-2.0.txt`).
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es la dependencia de coincidencias exactas de observación en las capas de búsqueda.
- Contexto e idioma: no aplica (no es un modelo de lenguaje).
- Artefacto de competición con 0 descargas y 0 likes; no hay evidencia de uso fuera de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Red base: https://huggingface.co/alexhegit/microduck-tug-rocm
- Modelo relacionado: https://huggingface.co/alexhegit/microduck-sprint-race-straight
- Framework de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
- Modelos base citados: `GinDuck/microduck-tug-norris-p10c`, `GinDuck/microduck-tug-norris-t07`, `GinDuck/microduck-tug-norris-t12`, `alinalabaz/microduck-tug-tape-v2`, `jrubiosainz/microduck-tug-cup3-h9-29a9ef4a`, `jrubiosainz/microduck-tug-cup3-p10g-3a94031b`, `jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0`, `jrubiosainz/microduck-tug-cup7-d53m3-bd1c0e87`
