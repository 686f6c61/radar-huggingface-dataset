# BurnyCoder/racingmania-specialist-campaign-02-seed1

## Resumen

racingmania-specialist-campaign-02-seed1 es un agente de aprendizaje por refuerzo (reinforcement learning) desarrollado por BurnyCoder para RacingMania, un juego de carreras contrarreloj 3D para navegador construido con three.js y la física de vehículos `RaycastVehicle` de cannon-es. No es un modelo de lenguaje: es una política de control entrenada con PPO que conduce un coche virtual en un circuito concreto, el circuito hecho a mano `campaign-02` (Rolling Hills, 793 m, sin saltos y con peralte de hasta 8 grados).

El agente se entrena desde cero sobre una única pista, lo que lo convierte en un "especialista" frente a los agentes entrenados sobre conjuntos de pistas más amplios. La observación combina el estado del coche con 20 puntos de anticipación de la línea central, y la política es una MLP de 2x256 con activación tanh que produce dos cabezas de tres vías: dirección (izquierda, ninguna, derecha) y pedales (acelerar, inercia, frenar).

Su relevancia es metodológica: forma parte de un estudio reproducible sobre conducción autónoma en videojuegos, con código, paper y resultados completos publicados en GitHub. La model card reporta una velocidad ponderada por éxito (SWS) de 0,312 en el conjunto de test de 971 pistas generadas no vistas, con una tasa de finalización del 21 %, lo que ilustra el coste de generalización de un especialista entrenado en una sola pista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y crítico), dos cabezas de 3 vías |
| Parametros totales | no disponible (no se declara el recuento; red pequeña de tipo MLP) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch y grafo ONNX en FP32) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | `final.pt` (PyTorch, con `agent` y `norm`), `policy.onnx` (ONNX Runtime) |

## Arquitectura y entrenamiento

La política es una red neuronal de tipo perceptrón multicapa con dos capas ocultas de 256 unidades y activación tanh, compartida entre actor y crítico, con dos cabezas de salida de tres vías cada una (dirección y pedales). La observación incluye el estado del coche más 20 puntos de anticipación sobre la línea central de la pista. El entrenamiento emplea PPO con 16 384 entornos paralelos, 32 pasos por rollout, tasa de aprendizaje de 0,001 con ajuste adaptativo y un total de 200 278 016 pasos de agente, completados en 0,36 horas de reloj en una sola GPU. Los estados iniciales combinan arranque parado y posición aleatoria sobre la línea central con probabilidad 0,5.

El objetivo de recompensa es el progreso sobre la línea central. El entrenamiento se realizó exclusivamente sobre la pista `campaign-02`, sin datos de otras pistas, lo que define su carácter de especialista. La física utilizada durante el entrenamiento es una versión portada a PyTorch por lotes de la misma física del coche del juego (versión v1), lo que permite entrenar y evaluar con el mismo modelo dinámico. El checkpoint incluye además el normalizador de observaciones congelado (`norm`), imprescindible para reproducir la inferencia.

## Capacidades

