# BurnyCoder/racingmania-specialist-finetune-campaign-02-seed1

## Resumen

racingmania-specialist-finetune-campaign-02-seed1 es un agente de aprendizaje por refuerzo (RL) desarrollado por BurnyCoder para RacingMania, un videojuego original de carreras contrarreloj en 3D para navegador construido con three.js y cannon-es (`RaycastVehicle`). No es un modelo de lenguaje: es una política de control entrenada con PPO que conduce un coche simulado sobre pistas generadas proceduralmente y pistas de campaña hechas a mano. El modelo parte del generalista `generalist/seed1` y se especializa mediante fine-tuning en una única pista de campaña (campaign-02, "Rolling Hills"), con el objetivo de medir cuánto rinde un especialista frente a un conductor desde cero y cuánto olvida al transferir.

La arquitectura es deliberadamente ligera: un perceptrón multicapa de dos capas de 256 unidades con activación tanh para actor y crítico, con dos cabezas de tres vías (dirección y pedales). La observación combina el estado del coche con 20 puntos de anticipación sobre la línea central. Se entrenó durante 200.278.016 pasos de agente en 0,25 horas de una sola GPU, lo que lo convierte en un caso de estudio útil sobre eficiencia de entrenamiento y especialización en RL.

Su relevancia actual reside en el ecosistema completo que acompaña al modelo: el repositorio incluye el juego, el port batcheado de la física del coche a PyTorch, el artículo y los resultados completos, además de pesos en PyTorch (`final.pt`) y ONNX (`policy.onnx`) listos para inferencia en el navegador. La licencia MIT facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de 3 vias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observacion: estado del coche + 20 puntos de anticipacion) |
| Tipos de cuantizacion | no disponible (exportacion ONNX con normalizador congelado) |
| Idiomas soportados | no aplica (agente de control, no modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`final.pt`), ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El agente es una política PPO con una red ActorCritic compartida de tipo MLP de dos capas de 256 unidades y activación tanh. Dispone de dos cabezas de tres vías: una para la dirección (izquierda, ninguna, derecha) y otra para los pedales (acelerar, inercia, frenar). La función de observación combina el estado del coche con 20 puntos de anticipación sobre la línea central de la pista, y el objetivo de recompensa es el progreso sobre dicha línea central. El entrenamiento se realizó sobre un port batcheado a PyTorch de la misma física del coche que usa el juego en el navegador (`RaycastVehicle` de cannon-es), lo que garantiza consistencia entre entrenamiento y despliegue.

El modelo se inicializa desde los pesos de `generalist/seed1` y se ajusta finamente durante 200.278.016 pasos de agente solo en la pista campaign-02, con estados de inicio de pie parado y aleatorios sobre la línea central (p=0,5). El entrenamiento completo consumió 0,25 horas de una sola GPU. Se exporta además un grafo ONNX que integra la función de observación, el normalizador congelado y el actor, tal y como lo ejecuta el juego en el navegador. El commit de referencia es `30ea48b44da682efcd11b720c278b3b21ff0f5af`.

## Capacidades

- Control de conducción autónoma en el simulador RacingMania: dirección y pedales en cada paso de simulación.
- Conducción sobre la pista de campaña campaign-02 ("Rolling Hills", 793 m, sin saltos, hasta 8° de peralte).
- Generalización parcial a pistas generadas proceduralmente no vistas durante el entrenamiento (herencia del generalista de partida).
- Inferencia determinista con la acción más probable, adecuada para evaluación reproducible.
- Exportación a ONNX para ejecución en el navegador mediante onnxruntime.
- Evaluación estandarizada mediante métricas SWS (success-weighted speed) y tasa de finalización.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni modalidades de visión o audio.

## Casos de uso

