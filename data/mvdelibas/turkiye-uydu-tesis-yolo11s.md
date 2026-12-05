# mvdelibas/turkiye-uydu-tesis-yolo11s

## Resumen

turkiye-uydu-tesis-yolo11s es un detector de objetos basado en YOLO11s, desarrollado por el usuario mvdelibas y publicado como espejo en Hugging Face de un entrenamiento realizado en EVREN, la plataforma nacional de inteligencia artificial de Turquia. El modelo localiza ocho tipos de instalaciones de gran superficie (plantas solares, invernaderos, canteras, pistas de aeropuerto, embalses, estadios, vertederos y plantas depuradoras) en teselas de color real de Sentinel-2 a 10 metros de resolucion sobre el territorio turco. Las etiquetas de entrenamiento se derivan de OpenStreetMap.

Se trata de un modelo experimental de deteccion de objetos en imagenes satelitales, no de un modelo de lenguaje. La version v2 amplia el conjunto de datos de 5.000 a 51.605 teselas, incorporando capturas reales de las mismas 3.802 ubicaciones de instalaciones en distintas fechas y estaciones (2022-2025, de marzo a noviembre). El autor declara un mAP@50 del 36,3 % en validacion, frente al 27,6 % de la v1 basada en YOLO11m, aunque advierte que los conjuntos de validacion no son identicos y que no se ha medido con un conjunto de prueba independiente etiquetado a mano.

