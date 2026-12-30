# Alb138/badminton-rally-analyzer

## Resumen

Badminton Rally Analyzer es un conjunto de dos modelos de visión por computador en PyTorch publicados por Alb138 para el análisis automático de intercambios de bádminton. El primero, `tracknet_best.pt`, es un modelo de seguimiento del volante (estilo TrackNetV2, entrenado desde cero) que localiza la trayectoria del volante a partir de tres fotogramas consecutivos. El segundo, `shot_video_best.pt`, es un clasificador de acciones R(2+1)D-18 preentrenado en Kinetics-400 que identifica el tipo de golpe entre ocho categorías a partir de 16 recortes del jugador que golpea.

El objetivo es automatizar la extracción de eventos (impactos, trayectoria del volante, tipo de golpe) en partidos de bádminton grabados, una tarea habitualmente manual en análisis deportivo. Los pesos se distribuyen en un repositorio de 0,2 GB bajo licencia AGPL-3.0, con los entrenamientos realizados sobre el NYCU Shuttlecock Trajectory Dataset (20 partidos profesionales) y ShuttleSet (28 partidos profesionales de golpes anotados).

La relevancia ahora es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, orientado a reproducir el pipeline del proyecto de GitHub del autor. Según la propia model card, el modelo de clasificación de golpes ya no se utiliza en el pipeline actual, sustituido por un modelo de 1 MB que lee el movimiento rastreado y obtiene mejores métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos independientes: TrackNetV2-style (CNN multi-fotograma) para seguimiento del volante y R(2+1)D-18 (vídeo 3D) para reconocimiento de acciones |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de visión; entrada basada en fotogramas: 3 para seguimiento, 16 recortes para el clasificador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelos de visión, sin procesamiento de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`: `tracknet_best.pt`, `shot_video_best.pt`) |

## Arquitectura y entrenamiento

`tracknet_best.pt` sigue el esquema TrackNetV2: una red convolucional que recibe tres fotogramas consecutivos y produce un mapa de calor con la posición del volante. Se entrenó desde cero con el NYCU Shuttlecock Trajectory Dataset, compuesto por 20 partidos profesionales. Los datos de entrenamiento no se distribuyen con los pesos y mantienen sus propios términos de licencia.

`shot_video_best.pt` es una R(2+1)D-18 preentrenada en Kinetics-400 y ajustada para clasificar 8 tipos de golpe a partir de 16 recortes del jugador que golpea. Se entrenó con las anotaciones de golpes de ShuttleSet (28 partidos profesionales). No se indica el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de RLHF/DPO (tampoco aplica en visión). La model card señala que las métricas del clasificador se calcularon usando instantes de impacto etiquetados a mano, y que el pipeline actual del proyecto ya no emplea este modelo.

## Capacidades

- Seguimiento del volante en vídeo mediante estimación de posición sobre ventanas de tres fotogramas.
- Clasificación de golpes de bádminton en 8 categorías a partir de recortes de vídeo del jugador.
- Procesamiento de vídeo grabado desde detrás de la pista, en modalidad de individuales.
- Integrable en un pipeline de análisis de partidos (detección de impactos, trayectoria y tipos de golpe).
- No incluye generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de audio ni de visión general fuera del dominio del bádminton.

## Casos de uso

- Análisis táctico de individuales: extraer la trayectoria del volante y la secuencia de golpes de un partido para estudiar patrones de juego y zonas de impacto.
- Etiquetado semi-automático de vídeo deportivo: usar las detecciones de impacto y trayectoria como preanotación para reducir el trabajo manual de analistas.
- Estadísticas de rally: contar golpes por intercambio y clasificar su tipo para generar métricas agregadas por jugador o por set.
- Investigación en visión deportiva: reproducir y comparar el esquema TrackNetV2 frente a otros métodos de seguimiento de objetos pequeños y rápidos.
- Docencia y demostraciones: ejemplo reproducible de un pipeline completo de seguimiento y reconocimiento de acciones con pesos abiertos.
- Control de calidad de grabaciones: detectar si la cámara está en la posición adecuada (detrás de la pista) y si el volante es rastreable a lo largo del vídeo.
- Integración en aplicaciones de análisis amateur: procesar vídeos de jugadores individuales para obtener resúmenes de golpes y trayectorias, siempre que la grabación cumpla las condiciones soportadas.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor | Conjunto |
|---|---|---|---|
| `tracknet_best.pt` | F1 | 0,937 | Partidos de retransmisión (held-out) |
| `tracknet_best.pt` | F1 | 0,917 | Partidos amateur (held-out) |
| `shot_video_best.pt` | Macro-F1 | 0,746 | ShuttleSet (held-out) |
| `shot_video_best.pt` | Accuracy | 0,787 | ShuttleSet (held-out) |
| Modelo de movimiento (1 MB, incluido en el repositorio de código) | Macro-F1 | 0,850 | No especificado en la model card |
| Modelo de movimiento (1 MB) | Accuracy | 0,872 | No especificado en la model card |
| Detector de impactos (incluido en el repositorio de código) | F1 | 0,974 | No especificado en la model card |

La model card indica que push/rush y drive son las clases más débiles del clasificador de golpes. Las tablas completas están en el repositorio de GitHub del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio de pesos ocupa 0,2 GB, lo que sugiere que ambos modelos caben en GPU de consumo, pero no se confirma con cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño de repositorio y arquitectura (TrackNetV2 y R(2+1)D-18) es plausible en GPUs de gama media, pero no hay datos publicados.
- Opciones de despliegue: PyTorch (formato `.pt`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica a modelos de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Badminton Rally Analyzer (`tracknet_best.pt` + `shot_video_best.pt`) | Seguimiento de volante + clasificación de golpes | No disponible | 3 fotogramas / 16 recortes | F1 0,937 (retransmisión); macro-F1 0,746 (golpes) | AGPL-3.0 | Hugging Face y GitHub (Alb138) |
| Modelo de movimiento del mismo proyecto (1 MB) | Clasificación de golpes a partir del movimiento rastreado | No disponible | No disponible | Macro-F1 0,850; accuracy 0,872 | AGPL-3.0 | Incluido en el repositorio de código |
| Detector de impactos del mismo proyecto | Detección de impactos | No disponible | No disponible | F1 0,974 | AGPL-3.0 | Incluido en el repositorio de código |
| Otros modelos de seguimiento de volante (p. ej. variantes de TrackNet) | Seguimiento de objetos | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo admite individuales grabados desde detrás de la pista; dobles y vistas laterales no se han probado.
- Las métricas del clasificador de golpes se calcularon con instantes de impacto etiquetados manualmente y el pipeline del proyecto ya no lo usa, por lo que su utilidad en producción es limitada.
- Clases débiles documentadas: push/rush y drive.
- No se documentan sesgos, riesgos de alucinación (no aplica a un modelo de visión cerrado) ni comportamiento en otros idiomas.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se distribuye el modelo o se ofrece como servicio en red, debe compartirse el código fuente correspondiente. Conviene revisar la compatibilidad con el uso comercial previsto.
- Los datasets de entrenamiento (NYCU Shuttlecock Trajectory Dataset y ShuttleSet) no se incluyen y mantienen sus propios términos; su uso está sujeto a condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de soporte mantenido más allá del proyecto del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Alb138/badminton-rally-analyzer
- Repositorio de código: https://github.com/Alb138/badminton-rally-analyzer
- Tablas de resultados: https://github.com/Alb138/badminton-rally-analyzer/tree/main/docs/results
- Dataset NYCU Shuttlecock Trajectory Dataset: no disponible
- Dataset ShuttleSet: no disponible
