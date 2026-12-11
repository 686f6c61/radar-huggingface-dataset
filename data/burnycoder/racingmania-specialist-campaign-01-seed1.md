# BurnyCoder/racingmania-specialist-campaign-01-seed1

## Resumen

racingmania-specialist-campaign-01-seed1 es un agente de aprendizaje por refuerzo (reinforcement learning) entrenado con PPO para conducir un coche en RacingMania, un juego de carreras 3D contrarreloj para navegador construido con three.js y el `RaycastVehicle` de cannon-es. Lo desarrolla BurnyCoder como parte de un proyecto de investigación abierta sobre conducción autónoma en videojuegos, con código, paper y resultados publicados en un repositorio de GitHub.

El modelo es un "especialista": se ha entrenado exclusivamente sobre una única pista de la campaña (campaign-01), con 200,27 millones de pasos de agente y 0,25 horas de reloj en una sola GPU. La red es un MLP de 2 capas de 256 unidades con activación tanh, con actor y crítico separados y dos cabezas de tres vías, que recibe el estado del coche más 20 puntos de anticipación de la línea central y emite acciones de conducción.

Su relevancia está en que sirve como referencia de especialización frente al modelo generalista del mismo proyecto: demuestra que un agente entrenado en una sola pista puede generalizar parcialmente a pistas generadas no vistas, aunque con una tasa de finalización mucho menor (19,8 % en test frente al ~80 % del generalista). Es un caso de estudio útil sobre el equilibrio entre especialización y generalización en RL aplicado a control continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y crítico), dos cabezas de tres vías |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación: estado del coche + 20 puntos de anticipación) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch y grafo ONNX congelado) |
| Idiomas soportados | no aplica (agente de control, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `final.pt` (PyTorch) y `policy.onnx` (ONNX) |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa (MLP) de dos capas de 256 unidades con activación tanh, que implementa un actor-crítico con dos cabezas de tres vías. La observación combina el estado del coche con 20 puntos de anticipación sobre la línea central de la pista, y el objetivo de entrenamiento es el progreso a lo largo de esa línea central. El algoritmo es PPO (Proximal Policy Optimization) con estados de inicio mixtos: salida parada y posición aleatoria sobre la línea central con probabilidad 0,5.

El entrenamiento se realizó sobre una única pista de la campaña (campaign-01), con 200.278.016 pasos de agente y 0,25 horas de reloj en una GPU. El modelo se entrenó con la semilla 1 y la versión de física v1. El checkpoint `final.pt` incluye los state dicts de `agent` y `norm`, la configuración de PPO y del entorno (`ppo`, `env_cfg`) y la dimensión de observación (`obs_dim`). El archivo `policy.onnx` empaqueta en un solo grafo la función de observación, el normalizador congelado y el actor, tal como lo ejecuta el juego en el navegador.

## Capacidades

- Control de conducción en un juego de carreras 3D: acelera, frena y gira para completar vueltas contrarreloj.
- Seguimiento de la línea central con anticipación de 20 puntos, lo que le permite trazar curvas y anticipar cambios de trayectoria.
- Generalización parcial a pistas generadas no vistas: completa aproximadamente una de cada cinco pistas de test.
- Rendimiento cercano al conductor scriptado de referencia en las pistas que domina (1,46× su velocidad en la pista de ejemplo).
- Inferencia determinista con la acción más probable, adecuada para despliegue reproducible.
- Exportación a ONNX para ejecución en el navegador mediante three.js y cannon-es.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo thinking: es un agente de control puro.

## Casos de uso

- Investigación en RL aplicado a control continuo: sirve como línea base de especialización para comparar con agentes generalistas entrenados en múltiples pistas, midiendo la brecha de generalización.
- Estudio de generalización en entornos procedurales: al evaluarse sobre 971 pistas generadas no vistas, permite analizar qué características de pista (longitud, peralte, saltos) favorecen la transferencia de política.
- Referencia de rendimiento para nuevos algoritmos: sus métricas SWS y tasa de finalización en conjuntos de test y campaña permiten comparar variantes de PPO, cambios en la observación o en la recompensa.
- Despliegue embebido en navegador: el grafo ONNX con normalizador congelado se ejecuta directamente en el cliente, sin backend de inferencia, lo que facilita demos interactivas y reproducciones.
- Generación de datos de conducción sintética: las trayectorias grabadas por el evaluador pueden reutilizarse como datos de imitación o para análisis de comportamiento.
- Docencia y divulgación: el proyecto incluye paper, curvas de entrenamiento y vídeos de evaluación, lo que lo hace útil para explicar el ciclo completo de entrenamiento y evaluación de un agente RL.
- Pruebas de reproducibilidad: el checkpoint incluye commit de git, configuración de entorno y semilla, lo que permite reproducir el entrenamiento y la evaluación de forma determinista.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Conjunto de pistas | Pistas | SWS | SWS [IC 95 %] | Finalizadas |
|---|---|---|---|---|
| Campaña (hechas a mano) | 5 | 0,5767 | [0,000, 1,188] | 40,0 % |
| Test (generadas no vistas) | 971 | 0,2865 | [0,250, 0,323] | 19,8 % |

La métrica SWS (success-weighted speed) se define como la media sobre pistas de finalizada × (tiempo del conductor scriptado / tiempo del agente); 1,0 significa completar todas las pistas tan rápido como el conductor de referencia. La evaluación es una ejecución determinista por pista desde parado con la acción más probable.

## Requisitos de hardware

- El modelo es un MLP de 2x256, por lo que la inferencia requiere muy poca memoria: del orden de kilobytes de pesos, sin necesidad de VRAM dedicada significativa.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso GPUs integradas) y también en CPU.
- Entrenamiento: 0,25 horas en una sola GPU según el autor; no se especifica el modelo de GPU.
- Despliegue: PyTorch (cargando `final.pt` dentro del repositorio con `uv sync`) u ONNX Runtime para el grafo `policy.onnx`, que es el formato usado por el juego en el navegador.
- No se proporcionan datos de latencia ni throughput; al tratarse de un MLP pequeño, la latencia por paso es del orden de microsegundos en CPU y menor en GPU.
- No requiere vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | SWS test | Finalización test | Licencia |
|---|---|---|---|---|---|---|
| specialist-campaign-01-seed1 | PPO | MLP 2x256 tanh | 1 pista, 200 M pasos | 0,2865 | 19,8 % | MIT |
| Generalista del mismo proyecto (seed0) | PPO | MLP (no especificado) | Múltiples pistas | no disponible en esta ficha | ~80 % (según la model card) | MIT |
| Conductor scriptado de referencia | Reglas | Script | No aplica | 1,0 (referencia) | no disponible | MIT |

