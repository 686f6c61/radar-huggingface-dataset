# dhaiwat10/cs2-ai

## Resumen

CS2 Neural Agent (dhaiwat10/cs2-ai) es un agente neuronal de apuntado y disparo para Counter-Strike 2 desarrollado por dhaiwat10. Se compone de dos etapas: un detector de pose basado en YOLO11s-pose que localiza la cabeza del jugador enemigo y una política de control recurrente (GRU de 2 capas) que decide el movimiento de cámara y el momento de disparo. El modelo se entrena exclusivamente con el dataset ArnieRamesh/CounterStrike-Dataset y se ejecuta en bucle cerrado a 60 FPS en servidores offline de práctica (`-insecure`).

El proyecto es relevante como ejemplo de aprendizaje por imitación aplicado a videojuegos y robótica: demuestra cómo combinar visión por computador (detección de keypoints) con una política secuencial para tareas de control en tiempo real. La detección fusionada en FP16 con CUDA Graphs alcanza unos 11–13 ms por fotograma en una NVIDIA L4, lo que permite operar a la frecuencia objetivo.

La licencia es MIT y el repositorio es de tamaño mínimo (0,0 GB), con dos checkpoints que suman unos 23 MB. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que genera acciones de control a partir de píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: YOLO11s-pose (detección de keypoint de cabeza) + AimFirePolicy (GRU de 2 capas, hidden_dim=256, seq_len=8) |
| Parametros totales | no disponible (checkpoints de 19,7 MB y 3,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (secuencia de 8 pasos en la política GRU) |
| Tipos de cuantizacion | FP16 (evaluación e inferencia en FP16); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión y control, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, librería Ultralytics) |

## Arquitectura y entrenamiento

El sistema consta de dos módulos. El primero, `pose_detector_v2_best.pt`, es un YOLO11s-pose con una clase (`player`) y un único keypoint (centro del cráneo/ojos). Se entrenó durante 30 épocas con 14.000 imágenes: 10.000 fotogramas reales de profesionales repartidos en 12 shards enmascarados que cubren los 7 mapas de CS2, más 4.000 fotogramas sintéticos de copy-paste multi-escala (34–245 px) con oclusión de bordes en `aim_botz`. El segundo módulo, `aim_policy_v2_best.pt`, es una política `AimFirePolicy` con una GRU de 2 capas (`hidden_dim=256`, `seq_len=8`) entrenada con 60.000 secuencias de combate de profesionales (51.724 con enfrentamiento: 28.000 de giro rápido, 30.300 de seguimiento de objetivo móvil, 26.600 de disparo y 8.300 negativas) extraídas de 21 partidas profesionales y 4.394 clips.

La innovación principal es el bucle cerrado en tiempo real: la detección se fusiona en FP16 con CUDA Graphs para reducir latencia, y la política incorpora una estimación de velocidad angular EMA para el adelanto (lead) sobre objetivos en movimiento. El entrenamiento es de imitación supervisada sobre demostraciones humanas; no se documenta RLHF ni DPO.

## Capacidades

- Detección de la cabeza del jugador enemigo con un keypoint (cráneo/ojos) a partir de fotogramas de CS2.
- Predicción de movimiento de cámara en yaw y pitch (control de apuntado).
- Decisión de disparo (clasificación binaria fuego/no fuego) con F1 de 0,897.
- Seguimiento de objetivos en movimiento mediante adelanto de velocidad angular EMA.
- Control en bucle cerrado a 60 FPS con latencia de 11–13 ms por fotograma en NVIDIA L4.
- Operación exclusiva en servidores offline de práctica (`-insecure`); no soporta tool calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en aprendizaje por imitación para videojuegos: el par detector+política sirve como banco de pruebas reproducible para estudiar cómo se transfieren demostraciones humanas a control en tiempo real, con métricas claras de error angular y F1 de disparo.
- Práctica offline de puntería: un jugador puede usar el agente en `aim_botz` con `-insecure` para generar escenarios de entrenamiento y comparar su propia precisión con la del modelo (98,01% de acierto en hitbox de cráneo).
- Robótica y control visual: la combinación de detección de keypoints y política recurrente es directamente reutilizable en tareas de seguimiento de objetivos con cámara y actuadores, sustituyendo el ratón por servos.
- Evaluación de detectores de pose: el checkpoint `pose_detector_v2_best.pt` puede emplearse como referencia para medir robustez en objetivos lejanos (97,03% de acierto con bots de menos de 60 px) y con oclusión.
- Docencia en visión por computador: el repositorio y el pipeline de entrenamiento permiten explicar de extremo a extremo la anotación de keypoints, el copy-paste sintético y la evaluación estratificada por distancia.
- Análisis de latencia en tiempo real: el uso de CUDA Graphs y FP16 documentado sirve como caso práctico para optimizar inferencia de YOLO en GPUs de datacenter (L4) con requisitos de 60 FPS.

