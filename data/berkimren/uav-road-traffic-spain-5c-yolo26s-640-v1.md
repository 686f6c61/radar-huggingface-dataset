# berkimren/uav-road-traffic-spain-5c-yolo26s-640-v1

## Resumen
uav-road-traffic-spain-5c-yolo26s-640-v1 es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el autor berkimren para detectar vehiculos en imagenes aereas de carreteras y cruces espanoles. El modelo resuelve la tarea de deteccion en cinco clases (car, two_wheeler, bus, van y truck) sobre imagenes capturadas desde drones o plataformas UAV, un escenario con camaras cenitales, escalas variables y objetos pequenos.

Se trata de un baseline ajustado desde pesos preentrenados en COCO, con entrada de 640 px y un entrenamiento de hasta 100 epocas sobre una unica GPU mediante la plataforma EVREN. El conjunto de datos asociado contiene 3.164 imagenes y 43.052 cajas, con particiones separadas por escena para evitar fugas de fotogramas casi identicos. Los resultados declarados son modestos: mAP@50 de 45,1 % y mAP@50-95 de 30,6 %, muy condicionados por el fuerte desbalanceo de clases (37.647 coches frente a 308 camiones).

Su relevancia es acotada pero util como referencia reproducible y como punto de partida para modelos de vigilancia de trafico, analisis de movilidad o sistemas de conteo vehicular en carreteras espanolas. La licencia AGPL-3.0 restringe el uso comercial sin licencia empresarial de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de deteccion en una etapa tipo convolutional (familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, archivo best.pt) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura YOLO26S de Ultralytics, una red de deteccion en una sola etapa con entrada de 640 px. Cuando la model card indica que se parte de pesos preentrenados en COCO, lo habitual en encuadres de transferencia es que se reemplaza la cabeza de deteccion por una de cinco clases y se ajusta sobre el nuevo dataset, aunque no se detalla la estrategia exacta de congelacion de pesos.

El dataset procede de 14.887 imagenes fuente repartidas en 24 escenas, de las que se selecciono un maximo de 240 fotogramas por escena, obteniendo 3.164 imagenes y 43.052 cajas. La particion se hace por escena completa (2.180 / 502 / 482) para que los resultados reflejen lugares no vistos, en lugar de la division aleatoria original que mezclaria fotogramas casi identicos entre entrenamiento y validacion. Las etiquetas, parcialmente inicializadas con propuestas de modelo y corregidas a mano, presentan un desbalanceo severo (37.647 coches frente a 308 camiones). El entrenamiento se realizo en la plataforma EVREN, con hasta 100 epocas y 1 GPU.

## Capacidades
- Deteccion de vehiculos en imagenes aereas con cinco clases: car, two_wheeler, bus, van y truck.
- Inferencia sobre imagenes de una sola vista a 640 px con el pipeline de Ultralytics.
- Capacidad razonable para la clase car (AP@50 del 94,1 %, recall del 94,0 %).
- Capacidad media para two_wheeler (AP@50 del 72,1 %, recall del 64,3 %).
- Rendimiento limitado para bus (AP@50 del 39,2 %, recall del 14,0 %) y muy bajo para van (AP@50 del 13,8 %, recall del 6,3 %) y truck (AP@50 del 7,6 %, recall del 0,0 %).
- No incluye soporte de tool calling, agentes, razonamiento multimodal generativo, audio ni otras capacidades de lenguaje; es exclusivamente un modelo de vision para deteccion de objetos.
- No genera etiquetas de texto ni respuestas conversacionales; su salida son cajas delimitadoras con clase y confianza.

