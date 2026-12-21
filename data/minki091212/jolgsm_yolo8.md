# minki091212/JolGSM_YOLO8

## Resumen

JolGSM_YOLO8 es un modelo de deteccion de objetos basado en YOLOv8n (Ultralytics), afinado por el usuario minki091212 para la deteccion de somnolencia y distraccion en el contexto de un asistente de estudio llamado JolGSM. Detecta a nivel de fotograma el estado abierto o cerrado de ojos y boca, la cara y objetos como el telefono movil o un cigarrillo, y la decision final de evento de somnolencia o distraccion se delega a reglas temporales (PERCLOS, duraciones) aplicadas sobre las detecciones.

El modelo parte de los pesos preentrenados en COCO (`yolov8n.pt`) y se ha afinado sobre etiquetas de bounding box derivadas del conjunto de datos de AI Hub sobre estado del conductor para la prevencion de accidentes por somnolencia. La arquitectura es una red neuronal convolucional de deteccion de un solo paso con aproximadamente 3,2 millones de parametros y entrada de 640 px, lo que lo hace muy ligero para inferencia en tiempo real en CPU o GPU de gama baja.

Su relevancia practica radica en que ofrece un detector compacto y listo para usar en pipelines de vision por computador orientados a monitorizacion de atencion (estudio, conduccion), con pesos en formato PyTorch (`.pt`) consumibles directamente mediante la libreria `ultralytics`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repositorio figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (CNN de deteccion de un solo paso, Ultralytics) |
| Parametros totales | Aproximadamente 3,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Coreano (etiqueta `ko` en la model card; las clases son identificadores en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, archivo `best.pt`) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, la variante nano de la familia YOLOv8 de Ultralytics, una red convolucional de deteccion de objetos en una sola etapa con backbone, cuello y cabeza de deteccion acoplados. Se parte de los pesos preentrenados en COCO (`yolov8n.pt`) y se realiza un afinado supervisado sobre un conjunto de datos propio con 7 clases: `face`, `eye_open`, `eye_closed`, `mouth_open`, `mouth_closed`, `phone` y `cigar`.

Los datos de entrenamiento provienen del conjunto de AI Hub "informacion de video del estado del conductor para la prevencion de la somnolencia al volante", cuyas etiquetas de bounding box por parte del cuerpo se convirtieron a formato YOLO. El reparto es de 286.918 imagenes de entrenamiento y 36.077 de validacion, dividido por persona para evitar fuga de identidad entre conjuntos. Las etiquetas `Leye`/`Reye` se unificaron en `eye_open`/`eye_closed` segun el valor `Opened`, y `Mouth` en `mouth_open`/`mouth_closed`; se descartaron los objetos con `isVisible` falso. El entrenamiento se detuvo de forma temprana en la epoca 18 de 20. La augmentation de color se desactivo (`hsv_h=0`, `hsv_s=0`) porque las imagenes de origen son de infrarrojo cercano en escala de grises.

## Capacidades

- Deteccion de objetos por fotograma con 7 clases: cara, ojo abierto, ojo cerrado, boca abierta, boca cerrada, telefono movil y cigarrillo.
- Deteccion de estado ocular (abierto/cerrado) y estado bucal (abierto/cerrado), pensada para alimentar reglas temporales como PERCLOS o duraciones de cierre.
- Deteccion de objetos distractores como el telefono movil en el encuadre.
- Inferencia en tiempo real gracias al tamano reducido (3,2 M de parametros, entrada de 640 px).
- Integracion directa con la libreria `ultralytics` mediante `YOLO(weights).predict(...)`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni capacidades de agente; es exclusivamente un detector de objetos.

## Casos de uso

