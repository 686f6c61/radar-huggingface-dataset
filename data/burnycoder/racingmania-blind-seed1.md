# BurnyCoder/racingmania-blind-seed1

## Resumen

racingmania-blind-seed1 es un agente de conduccion autonoma entrenado mediante aprendizaje por refuerzo (PPO) para RacingMania, un videojuego de carreras contrarreloj en 3D para navegador construido con three.js y cannon-es. Lo desarrolla BurnyCoder como parte de un proyecto de investigacion abierto que estudia si un piloto de RL puede generalizar a circuitos generados proceduralmente que nunca ha visto durante el entrenamiento. El modelo se publica como un control "ciego": su observacion conserva unicamente el punto mas cercano de la linea central del circuito, de modo que no puede anticipar la carretera que viene.

El interes de esta variante es experimental antes que practico. Sirve como contraste frente al piloto "generalista" del mismo proyecto, que si percibe el trazado por delante, y permite contrastar la hipotesis H3 sobre la importancia de la informacion anticipada en la conduccion. El agente entreno durante 1.000.341.504 pasos en 48.949 circuitos generados, con 1,6 horas de reloj en una sola GPU.

No es un modelo de lenguaje: es una politica de control (MLP de dos capas de 256 unidades con activacion tanh, cabezas de tres vias para actor y critico) que mapea estado del coche y punto de linea central a acciones de conduccion. Se publica bajo licencia MIT, con pesos en PyTorch y una exportacion ONNX, y su relevancia radica en la reproducibilidad completa del pipeline de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de tres vias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

La politica es una red neuronal de tipo perceptron multicapa con dos capas ocultas de 256 unidades y activacion tanh, compartida como actor y critico, con dos cabezas de tres vias que emiten la distribucion de acciones. La observacion combina el estado del coche con unicamente el punto mas cercano de la linea central del circuito (configuracion "blind"), lo que impide al agente ver la geometria futura del trazado. El objetivo de recompensa es el progreso a lo largo de la linea central.

El entrenamiento emplea PPO sobre una version en PyTorch por lotes de la fisica del coche del juego (cannon-es `RaycastVehicle`), lo que permite paralelizar miles de entornos. Se entrenaron 1.000.341.504 pasos de agente sobre 48.949 circuitos generados proceduralmente, partiendo de estados iniciales en parado y en puntos aleatorios de la linea central (probabilidad 0,5 cada uno), en 1,62 horas de reloj en una sola GPU. El commit de referencia es `62d58e9cec186ceae9803fe18a9a3772f532f20c` y la version de fisica es v1.

## Capacidades

- Control de conduccion en tiempo real sobre circuitos generados proceduralmente, con acciones deterministas (accion mas probable) o estocasticas.
- Generalizacion a circuitos no vistos durante el entrenamiento, incluidos los generados por el evaluador y los circuitos de campana hechos a mano.
- Arranque desde parado y desde puntos aleatorios de la linea central.
- Evaluacion reproducible en el navegador mediante repeticiones ("Watch replay") de los estados registrados por el evaluador.
- Exportacion a ONNX para despliegue fuera de PyTorch.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni vision. La variante "blind" carece deliberadamente de percepcion del trazado por delante.

## Casos de uso

