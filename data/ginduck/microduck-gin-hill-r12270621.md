# GinDuck/microduck-gin-hill-r12270621

## Resumen

Microduck Gin Hill r12270621 (también referenciado en la model card como QuackPack Hill r27) es una política de control para robots bípedos de la plataforma microduck, desarrollada por el usuario GinDuck. Se trata de un modelo de aprendizaje por refuerzo entrenado para generar locomoción (marcha) en simulación, exportado en formato ONNX y empaquetado según el esquema de manifiestos de políticas de microduck. No es un modelo de lenguaje: su pipeline declarado es `robotics` y opera sobre observaciones de 61 dimensiones con 14 acciones a 50 Hz.

El modelo destaca por su enfoque de agregación: la model card indica que recombina ejecuciones públicas de otros autores (dafrost22 y jrubiosainz), semilla a semilla, en lugar de entrenar desde cero. Es una política "perpetua", pensada para ejecutarse de forma continua hasta recibir instrucción de parada, y se carga directamente en un slot de política del robot mediante `robotctl`.

Su relevancia es acotada y experimental: el repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB y una licencia no declarada. La model card advierte explícitamente que es "simulation only", por lo que no hay evidencia de transferencia verificada a hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de aprendizaje por refuerzo; arquitectura de red no especificada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso |
| Tipos de cuantización | no disponible (exportación ONNX; el normalizador de observaciones está integrado en `policy.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

Parámetros operativos adicionales declarados: frecuencia de control de 50 Hz, 14 acciones de salida, 61 dimensiones de observación, ejecución perpetua hasta recibir orden de parada.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red neuronal ni el número de parámetros. Los únicos datos verificables son la interfaz de la política (61 entradas de observación, 14 salidas de acción, 50 Hz) y el artefacto exportado (`policy.onnx` con normalizador embebido, junto a `manifest.json` con esquema 2).

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, desde un checkout con cambios sin confirmar. El método descrito es la recombinación —semilla a semilla— de ejecuciones públicas de dafrost22 y jrubiosainz, no un entrenamiento aislado desde cero. No se indica número de pasos, recompensa, algoritmo de RL ni composición de los datos de simulación.

## Capacidades

- Generación de marcha bípeda continua para el robot microduck (política perpetua hasta orden de parada).
- Control a 50 Hz con observaciones brutas de 61 dimensiones; el normalizador está embebido en el ONNX.
- Salida de 14 acciones de control.
- Carga directa en un slot de política del daemon mediante `robotctl`.
- Ejecución en simulación (la model card la etiqueta como "simulation only").
- Integración con el ecosistema QuackPack para seguimiento de carreras y copas en iPhone.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en locomoción bípeda simulada: usar la política como punto de partida o línea base en simuladores compatibles con la interfaz de observación/acción de microduck, comparando su comportamiento con otras políticas del ecosistema.
- Servicio de marcha por defecto en robots simulados: cargarla en un slot con `robotctl policy load` para que el robot mantenga una marcha indefinida durante pruebas de estrés de simulación.
- Replicación de experimentos de agregación de políticas: utilizable para reproducir el método de recombinación semilla a semilla descrito por el autor sobre las ejecuciones de dafrost22 y jrubiosainz.
- Validación de la tubería de despliegue de políticas: sirve para verificar que el pipeline `robotctl` + esquema 2 de manifiesto + ONNX embebido con normalizador funciona de extremo a extremo.
- Benchmarking de carreras y copas QuackPack: al ser una política perpetua, encaja en modalidades de carrera continua integradas en el ecosistema QuackPack/imundo.ch.
- Docencia y experimentación con RL aplicado a robótica: ejemplo compacto (repositorio de 0,0 GB, ONNX único) para estudiar el flujo completo de entrenamiento en `microduck_rl`, exportación a ONNX y carga en robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye recompensas, tasas de éxito, métricas de velocidad ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño de los pesos no se indica (el repositorio ocupa 0,0 GB, pero no se especifica el tamaño de `policy.onnx`).
- GPU recomendadas: no disponible. El autor no indica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: probablemente sí, dado el pipeline `robotics` y el tamaño de repositorio casi nulo, pero no hay dato confirmado.
- Opciones de despliegue: el flujo documentado es `sudo robotctl policy load <slot> GinDuck/microduck-gin-hill-r12270621` en el daemon de microduck; al ser ONNX, en teoría es ejecutable con cualquier runtime ONNX Runtime.
- Latencia y throughput: no disponible; el único dato temporal es el periodo de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|
| GinDuck/microduck-gin-hill-r12270621 | Política RL para microduck (recombinación de ejecuciones de dafrost22 y jrubiosainz) | 61 obs / 14 acciones / 50 Hz, ONNX | no disponible | Hugging Face, 0 descargas |
| Ejecuciones públicas de dafrost22 | Políticas de referencia del ecosistema microduck | No detallada en la información disponible | no disponible | No disponible en esta búsqueda |
| Ejecuciones públicas de jrubiosainz | Políticas de referencia del ecosistema microduck | No detallada en la información disponible | no disponible | No disponible en esta búsqueda |

No se dispone de datos de rendimiento de ninguna de las alternativas para comparar recompensas, tasas de éxito o velocidad de marcha.

## Limitaciones y advertencias

- La model card declara "Simulation only": no hay evidencia de transferencia validada a un robot físico, por lo que su uso en hardware real es riesgo no cuantificado.
- Licencia no disponible: sin licencia declarada, el uso comercial y la redistribución quedan en una zona legal ambigua.
- Repositorio sin tracción: 0 descargas y 0 likes; ausencia de validación externa.
- Entrenamiento exportado desde un checkout con cambios sin confirmar (commit `debcfcae0`), lo que reduce la reproducibilidad exacta del experimento.
- No se documenta la arquitectura de red, el algoritmo de RL, la recompensa ni el volumen de simulación, lo que limita el análisis y la reproducibilidad.
- Al ser una política perpetua sin condición de parada intrínseca documentada, requiere supervisión externa durante la ejecución.
- No apta para tareas de lenguaje, visión, tool calling o agentes conversacionales: su ámbito es exclusivamente el control motor de microduck.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-hill-r12270621
- Repositorio del robot y daemon: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon
- QuackPack (seguimiento de carreras y copas): https://www.imundo.ch/quackpack/
