# BurnyCoder/racingmania-specialist-campaign-04-seed1

## Resumen

`racingmania-specialist-campaign-04-seed1` es un agente de conduccion autonoma entrenado con aprendizaje por refuerzo (PPO) para RacingMania, un videojuego de carreras 3D de tipo time-attack para navegador construido con three.js y cannon-es (`RaycastVehicle`). Lo desarrolla BurnyCoder como parte de una linea de investigacion sobre conductores con RL entrenados sobre un port en PyTorch de la fisica del coche del propio juego. Este checkpoint concreto es un "especialista": se ha entrenado exclusivamente sobre una unica pista hecha a mano, `campaign-04`, de 666 m, sin saltos y con peralte de hasta 5 grados.

El modelo no es un modelo de lenguaje ni un transformer: es una politica MLP de 2 capas ocultas de 256 unidades con activacion tanh para actor y critico, con dos cabezas de tres vias (direccion y pedal). La observacion combina el estado del coche con 20 puntos de look-ahead sobre la linea central, y el objetivo de entrenamiento es el progreso sobre la linea central. Se entrenaron 200 278 016 pasos de agente en unos 0,29 horas de una unica GPU, con 16 384 entornos paralelos.

Su relevancia es metodologica: sirve como referencia de especialista frente a politicas generalistas y permite comparar rendimiento en pista vista (campaign) frente a pistas generadas no vistas (test). Los resultados muestran una brecha muy marcada entre ambos regimenes: SWS de 0,4237 en campaign y de 0,0758 en test, con tasas de finalizacion del 20 % y del 5,25 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de 3 vias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observacion: estado del coche + 20 puntos de look-ahead) |
| Tipos de cuantizacion | no disponible (export ONNX en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`final.pt`) y ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La politica es una red MLP con dos capas ocultas de 256 unidades y activacion tanh, compartida como base para actor y critico, con dos cabezas de tres clases: una para direccion (izquierda, ninguna, derecha) y otra para pedal (acelerar, inactivo, frenar). La entrada es el estado del coche mas 20 puntos de look-ahead sobre la linea central de la pista. El objetivo es el progreso sobre la linea central. Se incluye un normalizador de observaciones (`RunningNorm`) que se congela en la exportacion ONNX, de modo que el grafo contiene la funcion de observacion, el normalizador y el actor.

El entrenamiento usa PPO con 200 000 000 de pasos de agente, 16 384 entornos paralelos, 32 pasos por rollout, learning rate de 0,001 con ajuste adaptativo y estados iniciales de salida parada y posicion aleatoria sobre la linea central (p=0,5). Se entreno unicamente sobre la pista `campaign-04` durante 0,29 horas en una GPU. La evaluacion es determinista, con accion mas probable, una ejecucion por pista desde parado, con intervalos bootstrap del percentil 95 sobre las pistas (una sola semilla).

## Capacidades

- Control de conduccion en un videojuego de carreras 3D: direccion y acelerador/freno discretos a partir del estado del coche y puntos de look-ahead.
- Especializacion en una pista concreta (`campaign-04`), con buen rendimiento en ella.
- Inferencia en navegador mediante el grafo ONNX exportado (`policy.onnx`), que integra observacion, normalizador y actor.
- Ejecucion en Python con PyTorch cargando `final.pt` (state dicts `agent` y `norm`, ajustes `ppo` y `env_cfg`, `obs_dim`).
- Reproduccion de la evaluacion oficial en el navegador mediante "Watch replay" y ejecucion en vivo con "Watch AI".
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento: es una politica de control, no un modelo generativo.

## Casos de uso