La model card menciona explícitamente al generalista `generalist/seed0` como término de comparación: en la pista de ejemplo, el especialista terminó en 27,63 s frente a 27,61 s del generalista, pero el generalista completa aproximadamente cuatro de cada cinco pistas de test, frente a una de cada cinco del especialista. No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado en una sola pista, su tasa de finalización en pistas no vistas es solo del 19,8 %, muy inferior a la del generalista.
- Sesgo hacia pistas fáciles: sus finalizaciones se concentran en pistas más cortas, con menos peralte y menos saltos que la media.
- Métricas no verificadas: los valores del model-index están marcados como `verified: false` y proceden de una única semilla.
- Intervalos de confianza amplios en la campaña (5 pistas), con límite inferior 0,000, lo que refleja alta varianza.
- Sin capacidades de lenguaje, tool calling ni razonamiento: no es adecuado para tareas de NLP.
- Dependencia de la física v1 y del commit `11c90044c89cbecc5c74ac9d04237b431365514e`: cambios en el entorno pueden invalidar el comportamiento.
- Licencia MIT: permite uso comercial, pero el proyecto es una demo de investigación sin garantías de robustez en producción.
- Riesgo de sobreajuste a la línea central: la observación se basa en puntos de anticipación de la centreline, lo que puede limitar la adaptación a trazadas alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-01-seed1
- Repositorio del proyecto (código, paper y resultados): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos de evaluación: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