## Benchmarks y rendimiento

Evaluación offline estratificada de `pose_detector_v2_best.pt` a 640×384 FP16 sobre 464 fotogramas de validación (1.271 bots), con radio de cráneo = 0,065 × altura de caja:

| Estrato de distancia | GT | Recall | MAE cabeza (px) | Mediana (px) | Acierto cráneo % | HS efectivo % |
|---|---:|---:|---:|---:|---:|---:|
| Lejos (bh < 60 px) | 413 | 97,82% | 1,22 | 1,08 | 97,03% | 94,92% |
| Medio (60 ≤ bh < 110 px) | 398 | 100,00% | 1,74 | 1,38 | 97,74% | 97,74% |
| Cerca (bh ≥ 110 px) | 460 | 98,91% | 3,49 | 2,99 | 99,12% | 98,04% |
| Total | 1.271 | 98,90% | 2,21 | 1,56 | 98,01% | 96,93% |

Métricas de la política `aim_policy_v2_best.pt`: yaw MAE = 0,542° (0,799° en objetivo móvil), pitch MAE = 0,189°, precisión direccional = 91,04%, F1 de disparo = 0,897.

Rendimiento en vivo en `aim_botz` (720p a 60 FPS, solo AK-47): con bots estáticos (`bot_stop 1`), 12 bajas en 30 s (24,0 bajas/min, incluyendo 4 headshots en 2,15 s); con bots en movimiento (`bot_stop 0`), 10 bajas en 18 taps (55,6% de eficiencia de 1-tap).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los checkpoints (19,7 MB y 3,3 MB) la inferencia cabe holgadamente en GPUs de consumo, aunque la latencia documentada se midió en una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (referencia medida con 11–13 ms por fotograma fusionado en FP16 con CUDA Graphs); cualquier GPU con soporte CUDA y FP16 debería poder ejecutar el pipeline.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, aunque no se publican cifras de latencia para estas.
- Opciones de despliegue: Ultralytics (PyTorch), script `live/play_cs2.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 11–13 ms por fotograma en L4; objetivo de 60 FPS en bucle cerrado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el detector se basa en YOLO11s-pose (Ultralytics), pero no se aportan métricas de otras variantes ni de agentes de aim alternativos, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Uso restringido a investigación offline y práctica con bots en servidores `-insecure`; el autor advierte explícitamente de no ejecutar herramientas de entrada automatizada en servidores online o protegidos por VAC.
- El agente está especializado en CS2 y en el modo `aim_botz`; no generaliza a otros juegos ni a entornos fuera del dominio de entrenamiento.
- Depende de las condiciones de entrenamiento (mapas de CS2, iluminación y modelos de jugador del dataset); el rendimiento puede degradarse con cambios de versión del juego o skins atípicas.
- La política se entrenó con demostraciones de jugadores profesionales, por lo que puede heredar sesgos de estilo de juego y no cubre todos los escenarios tácticos.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.
- Riesgo de fallo en objetivos muy ocluidos o a distancias extremas; el propio autor reporta el peor caso en bots lejanos (97,03% de acierto en cráneo frente a 99,12% en cercanos).
- Licencia MIT permite uso comercial del código y pesos, pero el uso del agente en entornos online puede violar los términos de servicio del juego y conllevar sanciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhaiwat10/cs2-ai
- Repositorio y pipeline de entrenamiento: https://github.com/Dhaiwat10/cs2-ai
- Dataset de entrenamiento: https://huggingface.co/datasets/ArnieRamesh/CounterStrike-Dataset
- Ultralytics (librería base): https://github.com/ultralytics/ultralytics