El modelo es relevante para practicas de SIG y teledeteccion que necesitan un cribado grueso y barato de instalaciones a escala nacional, pero el propio autor lo califica de no apto para decisiones autonomas: solo las clases de embalse y planta solar alcanzan una precision utilizable, mientras que invernadero, cantera y vertedero son poco fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | no disponible (pesos de 19,2 MB en PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | no disponible (exportacion ONNX con entrada fija 640 x 640) |
| Idiomas soportados | tr (turco; etiquetas de clase en turco) |
| Licencia | odbl-1.0-and-agpl-3.0 (Open Data Commons ODbL 1.0 y AGPL 3.0) |
| Formato de pesos | PyTorch/Ultralytics (.pt, 19,2 MB) y ONNX (.onnx, 37,8 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11s de Ultralytics, inicializada con pesos preentrenados en COCO y afinada para deteccion de objetos sobre teselas satelitales. La entrada son imagenes Sentinel-2 L2A en color real (bandas B04/B03/B02), convertidas a 8 bits mediante escalado por percentiles (2 % inferior y 98 % superior por banda) y recortadas en teselas de 640 x 640 pixeles a 10 m/pixel. El entrenamiento se ejecuto durante 60 epocas solicitadas, deteniendose en la 50 porque la perdida se volvio NaN tras la epoca 45; el mejor peso corresponde a la epoca 39. Se uso batch 32, AdamW, programacion de tasa de aprendizaje cosenoidal y paciencia de 25, sobre una GPU del cluster EVREN con un coste de 2,06 horas-GPU.

El conjunto de datos consta de 51.605 teselas etiquetadas a partir de OpenStreetMap para ocho clases: `gunes_enerji_santrali` (power=plant + plant:source=solar), `sera` (landuse=greenhouse_horticulture), `maden_ocagi` (landuse=quarry), `havalimani_pisti` (aeroway=runway), `baraj_golu` (water=reservoir), `stadyum` (leisure=stadium), `cop_sahasi` (landuse=landfill) y `aritma_tesisi` (man_made=wastewater_plant). Respecto a la v1, se mantienen las mismas 3.802 ubicaciones de instalaciones pero se anaden capturas de distintas fechas y estaciones, lo que aporta variedad temporal y estacional. No se documenta uso de RLHF ni de tecnicas de optimizacion posteriores al entrenamiento supervisado.

## Capacidades

- Deteccion de objetos en imagenes satelitales Sentinel-2 de color real a 10 m/pixel, con salida de cajas delimitadoras, clase y confianza.
- Localizacion de ocho clases de instalaciones de gran superficie sobre territorio turco.
- Mejor rendimiento en embalses (AP50 66,6 %) y plantas solares (AP50 62,8 %), clases con firma visual clara y bien representadas en OSM.
- Rendimiento intermedio en pistas de aeropuerto (AP50 50,4 %) y estadios (AP50 41,0 %).
- Rendimiento bajo en plantas depuradoras (AP50 31,7 %), canteras (AP50 21,4 %) e invernaderos (AP50 14,4 %).
- Rendimiento practicamente nulo en vertederos (AP50 2,4 %), que se confunden con canteras y suelo desnudo.
- Exportacion a ONNX para despliegue en entornos sin PyTorch, con entrada fija de 640 x 640.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla de las etiquetas de clase en turco.

## Casos de uso

- Cribado nacional de plantas solares: el modelo puede procesar teselas Sentinel-2 de todo el territorio turco para generar candidatos de plantas fotovoltaicas que luego se revisan manualmente, gracias a su AP50 del 62,8 % en esta clase y a su bajo coste de inferencia.
- Inventario de embalses y masas de agua artificiales: con un AP50 del 66,6 %, es la clase mas fiable y permite detectar embalses no registrados en OSM o verificar cambios en la superficie de agua a lo largo del tiempo.
- Monitorizacion de expansion de invernaderos: aunque con AP50 bajo (14,4 %), puede usarse como generador de candidatos en zonas conocidas para priorizar la revision manual de imagenes de alta resolucion.
- Deteccion de pistas de aeropuerto en imagenes de 10 m: con AP50 del 50,4 %, sirve para localizar aerodromos pequenos o pistas no cartografiadas en bases de datos oficiales.
- Analisis de cambios estacionales en instalaciones industriales: al haberse entrenado con capturas de distintas fechas y estaciones, el modelo tolera variaciones de vegetacion y sombras, lo que permite comparar detecciones entre imagenes de distintos meses.
- Investigacion en teledeteccion y SIG: el modelo y su conjunto de datos estan publicados en EVREN y Hugging Face, lo que facilita reproducir experimentos, comparar con otros detectores y estudiar el efecto de las etiquetas derivadas de OSM.
- Generacion de capas preliminares para sistemas de informacion geografica: las cajas detectadas pueden exportarse como geometrias para su visualizacion en QGIS o su cruce con otras capas, siempre con validacion humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validacion de Sentinel-2 de Turquia (10.424 teselas, etiquetas OSM). No verificados de forma independiente.

| Metrica (validacion, 10.424 teselas) | v2 (YOLO11s) | v1 (YOLO11m) |
|---|---:|---:|
| mAP@50 | 36,3 % | 27,6 % |
| mAP@50-95 | 18,9 % | 13,3 % |
| Precision (P) | 44,0 % | 30,7 % |
| Recall (R) | 39,1 % | 34,7 % |
| F1 | 40,2 % | 31,1 % |

AP50 por clase (v2 / v1):

| Clase | v2 | v1 |
|---|---:|---:|
| baraj_golu | 66,6 % | 51,0 % |
| gunes_enerji_santrali | 62,8 % | 60,5 % |
| havalimani_pisti | 50,4 % | 30,9 % |
| stadyum | 41,0 % | 35,6 % |
| aritma_tesisi | 31,7 % | 13,1 % |
| maden_ocagi | 21,4 % | 15,2 % |
| sera | 14,4 % | 10,1 % |
| cop_sahasi | 2,4 % | 1,4 % |

Advertencia del autor: los conjuntos de validacion de v1 y v2 no son identicos. v1 se midio con 1.002 teselas (24 % negativas); v2 usa 10.424 teselas que incluyen capturas de distintas fechas de las mismas ubicaciones de validacion de v1, con una proporcion de negativas mucho menor. Parte de la mejora puede atribuirse a la diversidad temporal y parte al cambio del conjunto de medicion. No se ha evaluado con un conjunto de prueba independiente etiquetado a mano.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para el peso de 19,2 MB con entrada 640 x 640; el modelo es extremadamente ligero.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU con latencia mayor. Para procesar grandes volumenes de teselas se recomienda una GPU con al menos 8 GB de VRAM y alto ancho de banda.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con soporte CUDA o DirectML.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT, OpenVINO, y exportaciones adicionales de Ultralytics a otros formatos. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste de entrenamiento fue de 2,06 horas-GPU, lo que sugiere una inferencia muy rapida por tesela en GPU moderna.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| turkiye-uydu-tesis-yolo11s (v2) | YOLO11s | no disponible (19,2 MB) | 640 x 640 | 36,3 % (validacion propia) | ODbL 1.0 + AGPL 3.0 | Hugging Face, EVREN |
| turkiye-uydu-tesis-yolo11m (v1) | YOLO11m | no disponible | 640 x 640 | 27,6 % (validacion propia) | no disponible | EVREN |
| YOLO11s preentrenado en COCO | YOLO11s | no disponible | 640 x 640 | no comparable (clases COCO) | AGPL 3.0 | Ultralytics |

La comparacion con detectores genericos preentrenados en COCO no es directa porque las clases y el dominio de imagenes difieren. No se dispone de otros detectores de instalaciones en Sentinel-2 sobre Turquia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica como no apto para decisiones autonomas y recomienda validacion visual obligatoria de todas las detecciones.
- mAP@50 global del 36,3 % y mAP@50-95 del 18,9 %, con precision del 44,0 % y recall del 39,1 %; el rendimiento es bajo para uso en produccion sin revision humana.
- Clases poco fiables: vertedero (AP50 2,4 %), invernadero (14,4 %) y cantera (21,4 %) no deben usarse para decisiones operativas; los vertederos se confunden con canteras y suelo desnudo.
- Etiquetas derivadas de OpenStreetMap: la cobertura incompleta de OSM introduce falsos negativos sistematicos, especialmente en invernaderos y canteras no cartografiadas.
- Conjunto de validacion no independiente: no se ha medido con un conjunto de prueba etiquetado a mano y los conjuntos de validacion de v1 y v2 no son comparables directamente.
- Entrenamiento interrumpido por NaN en la perdida tras la epoca 45, con mejor peso en la epoca 39; el modelo final no alcanzo las 60 epocas previstas.
- Ambito geografico limitado a Turquia y resolucion limitada a 10 m/pixel; objetos pequenos (estadios de 12-25 pixeles) son dificiles de detectar.
- Entrada fija de 640 x 640 en la exportacion ONNX; no se debe reducir la resolucion de entrada.
- Licencia dual ODbL 1.0 y AGPL 3.0: la AGPL impone obligaciones de liberacion de codigo modificado en servicios en red, lo que puede ser incompatible con productos propietarios. Revisar los terminos antes de uso comercial.
- Idioma de las etiquetas de clase en turco, lo que requiere mapeo si se integra en sistemas en otros idiomas.
- No se documentan sesgos sociales, pero el modelo puede heredar sesgos de cobertura de OSM (zonas mejor cartografiadas en areas urbanas o desarrolladas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/turkiye-uydu-tesis-yolo11s
- Publicacion en EVREN (plataforma nacional de IA de Turquia): https://evren.ssyz.org.tr/users/u43bd0650c87e
- Licencia ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Sentinel-2 en Copernicus: https://dataspace.copernicus.eu/
- OpenStreetMap: https://www.openstreetmap.org/