- Conducción autónoma de un coche virtual en el circuito `campaign-02` de RacingMania, con dirección y control de pedales discretos.
- Control reactivo basado en el estado del coche y en 20 puntos de anticipación de la línea central.
- Inferencia determinista mediante la acción más probable, adecuada para evaluación reproducible.
- Exportación a ONNX con la función de observación, el normalizador congelado y el actor en un único grafo, tal como lo ejecuta el juego en el navegador.
- Reproducción de las evaluaciones oficiales mediante "Watch replay" en el juego web.
- No dispone de tool calling, capacidades de agente multi-paso, multilingüismo, visión, audio ni modo de razonamiento extendido; no es un modelo generativo de texto.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a conducción: sirve como línea base de "especialista" frente a agentes entrenados en múltiples pistas, permitiendo medir la brecha de generalización con una configuración reproducible.
- Evaluación de la física del juego: al entrenar y evaluar con la misma dinámica portada a PyTorch, el agente permite detectar discrepancias entre la simulación por lotes y la física original de cannon-es.
- Generación de pilotos automáticos para el modo contrarreloj: el agente puede incorporarse como conductor controlado por IA en la pista `campaign-02` del juego web para demostraciones y repeticiones.
- Docencia y divulgación de PPO: la configuración completa (16 384 entornos, 32 pasos, lr 0,001, 200 M de pasos) y las curvas de entrenamiento publicadas permiten usarlo como ejemplo didáctico de un pipeline de RL a escala.
- Pruebas de regresión del motor de inferencia: el grafo ONNX y el checkpoint PyTorch permiten verificar que la exportación a ONNX Runtime produce las mismas acciones que la política original.
- Análisis de robustez ante pistas no vistas: con 971 pistas generadas de test, el modelo sirve para estudiar cómo decae el rendimiento de un especialista al cambiar la geometría del circuito.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (métricas no verificadas). SWS es la media sobre pistas de (finalizado) x (tiempo del conductor scriptado / tiempo del agente); 1,0 equivale a completar todas las pistas tan rápido como el conductor de referencia. Una ejecución determinista por pista desde parado con la acción más probable; intervalos del 95 % por bootstrap de percentiles sobre pistas (una semilla).

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Finalizadas |
|---|---|---|---|
| Campaign (hechas a mano) | 5 | 0,312 [0,000, 0,937] | 20,0 % |
| Test (generadas no vistas) | 971 | 0,312 [0,274, 0,351] | 21,0 % |

En la evaluación oficial sobre su propia pista (`campaign-02`, arranque parado, acción más probable, checkpoint final) completó el circuito en 23,32 s, frente a los 36,43 s del conductor scriptado, es decir, 1,56 veces su velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, del orden de decenas de MB; la red es una MLP 2x256 y el grafo ONNX incluye el normalizador y la función de observación.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada ejecutan la política sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU; el entrenamiento reportado se completó en 0,36 h en una sola GPU.
- Opciones de despliegue: PyTorch (cargando `final.pt` dentro del repositorio con `uv sync`), ONNX Runtime (`policy.onnx`) y el propio juego web en el navegador mediante three.js.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño de la red y el uso de ONNX Runtime, la inferencia por paso es de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Pista(s) | SWS (test) | Finalización (test) | Licencia |
|---|---|---|---|---|---|---|
| racingmania-specialist-campaign-02-seed1 | PPO, MLP 2x256 | 200 M pasos, una pista | campaign-02 | 0,312 | 21,0 % | MIT |
| Agentes generalistas de RacingMania | PPO, MLP | múltiples pistas | varias | no disponible | no disponible | MIT |
| Conductor scriptado de referencia | heurístico | no aplica | todas | 1,0 (referencia) | no disponible | MIT |

No se dispone de datos publicados de los agentes generalistas del mismo proyecto en la información proporcionada, por lo que la comparación cuantitativa con ellos queda como no disponible.

## Limitaciones y advertencias

- Especialista de una sola pista: entrenado exclusivamente en `campaign-02`, su tasa de finalización en pistas no vistas cae al 21 %, con un SWS de 0,312.
- Los intervalos de confianza se calculan con una única semilla; la variabilidad entre semillas no está caracterizada en la información disponible.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`).
- No es un modelo de lenguaje ni un agente general: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- Depende de la versión de física v1 y de la configuración exacta del entorno; cambios en la dinámica del coche pueden invalidar la política.
- La licencia MIT permite uso comercial, pero el modelo está ligado al proyecto RacingMania y a su código; conviene revisar las condiciones del repositorio.
- Riesgo de sobreajuste a la geometría y al peralte concretos de `campaign-02`; no se han documentado sesgos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-02-seed1
- Repositorio del proyecto (código, paper y resultados): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos y repeticiones oficiales: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Documentación de formatos (`policy.onnx`): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game/blob/main/docs/formats.md
- Vídeo de la evaluación en su propia pista: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-02-seed1/resolve/main/videos/specialist-campaign-02-seed1_campaign-02.mp4