- Referencia de especialista en experimentos de RL: sirve como linea base de rendimiento en pista vista para comparar con politicas generalistas entrenadas sobre multiples pistas.
- Estudio de generalizacion: la brecha entre campaign (SWS 0,4237) y test (SWS 0,0758) permite cuantificar el sobreajuste a una pista concreta y disenar curricula de entrenamiento.
- Benchmark de entornos de RL: el par juego + port en PyTorch de la fisica permite validar algoritmos PPO con entornos masivamente paralelos (16 384 instancias).
- Demostracion de despliegue en navegador: el ONNX autocontenido se puede cargar en el juego para mostrar conduccion automatica sin backend.
- Reproduccion de resultados: los CSV por pista en `eval/` y `run.json` permiten replicar la evaluacion y auditar hiperparametros.
- Docencia y divulgacion: ejemplo completo de pipeline de RL (entrenamiento, evaluacion, exportacion y visualizacion) con codigo y paper publicos.
- Pruebas de integracion de agentes en motores de juego: validar el bucle observacion-accion con `RaycastVehicle` antes de escalar a politicas mas complejas.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`). SWS es la media sobre pistas de finalizado x (tiempo del conductor scriptado / tiempo del agente); 1,0 equivale a finalizar todas las pistas a la velocidad del conductor de referencia.

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Finalizadas |
|---|---|---|---|
| Campaign (hechas a mano) | 5 | 0,424 [0,000, 1,271] | 20,0 % |
| Test (generadas no vistas) | 971 | 0,076 [0,056, 0,096] | 5,3 % |

En su propia pista, la evaluacion oficial (`eval_campaign.csv`) registra un tiempo de 20,07 s frente a los 42,52 s del conductor scriptado, es decir, 2,12 veces su velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; una MLP 2x256 con entrada de estado del coche y 20 puntos de look-ahead ocupa del orden de kilobytes en float32.
- GPU recomendadas: cualquiera; el entrenamiento completo se realizo en 0,29 horas en una unica GPU. Para inferencia basta CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU; el checkpoint es de 0,0 GB en el repositorio.
- Opciones de despliegue: PyTorch (cargando `final.pt` dentro del repositorio), ONNX Runtime (navegador o Python) y el propio juego en `web/index.html` o GitHub Pages.
- Latencia y throughput: no disponibles de forma explicita; el coste por paso es el de un forward de una MLP pequena.

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | SWS campaign | SWS test | Licencia |
|---|---|---|---|---|---|---|
| racingmania-specialist-campaign-04-seed1 | PPO | MLP 2x256 tanh | 200 M pasos, 1 pista | 0,4237 | 0,0758 | MIT |
| Otros especialistas de la misma campana | PPO | MLP 2x256 tanh | 200 M pasos, 1 pista | no disponible | no disponible | MIT |
| Politicas generalistas de RacingMania | PPO | no disponible | multiples pistas | no disponible | no disponible | MIT |

No se dispone de resultados de los modelos comparables en la informacion proporcionada; la comparacion cuantitativa queda pendiente de los demas checkpoints del proyecto.

## Limitaciones y advertencias

- Sobreajuste severo a una unica pista: SWS de 0,0758 y tasa de finalizacion del 5,25 % en 971 pistas generadas no vistas.
- Incluso en el conjunto campaign de 5 pistas solo finaliza el 20 % de las ejecuciones, pese a haber sido entrenado en una de ellas.
- Los intervalos de confianza son amplios y se calculan con una sola semilla; el SWS en campaign incluye el 0,000 en el limite inferior.
- Metricas declaradas por el autor con `verified: false`; no han sido verificadas de forma independiente.
- Evaluacion determinista con la accion mas probable y una sola ejecucion por pista; no refleja la variabilidad estocastica de la politica.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingues ni de razonamiento general.
- Depende de la version de fisica v1 y del contrato de observacion del repositorio; cambios en `env_cfg` o en `window_k` invalidan el checkpoint.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no hay garantias implicitas.
- El repositorio ocupa 0,0 GB y no tiene descargas ni likes, lo que limita la validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-04-seed1
- Repositorio del proyecto (codigo, paper y resultados): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos y controles del proyecto: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Video de evaluacion del especialista en campaign-04: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-04-seed1/resolve/main/videos/specialist-campaign-04-seed1_campaign-04.mp4