- Monitorizacion de atencion en sesiones de estudio: el modelo detecta en cada fotograma el estado de ojos y boca y la presencia de telefono; un modulo externo aplica reglas temporales (PERCLOS, cierres prolongados, apertura de boca sostenida) para disparar alertas de somnolencia o distraccion.
- Deteccion de somnolencia en conduccion (entorno de origen): las clases `eye_closed`, `mouth_open` y `cigar` estan alineadas con el dominio de conductores en cabina con camara de infrarrojo cercano, por lo que el modelo es directamente aplicable a sistemas de alerta en vehiculo.
- Sistemas de alerta en puestos de trabajo o vigilancia: al ser un modelo nano con 3,2 M de parametros, puede ejecutarse en dispositivos de borde (Raspberry Pi, Jetson, mini-PC) para procesar video en tiempo real sin GPU dedicada.
- Preprocesado para analitica de comportamiento: las detecciones por fotograma pueden registrarse y agregarse en series temporales para calcular metricas de atencion, tasa de parpadeo o frecuencia de distracciones por sesion.
- Filtro previo en pipelines de vision: usar el detector como etapa rapida para recortar regiones de interes (cara, ojos, boca) que alimenten modelos mas pesados de reconocimiento o clasificacion.
- Prototipado academico de deteccion de fatiga: el modelo sirve como linea base reproducible con pesos publicos y metricas por clase documentadas, util para comparar tecnicas de post-procesado temporal.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion de 36.077 imagenes (20 epocas, parada temprana en la 18). Las metricas no estan verificadas (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP50 | 0,953 |
| mAP50-95 | 0,642 |
| Precision | 0,936 |
| Recall | 0,921 |

Rendimiento por clase:

| Clase | Precision | Recall | mAP50 |
|---|---|---|---|
| face | 0,999 | 1,000 | 0,995 |
| eye_open | 0,965 | 0,972 | 0,987 |
| eye_closed | 0,889 | 0,863 | 0,925 |
| mouth_open | 0,943 | 0,880 | 0,941 |
| mouth_closed | 0,955 | 0,990 | 0,981 |
| phone | 0,947 | 0,931 | 0,965 |
| cigar | 0,851 | 0,809 | 0,874 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con aproximadamente 3,2 M de parametros y entrada de 640 px, el modelo cabe holgadamente en menos de 1 GB de VRAM en precision FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o GPU de datacenter (A100, H100) para lotes grandes; tambien es viable en CPU para video a baja tasa de fotogramas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM; tambien en aceleradores de borde como Jetson o Raspberry Pi con NPU/CPU.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO u otros formatos soportados por Ultralytics; descarga de pesos mediante `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JolGSM_YOLO8 | ~3,2 M | No aplica | mAP50 0,953 / mAP50-95 0,642 (validacion propia) | AGPL-3.0 | Hugging Face (0 descargas) |
| YOLOv8n (COCO, Ultralytics) | ~3,2 M | No aplica | No disponible en la informacion | AGPL-3.0 | Ultralytics / GitHub |
| Alternativas de deteccion de fatiga | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros detectores de somnolencia en la informacion proporcionada; el unico punto de referencia documentado es el modelo base YOLOv8n, del que JolGSM_YOLO8 hereda arquitectura y licencia.

## Limitaciones y advertencias

- Diferencia de dominio: los datos de entrenamiento son video en infrarrojo cercano (escala de grises) de conductores en cabina; en entornos de escritorio con webcam a color el rendimiento puede ser inferior a las metricas reportadas. Convertir la entrada a escala de grises puede mejorar los resultados.
- `eye_closed` es una clase de objeto pequeno con frontera ambigua en ojos entreabiertos, y presenta mas falsos positivos que el resto; no se recomienda decidir somnolencia con un solo fotograma, sino combinarla con reglas temporales.
- La clase `cigar` proviene del conjunto de datos de conduccion y apenas se usa en entornos de estudio.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en condiciones de iluminacion, oclusion o angulos distintos a los de entrenamiento.
- Licencia AGPL-3.0 heredada de Ultralytics YOLOv8: el uso comercial en productos distribuidos o como servicio en red puede obligar a liberar el codigo fuente; conviene revisar las condiciones de la licencia Ultralytics antes de desplegar en produccion.
- El conjunto de datos original de AI Hub no se incluye en el repositorio y su uso se rige por los terminos de AI Hub.
- El repositorio figura con 0 descargas y 0 likes, y las metricas declaradas no estan verificadas; no hay evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/minki091212/JolGSM_YOLO8
- Codigo fuente (JolGSM/ai_dp, carpeta `detection-ai/`): https://github.com/JolGSM/ai_dp
- Modelo base: Ultralytics/YOLOv8 (https://huggingface.co/Ultralytics/YOLOv8)
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
