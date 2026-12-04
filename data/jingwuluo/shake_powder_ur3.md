# JingwuLuo/shake_powder_ur3

## Resumen

`shake_powder_ur3` es una política de control robótico viso-lenguaje-acción (VLA) entrenada por JingwuLuo sobre la base `pi05_base` (π0.5) de Physical Intelligence, adaptada a una tarea concreta: un brazo UR3 con pinza paralela DH que coge una cuchara, toma una cucharada de polvo de un recipiente, la nivela y la deja sobre un pequeño cuenco en una balanza electrónica. El modelo no genera el gesto de sacudir el polvo: la tarea se divide en dos segmentos (A: coger y llenar la cuchara; B: girar la muñeca y colocar la cuchara sobre el cuenco), con un script externo que ejecuta el sacudido entre ambos.

La arquitectura subyacente es π0.5: un modelo VLA que combina un codificador visual SigLIP, un backbone de lenguaje Gemma 2B y un "action expert" de tipo Gemma 300M que produce directamente trayectorias de acciones. El ajuste fino aplica LoRA sobre Gemma 2B y sobre el action expert, mientras que SigLIP y la proyección de acciones se entrenan por completo. El entrenamiento usa 70 episodios de teleoperación (140 segmentos) del dataset `XinMou0813/powder_70episodes`, con 7 episodios (14 segmentos) reservados para evaluación.

Es relevante porque muestra un flujo completo de adaptación de π0.5 a una tarea de manipulación fina (vertido de polvo, control de pinza, parada precisa sobre una balanza) sobre hardware accesible (UR3), con métricas de error en espacio de articulaciones y un mecanismo explícito de disparo del sacudido basado en cinemática directa. El repositorio ocupa 6,3 GB e incluye el checkpoint final (paso 7999 de 8000), estadísticas de normalización, configuración de etiquetas y el script de disparo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π0.5 (SigLIP + Gemma 2B + action expert Gemma 300M), ajuste fino con LoRA |
| Parametros totales | no disponible (repo de 6,3 GB; pesos en formato orbax) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos orbax en precisión de entrenamiento) |
| Idiomas soportados | instrucciones en inglés (prompts de los segmentos A y B) |
| Licencia | Apache 2.0 |
| Formato de pesos | orbax (openpi), directorio `checkpoint_7999/params/` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y conserva la estructura de π0.5: un codificador visual SigLIP que procesa tres cámaras (vista cenital 480×640 y dos cámaras de muñeca 240×424), un backbone de lenguaje Gemma 2B que integra la instrucción en inglés y las observaciones, y un action expert de unos 300M parámetros que emite acciones absolutas por frame a 30 Hz. El ajuste fino aplica LoRA tanto a Gemma 2B como al action expert, mientras que SigLIP y la capa de proyección de acciones se entrenan de forma completa. El entrenamiento alcanza 8000 pasos y el checkpoint publicado corresponde al paso 7999.

Los datos son 70 episodios de teleoperación con PICO 4 sobre un UR3, segmentados en 140 tramos (A y B por episodio). Se reservan 7 episodios (16, 31, 37, 39, 48, 50, 53) para evaluación. El modelo predice incrementos relativos al estado actual para las articulaciones y valores absolutos para la pinza y la señal `segment_a_done`. Una innovación destacable es la salida `arc_points`: 10 puntos distribuidos por curvatura a lo largo de los siguientes 10–48 frames, que el servidor convierte en una spline cúbica y retemporiza según límites de velocidad (3,14 rad/s en base, hombro y codo; 6,28 rad/s en muñeca). El sacudido no lo genera el modelo: se dispara externamente mediante reglas cinemáticas.

## Capacidades

