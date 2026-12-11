# BurnyCoder/racingmania-specialist-finetune-campaign-01-seed1

## Resumen
`racingmania-specialist-finetune-campaign-01-seed1` es un agente de aprendizaje por refuerzo (PPO) entrenado para conducir en RacingMania, un videojuego de carreras contrarreloj 3D para navegador construido con three.js y cannon-es (`RaycastVehicle`). Lo desarrolla BurnyCoder como parte de una campana de experimentos reproducible: el agente parte de los pesos del generalista `generalist/seed1` y se ajusta durante 200 millones de pasos de entorno exclusivamente en el circuito hecho a mano `campaign-01` ("First Flight"). No es un modelo de lenguaje: es una politica de control que mapea el estado del coche y 20 puntos de previsualizacion de la pista a acciones discretas de direccion y pedal.

La relevancia es la del caso de estudio: mide cuanto conocimiento de conduccion general se transfiere al especializar un agente en una sola pista y cuanto se olvida en el resto. El autor publica resultados por pista, curvas de entrenamiento y checkpoints, ademas de exportar la politica a ONNX para que corra dentro del juego en el navegador. La arquitectura es una MLP pequena (2x256, tanh) con dos cabezas de tres acciones (izquierda/ninguna/derecha y gas/planeo/freno), lo que la hace extremadamente ligera en inferencia.

