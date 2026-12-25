# Alb138/badminton-rally-analyzer

## Resumen

Badminton Rally Analyzer es un paquete de pesos entrenados en PyTorch publicado por el usuario Alb138, vinculado al proyecto de código abierto del mismo nombre. No es un modelo de lenguaje, sino un conjunto de dos modelos de visión por computador especializados en análisis de vídeo de badminton: un detector de volante basado en TrackNetV2 y un clasificador de golpes basado en R(2+1)D-18. El problema que resuelve es la extracción automática de la trayectoria del volante y la identificación del tipo de golpe a partir de grabaciones de partidos individuales.

La relevancia del proyecto reside en su enfoque acotado y reproducible: ambos modelos se entrenaron con conjuntos de datos públicos (NYCU Shuttlecock Trajectory Dataset y ShuttleSet) y el autor publica métricas sobre partidos no vistos. El detector de volante alcanza un F1 de 0,937 en retransmisiones profesionales y 0,917 en partidos amateur; el clasificador de golpes obtiene un macro-F1 de 0,746 y una precisión de 0,787 sobre ocho tipos de golpe.

El repositorio de pesos ocupa 0,2 GB y se distribuye bajo licencia AGPL-3.0, la misma que el código del proyecto. El pipeline completo y las instrucciones de ejecución se encuentran en el repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: detector de volante tipo TrackNetV2 (CNN) y clasificador de golpes R(2+1)D-18 preentrenado en Kinetics-400 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión sobre vídeo; el detector trabaja con tres fotogramas simultáneos y el clasificador con 16 recortes) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precisión original) |
| Idiomas soportados | No aplica (entrada de vídeo; no hay datos de idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt): `tracknet_best.pt` y `shot_video_best.pt` |

## Arquitectura y entrenamiento

El componente de seguimiento de volante es un modelo estilo TrackNetV2 entrenado desde cero, que procesa tres fotogramas consecutivos para localizar el volante en cada uno. Se entrenó con el NYCU Shuttlecock Trajectory Dataset, formado por 20 partidos profesionales. El componente de clasificación de golpes emplea una red R(2+1)D-18 con inicialización Kinetics-400 y toma 16 recortes del jugador que golpea para asignar uno de ocho tipos de golpe; se entrenó con los golpes anotados de ShuttleSet, procedente de 28 partidos profesionales. El autor no documenta en la información disponible el número total de tokens (no aplica), detalles de aumento de datos ni procesos de ajuste fino adicionales.

## Capacidades

- Detección y seguimiento del volante en vídeo de badminton, procesando tres fotogramas a la vez.
- Clasificación de golpes en ocho categorías a partir de recortes del jugador que realiza el golpe.
- Extracción de trayectoria del volante sobre partidos grabados desde detrás de la pista.
- Inferencia sobre vídeo de partidos individuales, tanto de nivel profesional como amateur.
- Integración con el pipeline del repositorio de GitHub para localizar el momento del impacto y, a partir de él, nombrar el golpe.
- No dispone de generación de texto, tool calling, capacidades de agente ni procesamiento de lenguaje natural.

## Casos de uso

- Análisis táctico de partidos individuales: el detector de volante permite reconstruir la trayectoria completa a lo largo de un partido grabado desde detrás de la pista, lo que sirve de base para estudiar patrones de colocación del jugador.
- Estadística automática de tipos de golpe: el clasificador R(2+1)D-18 etiqueta cada impacto en una de ocho categorías, permitiendo generar recuentos y distribuciones de golpes por jugador y por set.
- Etiquetado semiautomático de vídeo para entrenamiento de modelos: los modelos pueden servir como preetiquetadores de volante y golpes sobre partidos nuevos, reduciendo el coste de anotación manual de futuros conjuntos de datos.
- Investigación académica en visión deportiva: los pesos públicos con métricas sobre partidos no vistos permiten reproducir resultados y comparar variantes del pipeline sin reentrenar desde cero.
- Evaluación de jugadores amateur: el detector mantiene un F1 de 0,917 en partidos amateur, lo que lo hace útil para analizar grabaciones no profesionales con el mismo pipeline que las retransmisiones.
- Material de entrenamiento o análisis de rendimiento en clubes: con vídeo grabado desde detrás de la pista, el pipeline puede alimentar informes de distribución de golpes y zonas de impacto del volante.
- Integración en proyectos de análisis de vídeo con PyTorch: los dos archivos .pt pueden cargarse en el pipeline del repositorio y usarse como bloque de detección y clasificación en una aplicación mayor de análisis deportivo.

