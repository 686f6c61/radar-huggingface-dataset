# manako/Detect-room-dirtiness-detection-winner

## Resumen

Detect-room-dirtiness-detection-winner es un modelo de deteccion de objetos publicado por el usuario manako en Hugging Face, derivado de un repositorio ganador de un proceso de mineria en una subred (identificador interno `winner`) y convertido en elemento de libreria mediante un puente de publicacion. El modelo detecta cinco clases de suciedad y objetos relacionados con la limpieza de interiores: derrames de liquido, papeleras, basura, moho y manchas. Su formato de despliegue es ONNX y el tipo de modelo de ejecucion es ultralytics-yolo.

El modelo resuelve una tarea concreta de vision por computador: la inspeccion visual automatizada de habitaciones para evaluar su nivel de suciedad. Es relevante para pipelines de robotica de limpieza, auditoria de calidad en hosteleria y mantenimiento de instalaciones, donde se necesita deteccion en tiempo real sobre imagenes o video.

El repositorio pesa 0,3 GB y el artefacto de pesos ocupa aproximadamente 9,9 MB, lo que indica un modelo YOLO de escala pequena o nano. No se dispone de informacion sobre la arquitectura interna exacta, el dataset de entrenamiento ni la licencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (ultralytics-yolo), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Tamano del artefacto | ~9,9 MB |
| Tamano del repositorio | 0,3 GB |
| Clases detectadas | liquid spillage, bin, litter, mould, stain |
| Tipo de elemento | detect |
| mAP50 registrado | 0,6956 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un detector de objetos de la familia YOLO, segun la etiqueta `model:ultralytics-yolo`, exportado a formato ONNX para inferencia. El tamano del artefacto (9,9 MB) sugiere una variante compacta de la familia (comparable a escalas nano o small), aunque no se especifica la version concreta de YOLO ni el numero de parametros.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, la composicion de clases, el numero de epocas ni si se aplicaron tecnicas de aumento de datos o ajuste fino. La model card indica que el modelo proviene de un repositorio ganador (`Targaryen101/aurora_fd87103fd`) seleccionado en un proceso de benchmark de tipo `synthetic_fixed`, con una puntuacion de rendimiento mAP50 de 0,6956 y un valor E de 0,0703. No se detalla la innovacion tecnica ni el proceso de seleccion mas alla de la metadata del puente de publicacion.

## Capacidades

- Deteccion de objetos en imagenes con cinco clases: derrames de liquido, papeleras, basura, moho y manchas.
- Inferencia en formato ONNX, apta para despliegue en entornos con runtime ONNX (ONNX Runtime, TensorRT, etc.).
- Deteccion en tiempo real orientada a inspeccion visual de interiores.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (no aplica a un detector visual).
- No se documenta modo thinking, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Robotica de limpieza automatizada: el detector identifica derrames y manchas en el suelo para que un robot de limpieza priorice zonas y seleccione el modo de fregado adecuado, aprovechando la inferencia ONNX de baja latencia.
- Auditoria de calidad en hosteleria: inspeccion de habitaciones de hotel o mesas de restaurante mediante captura de imagen para detectar basura o manchas antes de dar el servicio por valido.
- Mantenimiento de instalaciones: revision periodica de almacenes, oficinas o areas comunes para detectar acumulacion de basura o presencia de moho en paredes y superficies.
- Gestion de residuos: localizacion de papeleras y deteccion de basura fuera de su contenedor para planificar rutas de recogida o alertar a personal de limpieza.
- Control de higiene en industria alimentaria: deteccion de manchas y moho en superficies como senal temprana de incidencias sanitarias, integrada en un pipeline de vision con camaras fijas.
- Monitorizacion en edificios inteligentes: procesamiento de imagenes de camaras de vigilancia para generar alertas automaticas cuando se detecta suciedad o derrames en zonas comunes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP50 (benchmark sintetico fijo) | 0,6956 |
| E (score del proceso de seleccion) | 0,0703 |
| Tipo de benchmark | synthetic_fixed |
| Fecha del ultimo benchmark | 2026-12-11 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un detector de objetos. No se dispone de comparacion con otros detectores en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el artefacto ONNX de 9,9 MB en precision original; el consumo depende del tamano de entrada y del runtime.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime o TensorRT; para produccion, NVIDIA T4, L4, A10 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime, TensorRT, OpenVINO, o conversion a otros formatos; no se documenta soporte nativo para vLLM, llama.cpp ni Ollama (no aplican a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detect-room-dirtiness-detection-winner | no disponible (artefacto ~9,9 MB) | no aplica | 0,6956 | no disponible | Hugging Face (ONNX) |
| YOLOv8n (referencia generica) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| YOLOv5s (referencia generica) | no disponible | no aplica | no disponible | GPL-3.0 | Ultralytics |

No se dispone de datos de rendimiento de los modelos de referencia en las cinco clases especificas de este modelo, por lo que la comparacion cuantitativa no es posible. La comparativa se limita a la disponibilidad y el formato.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que el uso comercial queda sin garantias legales hasta confirmacion del autor.
- El modelo proviene de un proceso de mineria en subred con benchmark sintetico; el rendimiento en escenarios reales puede diferir del mAP50 registrado.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos de dominio, iluminacion o composicion de clases.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminacion, oclusion o angulos no representados en el entrenamiento.
- Solo detecta cinco clases; no cubre otras categorias de suciedad o desorden.
- No hay informacion sobre calibracion de umbrales de confianza ni sobre el preprocesado esperado de las imagenes.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- No se documentan limitaciones de idioma (no aplica), pero si de dominio: el modelo esta especializado en interiores.

## Enlaces

- Hugging Face: https://huggingface.co/manako/Detect-room-dirtiness-detection-winner
- Repositorio ganador de origen: Targaryen101/aurora_fd87103fd (revision ebbfe999d282e3c2e56c99a3a4cc1227df20b0bc)
- Puente de publicacion: 5cad999e904319e33944e83e7bc28ea6c1e7b14d
- Manifiesto de elemento: manako/Detect-room-dirtiness-detection
- Ultralytics (framework de referencia): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
