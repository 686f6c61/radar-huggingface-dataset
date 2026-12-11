# BurnyCoder/racingmania-specialist-campaign-01-seed0

## Resumen

racingmania-specialist-campaign-01-seed0 es un agente de aprendizaje por refuerzo (reinforcement learning) desarrollado por BurnyCoder para RacingMania, un juego de carreras 3D de tipo time-attack para navegador construido con three.js y el vehiculo `RaycastVehicle` de cannon-es. El agente se entrena sobre un port en PyTorch de la misma fisica del coche, lo que permite entrenar controladores de forma batcheada y evaluarlos despues en el juego real. Este checkpoint concreto es un "especialista": ha sido entrenado exclusivamente en una unica pista del modo campana (campaign-01, denominada "First Flight").

El modelo resuelve el problema de control de conduccion end-to-end a partir del estado del coche y 20 puntos de look-ahead sobre la linea central de la pista. Usa PPO con una MLP de 2x256 unidades tanh para actor y critico, con dos cabezas de tres vias. Se entrenaron 200.278.016 pasos de agente en 0,31 horas de una sola GPU, lo que lo convierte en un experimento de bajo coste computacional orientado a estudiar generalizacion frente a especializacion en conduccion autonoma dentro de un videojuego.

Su relevancia actual es metodologica: sirve como referencia negativa para ilustrar el sobreajuste a una sola pista. El propio autor documenta que el especialista completa campaign-01 en 19,71 s (1,53x la velocidad del conductor scriptado) pero se cae en pistas no vistas, como campaign-04, donde abandona a los 7,44 s en el metro 73 del trazado. Es, por tanto, una ficha de interes para investigadores que comparan especialistas frente a generalistas en entornos de RL con generacion procedural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de tres vias; PPO |
| Parametros totales | no disponible (MLP pequena, no se declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observacion: estado del coche + 20 puntos de look-ahead) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, no modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria pytorch); exportacion ONNX segun tags; tamano del repo 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal totalmente conectada (MLP) de dos capas ocultas de 256 unidades con activacion tanh, tanto para el actor como para el critico, con dos cabezas de tres vias cada una. El algoritmo de entrenamiento es PPO (Proximal Policy Optimization) sobre un objetivo de progreso respecto a la linea central de la pista. La observacion combina el estado del coche con 20 puntos de look-ahead, y los estados iniciales alternan entre parado y posicion aleatoria sobre la linea central con probabilidad 0,5.

El entrenamiento se realizo sobre una unica pista del modo campana (campaign-01, "First Flight", 628 m, 1 salto y hasta 6 grados de peralte), con 200.278.016 pasos de agente y 0,31 horas de reloj en una sola GPU. El commit de referencia es `d637109562f7f7e66a961ee21b33b911faf20d91`. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no es un modelo generativo de texto. La fisica corresponde a la version v1 del simulador.

## Capacidades

- Control de conduccion end-to-end en el juego RacingMania a partir del estado del coche y puntos de look-ahead.
- Conduccion especializada en una unica pista: acelera fuerte en rectas, mantiene velocidad en curvas y afronta el salto sin frenar.
- Toma de decisiones determinista con la accion mas probable en evaluacion.
- Entrenamiento y evaluacion reproducibles mediante el port en PyTorch de la fisica del juego.
- Exportacion a ONNX segun las etiquetas del repositorio.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni vision o audio: es un agente de RL para un dominio cerrado.

## Casos de uso

