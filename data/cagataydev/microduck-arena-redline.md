# cagataydev/microduck-arena-redline

## Resumen

Redline es una política de control entrenada para la simulacion MicroDuck Arena en la modalidad de sprint de 2 metros. Lo desarrolla el usuario cagataydev como una fusion (merge) del modelo base `jrubiosainz/microduck-sprint-d18`, especializada en las cinco salidas de puntuacion oficiales del circuito. No es un modelo de lenguaje: es un controlador de robotica para simulacion, distribuido en formato ONNX y pensado para ejecutarse en el simulador de la Arena de Pollen Robotics.

El modelo resuelve el problema de completar el sprint de 2 metros con el menor tiempo medio posible, manteniendo una tasa de finalizacion del 100 % en las pruebas registradas. Su resultado oficial es de 0,813 s con 5/5 finalizaciones, y en una validacion ampliada de 256 salidas nuevas obtuvo 256/256 finalizaciones con una media de 1,055 s. Emplea un controlador PPO separado para estados no familiares y una consigna de avance de 1,20 m/s.

Es relevante porque documenta un flujo completo de evaluacion reproducible en simulacion (revisiones fijadas, checksums, comparativas pareadas con intervalos bootstrap) y porque muestra el estado del arte de politicas de locomocion para el robot MicroDuck en tareas de velocidad. El repositorio tiene 0 GB declarados y no incluye idiomas ni parametros de red neuronal en el sentido de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control para robotica (no disponible el detalle de la red); controlador PPO separado para estados no familiares |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |
| Modelo base | jrubiosainz/microduck-sprint-d18 (relacion: merge) |
| Pipeline | robotics |
| Libreria | microduck |
| Tarea | sprint de 2 m en simulacion (MicroDuck Arena) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal de la politica. Se sabe que es una politica de control entrenada para el simulador MicroDuck Arena, que deriva por merge del modelo `jrubiosainz/microduck-sprint-d18` y que incorpora un controlador PPO independiente para gestionar estados no familiares. La politica se distribuye como grafo ONNX junto con un manifiesto (`manifest.json`), datos de evaluacion (`evaluation.json`) y sumas de comprobacion (`SHA256SUMS`).

El entrenamiento se centra en las cinco salidas de puntuacion del circuito estandar. La model card reporta una comparativa de movimientos entre la politica inicial (ejecutada en Apple silicon) y la version reentrenada (evaluada en Linux), con conteos de pasos de control actualizados (entre 33 y 60) y objetivos actualizados (entre 98 y 456) por salida. La consigna de avance seleccionada es de 1,20 m/s, entendida como entrada de control independiente de la velocidad real. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, por tratarse de un dominio de simulacion robotica y no de texto.

## Capacidades

- Control de locomocion en simulacion para el sprint de 2 metros del MicroDuck Arena.
- Ejecucion en las cinco salidas de puntuacion oficiales del circuito.
- Controlador PPO separado para estados no familiares, orientado a mantener la estabilidad fuera de la distribucion de entrenamiento.
- Consigna de avance configurable (1,20 m/s en la configuracion evaluada).
- Distribucion en ONNX, apta para inferencia en el runner del simulador.
- Reproducibilidad mediante revisiones fijadas, manifiesto y checksums.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues, por no ser un modelo de lenguaje.

## Casos de uso

- Evaluacion comparativa de politicas en simulacion: ejecutar Redline frente a otras politicas sobre el mismo conjunto de salidas (por ejemplo, las 1.024 salidas usadas en la comparativa independiente) para medir tiempo medio con penalizaciones y tasa de finalizacion.
- Investigacion en locomocion robotica: servir como referencia de politica de velocidad para estudiar el compromiso entre rapidez y estabilidad tras cruzar la linea de meta.
- Benchmarking reproducible en CI: integrar el grafo ONNX y el manifiesto en un pipeline que reproduzca la puntuacion oficial de 0,813 s en Linux antes de aceptar cambios.
- Desarrollo de controladores de respaldo: utilizar el controlador PPO separado como base para politicas que deban recuperarse de estados no vistos durante el entrenamiento.
- Docencia y divulgacion en robotica: emplear el material audiovisual y los ficheros de evaluacion para explicar el ciclo entrenamiento-simulacion-validacion con metricas pareadas.
- Analisis de robustez estadistica: reutilizar el protocolo de intervalos bootstrap pareados (10.000 remuestreos, semillas 53811671 a 53812694) para comparar variantes del modelo.
- Prototipado de fusiones de politicas: tomar Redline como punto de partida para merges sobre `microduck-sprint-d18` orientados a otras tareas del Arena.

## Benchmarks y rendimiento

