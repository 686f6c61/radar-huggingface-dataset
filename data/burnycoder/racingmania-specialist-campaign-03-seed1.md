# BurnyCoder/racingmania-specialist-campaign-03-seed1

## Resumen

`racingmania-specialist-campaign-03-seed1` es un agente de aprendizaje por refuerzo desarrollado por BurnyCoder para RacingMania, un juego original de carreras contrarreloj en 3D para navegador construido con three.js y cannon-es. El modelo resuelve un problema muy concreto: conducir de forma autónoma un circuito concreto del modo campaña (campaign-03, "Banked Sweepers") y servir como referencia de especialista frente a políticas generalistas entrenadas sobre múltiples pistas.

Técnicamente no es un modelo de lenguaje, sino una política PPO con arquitectura MLP de dos capas de 256 unidades con activación tanh, compartida entre actor y crítico, con dos cabezas de tres vías que deciden dirección (izquierda, ninguna, derecha) y pedal (acelerar, inercia, frenar). La observación combina el estado del coche con 20 puntos de previsión sobre la línea central, y el objetivo de entrenamiento es el progreso a lo largo de esa línea central.

Es relevante como pieza de un estudio comparativo sobre especialización frente a generalización en conducción autónoma dentro de videojuegos: el agente se entrena exclusivamente en una pista y se evalúa tanto en ella como en 971 pistas generadas no vistas, lo que permite medir directamente la brecha entre rendimiento en distribución y fuera de distribución. El repositorio incluye código, paper, resultados completos y pesos en PyTorch y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y crítico), dos cabezas de 3 vías |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación = estado del coche + 20 puntos de previsión |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`final.pt`) y ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa con dos capas ocultas de 256 unidades y activación tanh, del que se derivan dos cabezas de tres acciones cada una: una para el volante (izquierda, ninguna, derecha) y otra para el pedal (acelerar, inercia, frenar). El agente recibe como observación el estado del coche junto con 20 puntos de previsión sobre la línea central de la pista, y se entrena con PPO maximizando el progreso sobre esa línea central. La normalización de observaciones se realiza con un `RunningNorm` congelado en inferencia, integrado junto al actor en el grafo ONNX que ejecuta el juego en el navegador.

El entrenamiento se realizó desde cero únicamente sobre la pista campaign-03, con 200.278.016 pasos de agente, 16.384 entornos paralelos, 32 pasos por actualización, tasa de aprendizaje de 0,001 con ajuste adaptativo y estados iniciales mixtos (parado y posición aleatoria sobre la línea central con probabilidad 0,5). El coste computacional declarado es de 0,35 horas en una sola GPU. La física del simulador de entrenamiento es un port en PyTorch por lotes del mismo modelo de vehículo (`RaycastVehicle`) usado en el juego, lo que reduce la brecha entre simulación y despliegue.

## Capacidades

- Conducción autónoma de un coche en un circuito 3D con peralte de hasta 14 grados y un salto, controlando volante y pedales de forma discreta.
- Seguimiento de la línea central mediante 20 puntos de previsión, sin necesidad de mapa global ni planificación explícita.
- Inferencia determinista seleccionando la acción más probable, reproducible en el navegador mediante el grafo ONNX exportado.
- Ejecución en tiempo real dentro del juego (modo "Watch AI") y reproducción de evaluaciones oficiales grabadas (modo "Watch replay").
- Evaluación sistemática sobre conjuntos de pistas generadas proceduralmente para medir generalización fuera de distribución.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento: es una política de control, no un modelo generativo.

## Casos de uso

