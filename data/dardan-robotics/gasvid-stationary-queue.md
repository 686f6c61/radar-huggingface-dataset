# dardan-robotics/gasvid-stationary-queue

## Resumen

GasVid stationary-queue es un sistema de revisión humana asistida por modelos de clasificación de vídeo para detección de gas mediante imagen óptica de gases (optical gas imaging, OGI) en cámaras estáticas de 320 × 240 píxeles. Lo desarrolla Dardan Robotics, Inc. y combina tres evaluadores sobre una ventana de observación de cinco segundos: una vista completa del fotograma, una región del equipo de interés y un especialista en movimiento incorporado en esta versión.

El modelo no detecta fugas de forma autónoma ni mide concentración: su función es priorizar qué intervalos de vídeo requieren revisión humana, reduciendo el tiempo hasta la primera alerta. En la grabación de referencia 1472 a 18,6 m, la política anterior solicitaba atención por primera vez a +20 s y la nueva lo hace a +15 s, manteniendo el primer flag conjunto en +60 s.

Su relevancia radica en que introduce un especialista de movimiento que adelanta la ruta de revisión humana y en que documenta con detalle los criterios de decisión, las comprobaciones retrospectivas y los límites de transferencia entre cámaras, algo poco habitual en modelos de visión aplicados a seguridad industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de vídeo en PyTorch con tres ramas: vista completa, región de equipo y especialista en movimiento) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (ventanas de vídeo consecutivas de 5 segundos a 320 × 240) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | No especificado; el repositorio declara librería PyTorch y los scripts esperan ficheros `.pt` bajo `wide/` y `local/` |

## Arquitectura y entrenamiento

El sistema evalúa cada ventana de cinco segundos con tres puntuaciones: la de vista completa, la de la región de equipo y la del especialista de movimiento. La lógica operativa está en `review_gate.py` y retiene por separado la alerta de vista completa. El flag conjunto exige una puntuación de vista completa de al menos 0,635 y una puntuación local original de al menos 0,785. Una pasada activa una revisión por desacuerdo; un fallo de calidad obliga a inspección; y un mínimo de 0,102 en las tres puntuaciones solicita revisión inmediata. La regla antigua de dos de tres sigue activa cuando las puntuaciones completa y local original alcanzan 0,046 a la vez en dos de las últimas tres ventanas válidas. El especialista de movimiento tiene un corte propio de 0,768 y no puede elevar por sí solo un flag conjunto.

La rama nueva se entrenó con tres semillas sobre 2.303 clips de entrenamiento procedentes de 12 grabaciones, con 1.152 ventanas de seis grabaciones de validación. El conjunto seleccionado sobre datos de desarrollo no detectó 18 de 6.048 réplicas de nivel alto y cruzó el umbral en 0 de 864 réplicas de flujo bajo en seis condiciones, incluidas copias transformadas. El suelo numérico de revisión se deriva del percentil 95 por condición más alto en desarrollo, redondeado al alza, de `min(full, max(region, motion))` sobre 144 ventanas de flujo bajo. El entrenamiento requiere CUDA y un proceso documentado de decodificación y congelado de características (`freeze.py`). No se detallan la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de vídeo para priorización de revisión humana en cámaras OGI estáticas de 320 × 240.
- Evaluación conjunta de vista completa, región de equipo y movimiento en ventanas consecutivas de cinco segundos.
- Señal de movimiento independiente con umbral propio de 0,768.
- Gestión de casos pendientes mediante una instancia `LiveReview` por flujo y reconocimiento explícito con `acknowledge(track, case)`.
- Invalidación de evidencia temporal ante discontinuidades de cámara, coordenadas, calidad o tiempo.
- Replay reproducible de grabaciones reales mediante `station.py`, `test_queue.py` y `verify.py`.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión genérica, tool calling ni capacidades de agente.

## Casos de uso

