# cagataydev/microduck-arena-freewheel

## Resumen

`cagataydev/microduck-arena-freewheel` es una politica de control para robots simulados (pipeline `robotics`) entrenada especificamente para el evento "MicroDuck Arena · 2 m Roller Sprint" en modo simulacion. El modelo parte de `jrubiosainz/microduck-game-roller` y se distribuye como merge afinado mediante PPO, con pesos en formato ONNX y un manifest asociado. No es un modelo de lenguaje: es un controlador de politica que produce comandos de movimiento para un robot simulado tipo MicroDuck.

Su relevancia radica en que documenta de forma exhaustiva un resultado competitivo verificado (1,011 s sobre las cinco salidas oficiales, con 5/5 finalizaciones) y aporta evaluaciones independientes sobre 1.024 salidas nuevas, incluyendo comparativas frente a otras cinco politicas del ranking. Es un caso poco habitual de model card con trazabilidad estadistica completa (intervalos bootstrap, seeds, revisiones exactas), lo que lo convierte en un ejemplo interesante de evaluacion reproducible en robotica simulada.

El modelo es pequeno (repositorio de 0,0 GB), esta bajo licencia Apache 2.0 y solo es valido en el entorno de simulacion para el que fue entrenado; no se ha publicado informacion sobre su transferencia a hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada con PPO (no disponible el detalle de la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) con `manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es una politica de control para el MicroDuck Arena, un entorno de simulacion de robotica. Segun la model card, se entrena con PPO (Proximal Policy Optimization) sobre las cinco salidas de puntuacion del circuito "2 m Roller Sprint". El autor indica que utiliza un controlador PPO separado para estados no familiares, lo que sugiere una combinacion de politica base y controlador de respaldo para robustez fuera de la distribucion de entrenamiento.

El modelo deriva de `jrubiosainz/microduck-game-roller` mediante una relacion de merge (`base_model_relation: merge`). La model card documenta un proceso de reentrenamiento y ajuste de comandos de control y objetivos: la tabla "Comparing the movements" muestra, para cada una de las cinco salidas, los tiempos de la politica inicial, los tiempos tras reentrenar, el numero de pasos de control actualizados (74-76) y el numero de objetivos actualizados (756-766). El comando de avance seleccionado es de 0,30 m/s, un valor de entrada de control independiente de la velocidad real. No se especifica el numero de tokens ni datos de entrenamiento en el sentido habitual de un LLM, ya que no es un modelo de lenguaje.

## Capacidades

- Control de movimiento en simulacion para el circuito "2 m Roller Sprint" del MicroDuck Arena.
- Ejecucion de las cinco salidas de puntuacion oficiales con finalizacion completa (5/5).
- Politica especializada en velocidad: segun la model card, el circuito estandar recompensa la velocidad al cruzar la linea y la politica puede volcar inmediatamente despues.
- Comportamiento documentado por salida: las salidas 1 y 2 se ejecutan a velocidad completa; la salida 3 a media velocidad.
- Controlador PPO separado para estados no familiares.
- Inferencia en formato ONNX, compatible con runners de simulacion (Arena runner 5 en Linux x86-64).
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multi-paso, por no ser un modelo de lenguaje.

## Casos de uso

- Evaluacion comparativa de politicas de control en simulacion: el modelo sirve como referencia reproducible para comparar politicas de robotica simulada sobre conjuntos de salidas fijos (1.024 y 256 salidas documentadas), con seeds y revisiones exactas, lo que permite reproducir resultados en otros laboratorios.
- Benchmark de robustez en robotica simulada: la model card reporta 1.021/1.024 finalizaciones y 255/256 en validacion, de modo que el modelo puede usarse como linea base para medir la tasa de exito de nuevas politicas en condiciones no vistas.
- Investigacion en control con PPO: el par politica base + controlador PPO separado para estados no familiares es un patron util para estudiar generalizacion fuera de distribucion en tareas de locomocion simulada.
- Docencia y formacion en robotica: el repositorio incluye videos de repeticion, manifest, checksums y ficheros de evaluacion, lo que facilita montar practicas sobre evaluacion reproducible y analisis estadistico de politicas.
- Integracion en pipelines de simulacion: al distribuirse como ONNX con manifest y checksums SHA256, puede cargarse en runners de simulacion (Arena runner 5) dentro de flujos automatizados de evaluacion en Linux x86-64.
- Analisis estadistico de resultados: los ficheros `leader-check.json`, `field-check.json` y `comparison.json` permiten replicar comparativas con intervalos bootstrap emparejados y estudiar la incertidumbre de las diferencias de rendimiento entre politicas.

## Benchmarks y rendimiento

Resultados oficiales y evaluaciones independientes reportados en la model card:

| Metrica | Valor |
|---|---|
| Resultado oficial (5 salidas) | 1,011 s |
| Finalizaciones oficiales | 5/5 |
| Validacion independiente (256 salidas) | 255/256 finalizaciones, media 1,605 s |
| Prueba independiente (1.024 salidas) | 1.021/1.024 finalizaciones, mediana en exitos 1,450 s, media con penalizaciones 1,568 s |

Comparativa sobre las mismas 1.024 salidas (cada fallo cuenta como 40 s):

| Politica | Oficial | Finalizaciones | Mediana en exitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| cagataydev (Freewheel) | 1,011 s | 1.021/1.024 | 1,450 s | 1,568 s |
| jrubiosainz | 0,882 s | 1.008/1.024 | 1,260 s | 1,868 s |
| HlibPlakhtii | 0,886 s | 553/1.024 | 0,985 s | 18,935 s |
| rumezhak | 0,883 s | 449/1.024 | 1,000 s | 22,903 s |
| GinDuck | 0,883 s | 250/1.024 | 1,460 s | 30,631 s |
| alinalabaz | 0,884 s | 1/1.024 | 0,965 s | 39,962 s |

Comparativa tras el envio sobre 256 salidas nuevas:

| Politica | Puntuacion estandar | Finalizaciones | Mediana | Todas las salidas |
|---|---:|---:|---:|---:|
| Sliprail | 1,012 s | 255/256 | 1,450 s | 1,603 s |
| Freewheel | 1,011 s | 255/256 | 1,450 s | 1,603 s |

La diferencia estimada de tiempo ahorrado frente a la politica lider del evento es de +0,299 s de media, con intervalo bootstrap emparejado al 95 % de -0,004 a +0,639 s; al incluir el cero, la diferencia media es inconcluyente. La model card senala que Sliprail y Freewheel produjeron puntuaciones y resultados identicos en cada salida nueva, y que la puntuacion estandar mas rapida es especifica del circuito de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB y el modelo es una politica de control pequena; el consumo real depende del runner de simulacion).
- GPU recomendadas: no disponible. La model card menciona ejecuciones en Apple silicon (ensayo) y Linux x86-64 (evaluacion oficial con Arena runner 5).
- Compatibilidad con GPU de consumo: no disponible; el modelo es lo bastante pequeno para ejecutarse en CPU en simulacion, pero no se publican requisitos explicitos.
- Opciones de despliegue: ONNX Runtime mediante el runner de simulacion del MicroDuck Arena (Arena runner 5); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponible. Los tiempos reportados (1,011 s oficial, 1,450 s de mediana) corresponden al tiempo de recorrido en simulacion, no a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial | Finalizaciones (1.024 salidas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| cagataydev/microduck-arena-freewheel | Politica de control (ONNX) | 1,011 s | 1.021/1.024 | Apache 2.0 | Hugging Face |
| jrubiosainz/microduck-game-roller | Politica de control (modelo base) | 0,882 s | 1.008/1.024 | no disponible | Hugging Face |
| cagataydev/microduck-arena-sliprail | Politica de control (ONNX) | 1,012 s | 255/256 en 256 salidas | no disponible | Hugging Face |
| HlibPlakhtii (entrada Arena) | Politica de control | 0,886 s | 553/1.024 | no disponible | Arena |

## Limitaciones y advertencias

- Solo simulacion: el modelo esta entrenado y validado exclusivamente en el entorno MicroDuck Arena; no hay evidencia de transferencia a robot real.
- Especifico del circuito: la model card advierte que el circuito estandar recompensa la velocidad al cruzar la linea y que la politica puede volcar inmediatamente despues; el rendimiento fuera de ese circuito no esta garantizado.
- Diferencia no concluyente: la ventaja media frente a la politica lider (+0,299 s) tiene un intervalo bootstrap que incluye cero, por lo que no puede afirmarse superioridad estadistica.
- Dependencia del comando de control: el comando de avance de 0,30 m/s es una entrada de control independiente de la velocidad real; cambios en el runner o en la configuracion pueden alterar los resultados.
- Sin datos de sesgo, alucinacion o multilingueismo: no aplican a una politica de control, pero tampoco se documentan sesgos de simulacion ni dominios de fallo detallados.
- Sin parametros publicados: no se informa del numero de parametros, arquitectura de red ni proceso de cuantizacion, lo que limita la reproducibilidad del entrenamiento.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes), por lo que no existe validacion comunitaria independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el entorno de simulacion pueden tener condiciones propias no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-freewheel
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entrada oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABGM56YHWE76247ESTB
- Revision de competicion: https://huggingface.co/cagataydev/microduck-arena-freewheel/tree/9d544bd191934090c2c888ceb078831f92280de8
- Politica ONNX: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/manifest.json
- Datos de evaluacion: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/official.json
- Comparativa independiente: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/leader-check.json
- Comparativa de seis politicas: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/field-check.json
- Comparativa Sliprail/Freewheel: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/comparison.json
- Politica Sliprail: https://huggingface.co/cagataydev/microduck-arena-sliprail/tree/c1439bd03110a322b7d5ee1a2787d167a13c1b08
- Replay: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/replay.mp4
- Detalles de la grabacion: https://huggingface.co/cagataydev/microduck-arena-freewheel/blob/main/film.json
