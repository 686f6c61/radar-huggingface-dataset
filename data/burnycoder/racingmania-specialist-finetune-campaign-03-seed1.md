# BurnyCoder/racingmania-specialist-finetune-campaign-03-seed1

## Resumen

racingmania-specialist-finetune-campaign-03-seed1 es un agente de aprendizaje por refuerzo (RL) entrenado para conducir en RacingMania, un videojuego original de carreras contrarreloj en 3D para navegador construido con three.js y la física `RaycastVehicle` de cannon-es. El modelo lo desarrolla BurnyCoder y forma parte de una campana experimental de agentes especialistas: en concreto, este checkpoint se obtiene afinando el generalista de la semilla 1 sobre un unico circuito hecho a mano (campaign-03, "Banked Sweepers").

No es un modelo de lenguaje: es una politica PPO con arquitectura MLP de 2x256 unidades tanh para actor y critico, que observa el estado del coche mas 20 puntos de prevision sobre la linea central y emite dos decisiones discretas de tres vias (direccion y pedal). Se entrena durante 200.278.016 pasos de agente en 0,27 horas de GPU, partiendo de los pesos del generalista, lo que ilustra una estrategia de especializacion rapida sobre un modelo base ya competente.

Su relevancia es doble: por un lado, demuestra un pipeline completo de RL para conduccion en un juego con generacion procedural de circuitos y fisica de vehiculo realista; por otro, publica artefactos listos para produccion (checkpoint PyTorch, grafo ONNX con normalizador congelado, curvas de entrenamiento y evaluaciones por circuito) y una evaluacion honesta que expone el olvido catastrofico al especializar: 0,971 de SWS en el circuito de entrenamiento frente a 0,636 en circuitos generados no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de 3 vias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observacion = estado del coche + 20 puntos de look-ahead |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32) |
| Idiomas soportados | no aplica (agente de control, sin entrada de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `final.pt` (PyTorch) y `policy.onnx` (ONNX) |

## Arquitectura y entrenamiento

La politica es una red MLP con dos capas ocultas de 256 unidades y activacion tanh, compartida entre actor y critico, con dos cabezas de salida de tres vias: una para direccion (izquierda, ninguna, derecha) y otra para pedal (acelerar, inercia, frenar). La observacion combina el estado del coche con 20 puntos de previsión sobre la linea central del circuito, y el objetivo de recompensa es el progreso respecto a esa linea central. El entrenamiento usa PPO sobre un port batched en PyTorch de la misma fisica del coche que ejecuta el juego en el navegador, con estados iniciales de parado y aleatorios sobre la linea central (p=0,5).

Este checkpoint concreto se obtiene por ajuste fino del generalista de la semilla 1 sobre el circuito campaign-03 durante 200.278.016 pasos de agente (0,27 horas en una GPU). No se documentan en la informacion disponible el numero de tokens ni una composicion de dataset al uso, porque no se trata de un modelo entrenado con texto: los "datos" son rollouts de simulacion generados por el propio entorno. La innovacion practica es el empaquetado del normalizador congelado junto al actor en un unico grafo ONNX, que permite ejecutar la politica directamente en el navegador sin dependencias de PyTorch.

## Capacidades

- Control de conduccion en tiempo real: direccion y pedal discretos (tres opciones cada uno) a partir del estado del vehiculo y puntos de look-ahead.
- Conduccion sobre circuitos hechos a mano del modo campana, con rendimiento alto en el circuito de entrenamiento.
- Generalizacion parcial a circuitos generados proceduralmente no vistos (971 circuitos de test).
- Arranque desde parado y desde posiciones aleatorias sobre la linea central.
- Inferencia en navegador mediante ONNX Runtime, con el normalizador integrado en el grafo.
- Reproduccion determinista de la accion mas probable para evaluacion.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues: es un agente de control puro.

## Casos de uso

- Benchmark de RL para conduccion: sirve como referencia reproducible de PPO sobre fisica de vehiculo con `RaycastVehicle`, util para comparar algoritmos, semillas y estrategias de especializacion.
- Estudio del olvido catastrofico: el par generalista/especialista de esta campana permite medir cuanto rendimiento se pierde en circuitos no vistos al ajustar sobre uno solo, con metricas SWS y tasa de finalizacion por conjunto de circuitos.
- IA de oponentes en el juego: el checkpoint ONNX puede cargarse en el navegador para pilotar coches controlados por la maquina en circuitos del modo campana.
- Generacion de replays y demostraciones: los ficheros de evaluacion y los videos permiten reproducir exactamente las ejecuciones puntuadas, utiles para docencia o divulgacion de RL.
- Base para ajuste fino adicional: al partir de un generalista ya competente, se puede especializar en nuevos circuitos con pocas horas de GPU (0,27 h en este caso), lo que abarata experimentos iterativos.
- Pruebas de integracion de fisica y control: el pipeline PyTorch/ONNX con normalizador congelado sirve para validar que la fisica del simulador y la del navegador coinciden.
- Investigacion sobre generacion procedural: los 971 circuitos de test permiten estudiar la robustez de politicas ante distribuciones de pista distintas de las de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). SWS (success-weighted speed) es la media sobre circuitos de finalizado x (tiempo del piloto scriptado / tiempo del agente); 1,0 equivale a igualar al piloto de referencia scriptado.