El modelo se presenta como "evaluated" con fisica v1 y tarjeta generada el 2026-11-15. El repositorio pesa 0.0 GB segun Hugging Face, coherente con un checkpoint de una red de este tamano. La licencia es MIT.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de 3 acciones |
| Parametros totales | no disponible (MLP pequena; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observacion: estado del coche + 20 puntos de previsualizacion) |
| Tipos de cuantizacion | no disponible; exportacion a ONNX (`policy.onnx`) |
| Idiomas soportados | no aplica (control de agente, sin entrada/salida de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `final.pt` (state dicts `agent` y `norm`, configs `ppo` y `env_cfg`, `obs_dim`) y ONNX `policy.onnx` |

## Arquitectura y entrenamiento
El agente es una politica PPO con red actor-critico compartida de dos capas de 256 unidades y activacion tanh. La observacion combina el estado del coche con 20 puntos de previsualizacion sobre la linea central de la pista (parametro `window_k`), y la accion se factoriza en dos cabezas categoricas de tres valores: direccion (izquierda, ninguna, derecha) y pedal (gas, planeo, freno). El objetivo de recompensa es el progreso sobre la linea central. Los estados iniciales se muestrean con salida parada y posicion aleatoria en la linea central (p=0.5).

El entrenamiento consistio en 200.278.016 pasos de agente durante 0.26 horas de reloj en una sola GPU, partiendo de los pesos del generalista `generalist/seed1`. Se trata de un ajuste fino sobre un unico circuito (`campaign-01`), con semilla 1 y commit `1a990052bbe110107fb0393a6c8912bdf42312cd`. La fisica de entrenamiento es una implementacion por lotes en PyTorch del mismo modelo de coche del juego, lo que permite entrenar y desplegar con la misma dinamica. La evaluacion se hace de forma determinista con la accion mas probable desde parado.

## Capacidades
- Control de conduccion en un circuito concreto: direccion y pedal discretos a partir del estado del coche y de la geometria local de la pista.
- Generalizacion limitada a pistas generadas no vistas, cuantificada en el conjunto de test de 971 circuitos.
- Inferencia en navegador mediante ONNX Runtime con un grafo que incluye la funcion de observacion, el normalizador congelado y el actor.
- Ejecucion determinista (accion mas probable) o estocastica segun el modo de `agent.act`.
- No soporta tool calling, agentes multi-paso, texto, vision, audio ni capacidades multilingues; es una politica de control, no un modelo generativo.

## Casos de uso
- Benchmark de especializacion frente a generalizacion: comparar este especialista con el especialista desde cero y con el generalista para medir transferencia y olvido catastrofico en un mismo entorno.
- Reproduccion de experimentos de RL: el checkpoint incluye `ppo`, `env_cfg` y `obs_dim`, lo que permite reanudar entrenamiento o reevaluar con la misma configuracion.
- Demostracion jugable en navegador: cargar `policy.onnx` en el juego y usar "Watch AI" o "Watch replay" para mostrar la politica en accion sin backend.
- Generacion de datos de referencia para pruebas de fisica: las trayectorias registradas por el evaluador sirven para validar el port de `RaycastVehicle` a PyTorch.
- Estudio de curvas de aprendizaje en tareas con recompensa densa basada en progreso sobre linea central, utiles como material docente.
- Base para ajuste fino rapido en nuevos circuitos: 0.26 horas de GPU por especializacion hacen viable iterar sobre muchas pistas y semillas.
- Validacion de pipelines de exportacion PyTorch a ONNX con normalizador congelado integrado en el grafo.

## Benchmarks y rendimiento
Datos declarados por el autor en el `model-index` (no verificados). SWS (success-weighted speed) es la media sobre pistas de (finalizado x tiempo del conductor scriptado / tiempo del agente); 1.0 equivale a igualar al conductor de referencia en todas las pistas.

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Finalizadas |
|---|---|---|---|
| Campaign (hechas a mano) | 5 | 0.586 [0.000, 1.196] | 40.0 % |
| Test (generadas no vistas) | 971 | 0.478 [0.435, 0.523] | 31.8 % |

En la pista de entrenamiento (`campaign-01`, 628 m, 1 salto, peralte de hasta 6 grados), la evaluacion oficial registra 19.76 s frente a 30.17 s del conductor scriptado, es decir, 1.53x su velocidad. Los intervalos son bootstrap percentil al 95 % sobre pistas con una sola semilla.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB; la red es una MLP 2x256 y el grafo ONNX es minimo.
- GPU recomendadas: cualquiera; no requiere acelerador dedicado. Funciona en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el cuello de botella es la simulacion de fisica, no la red.
- Despliegue: PyTorch (dentro del repositorio con `uv sync`) y ONNX Runtime en el navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no aplican.
- Latencia y throughput: no disponibles de forma numerica; el autor indica 0.26 horas de reloj en una GPU para 200 millones de pasos de entrenamiento, pero no publica metricas de inferencia.

## Comparativa con modelos similares
| Modelo | Tipo | Entrenamiento | Pista objetivo | SWS test | Licencia |
|---|---|---|---|---|---|
| Este modelo (`specialist-finetune-campaign-01/seed1`) | PPO, MLP 2x256 | 200 M pasos desde `generalist/seed1` | `campaign-01` | 0.478 | MIT |
| Especialista desde cero (misma campana) | PPO, MLP 2x256 | 200 M pasos desde inicializacion aleatoria | `campaign-01` | no disponible en la informacion | MIT (presumible, misma campana) |
| Generalista `generalist/seed1` | PPO, MLP 2x256 | Entrenamiento general previo | Multiples pistas | no disponible en la informacion | MIT (presumible, misma campana) |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada; la comparacion cualitativa se limita a la procedencia de los pesos y al conjunto de entrenamiento.

## Limitaciones y advertencias
- Tasa de finalizacion baja: 31.8 % en pistas generadas no vistas y 40.0 % en las hechas a mano; el agente falla en la mayoria de los intentos.
- Intervalo de confianza muy amplio en el conjunto de 5 pistas hechas a mano ([0.000, 1.196]), con una sola semilla; las conclusiones estadisticas son fragiles.
- Olvido catastrofico esperable: el ajuste fino en una sola pista puede degradar el rendimiento en el resto, aspecto que el autor senala explicitamente como objeto de estudio.
- Metricas no verificadas (`verified: false` en el `model-index`); dependen de la fisica v1 y del conductor scriptado de referencia.
- Sin soporte de texto, vision ni herramientas; no debe presentarse como modelo de lenguaje ni usarse fuera del entorno RacingMania.
- La evaluacion es determinista y desde parado; el comportamiento en condiciones estocasticas o con estados iniciales distintos no esta cuantificado en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion, pero el juego y el repositorio asociados deben citarse segun las practicas del proyecto.
- No se documentan sesgos sociales ni riesgos de alucinacion por no tratarse de un modelo generativo de contenido.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-01-seed1
- Repositorio (codigo, paper y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos oficiales de evaluacion: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Documentacion de formatos (`policy.onnx`, seccion "Policy model"): `docs/formats.md` del repositorio
- Commit de entrenamiento: `1a990052bbe110107fb0393a6c8912bdf42312cd`