- Estudio de especializacion frente a generalizacion en RL: el modelo sirve como caso controlado de sobreajuste a una pista, comparando su rendimiento en campaign-01 (19,71 s) frente a su caida en campaign-04 a los 7,44 s.
- Benchmark de referencia para nuevos controladores: cualquier agente entrenado en campanas de RacingMania puede compararse contra este especialista usando la metrica SWS y la tasa de finalizacion.
- Docencia en aprendizaje por refuerzo: ilustra de forma tangible el efecto de entrenar 200 millones de pasos sobre un unico entorno y las consecuencias en transferencia.
- Validacion de ports de fisica: al entrenar sobre el port en PyTorch y evaluar en el juego real, permite verificar que la simulacion batcheada reproduce fielmente la fisica de cannon-es.
- Generacion de replays y material audiovisual: los clips oficiales reproducen exactamente las trayectorias registradas por el evaluador, utiles para demos y documentacion.
- Pruebas de integracion ONNX en navegador: la exportacion a ONNX permite experimentar con inferencia del agente dentro de un pipeline web.
- Analisis de sensibilidad a la semilla: al estar etiquetado como seed 0, facilita comparaciones entre semillas del mismo especialista.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| RacingMania validation tracks | SWS (success-weighted speed) | 0,1881 |
| RacingMania validation tracks | Finish rate | 0,132 |
| RacingMania campaign (hand-made) tracks | SWS | 0,3061 |
| RacingMania campaign (hand-made) tracks | Finish rate | 0,2 |

Resultados cualitativos de la evaluacion oficial (una ejecucion determinista por pista, salida parada, accion mas probable, checkpoint final): en campaign-01 completa en 19,71 s frente a los 30,17 s del conductor scriptado (1,53x). En campaign-04, no vista en entrenamiento, se cae a los 7,44 s en el metro 73 del trazado, mientras el conductor scriptado tarda 42,52 s en completarla.

## Requisitos de hardware

- Inferencia muy ligera: una MLP 2x256 tanh con observacion de estado del coche y 20 puntos de look-ahead; cabe en CPU y en cualquier GPU consumer.
- VRAM estimada: no disponible con precision, pero del orden de megabytes dado el tamano de la red y el tamano del repositorio (0.0 GB).
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para inferencia. El entrenamiento completo se realizo en 0,31 horas en una sola GPU.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo, exportacion ONNX (segun tags) e integracion en el juego web mediante el port de fisica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | SWS (campaign) | Finish rate (campaign) | Licencia |
|---|---|---|---|---|---|---|
| racingmania-specialist-campaign-01-seed0 | PPO | MLP 2x256 tanh | 1 pista (campaign-01), 200M pasos | 0,3061 | 0,2 | MIT |
| generalist/seed0 (mismo repositorio) | PPO | no disponible | multiple pista (generalista) | no disponible | no disponible | MIT |
| specialist-campaign-05 (mismo repositorio) | PPO | no disponible | 1 pista (campaign-05) | no disponible | no disponible | MIT |

La model card menciona un agente `generalist/seed0` que mantiene la aceleracion en pistas no vistas donde el especialista se cae, y un especialista entrenado en campaign-05 cuyos tiempos en campaign-01 quedan "a centesimas de segundo" de este modelo. No se proporcionan sus metricas numericas completas en la informacion disponible.

## Limitaciones y advertencias

- Sobreajuste severo a una unica pista: no generaliza a trazados con otra geometria y abandona la calzada en pistas no vistas (campaign-04 a los 7,44 s).
- Tasa de finalizacion baja incluso en su dominio: 0,2 en pistas de campana y 0,132 en validacion.
- Metricas no verificadas (`verified: false`) y declaradas por el autor; la evaluacion usa una sola ejecucion determinista por pista.
- Dominio cerrado: no es un modelo de lenguaje ni un agente general; no soporta tool calling, vision, audio ni multilingue.
- Dependencia de la version de fisica (v1) y del commit `d637109562f7f7e66a961ee21b33b911faf20d91`; cambios en el simulador pueden invalidar los resultados.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del juego y de las dependencias (three.js, cannon-es) por separado.
- Riesgo de interpretar los resultados como capacidad general de conduccion: el propio autor documenta que lo aprendido es "como conducir esta pista", no conduccion transferible.
- Sin datos publicados sobre sesgos, alucinacion o robustez fuera de las pistas evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-01-seed0
- Repositorio del proyecto (codigo, paper y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos y clips oficiales: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Clip 1 (mejor vuelta del especialista): https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-01-seed0/resolve/main/videos/specialist-campaign-01-seed0_campaign-01.mp4
- Clip 7 (falta de generalizacion en campaign-04): https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-01-seed0/resolve/main/videos/specialist-campaign-01-seed0_campaign-04.mp4