| Conjunto de circuitos | Circuitos | SWS [IC 95 %] | Finalizados |
|---|---|---|---|
| Campaign (hechos a mano) | 5 | 0,971 [0,292, 1,651] | 60,0 % |
| Test (generados no vistos) | 971 | 0,636 [0,589, 0,684] | 42,2 % |

En el circuito de entrenamiento (campaign-03, "Banked Sweepers", 1.160 m, 1 salto, hasta 14 grados de peralte), la evaluacion oficial registra una vuelta en 33,24 s desde parado, frente a los 48,50 s del piloto scriptado, es decir, 1,46x su velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una MLP de 2x256 en float32 ocupa del orden de unos pocos MB, aunque el dato exacto de parametros no esta disponible.
- GPU recomendadas: cualquiera; el modelo puede ejecutarse en CPU sin problema y en el navegador via ONNX Runtime (WASM/WebGL segun el runtime del juego).
- Cabe en cualquier GPU de consumo e incluso en dispositivos de gama baja; no requiere A100 ni H100.
- Opciones de despliegue: PyTorch (cargando `final.pt` con el codigo del repositorio), ONNX Runtime (navegador o servidor) y el propio juego web.
- Latencia y throughput: no disponibles de forma numerica; al ser una red diminuta, la latencia por paso es despreciable frente al coste de la simulacion fisica.
- Entrenamiento: 0,27 horas en una sola GPU para este ajuste fino de 200 millones de pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/observacion | SWS test generado | Licencia |
|---|---|---|---|---|---|
| specialist-finetune-campaign-03-seed1 (este) | PPO MLP especialista | no disponible | estado + 20 puntos | 0,636 | MIT |
| Generalista seed1 (referencia del autor) | PPO MLP generalista | no disponible | estado + 20 puntos | no disponible en esta ficha | MIT (presumible) |
| Especialista from-scratch campaign-03 | PPO MLP entrenado desde cero | no disponible | estado + 20 puntos | no disponible en esta ficha | MIT (presumible) |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada; la model card menciona explicitamente las comparaciones con el especialista from-scratch y el generalista, pero no incluye sus cifras en este documento.

## Limitaciones y advertencias

- Olvido catastrofico: al ajustar solo sobre campaign-03, el rendimiento en circuitos generados no vistos cae a 0,636 de SWS y solo finaliza el 42,2 % de las pistas de test.
- Tasa de finalizacion baja incluso en el conjunto de campana (60,0 %), con intervalos de confianza amplios por evaluar una sola semilla.
- Metricas no verificadas: el model-index marca `verified: false`; los resultados provienen del autor y no de una evaluacion independiente.
- Dependencia de la fisica del simulador: el agente se entrena contra un port en PyTorch de la fisica del juego; discrepancias entre simulador y navegador pueden degradar el comportamiento.
- Sin capacidades de lenguaje, vision ni tool calling; no es utilizable fuera del dominio de conduccion en RacingMania.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma porque no aplican a este tipo de modelo.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero conviene revisar los terminos del repositorio y de los assets del juego.
- Repositorio de 0,0 GB y sin descargas ni likes en el momento de la consulta: ecosistema minimo, poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-03-seed1
- Repositorio con codigo, paper y resultados completos: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos y controles del proyecto: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Video de evaluacion de este modelo: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-03-seed1/resolve/main/videos/specialist-finetune-campaign-03-seed1_campaign-03.mp4