## Casos de uso
- Conteo y clasificacion de trafico en carreteras espanolas: el modelo puede procesar fotogramas capturados por drones y contar vehiculos por categoria, con fiabilidad alta en turismos y moderada en motos.
- Monitorizacion de vigilancia aerea: puede integrarse en pipelines de drones para deteccion de vehiculos en tiempo real en carreteras y cruces, usando la clase car como indicador principal.
- Analisis de ocupacion de vias: a partir de detecciones de vehiculos en imagenes UAV, se pueden calcular densidades y patrones de trafico por tramo.
- Prototipos de investigacion en deteccion aerea: sirve como baseline reproducible para comparar futuras mejoras (resolucion, reequilibrado de clases, aumentos de datos).
- Segmentacion de escenas de carretera: como preprocesador para tareas posteriores de seguimiento de objetos o estimacion de flujo de trafico, con la salvedad de la baja cobertura en camiones y furgonetas.
- Control de accesos y vias privadas: en entornos con presencia dominante de turismos, el modelo puede ejecutarse en GPUs de consumo para alertas basicas de presencia vehicular.
- Generacion de datasets anotados: puede usarse como preetiquetador inicial en nuevas imagenes aereas de carreteras, revisando manualmente las clases con bajo rendimiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,45114 (45,1 %) |
| box mAP@50-95 | 0,30588 (30,6 %) |
| Precision (global) | 56,2 % |
| Recall (global) | 35,7 % |

Resultados por clase declarados en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| car | 94,1 % | 82,2 % | 94,0 % |
| two_wheeler | 72,1 % | 79,0 % | 64,3 % |
| bus | 39,2 % | 79,0 % | 14,0 % |
| van | 13,8 % | 17,5 % | 6,3 % |
| truck | 7,6 % | 100,0 % | 0,0 % |

Estos valores proceden del model-index y de la model card del autor y no estan verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; por el tipo de red (YOLO26S a 640 px), se espera que quepa en GPUs de consumo de gama media y alta, aunque no se publican cifras.
- GPU recomendadas: no disponible; la model card solo indica que el entrenamiento se realizo con 1 GPU en la plataforma EVREN.
- GPU de consumo: no se especifica compatibilidad concreta; por tamano de modelo de la familia YOLO-S, es previsible que funcione en tarjetas consumer, pero no hay datos declarados.
- Opciones de despliegue: el modelo se distribuye como best.pt y se carga con Ultralytics (YOLO(...).predict). No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uav-road-traffic-spain-5c-yolo26s-640-v1 | Deteccion de vehiculos UAV, 5 clases | 640 px | mAP@50 45,1 %; mAP@50-95 30,6 % | AGPL-3.0 | Hugging Face (0 descargas, 1 like) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria o del mismo dataset; por tanto, la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias
- Fuerte desbalanceo de clases en el dataset (37.647 coches frente a 308 camiones): el modelo tiene un recall practicamente nulo en truck (0,0 %) y muy bajo en van (6,3 %).
- Rendimiento global modesto (mAP@50 de 45,1 % y mAP@50-95 de 30,6 %), insuficiente para produccion en tareas que requieran deteccion fiable de vehiculos pesados.
- Precision global del 56,2 % y recall del 35,7 %, lo que implica una proporcion alta de falsos negativos.
- La licencia AGPL-3.0 de los pesos, derivada del uso de Ultralytics YOLO, obliga a compartir el codigo derivado y requiere una licencia empresarial de Ultralytics para uso comercial.
- El dataset asociado es CC BY 4.0 y exige citar a los autores (Sohail, H., Döller, M., & Mohebbi, M. R., 2026, DOI 10.5281/zenodo.23135144).
- Las etiquetas de origen se iniciaron parcialmente con propuestas de modelo y se corrigieron a mano, por lo que puede haber ruido residual.
- No se informan sesgos por escena, condiciones meteorologicas, iluminacion, altitud de vuelo ni resolucion de las imagenes UAV, lo que limita conocer su robustez fuera de la distribucion de entrenamiento.
- Los resultados se obtuvieron separando por escena, lo que reduce la fuga de datos, pero no se aportan metricas de validacion independiente ni verificacion externa.
- Uso sensible: los tags incluyen surveillance y defense, por lo que su aplicacion en vigilancia debe evaluar implicaciones legales y de privacidad.
- No hay informacion sobre cuantizacion, exportacion a formatos optimizados ni requisitos exactos de hardware para despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/uav-road-traffic-spain-5c-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/uav-road-traffic-spain-5c-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23135144
- Entrenamiento en plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-arac-tespiti-ispanya-kara-yolo26s
- Referencia a Ultralytics: no disponible en la informacion proporcionada
