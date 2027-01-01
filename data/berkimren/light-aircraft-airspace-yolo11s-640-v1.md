# berkimren/light-aircraft-airspace-yolo11s-640-v1

## Resumen

light-aircraft-airspace-yolo11s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, entrenado para identificar aeronaves ligeras, drones, personas, coches y girocopteros en espacio aereo de baja altitud. Lo desarrolla el usuario berkimren y se publica bajo licencia AGPL-3.0 con pesos en formato PyTorch (`best.pt`). El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 epocas a 640 px sobre el conjunto de datos `berkimren/light-aircraft-airspace-yolo`, compuesto por 820 imagenes de camaras a bordo y en tierra en un aerodromo.

La relevancia practica del modelo radica en su aplicacion a sistemas de deteccion y evasion (detect-and-avoid) en entornos de aviacion ligera, donde la deteccion temprana de aeronaves y drones es critica. Al ser un YOLO11S, ofrece un equilibrio entre velocidad de inferencia y precision adecuado para despliegue en hardware moderado, aunque sus metricas actuales (mAP@50 de 40,1 % y mAP@50-95 de 20,8 %) indican que se trata de una linea base mas que de un modelo listo para produccion. El contexto de entrenamiento incluye 5 clases y un dataset con limitaciones conocidas, como objetos pequenos (la mitad de las aeronaves ocupan menos de 25 px) y solapamiento entre particiones de entrenamiento y validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics), red convolucional de deteccion de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; compatible con exportacion a ONNX/TensorRT segun Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S de Ultralytics, una red neuronal convolucional de deteccion en una sola etapa con backbone, cuello y cabeza de prediccion. Se inicializa desde pesos preentrenados en COCO y se ajusta durante hasta 100 epocas con imagenes de 640 px en una unica GPU. No se documentan innovaciones tecnicas adicionales ni tecnicas de regularizacion especificas en la informacion disponible.

El conjunto de entrenamiento consta de 820 imagenes (577 / 114 / 129 para entrenamiento, validacion y test) capturadas por camaras a bordo y en tierra en un aerodromo, con 1.220 cajas etiquetadas y 73 imagenes sin objetos. Las imagenes grandes se redujeron a un maximo de 2.560 px y se eliminaron 44 imagenes por cajas erroneas sobre el tren de aterrizaje en camaras de ojo de pez. La particion mantiene bloques de aproximadamente un minuto juntos, lo que provoca que 143 de las 243 imagenes de validacion y test se parezcan estrechamente a alguna imagen de entrenamiento. Aproximadamente la mitad de las aeronaves ocupan menos de 25 px, por lo que se recomienda entrenar a mayor resolucion. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes con 5 clases: person, car, drone, gyrocopter y airplane.
- Deteccion de aeronaves ligeras y drones en espacio aereo de baja altitud, orientada a sistemas detect-and-avoid.
- Inferencia en una sola etapa adecuada para aplicaciones near real-time en hardware moderado.
- Integracion con el ecosistema Ultralytics (prediccion, validacion, exportacion a ONNX/TensorRT).
- Analisis de imagenes de camaras a bordo (incluidas configuraciones de ojo de pez) y camaras en tierra.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Sistemas detect-and-avoid en aviacion ligera: el modelo puede procesar fotogramas de camaras a bordo para identificar aeronaves y drones cercanos en espacio aereo de baja altitud. Es adecuado por su velocidad de inferencia YOLO11S, aunque la precision actual (mAP@50 de 40,1 %) lo hace apto para prototipos y validacion.
- Monitorizacion de aerodromos con camaras en tierra: deteccion de personas, coches, aeronaves y girocopteros en imagenes de vigilancia. El modelo se entreno con datos de ese escenario, por lo que la distribucion es representativa.
- Prototipado de sistemas anti-drone: la clase `drone` permite construir pipelines de alerta temprana en entornos controlados, integrando el modelo con reglas o modulos de seguimiento.
- Investigacion academica en deteccion de aeronaves ligeras: linea base reproducible para comparar con modelos de mayor resolucion o arquitecturas alternativas.
- Validacion de pipelines de vision para plataformas UAV: el modelo sirve como componente de percepcion en pruebas de vuelo controladas.
- Anotacion asistida y pre-etiquetado: el modelo puede generar cajas candidatas para acelerar el etiquetado de nuevos datos de aeronaves y drones, siempre con revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset `berkimren/light-aircraft-airspace-yolo` (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 40,09 % |
| mAP@50-95 (box) | 20,80 % |
| Precision | 69,0 % |
| Recall | 35,1 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| person | 62,3 % | 93,3 % | 51,7 % |
| car | 43,5 % | 59,6 % | 36,9 % |
| drone | 38,6 % | 72,8 % | 23,5 % |
| gyrocopter | 38,6 % | 59,9 % | 35,7 % |
| airplane | 14,0 % | 19,2 % | 16,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; YOLO11S a 640 px suele requerir menos de 2 GB en FP16, dato no confirmado por el autor.
- GPU recomendadas: no disponible; el modelo se entreno en una unica GPU sin especificar modelo.
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: Ultralytics (Python), con exportacion segun libreria a ONNX/TensorRT; no se documentan otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni resultados frente a alternativas.

## Limitaciones y advertencias

- Precision limitada: mAP@50 de 40,1 % y recall de 35,1 % indican deteccion incompleta; la clase `airplane` es especialmente debil (AP@50 de 14,0 %).
- Objetos pequenos: la mitad de las aeronaves ocupan menos de 25 px, por lo que se recomienda entrenar a mayor resolucion o usar imagenes de alta calidad.
- Solapamiento de datos: 143 de las 243 imagenes de validacion y test se parecen estrechamente a alguna de entrenamiento, lo que puede inflar las metricas.
- Dataset pequeno (820 imagenes) y con un unico escenario (un aerodromo), lo que limita la generalizacion a otros entornos.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Datos de entrenamiento CC BY 4.0: es obligatorio citar a los autores del dataset (Brinkhaus et al., 2024) al usar el modelo.
- No es un modelo de lenguaje: no dispone de capacidades de razonamiento, generacion de texto ni multilingues.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en deteccion, agravado por el bajo recall.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/light-aircraft-airspace-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/light-aircraft-airspace-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.14258778
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/alcak-hava-sahasinda-hafif-hava-araci-tespiti-yolo11s
- Cita del dataset: Brinkhaus, H. O., Hartmann, N., Hinneburg, L., Lorenz, S., Puhlfurst, G., Schirmer, S., & Schopferer, S. (2024). KI4Flight: Dataset for Drone-based Object Detection of Light and Ultralight Aircraft. Zenodo. https://doi.org/10.5281/zenodo.14258778 (CC BY 4.0)
