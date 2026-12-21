# cagataydev/microduck-arena-summit

## Resumen

Summit es una politica de control para robotica simulada publicada por el usuario cagataydev dentro del entorno MicroDuck Arena, una competicion de simulacion de un vehiculo tipo MicroDuck en un circuito de escalada de 1,5 m. El modelo se presenta como un especialista "simulation only", entrenado sobre los cinco puntos de salida puntuables de la prueba, y se distribuye como un grafo ONNX de politica (microduck-policy) derivado de un modelo base de la familia hill-d18 de jrubiosainz.

Su relevancia es acotada pero concreta: no es un modelo de lenguaje ni un modelo multimodal, sino una politica de control entrenada con refuerzo (PPO) que aprende a recorrer el circuito a maxima velocidad, priorizando el tiempo de llegada a meta. En la evaluacion oficial de la Arena registro 0,736 s con 5/5 llegadas, y en pruebas independientes sobre 1.024 salidas nuevas mantuvo 1.024/1.024 llegadas con una media de 1,070 s, frente a politicas competidoras que, con tiempos oficiales similares, fallaban en un porcentaje elevado de salidas.

La ficha se centra en lo que el autor documenta: el artefacto ONNX, el manifiesto, los ficheros de evaluacion y los resultados comparativos. No hay informacion sobre arquitectura de red, numero de parametros ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de control en formato ONNX; el autor no describe la topologia de red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de texto) |
| Tipos de cuantizacion | No disponible (se distribuye un unico grafo ONNX) |
| Idiomas soportados | No disponible (no aplica; modelo de robotica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`), acompanado de `manifest.json`, `evaluation.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El autor no publica la arquitectura interna de la red. La model card indica que la politica se entrena sobre cinco salidas puntuables del circuito de escalada de 1,5 m y que utiliza un controlador PPO separado para estados no familiares. El modelo base declarado es `jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed`, con relacion de merge, lo que sugiere que Summit se obtiene fusionando o ajustando politicas previas de la misma familia antes de exportar el grafo final a ONNX.

El proceso de ajuste se documenta parcialmente en una tabla que compara la politica inicial (ejecutada en Apple silicon) con la version reentrenada (evaluada en Linux) para cada una de las cinco salidas: los tiempos apenas cambian (0,730-0,740 s en ambos casos), pero se reportan entre 55 y 62 pasos de control actualizados y entre 323 y 576 objetivos actualizados por salida, incluyendo suavizado dentro de los limites del servo. La orden de avance seleccionada es de 1,20 m/s como entrada de control, independiente de la velocidad real alcanzada. No se detallan volumen de datos, numero de iteraciones de PPO ni composicion del dataset de simulacion.

## Capacidades

- Control de locomocion en simulacion para el vehiculo MicroDuck en el circuito de escalada de 1,5 m de MicroDuck Arena.
- Ejecucion de las cinco salidas oficiales de la prueba con llegada a meta en todas ellas.
- Politica de velocidad orientada a minimizar el tiempo de recorrido (objetivo de la competicion), no a la estabilidad posterior a la linea de meta.
- Controlador PPO separado para gestionar estados no familiares durante el episodio.
- Exportacion a ONNX para inferencia portable en Linux x86-64 y Apple silicon.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues: es exclusivamente una politica de robotica.

## Casos de uso

- Evaluacion comparativa de politicas de control en simulacion: Summit sirve como referencia de linea base reproducible (5/5 llegadas, 0,736 s oficiales) para medir nuevas politicas en el mismo circuito y con las mismas salidas.
- Investigacion en aprendizaje por refuerzo aplicado a robotica: el par de ficheros `policy.onnx` y `manifest.json` permite reproducir la inferencia y analizar los pasos de control y los objetivos por salida reportados por el autor.
- Pruebas de robustez estadistica: el autor ejecuta 1.024 salidas nuevas con semillas concretas (53811671 a 53812694) y un bootstrap emparejado de 10.000 remuestreos, un protocolo replicable para validar politicas antes de enviarlas a la Arena.
- Benchmarking de generalizacion entre entornos: la comparacion entre ejecucion en Apple silicon y Linux x86-64 con el mismo grafo permite estudiar diferencias de comportamiento por plataforma y motor de simulacion.
- Desarrollo de controladores hibridos: el uso de un controlador PPO separado para estados no familiares es un patron reutilizable en pipelines donde una politica rapida se complementa con un modulo de recuperacion.
- Docencia y divulgacion en robotica simulada: el circuito de 1,5 m y los resultados publicados (tiempos medianos, tasas de llegada, penalizaciones de 60 s por fallo) constituyen un caso practico cerrado para explicar metricas de evaluacion en RL.

## Benchmarks y rendimiento

Resultados oficiales y comparativas publicadas por el autor en la model card:

| Politica | Oficial | Llegadas (1.024 salidas) | Mediana en exitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| cagataydev (Summit) | 0,736 s | 1.024/1.024 | 1,070 s | 1,070 s |
| GinDuck | 0,736 s | 942/1.024 | 1,320 s | 6,023 s |
| jrubiosainz | 0,735 s | 744/1.024 | 0,845 s | 17,028 s |
| rumezhak | 0,737 s | 744/1.024 | 0,845 s | 17,028 s |
| HlibPlakhtii | 0,738 s | 744/1.024 | 0,845 s | 17,028 s |
| alinalabaz | 0,736 s | 0/1.024 | — | 60,000 s |

Cada fallo computa como 60 s. El autor estima un ahorro medio de +15,958 s frente al lider del evento, con intervalo bootstrap emparejado al 95 % de +14,340 a +17,576 s.

Comparativa tras el envio, sobre 256 salidas nuevas en Linux:

| Politica | Puntuacion estandar | Llegadas | Mediana | Todas las salidas |
|---|---:|---:|---:|---:|
| Switchback | 0,739 s | 256/256 | 1,075 s | 1,079 s |
| Summit | 0,736 s | 256/256 | 1,065 s | 1,068 s |

Validacion previa al envio: 0,736 s en las cinco salidas estandar (5/5 llegadas) y 256/256 llegadas con media de 1,067 s en la ejecucion de validacion separada. No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor no publica el tamano del grafo ONNX ni el consumo de memoria. El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que indica un artefacto muy pequeno.
- GPU recomendadas: no disponibles. Las evaluaciones reportadas se ejecutaron en Linux x86-64 (Arena runner 5) y en Apple silicon, sin especificar acelerador.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el formato ONNX y el tamano aparente del artefacto, es razonable esperar ejecucion en CPU, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: inferencia mediante ONNX Runtime (formato del unico peso distribuido). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robotica.
- Latencia y throughput: no disponibles. Los tiempos reportados (0,736 s oficiales, ~1,07 s de mediana en 1.024 salidas) son tiempos de recorrido del circuito en simulacion, no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Summit (cagataydev) | Politica de control ONNX para MicroDuck Arena | No disponible | No aplica | 0,736 s oficial; 1.024/1.024 llegadas | Apache-2.0 | Hugging Face |
| Switchback (cagataydev) | Politica de control ONNX para MicroDuck Arena | No disponible | No aplica | 0,739 s oficial; 256/256 llegadas | No disponible | Hugging Face |
| hill-d18-s4-s3-6b4cc14d-20261218-sealed (jrubiosainz) | Modelo base de la familia hill | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Entradas de la Arena (GinDuck, jrubiosainz, rumezhak, HlibPlakhtii, alinalabaz) | Politicas de control | No disponible | No aplica | 0,735-0,738 s oficiales; 0-942/1.024 llegadas | No disponible | Hugging Face Spaces |

No hay modelos comparables fuera del ecosistema MicroDuck Arena en la informacion disponible.

## Limitaciones y advertencias

- Modelo "simulation only": no hay evidencia de transferencia a un robot fisico ni validacion fuera del simulador.
- La politica prioriza la velocidad hasta la linea de meta y puede volcar inmediatamente despues; no es adecuada para tareas que requieran estabilidad posterior.
- El rendimiento depende del punto de salida: el autor indica que las salidas 1 y 2 se ejecutan a velocidad completa, la salida 3 a media velocidad en el clip de muestra, y que la media reportada cubre cinco ejecuciones en Linux.
- Las comparativas con otras politicas son experimentos de simulacion no oficiales y no alteran la clasificacion de la Arena; solo la Arena fija la puntuacion oficial.
- Las diferencias pequenas entre medias pueden reflejar variacion de muestreo, segun el propio autor.
- Riesgo de sobreajuste a las cinco salidas estandar y al circuito concreto; la generalizacion a otros circuitos o condiciones no esta documentada.
- No se especifican sesgos, limitaciones de idioma ni restricciones adicionales de licencia; la licencia Apache-2.0 permite uso comercial, pero el uso fuera de simulacion no esta validado.
- El controlador PPO separado para estados no familiares no se describe en detalle, por lo que su comportamiento fuera de distribucion es dificil de predecir.
- El repositorio no incluye informacion sobre arquitectura, parametros ni datos de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-summit
- Modelo base: https://huggingface.co/jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed
- Politica ONNX: https://huggingface.co/cagataydev/microduck-arena-summit/resolve/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-summit/resolve/main/manifest.json
- Datos de evaluacion: https://huggingface.co/cagataydev/microduck-arena-summit/resolve/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-summit/resolve/main/SHA256SUMS
- Resultado oficial: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABGQ5PNA714DSYXG2YG
- Revision de la competicion: https://huggingface.co/cagataydev/microduck-arena-summit/tree/86cbb4e1411705b43a2aa23a1fb2b263a5043048
- Comparativa con Switchback: https://huggingface.co/cagataydev/microduck-arena-switchback/tree/6ac9dfdd0af32babeb48092bb3b8b49dbf207960
- Reproduccion local: https://huggingface.co/cagataydev/microduck-arena-summit/resolve/main/race.mp4
- Replay de la Arena: https://huggingface.co/cagataydev/microduck-arena-summit/resolve/main/replay.mp4
