# minodori/so101_tomato_v7b_dp

## Resumen

`so101_tomato_v7b_dp` es una política de difusión (Diffusion Policy) entrenada con LeRobot 0.6.1 para controlar un brazo robótico SO-101 que recoge un tomate de PLA de 50 mm y lo deposita en una caja. Lo publica el usuario minodori en Hugging Face como artefacto de robótica con pesos en `safetensors` y unos 277,8 millones de parámetros.

El modelo resuelve una tarea de manipulación concreta con dos entradas visuales (cámara cenital de 1280x720 y cámara de muñeca de 640x480) más el estado articular de 6 dimensiones, y se entrenó sobre 60 episodios de teleoperación (30 posiciones repetidas dos veces) del dataset `minodori/so101_tomato_v7b`. Es relevante como ejemplo reproducible e inspeccionable de un pipeline completo de imitación robótica: dataset, entrenamiento, evaluación en robot real y análisis publicado en un repositorio de GitHub.

La evaluación en robot real con 3 ensayos por posición da 18/18 en las 6 posiciones demostradas, 12/12 en 4 posiciones intermedias nunca demostradas y 0/12 fuera del área demostrada, lo que delimita con precisión el alcance de generalización del checkpoint (paso 40.000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora de difusión condicionada por observaciones de estado e imágenes; backbone exacto no disponible) |
| Parametros totales | 277.839.366 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico; ventana de acción de 64 pasos predichos, 32 ejecutados y horizonte de observación no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los metadatos no declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB, librería `lerobot`) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy: un modelo de difusión que genera, de forma iterativa, trayectorias de acción (posiciones articulares del brazo y apertura/cierre de la pinza) condicionadas a la observación actual. El cableado de inferencia documentado usa DDIM con 10 pasos de denoising y extrae 64 pasos de acción predichos, de los que se ejecutan los primeros 32 (sin ensamblado temporal, es decir, sin temporal ensemble).

Las entradas son `observation.state` (6 dimensiones), `observation.images.top` a 1280x720 y `observation.images.wrist` a 640x480. El entrenamiento se hizo con LeRobot 0.6.1 sobre el dataset `minodori/so101_tomato_v7b` (ronda 7: 60 episodios teleoperados, 30 posiciones x 2 repeticiones), checkpoint en el paso 40.000. Requiere un parche local del repositorio de GitHub porque las dos cámaras tienen resoluciones distintas y deben redimensionarse antes de apilarlas. No se documenta número de tokens, composición de datos ni fases de RLHF/DPO (no aplica en este tipo de modelo).

## Capacidades

- Generación de trayectorias de acción para un brazo SO-101: aproximación, agarre de un tomate de PLA de 50 mm y depósito en una caja.
- Control multi-entrada con fusión de estado articular y dos vistas de cámara (cenital y muñeca).
- Planificación en bloques de 64 pasos de acción con ejecución de 32 y denoising DDIM en 10 pasos.
- Generalización limitada entre posiciones: funciona en las posiciones demostradas y en 4 posiciones intermedias no vistas, pero no fuera del área cubierta por la demo.
- Restricciones de seguridad operativa aplicadas en despliegue: límite de 10 grados por paso de brazo, pinza en 40 y hasta 40 segundos por ensayo.
- No hay soporte de tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general fuera del bucle de control robótico.

## Casos de uso

- Recogida y clasificación de piezas en un banco de laboratorio: el modelo permite ejecutar una tarea pick-and-place reutilizando el checkpoint directamente con LeRobot, sin reentrenar, dentro del área de recogida demostrada.
- Línea base de imitación para nuevos robots SO-101 con la misma configuración de cámaras: el repo y sus scripts sirven para reproducir el pipeline y comparar nuevas políticas frente a 18/18 en posiciones demostradas.
- Evaluación de generalización espacial: el protocolo con posiciones intermedias (12/12) y exteriores (0/12) sirve para medir cuánto extrapola un método de imitación con 60 episodios.
- Generación de datos sintéticos de evaluación en simuladores LeRobot, cargando el checkpoint como referencia de acción antes de añadir aleatorización.
- Investigación sobre límites de horizonte de planificación: al ejecutar 32 de 64 pasos se puede estudiar el efecto del punto de replanificación (pausas, reapertura de pinza) en métricas de tiempo de ciclo.
- Demos educativas de manipulación robótica en formación, operadas con supervisión manual obligatoria (parada de emergencia a mano).

## Benchmarks y rendimiento

| Prueba (robot real, 3 ensayos por posición) | Resultado |
|---|---|
| 6 posiciones demostradas | 18/18 |
| 4 posiciones intermedias no demostradas | 12/12 |
| 4 posiciones fuera del área demostrada | 0/12 |

Condiciones de evaluación: sin ensamblado temporal, 32 de 64 pasos predichos ejecutados, DDIM en 10 pasos, límite de 10 grados por paso de brazo, pinza en 40, hasta 40 s por ensayo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 277,8 millones de parámetros y pesos en fp32/safetensors (repo de 1,1 GB) el modelo cabe con holgura en una GPU de consumo de 8 GB, aunque el coste real lo domina la carga de las dos cámaras.
- GPU recomendadas: no especificadas por el autor; una sola GPU (p. ej. RTX 3060 o superiores) debería ser suficiente para un bucle de control de pocas decenas de pasos de DDIM por bloque de 32 acciones, aunque no hay datos medidos.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de pesos; no hay cifras oficiales.
- Opciones de despliegue: inferencia mediante LeRobot 0.6.1 con el parche del repositorio de GitHub; no se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible; el autor fija un máximo de 40 s por ensayo y un límite de 10 grados por paso de brazo como medidas de seguridad operativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_tomato_v7b_dp | 277.839.366 | 64 pasos de acción predichos (32 ejecutados) | 18/18, 12/12 y 0/12 en robot real | Apache 2.0 | Hugging Face (0 descargas, minodori) |
| Otros checkpoints de la misma colección (p. ej. variantes ACT del repo so101-tomato-act-dp) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |
| Otras políticas robóticas de imitación lanzadas con LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de alternativas en la información proporcionada, por lo que no se ofrece una comparativa cuantitativa.

## Limitaciones y advertencias

- El resultado está validado únicamente para este robot, tablero, cámara y tomate; el propio autor lo advierte.
- Un solo entrenamiento y 3 ensayos por posición: la significancia estadística es baja y no se reportan intervalos de confianza.
- Generalización espacial nula fuera del área demostrada (0/12 en posiciones exteriores).
- Comportamiento conocido en los puntos de frontera de planificación (cada 32 pasos): el brazo puede pausarse, reabrir la pinza sobre la caja o bajar de nuevo un tomate que ya tenía agarrado. El autor recomienda mantener una mano sobre la parada de emergencia.
- Requiere aplicar un parche local del repositorio de GitHub para remuestrear y apilar las cámaras de dos resoluciones distintas; sin el parche el pipeline de inferencia puede fallar.
- Riesgo de alucinación en el sentido usual de texto no aplica; el riesgo equivalente es una trayectoria incorrecta o insegura en presencia de condiciones visuales fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero no hay usuario ni soporte en el Hub (0 descargas, 0 likes) y el artefacto tiene cuatro días de antigüedad respecto a la captura.
- No hay información de sesgos, idiomas ni intrínsecos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/minodori/so101_tomato_v7b_dp
- Dataset de entrenamiento: https://huggingface.co/datasets/minodori/so101_tomato_v7b
- Repositorio con scripts y análisis: https://github.com/minodori/so101-tomato-act-dp
