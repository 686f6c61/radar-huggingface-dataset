# berkimren/light-aircraft-airspace-yolo26s-640-v1

## Resumen

light-aircraft-airspace-yolo26s-640-v1 es un detector de objetos basado en Ultralytics YOLO26S, entrenado a 640 px durante hasta 100 epocas sobre una unica GPU a partir de pesos preentrenados en COCO. Lo desarrolla el usuario berkimren y esta orientado a la deteccion de aeronaves ligeras y otros objetos en espacio aereo de baja altitud, con cinco clases: person, gyrocopter, car, drone y airplane. El caso de uso declarado es detect-and-avoid en entornos de aviacion ligera.

El modelo se publica como linea base, no como detector terminado: el propio autor advierte de que las metricas son bajas (mAP@50 del 34,2 % y mAP@50-95 del 17,2 %). Se entrena sobre el dataset berkimren/light-aircraft-airspace-yolo, derivado de KI4Flight (CC BY 4.0), con 820 imagenes de camaras aereas y de tierra en un aerodromo, 1.220 cajas y 73 imagenes sin objetos.

Su relevancia actual es limitada pero concreta: sirve como punto de partida reproducible para quien quiera trabajar en deteccion de trafico aereo de baja altitud con YOLO26, y documenta de forma transparente las limitaciones del dataset (objetos pequenos, fondo repetido entre splits y cajas erroneas eliminadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO26, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en best.pt, formato PyTorch/Ultralytics) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26 en variante S (small), gestionado mediante la libreria Ultralytics. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a una resolucion de entrada de 640 px durante hasta 100 epocas en una sola GPU, sobre la plataforma EVREN.

El dataset de entrenamiento contiene 820 imagenes procedentes de camaras aereas y de tierra en un aerodromo, con 1.220 cajas anotadas y 73 imagenes sin objetos. Las imagenes grandes se redujeron a un maximo de 2.560 px y se eliminaron 44 imagenes del conjunto original por contener cajas erroneas de gran tamano sobre el tren de aterrizaje vistas por la camara ojo de pez. El split mantiene bloques de aproximadamente un minuto juntos (577 / 114 / 129 imagenes); como el fondo es el mismo, 143 de las 243 imagenes de validacion y test se parecen mucho a alguna imagen de entrenamiento. Aproximadamente la mitad de las aeronaves ocupan menos de 25 px, por lo que se recomienda entrenar a resolucion alta. No se documenta en la informacion disponible el uso de tecnicas como RLHF, DPO o aumentos de datos especificos.

## Capacidades

- Deteccion de objetos en imagenes con cinco clases: person, gyrocopter, car, drone y airplane.
- Inferencia a 640 px mediante la API de Ultralytics (model.predict).
- Deteccion de aeronaves ligeras y drones en escenarios de espacio aereo de baja altitud (detect-and-avoid).
- Deteccion conjunta de objetos de contexto en tierra (personas y coches) en el mismo escenario de aerodromo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni soporte de agentes.
- No es un modelo multilingue ni tiene capacidades de lenguaje.

## Casos de uso

- Linea base para investigacion en deteccion de trafico aereo de baja altitud: sirve como punto de partida reproducible (640 px, 100 epocas) para comparar mejoras de arquitectura, resolucion o datos en el mismo dataset.
- Sistemas de detect-and-avoid en aeronaves ligeras: el modelo puede integrarse en un pipeline de vision embarcada para avisar de la presencia de gyrocopters, drones u otras aeronaves, aunque su recall bajo (28,1 %) exige validacion adicional antes de uso operativo.
- Monitorizacion de espacio aereo en aerodromos: con camaras fijas de tierra, permite detectar aeronaves y drones en aproximacion, aprovechando que la clase person alcanza un AP@50 del 59,8 % para contextualizar presencia humana en pista.
- Deteccion de drones en entornos controlados: la clase drone obtiene un AP@50 del 22,1 %, util como primer filtro en sistemas de alerta que combinen varias fuentes.
- Prototipado rapido con Ultralytics: al cargarse con hf_hub_download y la API de YOLO, se puede desplegar en minutos para pruebas de concepto en entornos de defensa o seguridad.
- Generacion de datos y reentrenamiento: el modelo y su dataset asociado permiten experimentar con resoluciones mayores (dado que la mitad de las aeronaves son menores de 25 px) y con tecnicas de aumento para mejorar las clases con peor rendimiento (airplane, 17,5 % AP@50).
- Analisis forense de grabaciones de aerodromo: aplicar el detector sobre videos para localizar fotogramas con aeronaves y reducir el coste de revision manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,34222 (34,2 %) |
| box mAP@50-95 | 0,17156 (17,2 %) |
| Precision | 63,8 % |
| Recall | 28,1 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| person | 59,8 % | 89,5 % | 48,1 % |
| gyrocopter | 37,4 % | 63,4 % | 32,9 % |
| car | 34,1 % | 63,1 % | 24,9 % |
| drone | 22,1 % | 72,1 % | 17,6 % |
| airplane | 17,5 % | 27,9 % | 16,7 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de la variante S de YOLO y la resolucion de 640 px, es esperable que quepa en GPU de consumo, aunque no se aporta cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica GPU, sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente si, pero no se confirma en la documentacion disponible.
- Opciones de despliegue: Ultralytics (YOLO + best.pt) mediante hf_hub_download; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el modelo es una variante S de la familia YOLO26 de Ultralytics, pero no se dispone de metricas de otros detectores sobre el mismo dataset para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El propio autor califica el modelo como linea base y no como detector terminado; las metricas son bajas (mAP@50 del 34,2 %, recall del 28,1 %).
- Riesgo alto de falsos negativos: el recall global es del 28,1 %, con clases especialmente debiles como airplane (16,7 % de recall) y drone (17,6 %).
- Sesgo de dominio: el dataset proviene de un unico aerodromo con camaras aereas y de tierra; el fondo repetido entre splits (143 de 243 imagenes de validacion y test se parecen a imagenes de entrenamiento) puede inflar las metricas respecto a escenarios nuevos.
- Objetos pequenos: aproximadamente la mitad de las aeronaves ocupan menos de 25 px, lo que limita la deteccion a 640 px; se recomienda entrenar a mayor resolucion.
- Calidad del dataset: se eliminaron 44 imagenes por cajas erroneas sobre el tren de aterrizaje vistas por camara ojo de pez; pueden persistir anotaciones ruidosas.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (KI4Flight, Brinkhaus et al., 2024).
- No se documentan sesgos demograficos ni de otro tipo mas alla de los derivados del dominio de captura.
- No apto para uso operativo en aviacion sin validacion adicional y sin certificacion del sistema completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/light-aircraft-airspace-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/light-aircraft-airspace-yolo
- DOI del dataset original (KI4Flight): https://doi.org/10.5281/zenodo.14258778
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/alcak-hava-sahasinda-hafif-hava-araci-tespiti-yolo26s