- Investigacion en generalizacion de RL: sirve como control experimental para medir cuanto aporta la percepcion anticipada del trazado comparandolo con el piloto generalista del mismo proyecto.
- Benchmark de algoritmos de RL: el pipeline completo (entorno por lotes, PPO, evaluacion con intervalos bootstrap) permite reproducir y comparar variantes de algoritmo sobre el mismo conjunto de circuitos.
- Validacion de fisicas de vehiculo: al entrenar sobre un port fiel de cannon-es, el agente puede usarse para detectar discrepancias entre la simulacion por lotes y el motor del navegador.
- Generacion de repeticiones demostrativas: los clips de evaluacion sirven como material de validacion visual del comportamiento aprendido en circuitos de campana.
- Pruebas de robustez fuera de distribucion: el conjunto de circuitos "out-of-range" permite medir la degradacion del agente cuando la dificultad excede el rango de entrenamiento.
- Integracion en el juego como piloto controlado por ordenador: mediante la exportacion ONNX, el agente puede ejecutarse en el navegador como oponente o demostracion, aunque su naturaleza ciega limita su calidad en trazados complejos.
- Docencia de aprendizaje por refuerzo: la simplicidad de la arquitectura y la publicacion de resultados completos lo hacen util como ejemplo reproducible de PPO en un dominio continuo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). La metrica SWS (success-weighted speed) es la media sobre circuitos de (finalizado) x (tiempo del piloto scriptado / tiempo del agente); 1,0 equivale a completar todos los circuitos tan rapido como el piloto de referencia. Una ejecucion determinista por circuito desde parado con la accion mas probable.

| Conjunto de circuitos | SWS | Tasa de finalizacion |
|---|---|---|
| Test (generados no vistos) | 1,0101 | 0,7333 |
| Validacion | 1,0029 | 0,7259 |
| Muestra de entrenamiento | 1,0081 | 0,732 |
| Entrenamiento propios | 1,0081 | 0,732 |
| Test fuera de rango | 0,6049 | 0,4385 |
| Campana (hechos a mano) | 1,4433 | 1,0 |
| Test sin filtrar | 1,0216 | 0,735 |

El mejor resultado se da en los circuitos de campana hechos a mano (SWS 1,4433, finalizacion del 100 %), mientras que el rendimiento cae de forma marcada en el conjunto fuera de rango (SWS 0,6049, finalizacion del 43,85 %). En el circuito tecnico `campaign-04` (666 m, sin saltos, peralte de hasta 5 grados) completo en 24,56 s frente a los 42,52 s del piloto scriptado, 1,73 veces su velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; la red MLP 2x256 ocupa del orden de megabytes y cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada para inferencia; el entrenamiento se completo en una sola GPU en 1,62 horas.
- Cabe en cualquier GPU consumer (GTX 10xx en adelante) y en CPU para inferencia en tiempo real.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (incluido el navegador via onnxruntime-web) y el bucle de evaluacion del repositorio del proyecto.
- Latencia y throughput: no disponibles de forma explicita; el coste por paso es el de un forward de una MLP pequena, compatible con ejecucion en tiempo real en el juego.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrenamiento | Percepcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racingmania-blind-seed1 | MLP 2x256 tanh, PPO | 1e9 pasos, 48.949 circuitos | Solo punto mas cercano (ciego) | MIT | Hugging Face |
| Piloto generalista del mismo proyecto | MLP, PPO | Mismo pipeline | Trazado por delante | MIT | Repositorio del proyecto |
| Otros agentes de RL en videojuegos de carreras | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el piloto generalista del mismo proyecto, que comparte entrenamiento y se diferencia unicamente en la observacion. No se dispone de datos publicados de otros agentes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "blind" no percibe la carretera por delante, por lo que su conduccion es reactiva y su calidad decae en trazados tecnicos o con curvas cerradas no vistas.
- La tasa de finalizacion en circuitos generados no vistos ronda el 73 %, lo que implica que aproximadamente uno de cada cuatro intentos no termina.
- El rendimiento fuera de distribucion cae con fuerza (SWS 0,6049, finalizacion del 43,85 %), lo que limita su uso en circuitos de dificultad superior al rango de entrenamiento.
- Los resultados son de una sola semilla y con intervalos bootstrap sobre circuitos; no estan verificados de forma independiente.
- No se han documentado sesgos eticos ni de datos; al no procesar lenguaje, los riesgos tipicos de los modelos generativos no aplican.
- La licencia MIT permite uso comercial, pero el modelo depende de la fisica y del juego RacingMania; conviene revisar la licencia del proyecto anfitrion antes de integrarlo en productos derivados.
- La version de fisica es v1; cambios en el motor del juego pueden invalidar el comportamiento aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-blind-seed1
- Repositorio del proyecto (codigo, paper y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos y repeticiones: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
