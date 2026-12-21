# cagataydev/microduck-arena-ridgeline

## Resumen

Ridgeline es una politica de control entrenada mediante aprendizaje por refuerzo para el ecosistema MicroDuck Arena de Pollen Robotics. Concretamente, resuelve la prueba "1.5 m Hill Climb", una tarea de simulacion en la que un robot cuadrupedo simulado debe subir una pendiente lo mas rapido posible. El modelo no es un modelo de lenguaje: es un controlador neuronal exportado en formato ONNX que recibe 61 valores de observacion y emite 14 objetivos articulares a 50 Hz.

El desarrollo corre a cargo del usuario cagataydev y se basa en el framework de entrenamiento `microduck_rl` y el evaluador oficial de Pollen Robotics. La politica parte de un actor previo entrenado para correr en terreno plano ("Sock Heist walker") y se adapta al ascenso continuo mediante PPO reanudado en la actualizacion 1800 y finalizado en la 2500, con 4.096 mundos paralelos en mjlab. Los 15 coeficientes de ajuste de entrada, offsets de sensores y salidas motoras se optimizaron con busqueda por entropia cruzada.

Su relevancia reside en que obtiene el mejor resultado publicado en la prueba: 1,069 s en los cinco arranques estandar de la Arena, con 5/5 finalizaciones, y 255/256 finalizaciones en 256 arranques no vistos, superando a la entrada anterior, High Step. Es un ejemplo de transferencia de politicas de locomocion y de evaluacion reproducible en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (actor de PPO) exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 61 valores por paso |
| Tipos de cuantizacion | no disponible (exportacion ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en los metadatos; el video local se distribuye bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

Se trata de una politica de control neuronal entrenada con PPO (Proximal Policy Optimization) dentro del framework `microduck_rl` de Pollen Robotics, con simulacion en mjlab. El entrenamiento se reanudo en la actualizacion 1800 con 4.096 mundos paralelos en Hugging Face Jobs y la exportacion corresponde a la actualizacion 2500. El punto de partida fue el actor "Sock Heist walker", adaptado de marcha a carrera continua en terreno plano.

La funcion de recompensa prima la velocidad hacia delante temprana durante el acercamiento y el primer medio segundo del cronometro, y penaliza el movimiento lateral. La misma red de retroalimentacion se emplea en todos los arranques, sin controladores especificos por inicio. Los 15 coeficientes de ajuste (escalado de entradas, offsets de sensores y salidas motoras) se optimizaron mediante busqueda por entropia cruzada, y la exportacion proviene de la ronda 35 de ese proceso. La interfaz es fija: 61 valores de entrada y 14 objetivos articulares de salida a 50 Hz. El comando de avance seleccionado es de 1,00 m/s, entendido como entrada de control independiente de la velocidad real.

## Capacidades

- Control de locomocion cuadrupeda simulada para ascenso en pendiente de 1,5 m.
- Seguimiento de un comando de velocidad hacia delante (1,00 m/s) con penalizacion de deriva lateral.
- Generalizacion a arranques no vistos: 255/256 finalizaciones en 256 arranques nuevos.
- Estabilidad tras la linea de meta: 0/5 inclinaciones superiores a 60 grados en extensiones de un segundo, tanto con comando mantenido como liberado.
- Ejecucion determinista en inferencia a 50 Hz con entrada de 61 valores y salida de 14 articulaciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion comparativa de politicas de locomocion: la politica se puntua con `uv run arena score policy.onnx --event hill-climb-1m5` en el checkout de la Arena, lo que permite comparar controladores bajo reglas identicas de cronometraje y penalizacion.
- Referencia base para transferencia sim-a-real: al partir de un walker de terreno plano adaptado a carrera, sirve como punto de partida para experimentos de ascenso en pendiente antes de validar en hardware fisico.
- Investigacion en optimizacion de recompensas: los 15 coeficientes ajustados por entropia cruzada y la recompensa de velocidad temprana documentan una receta reproducible para primar arranques rapidos.
- Benchmark de robustez en arranques: el conjunto de 256 arranques no vistos con 255 finalizaciones permite medir la varianza de una politica bajo condiciones iniciales distintas.
- Docencia y demostracion en simulacion: el replay y el video de la Arena ilustran el comportamiento de una politica PPO en una tarea de control continuo con observaciones de 61 dimensiones.
- Integracion en pipelines de evaluacion automatica: el formato ONNX y la interfaz fija de 61 entradas y 14 salidas a 50 Hz facilitan la carga en runners de simulacion y la comparacion automatizada entre revisiones.

## Benchmarks y rendimiento

Resultados publicados en la model card (Arena 0.7.0, runner 5, Linux x86-64):

| Metrica | High Step | Ridgeline |
|---|---:|---:|
| Cinco arranques estandar (Arena) | 1,185 s | 1,069 s |
| Finalizaciones en 256 arranques no vistos | 240/256 | 255/256 |
| Mediana en finalizaciones exitosas | 1,435 s | 1,075 s |
| Media con penalizaciones (256 arranques) | 5,104 s | 1,311 s |

Otros datos de validacion:

| Prueba | Resultado |
|---|---|
| Validacion Linux (cinco arranques estandar) | 1,069 s, 5/5 finalizaciones |
| Validacion separada | 30/30 finalizaciones, media 1,071 s |
| Comprobacion en Apple silicon (64 arranques adicionales) | 64/64 finalizaciones, media 1,081 s |
| Comparativa interna previa a la release (256 arranques) | High Step 244/256, mediana 1,435 s, media 4,183 s; Ridgeline 255/256, mediana 1,070 s, media 1,311 s |

## Requisitos de hardware

- Inferencia en CPU: el modelo es una politica ONNX de 61 entradas y 14 salidas a 50 Hz; el repositorio ocupa 0,0 GB, por lo que cabe en cualquier equipo capaz de ejecutar el runner de simulacion.
- GPU: no se especifican requisitos de GPU para la inferencia; el entrenamiento se realizo con 4.096 mundos paralelos en mjlab sobre Hugging Face Jobs, sin detallar el hardware.
- GPU de consumo: no disponible; no hay datos de VRAM necesaria.
- Despliegue: exportacion ONNX cargada por el runner de la Arena (`arena score policy.onnx --event hill-climb-1m5`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la frecuencia de control es de 50 Hz y los tiempos publicados son de la tarea de simulacion, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado Arena (5 arranques) | Finalizaciones (256 arranques) | Mediana | Media con penalizaciones | Licencia |
|---|---|---:|---:|---:|---:|---|
| High Step | Politica PPO MicroDuck | 1,185 s | 240/256 | 1,435 s | 5,104 s | no disponible |
| Ridgeline | Politica PPO MicroDuck | 1,069 s | 255/256 | 1,075 s | 1,311 s | no disponible |

No se dispone de datos de otros controladores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: la model card indica explicitamente que la exportacion de competicion no ha sido validada en robots fisicos.
- Licencia no disponible en los metadatos; el video local esta bajo CC BY-NC-SA 4.0, lo que restringe usos comerciales de ese material.
- Un arranque de los 256 no vistos termino en caida, por lo que la politica no es infalible.
- La velocidad de avance es un comando de control (1,00 m/s) y no una medida de la velocidad real alcanzada.
- La CLI de la Arena busca velocidades de comando, por lo que puede seleccionar un ajuste distinto al de la exportacion.
- Depende de la version del entorno: los resultados se obtuvieron con Arena 0.7.0, runner 5, Python 3.12 y geometria simulada de Pollen Robotics; cambios de version pueden alterar las puntuaciones.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni multilingues, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-ridgeline
- Politica ONNX: https://huggingface.co/cagataydev/microduck-arena-ridgeline/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-ridgeline/blob/main/manifest.json
- Datos de evaluacion: https://huggingface.co/cagataydev/microduck-arena-ridgeline/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-ridgeline/blob/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-ridgeline/blob/main/official.json
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-ridgeline/blob/main/frozen.json
- Revision de competicion: https://huggingface.co/cagataydev/microduck-arena-ridgeline/tree/fe7647e9a5ac1928fcff4763dbf4bdc2ff8f7fe2
- Arena de Pollen Robotics: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABCMJA021AEG9HZZ3D8
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Modelo High Step: https://huggingface.co/cagataydev/microduck-arena-high-step
- Revision de High Step: https://huggingface.co/cagataydev/microduck-arena-high-step/tree/dbad72362ea3bb663fd089e68b2077284bbad481
- Licencia del video: https://creativecommons.org/licenses/by-nc-sa/4.0/