| Politica | Resultado oficial | Finalizaciones | Mediana en exitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| cagataydev (Redline) | 0,813 s | 1.024/1.024 | 1,055 s | 1,055 s |
| GinDuck | 0,812 s | 1.024/1.024 | 1,175 s | 1,175 s |
| jrubiosainz | 0,811 s | 1.019/1.024 | 1,040 s | 1,283 s |
| bp-tsuji | 0,813 s | 998/1.024 | 0,930 s | 2,182 s |
| rumezhak | 0,813 s | 998/1.024 | 0,930 s | 2,182 s |
| alinalabaz | 0,812 s | 0/1.024 | — | 50,000 s |

Comparativa independiente contra el lider del evento (1.024 salidas nuevas, mismas consignas): Redline obtiene 1.024/1.024 finalizaciones y media de 1,055 s; jrubiosainz obtiene 1.019/1.024 y media de 1,283 s. Cada fallo cuenta como 50 s. El ahorro medio estimado a favor de Redline es de +0,228 s, con intervalo bootstrap pareado al 95 % de +0,037 a +0,467 s.

Validacion previa al envio (256 salidas nuevas, runner 5 en Linux x86-64, semillas 59164022 a 59164277): Redline 256/256 finalizaciones y media de 1,055 s; Afterburner 254/256 y media de 1,491 s.

Resultados por salida (politica inicial en Apple silicon frente a reentrenada en Linux): salida 1, 0,810 s / 0,810 s; salida 2, 0,810 s / 0,810 s; salida 3, 0,815 s / 0,815 s; salida 4, 0,810 s / 0,815 s; salida 5, 0,810 s / 0,815 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0 GB y el modelo se distribuye como ONNX para el runner del simulador.
- GPU recomendadas: no disponibles; la evaluacion oficial se realizo con Arena runner 5 en Linux x86-64 y una prueba previa en Apple silicon.
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos de aceleracion.
- Opciones de despliegue: runner de MicroDuck Arena y ejecucion local del simulador con el grafo `policy.onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; las metricas publicadas son tiempos de carrera en simulacion (0,813 s oficial, 1,055 s de media en validacion), no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial | Finalizaciones (1.024) | Media con penalizaciones | Licencia |
|---|---|---:|---:|---:|---|
| Redline (cagataydev) | Politica de control, simulacion | 0,813 s | 1.024/1.024 | 1,055 s | Apache 2.0 |
| GinDuck | Politica de control, simulacion | 0,812 s | 1.024/1.024 | 1,175 s | no disponible |
| jrubiosainz (modelo base) | Politica de control, simulacion | 0,811 s | 1.019/1.024 | 1,283 s | no disponible |
| Afterburner (cagataydev) | Politica de control, simulacion | 0,816 s | 254/256 (256 salidas) | 1,491 s | no disponible |

Redline se distingue por combinar una tasa de finalizacion del 100 % con la menor media con penalizaciones entre las politicas comparadas en el mismo conjunto de salidas. Su resultado oficial (0,813 s) es ligeramente peor que el de jrubiosainz (0,811 s), pero la comparativa ampliada favorece a Redline por estabilidad.

## Limitaciones y advertencias

- Ambito restringido a simulacion: la model card indica explicitamente "simulation only"; no hay evidencia de transferencia a hardware real.
- La politica puede volcar el robot inmediatamente despues de cruzar la linea, porque el circuito estandar premia la velocidad.
- El resultado oficial se calcula solo sobre las cinco salidas estandar; las comparativas ampliadas son no oficiales y no afectan a la clasificacion del Arena.
- Las diferencias pequenas entre medias pueden deberse a variacion de muestreo, segun la propia model card.
- Algunos cambios de objetivo no alteran los pares de motor simulados, lo que limita la interpretacion de los conteos de pasos de control.
- No se dispone de informacion sobre sesgos, alucinacion ni cobertura idiomatica por no ser un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el uso esta condicionado a que el entorno de ejecucion sea compatible con el formato ONNX y el runner del simulador.
- Riesgo de sobreajuste a las cinco salidas de puntuacion: el controlador PPO separado mitiga estados no familiares, pero no se documenta su cobertura fuera de las condiciones evaluadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-redline
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sprint-d18
- Arena de Pollen Robotics (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABGQJZVW6KBNW1VC9KB
- Revision de competicion: https://huggingface.co/cagataydev/microduck-arena-redline/tree/fd9acff3148c9a5989bc7412ed735e2f14835e01
- Politica ONNX: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/manifest.json
- Datos de evaluacion: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/SHA256SUMS
- Resultados oficiales por salida: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/official.json
- Comparativa contra el lider: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/leader-check.json
- Comparativa de seis politicas: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/field-check.json
- Comparativa tras envio: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/comparison.json
- Replay oficial: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/replay.mp4
- Simulacion local: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/race.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-redline/blob/main/film.json
- Modelo Afterburner: https://huggingface.co/cagataydev/microduck-arena-afterburner