- Auditoría de grabaciones de una planta con cámara fija: el sistema procesa ventanas de cinco segundos y genera una cola de revisión ordenada para que un operador valide solo los intervalos marcados, en lugar de revisar el vídeo completo.
- Detección temprana asistida en una salida conocida: con la política actual, la primera solicitud de atención en la grabación 1472 se adelanta de +20 s a +15 s respecto a la versión anterior, lo que permite al operador iniciar la comprobación antes.
- Integración en un sistema de revisión con intervención humana: la instancia `LiveReview` mantiene abierto cada caso hasta que un revisor llama a `acknowledge`, de modo que ninguna alerta se cierra sin confirmación explícita.
- Control de calidad del propio pipeline de vídeo: las comprobaciones de discontinuidad de cámara, coordenadas, calidad y tiempo descartan evidencia temporal cuando el flujo no es continuo.
- Evaluación retrospectiva de campañas de campo: el repositorio incluye réplicas y auditorías sobre 3.640 observaciones no modificadas de 13 grabaciones, útiles para comparar políticas de decisión antes de desplegarlas.
- Diagnóstico de transferencia entre cámaras: los controles de desplazamiento comparan 13 pares de vistas de un ensayo de CSU y documentan diferencias de puntuación entre vistas, lo que sirve para decidir si un modelo puede reutilizarse en otra cámara.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Réplicas de nivel alto no detectadas (conjunto seleccionado) | 18 de 6.048 |
| Réplicas de nivel bajo que cruzan umbral | 0 de 864 en seis condiciones |
| Flag conjunto en nivel alto programado (política anterior / actual) | 3.134 / 3.134 |
| Revisión manual en nivel alto (anterior / actual) | 40 / 41 |
| Nivel alto sin derivación ni flag (anterior / actual) | 11 / 10 |
| Revisión en nivel más bajo (anterior / actual) | 2 / 2 |
| Flag conjunto en nivel más bajo (anterior / actual) | 0 / 0 |
| Observaciones evaluadas | 3.640 ventanas de 5 s de 13 grabaciones (3.185 de nivel alto y 455 de nivel bajo) |
| Filas de frontera adicionales | 78 intervalos finales, todos con flag conjunto |
| Réplicas alteradas en la auditoría | 11.232 mediciones repetidas sobre 2.808 clips |
| Conflictos de calendario restantes | 10, todos en nivel 1 (tres en 1241 y siete en 1472) |

La referencia nominal es de 5,3 g/h. Las 43 derivaciones forman 34 grupos consecutivos de la misma cámara. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponibles. El entrenamiento requiere CUDA; no se especifica hardware de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios del repositorio (`test_queue.py`, `verify.py`, `station.py`, `freeze.py`) sobre PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica explícitamente que el tiempo de cómputo real es desconocido.
- Entorno: Python 3.11 o superior y FFmpeg en el PATH.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor referencia un sistema anterior del mismo proyecto, `dardan-robotics/gasvid-local-motion`, pero no se aportan sus especificaciones ni métricas comparativas.

## Limitaciones y advertencias

- El sistema no puede medir concentración de gas, no establece condiciones de seguridad y no autoriza movimiento de robots.
- Una puntuación baja no demuestra ausencia de gas.
- Los resultados miden comportamiento retrospectivo sobre una instalación reutilizada y no constituyen una afirmación de precisión independiente en campo.
- La restricción de selección más estricta convierte la política final en exploratoria.
- El ruido de sensor añadido elevó las derivaciones de flujo bajo de cuatro a siete en esa condición.
- Los controles de transferencia entre cámaras no pueden descartar una alerta y el campo de contexto en vivo informa de movimiento sin corregir.
- Los registros de transferencia del estudio VOC describen calidad de entrada y transferencia sin etiquetas verificadas de pluma.
- Los IDs pendientes residen en memoria de proceso; el trabajo sobresaliente debe almacenarse aparte para sobrevivir a reinicios.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales de uso responsable.
- No se especifican idiomas, sesgos conocidos ni riesgos de alucinación en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-stationary-queue
- Dataset de tiempos de revisión: https://huggingface.co/datasets/dardan-robotics/gasvid-review-timing
- Sistema anterior: https://huggingface.co/dardan-robotics/gasvid-local-motion
- Estudio GasVid: https://doi.org/10.1016/j.apenergy.2019.113998
- Archivo de grabaciones: https://drive.google.com/drive/folders/1J (enlace truncado en la model card)