## Benchmarks y rendimiento

| Modelo | Tarea | Metricas | Conjunto de evaluacion |
|---|---|---|---|
| `tracknet_best.pt` | Deteccion de volante | F1 0,937 (profesional) / F1 0,917 (amateur) | Partidos no vistos |
| `shot_video_best.pt` | Clasificacion de golpes (8 clases) | Macro-F1 0,746; accuracy 0,787 | Partidos no vistos de ShuttleSet |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan 0,2 GB en total y ambos modelos son de tamaño reducido (R(2+1)D-18 y un detector estilo TrackNetV2), por lo que deberían ejecutarse en GPU de gama media y consumo.
- GPU recomendadas: no se especifican; por el tamaño de los modelos, cualquier GPU compatible con PyTorch con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabida en GPU de consumo: previsiblemente sí en GPUs de consumo actuales (por ejemplo, series RTX), pero el autor no publica requisitos ni mediciones.
- Opciones de despliegue: PyTorch directo mediante el pipeline del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Badminton Rally Analyzer (este) | Deteccion de volante + clasificacion de golpes | 3 fotogramas (detector) y 16 recortes (clasificador) | F1 0,937/0,917 y macro-F1 0,746 | AGPL-3.0 | Pesos en Hugging Face |
| TrackNetV2 original | Deteccion de volante en tennis y badminton | Multiples fotogramas | No disponible en esta informacion | No disponible | Codigo publico (no verificado) |
| Alternativas comerciales de analisis de badminton | Sistemas propietarios de captura y analisis | Video completo | No disponible | Propietaria | Solo como servicio |
| Modelos genericos de clasificacion de acciones (Kinetics) | Clasificacion de acciones en video | Clips de video | No disponible en esta informacion | Variable | Publicos, sin especializacion en badminton |

## Limitaciones y advertencias

- Solo soporta partidos individuales grabados desde detrás de la pista; los dobles y las perspectivas laterales no se probaron.
- La métrica del clasificador de golpes se midió usando tiempos de impacto anotados manualmente; en el pipeline completo, un golpe solo se nombra si antes se detecta correctamente el impacto.
- Los golpes de tipo push/rush y drive son los más débiles del clasificador.
- Riesgo de fallos en la detección cuando el volante aparece pequeño, con mala iluminación o en vídeo amateur de baja calidad; las métricas publicadas son medias y no garantizan el rendimiento en todas las condiciones.
- Sesgos no documentados: el entrenamiento se basa en partidos profesionales asiáticos (NYCU y ShuttleSet) y no hay información sobre sesgos por estilo de juego, género o cámara.
- Licencia AGPL-3.0: se aplica al código y a los pesos; el uso en productos o servicios en red obliga a compartir el código fuente derivado. Los conjuntos de datos de entrenamiento mantienen sus propias condiciones y no se incluyen.
- No se especifican requisitos de hardware, latencia ni throughput en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Alb138/badminton-rally-analyzer
- Repositorio del proyecto: https://github.com/Alb138/badminton-rally-analyzer
- Tablas de resultados: https://github.com/Alb138/badminton-rally-analyzer/tree/main/docs/results
- NYCU Shuttlecock Trajectory Dataset: no disponible
- ShuttleSet: no disponible
