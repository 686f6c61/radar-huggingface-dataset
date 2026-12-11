# BurnyCoder/racingmania-generalist-seed0

## Resumen

racingmania-generalist-seed0 es un agente de aprendizaje por refuerzo (reinforcement learning) entrenado con PPO para conducir en RacingMania, un videojuego de carreras 3D de tipo time-attack que se ejecuta en el navegador (three.js + cannon-es con `RaycastVehicle`). Lo desarrolla BurnyCoder como parte de un proyecto de investigación abierto que incluye código, artículo y resultados completos. El modelo no es un LLM: es una política neuronal que, a partir de la observación de la carretera por delante, decide aceleración y dirección para completar vueltas lo más rápido posible.

El interés del modelo reside en su capacidad de generalización: fue entrenado exclusivamente sobre 48.949 pistas generadas proceduralmente y, sin embargo, completa con éxito pistas hechas a mano que nunca vio durante el entrenamiento, con tiempos muy inferiores a los del conductor scriptado del juego (por ejemplo, 21,27 s frente a 42,52 s en la pista `campaign-04`, es decir, el doble de rápido). El entrenamiento requirió 1.000 millones de pasos de agente y aproximadamente 1,3 horas en una única GPU, lo que lo convierte en un caso práctico y reproducible de RL profundo aplicado a un dominio con física simulada.

Se publica como semilla 0 de una familia de agentes "generalist" (frente a los "specialist"), con pesos en formato PyTorch y exportación ONNX, licencia MIT y una evaluación oficial exhaustiva sobre seis conjuntos de pistas distintos. Es relevante ahora como referencia reproducible para quienes trabajan en conducción autónoma simulada, generación procedural de entornos y evaluación rigurosa de políticas de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política entrenada con PPO (arquitectura exacta no disponible en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observación es el estado del vehículo y la carretera por delante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |
| Version de fisica | v1 |
| Entrenamiento | PPO, 1.000 millones de pasos de agente, 48.949 pistas generadas, semilla 0, ~1,3 h en una GPU |

## Arquitectura y entrenamiento

El agente se entrena con Proximal Policy Optimization (PPO) sobre un port a PyTorch batcheado de la misma física de coche que usa el juego en el navegador (`RaycastVehicle` de cannon-es), lo que garantiza que la política aprendida en entrenamiento se transfiera al juego real. La observación se limita a lo que el coche "ve" de la carretera por delante; la política aprende a leer las curvas, elegir una velocidad adecuada para cada una, mantenerse en la mitad interior de la pista y acelerar a la salida. La acción evaluada en los resultados oficiales es la acción más probable (política determinista) con salida desde parado y checkpoint final.

El entrenamiento se realizó sobre 48.949 pistas generadas proceduralmente con la semilla 0, durante 1.000 millones de pasos de agente y en aproximadamente 1,3 horas sobre una sola GPU. La evaluación oficial se realizó sobre seis conjuntos de pistas: muestra de entrenamiento, validación, test con pistas generadas no vistas, test sin filtrar, pistas fuera de rango (out-of-range) y las pistas hechas a mano de la campaña, que el modelo nunca vio durante el entrenamiento. Esta separación entre pistas generadas y hechas a mano es la que permite medir generalización real frente a memorización del generador.

## Capacidades

- Conducción autónoma en el videojuego RacingMania: control de aceleración y dirección a partir de la observación de la carretera por delante.
- Generalización a pistas generadas no vistas durante el entrenamiento (conjunto de test con semillas reservadas).
- Generalización a pistas hechas a mano diseñadas de forma independiente al generador procedural (conjunto de campaña).
- Lectura de curvas: ajuste de velocidad por curva y trazada por la mitad interior de la pista.
- Salida desde parado y completado de vueltas hasta el checkpoint final.
- Exportación a ONNX para despliegue fuera de PyTorch.
- No dispone de tool calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento extendido: es una política de control, no un modelo de propósito general.
- Reproducibilidad: semilla 0 publicada dentro de una familia de agentes, con resultados oficiales por conjunto de evaluación.

## Casos de uso

- Investigación en RL profundo aplicado a conducción: sirve como referencia reproducible de un pipeline completo (física batcheada, PPO, evaluación sobre conjuntos separados) para comparar algoritmos o hiperparámetros.
- Conducción autónoma simulada: el agente puede integrarse como controlador en entornos simulados con física de vehículo para estudiar toma de curvas, frenada y trazadas antes de trasladar ideas a simuladores más complejos.
- Generación procedural de entornos de entrenamiento: el proyecto demuestra cómo entrenar sobre decenas de miles de pistas generadas y evaluar la generalización sobre pistas hechas a mano, un patrón reutilizable en otros dominios con entornos procedurales.
- Benchmarking de generalización: los seis conjuntos de evaluación (train sample, val, test, test sin filtrar, out-of-range y campaña) permiten medir la brecha entre rendimiento en distribución y fuera de distribución; útil para estudiar sobreajuste al generador.
- Docencia y divulgación: al ejecutarse en el navegador y publicarse con vídeos de repetición de las evaluaciones oficiales, sirve para explicar RL, PPO y evaluación rigurosa con material visual verificable.
- Desarrollo de agentes para videojuegos: como piloto automático o "ghost" en un juego de carreras, con exportación ONNX para integrarlo en el runtime del juego.
- Pruebas de física y balanceo: un agente que conduce de forma consistente puede usarse para detectar pistas mal diseñadas, curvas imposibles o comportamientos anómalos de la física del vehículo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente, `verified: false`). Métricas: SWS (success weighted speed) y tasa de finalización (finish rate).

