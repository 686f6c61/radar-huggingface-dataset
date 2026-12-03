# kenantabak/yolo26s-electric-standard-license-plate-tr

## Resumen

YOLO26s electric-standard-license-plate-tr es un modelo de deteccion de objetos de dos clases entrenado para distinguir entre matricula electrica (`Electric-plate`) y matricula estandar (`Normal-plate`) en vehiculos turcos. Lo desarrolla el usuario kenantabak sobre la arquitectura YOLO26s de Ultralytics, empleando la plataforma EVREN (infraestructura de entrenamiento con una NVIDIA H200) y publicandolo bajo licencia MIT con pesos en formato PyTorch (`best.pt`) y ONNX (`best.onnx`).

El modelo resuelve una tarea de vision por computador muy concreta: la clasificacion y localizacion de matriculas segun su tipologia (vehiculos electricos frente a convencionales), lo que resulta util en sistemas de gestion de trafico, control de acceso a zonas de bajas emisiones y analitica de flotas. Con un tamano de repositorio de 0,1 GB y unos pesos de 18,47 MB (`.pt`) y 36,29 MB (`.onnx`), es un modelo ligero orientado a inferencia en produccion, con validacion declarada sobre ONNX Runtime en CPU.

La relevancia actual del modelo es limitada pero practica: cubre un nicho especifico del mercado turco con metricas de validacion publicadas (mAP@50 del 94,59 %, mAP@50-95 del 65,94 %) y un pipeline de exportacion a ONNX que facilita el despliegue en entornos sin GPU. No obstante, no se dispone de informacion sobre el volumen del dataset, la composicion de las clases ni el proceso de anotacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se publican pesos FP32 en `.pt` y `.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT (el runtime de Ultralytics YOLO se rige por su propia licencia open source) |
| Formato de pesos | `best.pt` (PyTorch, 18,47 MB) y `best.onnx` (36,29 MB) |
| Entrada | 640x640 |
| Clases | `Electric-plate`, `Normal-plate` |
| Libreria | ultralytics |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s, una variante de la familia YOLO de Ultralytics orientada a deteccion de objetos en tiempo real. Se trata de un detector de una sola etapa con backbone convolucional, neck de agregacion multi-escala y cabeza de prediccion densa, con resolucion de entrada de 640x640. No se dispone de informacion detallada sobre el numero de capas, el numero de parametros ni las innovaciones especificas de la variante "26s" respecto a generaciones anteriores.

El entrenamiento se realizo en la plataforma EVREN sobre una NVIDIA H200, segun indica la model card. No se especifica el numero de imagenes del dataset, la composicion por clase, las tecnicas de aumento de datos ni si se aplicaron procesos de ajuste fino adicionales. El autor declara haber superado un control de calidad interno (`PRODUCTION`) y una verificacion de inferencia en CPU con ONNX Runtime sobre 15 imagenes reales, con 133 detecciones y una mediana de 112,6 ms por imagen.

## Capacidades

- Deteccion de objetos en imagenes con dos clases: matricula electrica y matricula estandar.
- Localizacion mediante cajas delimitadoras (bounding boxes) con puntuaciones de confianza.
- Exportacion a ONNX para inferencia en CPU sin dependencia de GPU.
- Inferencia en tiempo real gracias al tamano reducido del modelo (18,47 MB en `.pt`).
- Integracion con el ecosistema Ultralytics (entrenamiento, validacion, exportacion y despliegue).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision adicional, audio).

## Casos de uso

- Control de acceso a zonas de bajas emisiones: el modelo detecta y clasifica matriculas de vehiculos electricos frente a convencionales, permitiendo decidir automaticamente si un vehiculo puede acceder a un area restringida. Su tamano reducido permite desplegarlo en dispositivos de borde en los accesos.
- Analitica de trafico urbano: procesando flujos de video de camaras de vigilancia, el modelo permite cuantificar la proporcion de vehiculos electricos en una via o franja horaria, informacion util para planificacion de infraestructura de recarga.
- Gestion de flotas: en aparcamientos corporativos o logisticos, el modelo puede clasificar los vehiculos entrantes por tipologia de matricula para asignar plazas de recarga o aplicar tarifas diferenciadas.
- Peajes y tarificacion dinamica: integrado en un pipeline de lectura de matriculas, el modelo aporta la clasificacion electrico/estandar que permite aplicar descuentos o exenciones automaticas.
- Verificacion en inspecciones tecnicas: como paso previo a la lectura OCR de la matricula, el modelo localiza la placa y valida su tipologia, reduciendo falsos positivos en sistemas de reconocimiento.
- Despliegue en dispositivos sin GPU: la version ONNX con inferencia en CPU (mediana de 112,6 ms por imagen en la validacion del autor) permite ejecutar el modelo en mini-PC, Raspberry Pi o servidores sin acelerador, lo que abarata el coste de despliegue en flotas de camaras.
- Investigacion en vision por computador: sirve como punto de partida para fine-tuning sobre datasets propios de matriculas o para comparar el rendimiento de YOLO26s frente a otras variantes en tareas de deteccion de placas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 | 94,59 % |
| mAP@50-95 | 65,94 % |
| Precision | 90,29 % |
| Recall (sensibilidad) | 95,31 % |
| F1 | 92,72 % |
| Resolucion de entrada | 640x640 |
| Validacion ONNX Runtime CPU | 15/15 imagenes, 133 detecciones, mediana 112,6 ms |

No se han publicado resultados comparativos frente a otros modelos de deteccion de matriculas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos (18,47 MB en `.pt`, 36,29 MB en `.onnx`), la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. El autor entreno en una NVIDIA H200, pero para inferencia no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime (CPU o GPU), TensorRT (previa exportacion), OpenVINO (previa exportacion), y en general cualquier runtime que soporte el grafo ONNX.
- Latencia y throughput: la model card reporta una mediana de 112,6 ms por imagen en CPU con ONNX Runtime sobre 15 imagenes. No se documenta throughput en GPU ni latencia en otros backends.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s electric-standard-license-plate-tr | no disponible | 640x640 | 2 (matricula electrica / estandar) | MIT | Hugging Face |
| YOLOv8n / YOLOv8s (Ultralytics, generico) | ~3,2 M / ~11,2 M | 640x640 | 80 (COCO) | AGPL-3.0 / comercial | Hugging Face, GitHub |
| Modelos de deteccion de matriculas genericos (p. ej. variantes YOLOv5/v8 fine-tuneadas) | variable | 640x640 | 1 (matricula) | variable | Hugging Face, Roboflow |

No se dispone de datos de rendimiento comparables de otros modelos especificos de clasificacion electrico/estandar en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente con matriculas turcas; su rendimiento en matriculas de otros paises o formatos no esta documentado y probablemente sea deficiente.
- Solo distingue dos clases (`Electric-plate` y `Normal-plate`); no realiza OCR ni lectura de caracteres.
- No se documenta el tamano ni la composicion del dataset de entrenamiento, por lo que no es posible evaluar el riesgo de sesgo geografico, de iluminacion, de angulo de camara o de condiciones meteorologicas.
- Riesgo de alucinacion inherente a los detectores: puede producir falsos positivos en objetos con forma similar a una matricula (senales, pegatinas, reflejos) y falsos negativos en placas parcialmente ocultas o degradadas.
- La validacion ONNX en CPU se realizo sobre solo 15 imagenes, una muestra muy reducida para garantizar robustez en produccion.
- La licencia del modelo es MIT, pero el runtime de Ultralytics YOLO tiene su propia licencia (AGPL-3.0 para la version open source), lo que puede condicionar el uso comercial del pipeline completo; es necesario revisar los terminos de Ultralytics antes de desplegar en produccion.
- El modelo fue creado y actualizado el 30 de noviembre de 2026, con solo 85 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por parte de la comunidad.
- No se documentan procesos de calibracion de confianza ni umbrales recomendados para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-electric-standard-license-plate-tr
- Dataset asociado: https://huggingface.co/datasets/kenantabak/evren-electric-standard-license-plate-2class-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/elektrikli-ve-standart-arac-plakasi-siniflandirma-tespiti
- GitHub del autor: https://github.com/kenantabak
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
