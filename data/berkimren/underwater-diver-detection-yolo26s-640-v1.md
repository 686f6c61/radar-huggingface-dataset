# berkimren/underwater-diver-detection-yolo26s-640-v1

## Resumen

`underwater-diver-detection-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren, especializado en la deteccion de buceadores en imagenes de camara subacuatica. Resuelve un problema concreto de vision por computador en entornos maritimos y de robotica: localizar un buceador en imagenes de camaras sumergidas, una tarea con condiciones de baja visibilidad, distorsion del agua y cambios de iluminacion.

El modelo parte de pesos preentrenados en COCO y se ha ajustado fino a 640 px durante hasta 100 epocas sobre un unico conjunto de datos de 3.391 imagenes subacuaticas con una unica clase (`diver`). Es relevante ahora porque las etiquetas indican que apunta a aplicaciones de robotica, maritime y defense, donde la deteccion fiable de buceadores es un componente de vigilancia, seguridad y seguimiento.

Se trata de un modelo pequeno (variante S de la familia YOLO26) orientado a inferencia en tiempo real en entornos con recursos limitados, publicado bajo licencia AGPL-3.0 y distribuido en formato de pesos Ultralytics (`best.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje natural) |
| Licencia | AGPL-3.0 (uso comercial sujeto a licencia Enterprise de Ultralytics) |
| Formato de pesos | `best.pt` (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa. Se inicializo con pesos preentrenados en COCO y se ajusto fino en un unico GPU durante hasta 100 epocas con imagenes de entrada de 640 px. La libreria declarada es `ultralytics` y el pipeline es `object-detection` con una unica clase de salida (`diver`).

El entrenamiento se realizo sobre el conjunto de datos `berkimren/underwater-diver-detection-yolo` (licencia CC BY 4.0, DOI 10.5281/zenodo.10220989). Este conjunto contiene 3.391 imagenes de camara subacuatica de 640x640 px procedentes de un lago y una piscina de pruebas, con 3.391 cajas anotadas. El reparto mantiene juntos bloques de un minuto (2.428 / 551 / 412 imagenes) y difiere del reparto original del dataset. Cada fotograma contiene exactamente un buceador y no hay imagenes de fondo sin objeto. No se incluyeron las 7.621 imagenes aumentadas del conjunto original. El modelo se entreno en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas, limitada a una unica clase: `diver` (buceador).
- Localizacion mediante cajas delimitadoras (bounding boxes) con prediccion a resolucion de 640 px.
- Inferencia de una etapa orientada a tiempo real, propia de la variante S de YOLO26.
- Compatible con el ecosistema Ultralytics (`YOLO(...)`, `model.predict(...)`).
- Exportacion a formatos de despliegue propios de Ultralytics (ONNX, TensorRT, entre otros), segun la libreria `ultralytics`; formatos concretos no disponibles en la informacion.
- Capacidades multilingues: no aplica (modelo de vision).
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica (detector de objetos).

## Casos de uso

- Seguridad de instalaciones acuaticas: el modelo puede detectar la presencia de un buceador en imagenes de camara subacuatica en un lago o piscina, integrandose en un sistema de alerta temprana con inferencia en tiempo real.
- Robotica subacuatica (AUV/ROV): un vehiculo autonomo puede emplear las cajas predichas para seguir o evitar a un buceador durante operaciones, gracias a la salida de deteccion de una etapa adecuada para bucles de control.
- Vigilancia maritima y portuaria: la deteccion de buceadores en el agua es relevante para seguridad de puertos y control de intrusos en zonas restringidas.
- Apoyo a operaciones de buceo profesional: un supervisor puede usar el modelo para registrar y monitorizar la posicion de un buceador en grabaciones de camara sumergida.
- Sistemas de defensa y seguridad: las etiquetas indican orientacion defense; el modelo puede servir como componente de deteccion en pipelines de perception para vigilancia de areas maritimas.
- Investigacion y analisis de video submarino: procesamiento automatico de grabaciones para contar o localizar buceadores en estudios de monitorizacion, reduciendo la revision manual de miles de fotogramas.
- Prototipado rapido en vision subacuatica: al ser un peso `best.pt` compatible con Ultralytics, permite a desarrolladores desplegar una linea base funcional en pocos pasos y compararla con modelos propios.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor del modelo (no verificados, `verified: false`) sobre el conjunto de validacion "Diver detection with an underwater camera (1 class)".

| Metric | Box |
|---|---|
| mAP@50 | 0,995 (99,5 %) |
| mAP@50-95 | 0,91882 (91,9 %) |
| Precision | 100,0 % |
| Recall | 100,0 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| diver | 99,5 % | 100,0 % | 100,0 % |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante S de YOLO26 con entrada de 640 px, el requisito tipico de esta familia es reducido, pero no se confirma en la informacion.
- GPU recomendadas: no disponibles en la informacion. El entrenamiento se realizo en 1 GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el modelo es de tamano pequeno (0,0 GB de repo segun metadatos) pero no se especifican requisitos concretos.
- Opciones de despliegue: inferencia con la libreria `ultralytics` (segmento de codigo en la model card con `YOLO(hf_hub_download(...))` y `model.predict("image.jpg", imgsz=640)`). Exportacion a otros formatos compatible con Ultralytics, aunque no se detalla en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion disponible. Comparativas con otras variantes de YOLO26, YOLOv8 o detectores de objetos subacuaticos especificos no pueden establecerse sin resultados publicados en la ficha.

## Limitaciones y advertencias

- Entrenado sobre solo dos entornos (un lago y una piscina de pruebas) y con una unica clase: la generalizacion a otros escenarios (mar abierto, alta turbidez, otros equipos de buceo, iluminacion nocturna) no esta validada.
- El conjunto de datos contiene exactamente un buceador por fotograma y ninguna imagen de fondo sin objeto; el modelo puede verse afectado en escenarios con multiples buceadores o con falsos positivos sobre fondos complejos.
- Los resultados declarados (precision y recall del 100 %) provienen de datos no verificados (`verified: false`); deben tratarse con cautela y validarse en el dominio de despliegue.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos y falsos negativos; las cifras perfectas en validacion no garantizan ese comportamiento en produccion.
- Licencia AGPL-3.0: el uso comercial puede requerir una licencia Enterprise de Ultralytics; conviene revisar los terminos antes de integrarlo en productos cerrados.
- Los datos de entrenamiento son CC BY 4.0 y exigen atribucion a los autores del dataset si se utiliza el modelo.
- No se especifican parametros, cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue sin pruebas propias.
- No disponible informacion sobre sesgos especificos mas alla de los derivados de la limitada cobertura geografica y ambiental del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/underwater-diver-detection-yolo26s-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/underwater-diver-detection-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.10220989
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/su-alti-kamerasinda-dalgic-tespiti-yolo26s
