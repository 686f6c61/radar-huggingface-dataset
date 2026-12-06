# Has1tas/yolo26s-aerial-uav

## Resumen

YOLO26s aerial UAV es un detector de objetos basado en la arquitectura YOLO26s de Ultralytics, especializado en imágenes aéreas capturadas desde drones. Lo desarrolla el usuario Has1tas y fue entrenado para la competición TEKNOFEST 2026 Aviation AI, tarea 1. El modelo detecta cuatro clases: vehículos, personas y dos tipos de zonas de aterrizaje marcadas (UAP, aparcamiento de coches voladores, y UAI, zona de aterrizaje de ambulancias voladoras).

El modelo se distribuye como un checkpoint de aproximadamente 20,5 MB en formato `.pt` (PyTorch serializado), compatible con la librería Ultralytics. Trabaja a una resolución de entrada de 1280 píxeles, que coincide con la resolución de entrenamiento. Su caso de uso principal es la inspección y monitorización de escenas aéreas, con un proyecto complementario que añade estimación de movimiento de vehículos y evaluación de la idoneidad de zonas de aterrizaje mediante reglas de procesamiento de imagen.

La relevancia de este modelo radica en su especialización vertical: en lugar de un detector genérico, ofrece clases adaptadas a un dominio concreto (logística con drones, competiciones de aviación no tripulada) y una integración práctica con un pipeline de demostración que incluye interfaz web local, procesamiento de vídeo y exportación de resultados en CSV. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de una etapa, tres escalas de detección con strides 8, 16 y 32) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (se distribuye checkpoint `.pt`; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de salida en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch serializado, Ultralytics) |
| Resolución de inferencia | 1280 px (`imgsz=1280`) |
| Clases | 4: Vehicle (Car), Person (Human), UAP, UAI |
| Tamaño del checkpoint | ~20,5 MB |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26s de Ultralytics, una arquitectura de detección de objetos de una etapa. Según la información extraída del checkpoint, el modelo inspeccionado presenta tres escalas de detección con strides 8, 16 y 32, y no incluye una salida P2 con stride 4, a pesar de que el nombre del run (`s_p2_1280_A`) contenga la etiqueta `p2`. El YAML embebido identifica `yolo26s.yaml` con escala `s`. El run name es una etiqueta heredada y el modelo se publica como YOLO26s.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica), la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplica a detección de objetos). La model card indica explícitamente que no se realizó entrenamiento ni evaluación independiente para la elaboración de la ficha, y que los datos de arquitectura se extrajeron únicamente de `checkpoint_info.json` mediante `torch.load`. El modelo fue entrenado a resolución 1280, lo que condiciona la inferencia. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal (no aplican a este tipo de modelo).

## Capacidades

- Detección de objetos en imágenes aéreas: dibuja cajas delimitadoras alrededor de cuatro clases (Vehicle, Person, UAP, UAI).
- Procesamiento de imágenes individuales, secuencias de imágenes consecutivas y vídeo corto (hasta 600 fotogramas en el pipeline complementario).
- Estimación de movimiento de vehículos (estacionario o en movimiento) mediante comparación de fotogramas consecutivos, implementada en el pipeline complementario, no en el modelo.
- Evaluación de idoneidad de zonas de aterrizaje (UAP/UAI) mediante reglas de procesamiento de imagen (bordes visibles y solapamiento de obstáculos), también en el pipeline complementario.
- Exportación de resultados a CSV con códigos de estado por objeto.
- Ejecución en CPU sin necesidad de GPU (con latencia mayor).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; es exclusivamente un modelo de visión para detección.

## Casos de uso