- Estudio de especialización frente a generalización: el agente sirve como referencia de política entrenada en una sola pista y se compara con políticas generalistas sobre las mismas 971 pistas generadas, cuantificando la caída de rendimiento fuera de distribución.
- Referencia de rendimiento en el circuito campaign-03: con un tiempo de 33,46 s frente a los 48,50 s del conductor scriptado (1,45 veces su velocidad), se usa como baseline para evaluar nuevas políticas en esa pista.
- Demostración interactiva de RL en navegador: el `policy.onnx` se carga en el juego y permite al usuario ver al agente conducir en vivo, útil para divulgación y docencia sobre aprendizaje por refuerzo.
- Pruebas de integración del pipeline de simulación: al compartir física entre entrenamiento y juego, el agente valida que el port en PyTorch del modelo de vehículo se comporta de forma consistente con cannon-es.
- Generación de datos de conducción sintética: las trayectorias registradas durante la evaluación pueden emplearse para análisis de dinámica del vehículo, estudio de trazadas o depuración de la física del juego.
- Reproducibilidad de experimentos: con semilla fija (seed 1), commit de git documentado y configuración completa en `run.json`, el agente permite replicar el experimento y comparar variantes de hiperparámetros o de objetivo de recompensa.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados). La métrica SWS (success-weighted speed) se define como la media sobre pistas de (tiempo del conductor scriptado / tiempo del agente) para las pistas terminadas; 1,0 equivale a terminar todas las pistas tan rápido como el conductor de referencia. Una ejecución determinista por pista, desde parado y con la acción más probable; intervalos de confianza al 95 % por bootstrap sobre pistas (una sola semilla).

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Tasa de finalización |
|---|---|---|---|
| Campaña (hechas a mano) | 5 | 0,290 [0,000, 0,870] | 20,0 % |
| Test (generadas no vistas) | 971 | 0,329 [0,291, 0,367] | 22,3 % |

En su propia pista (campaign-03) el agente completa la vuelta en 33,46 s, frente a los 48,50 s del conductor scriptado.

## Requisitos de hardware

- Inferencia en CPU: el grafo ONNX es una MLP pequeña (dos capas de 256 unidades), por lo que se ejecuta en cualquier CPU moderna sin GPU dedicada.
- GPU: no requiere GPU para inferencia; el entrenamiento declarado se completó en 0,35 horas en una sola GPU (modelo no especificado).
- Cabe holgadamente en cualquier GPU de consumo e incluso en entornos sin GPU; el tamaño del repositorio es de 0,0 GB.
- Despliegue: ONNX Runtime para el navegador (vía `policy.onnx`) o PyTorch con el repositorio clonado (`uv sync`) para cargar `final.pt` con `ActorCritic` y `RunningNorm`.
- Latencia y throughput: no disponibles; al tratarse de una MLP de dos capas, la latencia por paso es del orden de microsegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

No se han publicado en la información disponible otros agentes de la misma familia con resultados comparables en las mismas pistas. El repositorio del proyecto incluye políticas generalistas y otras semillas, pero sus cifras no se detallan en la información proporcionada.

| Modelo | Algoritmo | Entrenamiento | Pistas de test | SWS | Licencia |
|---|---|---|---|---|---|
| racingmania-specialist-campaign-03-seed1 | PPO, MLP 2x256 | 1 pista (campaign-03) | 971 generadas | 0,329 | MIT |
| Políticas generalistas del proyecto | no disponible | múltiples pistas | no disponible | no disponible | MIT |

## Limitaciones y advertencias

- Generalización limitada: la tasa de finalización cae al 20-22 % incluso en su propio conjunto de campaña, y el SWS en pistas no vistas es de 0,329, lejos de 1,0.
- Entrenado exclusivamente en una pista: no se espera que complete circuitos con características geométricas distintas (peraltes, saltos, curvas de radio diferente) sin reentrenamiento.
- Métricas no verificadas: los resultados del model-index figuran con `verified: false` y proceden de una sola semilla, con intervalos de confianza amplios (el de campaña llega a 0,000 en el extremo inferior).
- Sin datos de sesgos ni de alucinación: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero sí posibles sesgos de comportamiento derivados del objetivo de progreso sobre la línea central (por ejemplo, trazadas poco realistas).
- Licencia MIT: permite uso comercial y modificación, pero el proyecto depende del juego RacingMania y de su física; conviene revisar las condiciones del repositorio para usos derivados.
- Dependencia del entorno: la política asume el mismo modelo de vehículo y la misma representación de observaciones; cambios en la física o en el número de puntos de previsión invalidan los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-03-seed1
- Repositorio del proyecto (código, paper y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos y controles del proyecto: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Vídeo de evaluación del especialista en su pista: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-03-seed1/resolve/main/videos/specialist-campaign-03-seed1_campaign-03.mp4
