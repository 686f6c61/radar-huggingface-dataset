# delvek/versalit-epi-2

## Resumen

Versalit EPI-2 es un detector de objetos especializado en equipos de protección individual (EPI) para manos, ojos y pies: guantes, gafas de protección y botas, además de sus correspondientes clases negativas (sin guante, sin gafas, sin bota). Lo desarrolla Delvek de Sousa bajo el paraguas de Versalit, y es el segundo modelo de una serie abierta que complementa a Versalit EPI-1, centrado en casco y chaleco. El modelo aborda un hueco concreto en la detección abierta de EPI: la mayoría de detectores verifican el casco, pero los accidentes graves más frecuentes afectan a manos, ojos y pies, y apenas existen modelos abiertos con documentación en portugués que cubran estas categorías.

Técnicamente es un fine-tuning de RF-DETR en su variante Small, entrenado a resolución 512 sobre el dataset BIDJOE/ppe-14classes (28.821 imágenes en formato YOLO, procedentes de Roboflow Universe), remapeado de 14 a 6 clases. Se distribuye como un único fichero ONNX en FP32 de aproximadamente 114 MB, con licencia Apache-2.0, lo que permite uso comercial, modificación y redistribución sin restricciones adicionales.

Su relevancia práctica está en el enfoque de doble señal: no solo detecta la presencia del EPI, sino también la ausencia (mano sin guante, rostro sin gafas, pie sin bota), lo que habilita alertas directas en sistemas de videovigilancia de seguridad laboral. Las métricas publicadas son modestas (mAP50 de 0,599), por lo que debe entenderse como una base abierta para fine-tuning con imágenes propias más que como un sistema listo para certificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (variante Small), transformer de detección de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 512 px) |
| Tipos de cuantizacion | FP32 (único formato publicado); cuantización INT8 posible vía exportación ONNX propia, no documentada por el autor |
| Idiomas soportados | portugués (documentación y etiquetas de clase) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero `epi-2.onnx`, ~114 MB) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR, un detector de objetos basado en transformer con licencia Apache-2.0, en su variante Small y a resolución de entrada de 512 píxeles. Se trata de un fine-tuning sobre el dataset BIDJOE/ppe-14classes, compuesto por 28.821 imágenes en formato YOLO provenientes de Roboflow Universe (conjunto "PPEs", licencia CC BY), que el autor remapea de 14 clases originales a 6 clases finales centradas en manos, ojos y pies. El pipeline de entrenamiento es reproducible y está documentado en el repositorio: descarga del dataset, conversión de YOLO a COCO con remapeo de clases, entrenamiento (`train.py --size small --epochs 16`) y exportación a ONNX.

El entrenamiento se realizó en una RTX 3060 de 12 GB. El autor indica que el checkpoint final se seleccionó en la época 2 por mejor mAP50:95 en EMA, y que las épocas posteriores empezaron a degradarse, atribuyéndolo a la presencia de objetos pequeños (guantes y gafas en fotogramas completos). Las imágenes del dataset se redimensionaron a 416 px, un detalle relevante porque limita la resolución efectiva de los objetos pequeños en inferencia. No se documenta uso de RLHF, DPO ni técnicas de destilación; es un fine-tuning supervisado convencional sobre un backbone preentrenado.

## Capacidades

- Detección de objetos en imágenes estáticas y en vídeo (el repositorio incluye `infer.py` con soporte para ambos modos).
- Seis clases de salida: `luva`, `óculos`, `bota` (EPI presente) y `sem_luva`, `sem_oculos`, `sem_bota` (EPI ausente).
- Detección de ausencia de EPI como clase positiva, lo que permite generar alertas sin lógica post-hoc adicional.
- Etiquetado visual con código de color en la demo: verde para EPI presente, rojo para EPI ausente.
- Ejecución sobre ONNX Runtime, sin dependencia de frameworks de deep learning pesados en producción.
- Capacidades multilingües: no aplica; el modelo es puramente visual y su documentación está en portugués.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking; no es un modelo de lenguaje.
- No dispone de visión general más allá de las seis clases entrenadas: no describe escenas ni reconoce otros objetos.

## Casos de uso

- Monitorización de línea de producción en fábrica: el modelo se integra en un pipeline de vídeo que procesa fotogramas de cámaras fijas y emite alertas cuando detecta `sem_luva`, `sem_oculos` o `sem_bota` en operarios. La doble señal (presencia y ausencia) evita tener que construir lógica de negación sobre detecciones positivas.
- Control de acceso a zonas de riesgo: en la entrada de un área con requisitos de EPI, el sistema captura una imagen del trabajador y verifica las tres categorías antes de permitir el paso, registrando la incidencia si falta alguna protección.
- Auditoría de cumplimiento con revisión humana: el detector preetiqueta fotogramas de archivo para que un responsable de prevención revise solo los casos marcados como ausencia, reduciendo el volumen de inspección manual.
- Análisis de vídeo retrospectivo: procesamiento por lotes de grabaciones para cuantificar la tasa de cumplimiento por turno, zona o tarea, usando las detecciones por fotograma como serie temporal.
- Base para fine-tuning con datos propios: al ser Apache-2.0 y estar en ONNX, un equipo puede partir de este checkpoint y reentrenar con fotografías de su planta concreta (iluminación, EPI sucio, ángulos específicos) para adaptar el modelo a su entorno real.
- Prototipado rápido en edge: el tamaño de ~114 MB en FP32 permite desplegar en dispositivos con recursos limitados (Jetson, mini-PC con GPU integrada) usando ONNX Runtime, sin necesidad de servidores GPU dedicados.
- Integración en sistemas de gestión de seguridad: las detecciones se pueden publicar como eventos en un bus de mensajes y alimentar dashboards de cumplimiento o sistemas de tickets de prevención.

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas sobre el split de validación del dataset BIDJOE/ppe-14classes (imágenes no vistas en entrenamiento):