- Generación de trayectorias de acción absolutas a 30 Hz para un brazo UR3 de 6 grados de libertad más pinza paralela.
- Control de pinza (apertura/cierre) con repetición de objetivo durante ~0,4 s para esperar el cierre mecánico.
- Percepción visual multi-cámara (vista cenital y dos muñecas) para localizar cuchara, recipiente de polvo y cuenco sobre la balanza.
- Seguimiento de instrucciones en inglés de dos segmentos: "Pick up the spoon and scoop one spoonful of powder." y "Move the spoon of powder above the target container."
- Emisión de una señal auxiliar `segment_a_done` (no fiable de forma aislada, según el autor).
- Salida de puntos de arco (`arc_points`) para suavizado y retemporización en el servidor.
- No soporta tool calling, agentes multi-paso, visión general, audio ni diálogo; es una política de robot específica de tarea.
- El brazo izquierdo se mantiene estático (dimensiones 0–6 reproducen una posición fija); no controla la izquierda.

## Casos de uso

- Automatización de dosificación de polvos en laboratorio: el modelo ejecuta la secuencia coger cuchara, llenar, nivelar y colocar sobre balanza, con el sacudido disparado por el script externo cuando la cinemática indica que el brazo está en la pose de sacudido.
- Reproducción fiable de una tarea de manipulación fina sobre UR3: útil para comparar políticas VLA frente a programación cinemática clásica en tareas donde el vertido y la nivelación requieren percepción.
- Base para adaptaciones a otras tareas de cocina o química: el pipeline (dataset de teleoperación, LoRA sobre π0.5, evaluación en espacio de articulaciones) se puede replicar con nuevos episodios.
- Investigación en evaluación offline de políticas VLA: el autor publica un protocolo de replay abierto con `--uniform --cap 1` y métricas de error articular (mediana y p90), reutilizable para comparar checkpoints.
- Despliegue en celda robotizada con GPU NVIDIA: el servidor openpi expone un websocket (`WebsocketClientPolicy.infer`) que el bucle de control consulta cada 4–8 frames, integrable en un PLC o PC industrial.
- Validación de mecanismos de disparo basados en cinemática: el script `pre_shake_trigger.py` (solo numpy y scipy) sirve como referencia para detectar poses de parada con tolerancias configurables (6 cm, 15°, 0,002 rad/frame).
- Docencia en robótica de manipulación: el repositorio incluye configuración de etiquetas, estadísticas de normalización y un ejemplo mínimo de bucle de control.

## Benchmarks y rendimiento

Evaluación offline del autor sobre 7 episodios reservados (14 segmentos), replay abierto, inferencia cada 8 frames, error máximo por articulación en radianes:

| Métrica (mediana / p90) | Segmento A | Segmento B |
|---|---|---|
| Primeros 8 frames vs. grabación | 0,023 / 0,054 rad | 0,018 / 0,077 rad |
| Trayectoria concatenada (inferencia cada 8 frames) | 0,012 / 0,037 rad | 0,010 / 0,047 rad |
| Deriva en fase de mantenimiento final | 0,005 / 0,016 rad | 0,006 / 0,014 rad |