- Evaluación de especialización frente a generalización: el modelo sirve para medir cuánto gana un especialista en su pista (SWS 0,892 en campaña) y cuánto pierde en pistas no vistas (SWS 0,446 en test), un experimento controlado útil en investigación de RL.
- Conducción en vivo dentro del juego: se selecciona el modelo en la tabla de pilotos IA de una pista y se pulsa "Watch AI" para verlo conducir en el navegador con el grafo ONNX.
- Reproducción de evaluaciones oficiales: los clips de vídeo incluidos reproducen exactamente los estados registrados por el evaluador, lo que permite auditar el comportamiento del agente sin reentrenar.
- Baseline para comparativas de algoritmos: al estar construido sobre PPO con una arquitectura MLP fija, sirve como referencia para probar variantes (SAC, TD3, curriculums) sobre la misma física y el mismo conjunto de pistas.
- Estudio de olvido catastrófico: comparar este especialista con el especialista desde cero y con el generalista permite cuantificar la pérdida de rendimiento fuera de la pista de ajuste.
- Integración en pipelines de investigación: los checkpoints `final.pt` y `policy.onnx` se cargan desde Python con el repositorio clonado (`uv sync`) para análisis offline de políticas y curvas de entrenamiento.
- Docencia y divulgación: el ecosistema completo (juego, artículo, resultados y vídeos) facilita explicar RL aplicado a un dominio tangible con tiempos de entrenamiento de minutos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index de la model card. SWS = media sobre pistas de (finalizado x tiempo del conductor scriptado / tiempo del agente); 1,0 equivale a completar todas las pistas a la velocidad del conductor de referencia. Una ejecución determinista por pista desde parado con la acción más probable; intervalos de confianza del 95 % por bootstrap sobre pistas (una semilla).

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Tasa de finalización |
|---|---|---|---|
| Campaña (hechas a mano) | 5 | 0,892 [0,278, 1,507] | 60,0 % |
| Test (generadas no vistas) | 971 | 0,446 [0,403, 0,490] | 29,7 % |

En la pista de entrenamiento (campaign-02, "Rolling Hills"), la evaluación oficial registra un tiempo de 23,37 s frente a los 36,43 s del conductor scriptado, es decir, 1,56 veces su velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; la red es un MLP 2x256, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU moderna (RTX 4090, A100, H100) ejecuta la inferencia sin cuello de botella. El entrenamiento se completó en 0,25 horas de una sola GPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual; también en CPU y en el navegador vía onnxruntime.
- Opciones de despliegue: PyTorch (cargando `final.pt` con el repositorio), ONNX Runtime (`policy.onnx`) y ejecución directa en el navegador dentro del juego.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racingmania-specialist-finetune-campaign-02-seed1 | PPO | MLP 2x256 tanh | Fine-tuning desde `generalist/seed1`, 200,3 M pasos, 0,25 h | MIT | Hugging Face |
| racingmania specialist from scratch (campaign-02) | PPO | MLP 2x256 tanh | Desde cero, solo campaign-02 | MIT | Repositorio del autor (referenciado en la model card) |
| racingmania generalist seed1 | PPO | MLP 2x256 tanh | Entrenamiento generalista, pistas generadas | MIT | Repositorio del autor (referenciado en la model card) |

No se dispone de datos comparativos de rendimiento entre estos tres modelos en la información proporcionada, salvo la mención cualitativa de que el especialista desde cero y el generalista se usan como referencias en los vídeos y resultados del repositorio.

## Limitaciones y advertencias

- El modelo es un agente de control específico del simulador RacingMania; no es un modelo de lenguaje y no puede usarse para tareas de texto, código o visión.
- Rendimiento fuera de la pista de entrenamiento limitado: SWS de 0,446 y tasa de finalización del 29,7 % en pistas generadas no vistas, frente a 0,892 y 60,0 % en campaña.
- Intervalos de confianza amplios en el conjunto de campaña (solo 5 pistas) y evaluación con una única semilla, lo que reduce la fiabilidad estadística de las cifras.
- Métricas no verificadas (`verified: false`) en el model-index; proceden del propio autor.
- Riesgo de sobreajuste a campaign-02 por el fine-tuning exclusivo sobre esa pista, con posible olvido de comportamiento en otras pistas.
- Dependencia de la física concreta del simulador (port a PyTorch de `RaycastVehicle`); cambios en la física invalidan los pesos.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías del autor.
- No se han documentado sesgos de comportamiento más allá del rendimiento desigual entre conjuntos de pistas.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-02-seed1
- Repositorio del proyecto (código, artículo y resultados): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos y controles del proyecto: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Vídeo de evaluación de este modelo: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-02-seed1/resolve/main/videos/specialist-finetune-campaign-02-seed1_campaign-02.mp4