| Metrica | Valor |
|---|---|
| mAP50 | 0,599 |
| mAP50:95 | 0,301 |
| Precisión | 0,678 |
| Recall | 0,591 |
| Tamaño del modelo | ~114 MB (ONNX, FP32, RF-DETR Small @512) |
| Hardware de entrenamiento | RTX 3060 12 GB |

No se han publicado resultados comparativos frente a otros detectores en la información disponible. El autor señala que el checkpoint final se eligió en la época 2 y que las épocas posteriores degradaron las métricas, lo que sugiere que el modelo está en el límite de lo que el dataset permite aprender con esta configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un RF-DETR Small en FP32 a 512 px, el rango habitual es de 2 a 4 GB, aunque el autor no publica la cifra.
- GPU recomendadas: el entrenamiento se hizo en RTX 3060 de 12 GB; para inferencia es suficiente con GPUs consumer de gama media (RTX 3060, RTX 4060) o incluso CPU con ONNX Runtime para cargas moderadas.
- Cabe en GPU consumer: sí, con holgura en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (documentado por el autor), servidores de inferencia compatibles con ONNX (Triton, ONNX Runtime Server) y despliegue en edge (Jetson, mini-PC). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de FPS ni de latencia por imagen.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases EPI | Contexto/entrada | mAP50 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Versalit EPI-2 | RF-DETR Small | Guantes, gafas, botas (+ ausencias) | 512 px | 0,599 | Apache-2.0 | ONNX |
| Versalit EPI-1 | No disponible en la información | Casco, chaleco (+ ausencia de casco) | No disponible | 0,938 | No disponible en la información | No disponible |
| Detectores YOLO genéricos fine-tuneados sobre PPE | YOLO (varias versiones) | Variable según dataset | Variable | No comparable sin datos | GPL o AGPL según versión | PyTorch, ONNX |

La comparación con EPI-1 es la más directa porque pertenece a la misma serie: EPI-1 cubre casco y chaleco con un mAP50 de 0,938, muy superior al de EPI-2, lo que refleja la mayor dificultad de detectar objetos pequeños (guantes, gafas) frente a objetos grandes (casco). No se dispone de datos suficientes para comparar con detectores PPE de terceros de forma rigurosa.

## Limitaciones y advertencias

- El dataset de entrenamiento es mayoritariamente de obra e industria genérica; en entornos reales de planta (luz baja, EPI sucio, ángulos inusuales) el rendimiento puede caer y requerir fine-tuning con fotografías propias.
- Las clases de ausencia (`sem_luva`, `sem_oculos`, `sem_bota`) dependen de que la mano, el rostro o el pie estén visibles en el fotograma; si la cámara no captura la zona, no hay detección de ausencia.
- Las imágenes del dataset se redimensionaron a 416 px, por lo que los detalles pequeños (un guante fino en un fotograma 4K) exigen recorte previo para detectarse con fiabilidad.
- mAP50 de 0,599 y recall de 0,591 implican una tasa de falsos negativos relevante; no es adecuado como único mecanismo de control de seguridad.
- El propio autor lo describe como una ayuda de monitorización, no como una certificación regulatoria; no debe usarse para decisiones disciplinarias o de cumplimiento normativo sin revisión humana.
- No se han documentado análisis de sesgos por tono de piel, género o condiciones de iluminación; en un dominio de seguridad laboral esto es un riesgo a evaluar antes de producción.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el dataset de origen (Roboflow Universe "PPEs", CC BY) impone obligación de atribución sobre los datos, no sobre el modelo entrenado.
- El modelo solo detecta las seis clases entrenadas; cualquier otro EPI (mascarilla, protección auditiva, arnés) no se reconoce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delvek/versalit-epi-2
- Página del modelo en Versalit: https://versalit.ia.br/modelos/epi-2.html
- Versalit EPI-1: https://huggingface.co/delvek/versalit-epi-1
- Versalit SAC-1: https://huggingface.co/delvek/versalit-sac-1
- Catálogo de modelos Versalit: https://versalit.ia.br/modelos/
- Dataset BIDJOE/ppe-14classes: https://huggingface.co/datasets/BIDJOE/ppe-14classes
- Dataset original PPEs en Roboflow Universe: https://universe.roboflow.com/personal-protective-equipment/ppes-kaxsi
- Sitio de Versalit: https://versalit.ia.br