Datos adicionales reportados: cierre de pinza coincidente con la grabación en 4 de 7 segmentos (0–2 frames), 3 segmentos con retraso de 7–8 frames (~0,25 s); desviación máxima del brazo izquierdo < 0,001 rad. La señal `segment_a_done` no es fiable: en 7 segmentos A, 2 la mantienen estable a 1, 3 la superan de forma intermitente (una ~17 frames antes de la etiqueta) y 2 nunca superan 0,5; en B nunca supera 0,5. El disparador cinemático `pre_shake_trigger.py` se validó sobre los 70 episodios de entrenamiento: 70/70 disparan, 68 en el frame 8 tras la parada del operador, 2 algo antes (9 y 40 frames) pero ya en la pose de sacudido, sin falsos positivos durante el llenado. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA 12; JAX reserva por defecto el 75 % de la VRAM (ajustable con `XLA_PYTHON_CLIENT_MEM_FRACTION=0.5` si se comparte GPU).
- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 6,3 GB, por lo que se requiere al menos una GPU con holgura sobre esa cifra (A100, H100, L40S, RTX 4090/3090 de 24 GB son candidatas razonables, sin confirmación del autor).
- Cabe en GPU de consumo de 24 GB si la reserva de JAX se ajusta, aunque no está verificado en la información disponible.
- Despliegue mediante servidor openpi (`python shake_powder_ur3/powder_train.py serve --port 8000 --cap 1 --velocity-fraction 0.5`) y cliente `openpi_client.websocket_client_policy.WebsocketClientPolicy`.
- Requiere parchear openpi con `integrations/openpi/patches/` del repositorio `luo-jingw/VLA_AGENT` (commit `bd09040` o posterior) y openpi en el commit `838376e`.
- Descarga del tokenizador PaliGemma en el primer arranque (`gs://big_vision/paligemma_tokenizer.model`); sin red, copiar `~/.cache/openpi/big_vision/` o definir `OPENPI_DATA_HOME`.
- Latencia y throughput: no disponibles; el autor recomienda descartar los primeros `d = latencia × 30` objetivos de cada respuesta en ejecución asíncrona.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shake_powder_ur3 (este) | no disponible (π0.5 + LoRA) | no disponible | Manipulación UR3, 2 segmentos | Apache 2.0 | Hugging Face |
| π0.5 base (`pi05_base`) | no disponible | no disponible | VLA generalista | no disponible | Physical Intelligence / openpi |
| π0 (openpi) | no disponible | no disponible | VLA generalista | Apache 2.0 (openpi) | openpi |
| OpenVLA | ~7B | no disponible | VLA generalista | no disponible | Hugging Face |

La comparación cuantitativa con estos modelos no está disponible en la información proporcionada; las alternativas se citan por categoría (VLA open source), no por resultados medidos en esta tarea.

## Limitaciones y advertencias

- Modelo específico de una sola tarea y un solo robot (UR3 con pinza DH, montaje concreto); la pose de referencia del disparador está en el sistema de la base de esa máquina y requiere recalibración al cambiar robot o instalación.
- El sacudido no lo genera el modelo: depende de un script externo y de la regla `pre_shake_trigger.py`; el autor advierte explícitamente de no usar `segment_a_done` como único disparador.
- La señal `segment_a_done` es poco fiable (2 de 7 segmentos nunca superan 0,5; 1 se adelanta ~17 frames); debe tratarse como auxiliar.
- El brazo izquierdo no se controla: las dimensiones 0–6 solo reproducen una posición fija. Usarlas para controlar la izquierda no está soportado.
- El estado de la pinza en `observation/state` es la última instrucción enviada (0 abierta, 1 cerrada), no la apertura medida; enviar otro valor rompe la coherencia.
- No incluye `train_state` (estado del optimizador): no se puede reanudar el entrenamiento desde este checkpoint.
- Riesgo de alucinación de trayectorias fuera de distribución si cambian iluminación, posición de objetos o fondo respecto a los 70 episodios de teleoperación; no hay datos publicados sobre robustez ante estas variaciones.
- Solo se han validado instrucciones en inglés; no hay soporte multilingüe declarado.
- En producción, el autor recomienda `--cap 1 --velocity-fraction 0.5` (no más rápido que la demostración) por riesgo de derramar el polvo; `--uniform` está pensado solo para replay offline.
- Licencia Apache 2.0 permite uso comercial, pero la política depende de openpi y del tokenizador PaliGemma, cuyas condiciones deben revisarse por separado.
- No se han publicado análisis de sesgos (el modelo no genera texto libre) ni evaluaciones en hardware distinto al del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JingwuLuo/shake_powder_ur3
- Dataset de entrenamiento: https://huggingface.co/datasets/XinMou0813/powder_70episodes
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Repositorio VLA_AGENT con parches de integración: https://github.com/luo-jingw/VLA_AGENT
- Tokenizador PaliGemma: gs://big_vision/paligemma_tokenizer.model