| Conjunto de evaluacion | SWS | Finish rate |
|---|---|---|
| Pistas de campana (hechas a mano, no vistas) | 1,5959 | 1,0000 |
| Pistas de validacion | 1,2423 | 0,8274 |
| Muestra de pistas de entrenamiento | 1,2336 | 0,8260 |
| Test sin filtrar | 1,2271 | 0,8150 |
| Test (pistas generadas no vistas) | 1,1993 | 0,8023 |
| Test fuera de rango (out-of-range) | 0,7875 | 0,5241 |

Dato adicional de la model card: en la pista de campaña `campaign-04` (666 m, sin saltos, peralte de hasta 5°), el agente completó la vuelta en 21,27 s frente a los 42,52 s del conductor scriptado, es decir, 2,00× su velocidad. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se especifica el número de parámetros de la red de política.
- GPU recomendadas: no disponible para inferencia; para entrenamiento, el autor indica aproximadamente 1,3 horas en una única GPU para 1.000 millones de pasos de agente (modelo de GPU no especificado).
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el reducido tamaño del repositorio y que el juego se ejecuta en el navegador, pero no se dispone de cifras concretas de VRAM.
- Opciones de despliegue: PyTorch (librería declarada) y exportación ONNX; integración en el runtime del juego en el navegador vía ONNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El agente se evalúa con la acción más probable en cada paso, lo que implica una única pasada por la red por paso de simulación.

## Comparativa con modelos similares

No se dispone de información sobre otros agentes de RL para RacingMania ni sobre modelos comparables de la misma categoría en la documentación proporcionada. La model card menciona la existencia de un agente "specialist" entrenado para una pista concreta y comparaciones cualitativas con el conductor scriptado del juego, pero no se detallan sus especificaciones ni resultados numéricos completos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racingmania-generalist-seed0 | no disponible | no aplica | SWS 1,1993 / finish 0,8023 en test | MIT | Hugging Face |
| Agente specialist (mismo proyecto) | no disponible | no aplica | no disponible en detalle | no disponible | mencionado en la model card |
| Conductor scriptado del juego | no aplica | no aplica | 42,52 s en `campaign-04` frente a 21,27 s del generalist | no disponible | incluido en el juego |

## Limitaciones y advertencias

- Es un modelo específico de dominio: solo conduce en RacingMania y no sirve para otras tareas de visión, lenguaje o control fuera de ese juego y su física v1.
- Caída notable fuera de distribución: en pistas fuera de rango (out-of-range) el SWS baja a 0,7875 y la tasa de finalización a 0,5241, frente a 1,1993 y 0,8023 en el test estándar; es decir, aproximadamente la mitad de las pistas fuera de rango no se completan.
- Tasa de finalización inferior al 83 % incluso en distribución: en validación y muestra de entrenamiento ronda el 0,826-0,827, por lo que el agente falla en una de cada seis pistas aproximadamente.
- Los resultados están declarados por el autor y marcados como no verificados (`verified: false`); no han sido replicados de forma independiente.
- La arquitectura exacta, el número de parámetros y los detalles de observación y recompensa no están disponibles en la información proporcionada, lo que limita la reproducibilidad a partir de la ficha.
- Dependencia de la física v1: cambios en el motor de física del juego o en la versión del port a PyTorch pueden invalidar la política entrenada.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del proyecto y del juego original para despliegues de producto.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe, ya que no es un modelo generativo de texto.
- El repositorio tiene un tamaño de 0,0 GB y cero descargas y likes en el momento de la consulta, lo que sugiere una adopción todavía nula y ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-generalist-seed0
- Repositorio del proyecto (código, artículo y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos de evaluación en el README del proyecto: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Vídeo de la vuelta en pista de campaña `campaign-04`: https://huggingface.co/BurnyCoder/racingmania-generalist-seed0/resolve/main/videos/generalist-seed0_campaign-04.mp4
- Vídeo de la vuelta en pista de test `test-2000747`: https://huggingface.co/BurnyCoder/racingmania-generalist-seed0/resolve/main/videos/generalist-seed0_test-2000747.mp4