- Inspección de aparcamientos y zonas de aterrizaje para drones: el modelo detecta las marcas UAP y UAI en imágenes aéreas, y el pipeline complementario evalúa si la zona parece despejada, útil para planificación de aterrizajes en entornos controlados.
- Monitorización de tráfico en recintos: detección de vehículos y personas en imágenes de drones para conteo y localización, con estimación de movimiento entre fotogramas consecutivos.
- Análisis de vídeo aéreo de corta duración: el pipeline admite hasta 600 fotogramas por vídeo, permitiendo revisar secuencias de un dron y exportar detecciones a CSV para análisis posterior.
- Prototipado rápido de pipelines de visión aérea: la integración con Ultralytics y la descarga directa desde Hugging Face facilitan incorporar el detector en scripts Python con pocas líneas de código.
- Demostración educativa o de competición: reproduce el flujo de la tarea 1 de TEKNOFEST 2026 Aviation AI, sirviendo como referencia para equipos que aborden problemas similares.
- Verificación de presencia de personas en zonas restringidas: detección de la clase Person en imágenes aéreas para alertar sobre intrusión en áreas marcadas.
- Automatización de informes de inspección: la salida CSV con códigos de estado (movimiento, idoneidad de aterrizaje) puede alimentar hojas de cálculo o sistemas de reporting para revisiones periódicas de recintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como mAP, precisión, recall ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es de ~20,5 MB, por lo que la huella de memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño del modelo y la resolución de 1280 px, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; no se documentan requisitos para A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte CUDA y memoria suficiente para inferencia a 1280 px; no se indica un mínimo concreto.
- Opciones de despliegue: Ultralytics (`YOLO(path).predict(...)`), con soporte de `device="cpu"` o CUDA. El pipeline complementario ofrece una interfaz web local en `http://127.0.0.1:7860`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card advierte que el procesamiento en CPU "puede tardar un rato" y que el vídeo está limitado a 600 fotogramas y las peticiones de imagen a 100 imágenes.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s aerial UAV (Has1tas) | YOLO26s | 4 (Vehicle, Person, UAP, UAI) | 1280 | AGPL-3.0 | Hugging Face |
| YOLOv8 / YOLO11 (Ultralytics, genéricos) | YOLO | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics / Hugging Face |
| Detectores aéreos especializados (p. ej. VisDrone) | YOLO / Faster R-CNN | variable | variable | variable | Hugging Face / papers |

No se dispone de datos de rendimiento comparativo (mAP, latencia) en la información proporcionada, por lo que la comparación se limita a características estructurales. Los modelos genéricos de Ultralytics ofrecen 80 clases COCO pero no incluyen las clases específicas UAP/UAI; los detectores especializados en datasets aéreos como VisDrone no están documentados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado para una competición concreta, puede tener sesgos hacia las condiciones de imagen de ese dataset (iluminación, altitud, tipo de dron).
- Riesgo de alucinación: como todo detector, puede producir falsos positivos y falsos negativos; no se han publicado métricas de precisión o recall.
- Limitaciones de contexto o idioma: no aplica contexto textual; las etiquetas de salida están en inglés y el modelo no procesa texto.
- Restricciones de licencia: AGPL-3.0 implica obligaciones de copyleft para uso en red y distribución; el uso comercial requiere revisar el cumplimiento de la licencia.
- Caveat importante: la model card advierte que la idoneidad de aterrizaje es una estimación basada en imagen, no una prueba de que el aterrizaje real sea seguro. Un solo fotograma no puede establecer movimiento; los objetos nuevos o no emparejados se marcan como estacionarios.
- Inconsistencia de IDs: el checkpoint almacena los IDs de las clases de aterrizaje en orden distinto al del pipeline complementario (UAI=2 y UAP=3 en el checkpoint; UAP=2 y UAI=3 en la salida del pipeline). Es necesario mapear por nombre para evitar confusiones.
- El pipeline complementario limita vídeos a 600 fotogramas e imágenes a 100 por petición, y el vídeo de salida no tiene audio.
- No se realizó entrenamiento ni evaluación independiente para la model card; los datos de arquitectura provienen únicamente del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Has1tas/yolo26s-aerial-uav
- Pesos del modelo (enlace citado en la model card): https://huggingface.co/1at33/yolo26s-aerial-uav
- Repositorio del pipeline y demo: https://github.com/hasbitas/aerial-detection-pipeline
- README del proyecto (solución de problemas): https://github.com/hasbitas/aerial-detection-pipeline#troubleshooting
- Python: https://www.python.org/downloads/
