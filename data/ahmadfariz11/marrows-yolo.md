# ahmadfariz11/marrows-yolo

## Resumen

MARROWS-YOLO es un modelo de detección de objetos basado en la familia YOLO, entrenado para la detección de estructuras celulares en imágenes de microscopía de médula ósea. Forma parte del proyecto MARROWS (Medical AI Recognition and Results Optimization With YOLO System), un sistema de extremo a extremo que combina un backend de inferencia con FastAPI y una interfaz clínica en SvelteKit. El autor es Ahmad Fariz, y los pesos se distribuyen en formato PyTorch (`best.pt`) bajo licencia MIT.

El modelo resuelve una tarea de visión por computador aplicada al ámbito médico: localizar y clasificar células en frotis de médula ósea para asistir en el análisis hematológico. Se publica como pesos ya entrenados listos para usar con la librería Ultralytics, lo que reduce la barrera de entrada para integrarlo en pipelines de inferencia existentes.

La información pública disponible es escasa: el repositorio de Hugging Face ocupa 0,0 GB, no registra descargas ni interacciones, y la model card no detalla arquitectura exacta, número de parámetros, dataset de entrenamiento ni métricas de rendimiento. Por tanto, varios campos de esta ficha se marcan como "no disponible", y la evaluación debe hacerse con cautela hasta que el autor publique documentación técnica adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics; variante concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `best.pt`) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`) |
| Pipeline | object-detection |
| Tarea | Detección de objetos en microscopía de médula ósea |
| Framework de inferencia | Ultralytics (`ultralytics.YOLO`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO, una arquitectura de detección de objetos de una sola etapa (single-stage) que predice cajas delimitadoras y clases directamente sobre la imagen en una única pasada de la red. La model card no especifica la variante concreta (YOLOv5, YOLOv8, YOLO11 u otra), ni el número de parámetros, ni la resolución de entrada. El uso documentado con `ultralytics.YOLO("best.pt")` sugiere compatibilidad con el ecosistema Ultralytics, que habitualmente emplea una backbone de tipo CSPDarknet o similar con cuello PAN-FPN y cabezas de detección desacopladas.

No se dispone de información sobre el dataset de entrenamiento: no se indica el número de imágenes, la procedencia de las muestras de médula ósea, las clases detectadas, el proceso de anotación ni si se aplicaron técnicas de aumento de datos o validación cruzada. Tampoco se documenta si hubo ajuste fino desde un checkpoint preentrenado en COCO u otro corpus, ni métricas de validación. Esta ausencia de trazabilidad es una limitación importante para evaluar la calidad y la generalización del modelo en entornos clínicos.

## Capacidades

- Detección de objetos en imágenes de microscopía de médula ósea (cajas delimitadoras y etiquetas de clase).
- Inferencia mediante la API de Ultralytics con un umbral de confianza configurable (`conf=0.25` en el ejemplo de la model card).
- Visualización de resultados con `results[0].show()`.
- Integración en pipelines de Python para procesamiento por lotes de imágenes.
- Compatible con el backend FastAPI y la interfaz SvelteKit del proyecto MARROWS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión, no de lenguaje).
- No se documentan capacidades especiales como segmentación, clasificación de instancias o detección con tracking.

## Casos de uso

- **Análisis asistido de frotis de médula ósea**: el modelo puede procesar imágenes de microscopía y devolver cajas delimitadoras sobre estructuras celulares, sirviendo como primera pasada para que un hematólogo revise y confirme. Es adecuado porque está entrenado específicamente en este dominio y se integra con Ultralytics en pocas líneas de código.
- **Precribado en laboratorios de hematología**: en un flujo de alta carga, el modelo puede priorizar muestras con detecciones anómalas para revisión manual, reduciendo el tiempo de triaje. La licencia MIT permite desplegarlo en infraestructura propia sin restricciones comerciales.
- **Integración en el sistema MARROWS**: el backend FastAPI del proyecto puede cargar `best.pt` y exponer un endpoint de inferencia que la interfaz SvelteKit consuma para mostrar detecciones al clínico. El modelo está pensado como componente de este sistema de extremo a extremo.
- **Investigación en visión médica**: sirve como baseline o punto de partida para experimentos de detección celular, fine-tuning con datasets propios o comparación de arquitecturas YOLO en el dominio hematológico.
- **Generación de datasets anotados asistida**: las detecciones del modelo pueden usarse como preanotaciones para acelerar el etiquetado manual de nuevas imágenes de médula ósea, con revisión humana posterior.
- **Prototipado rápido de demos clínicas**: gracias a la API de Ultralytics y a la licencia permisiva, es viable montar una demo funcional en horas para validar un caso de uso antes de invertir en un modelo más robusto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como mAP, precisión, recall, F1 ni matrices de confusión, ni comparaciones con otros detectores en el dominio de médula ósea.

## Requisitos de hardware

- **VRAM estimada**: no disponible con precisión al desconocerse la variante YOLO y el número de parámetros. Como referencia orientativa de la familia YOLO, las variantes nano/small suelen requerir menos de 2 GB en FP16, mientras que las variantes medium/large pueden situarse entre 4 y 8 GB; estas cifras son estimaciones genéricas y no datos del modelo.
- **GPU recomendadas**: no especificadas por el autor. Para inferencia en producción, una GPU con al menos 8 GB de VRAM (RTX 3070/4060 o superior) es un punto de partida razonable para variantes pequeñas; para lotes grandes o variantes mayores, A100 o H100.
- **Consumer GPU**: probablemente sí para variantes ligeras, pero no confirmado por el autor.
- **Opciones de despliegue**: Ultralytics (Python), exportación a ONNX/TensorRT/OpenVINO según el soporte estándar de Ultralytics (no confirmado en la model card), integración con FastAPI en el backend del proyecto MARROWS.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: se desconocen la variante YOLO, el número de parámetros y las métricas del modelo. Como referencia cualitativa de la familia:

| Modelo | Tarea | Licencia | Disponibilidad | Métricas publicadas |
|---|---|---|---|---|
| MARROWS-YOLO | Detección en médula ósea | MIT | Hugging Face (0 descargas) | no disponible |
| YOLOv8 (Ultralytics) | Detección general | AGPL-3.0 | GitHub / Ultralytics | mAP en COCO publicada |
| YOLO11 (Ultralytics) | Detección general | AGPL-3.0 | GitHub / Ultralytics | mAP en COCO publicada |
| Detectores médicos especializados | Detección celular | variable | variable | variable |

La comparación directa con alternativas especializadas en médula ósea no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Ausencia de documentación técnica**: no se especifican arquitectura exacta, parámetros, dataset, clases ni métricas, lo que impide evaluar la calidad y la generalización del modelo.
- **Riesgo de sesgo de dominio**: al desconocerse la procedencia de las imágenes de entrenamiento (microscopio, tinción, población), el modelo puede no generalizar a muestras de otros laboratorios o protocolos de tinción.
- **Riesgo de alucinación en detección**: como cualquier detector, puede producir falsos positivos y falsos negativos; en contexto clínico esto es crítico y exige revisión humana obligatoria.
- **Uso clínico no validado**: no hay evidencia de validación regulatoria ni estudios clínicos; no debe usarse como herramienta diagnóstica autónoma.
- **Licencia MIT**: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar posibles dependencias de Ultralytics (cuya licencia AGPL-3.0 puede afectar al despliegue si se usa su código).
- **Repositorio sin actividad**: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento.
- **Formato de pesos único**: solo se distribuye `best.pt`; no hay versiones ONNX, TensorRT ni cuantizadas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/ahmadfariz11/marrows-yolo
- Portfolio del autor: https://ahmedamedfz.github.io
- Código fuente full-stack del proyecto MARROWS: https://github.com/ahmedamedfz/marrows-ai
- LinkedIn del autor: https://www.linkedin.com/in/ahmad-fariz-113000128/
