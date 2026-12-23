# berkimren/himalayan-landslide-hlad-yolo26s-640-v1

## Resumen

`himalayan-landslide-hlad-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para detectar deslizamientos de tierra en imagenes de teledeteccion de la region del Himalaya (Butan, Nepal y Sikkim). Se trata de un modelo de una sola clase ("landslide") ajustado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas de entrenamiento sobre una unica GPU.

El modelo resuelve un problema concreto de gestion de desastres: la identificacion automatica de zonas de deslizamiento en imagenes aereas o satelitales para apoyar la evaluacion rapida de riesgos en terrenos montanosos. Su relevancia practica radica en que ofrece un punto de partida reproducible y ligero (variante "s" de YOLO26) para pipelines de monitorizacion de deslizamientos, con metricas de validacion publicadas por el autor.

El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta. La arquitectura concreta de YOLO26S no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 640x640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (formato Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLO26 en su variante pequena ("s"), implementado con la libreria Ultralytics. Se entreno a partir de pesos preentrenados en COCO, con resolucion de 640 px y hasta 100 epocas sobre una unica GPU en la plataforma EVREN. No se proporcionan detalles sobre el numero de parametros, la composicion exacta de la arquitectura ni innovaciones tecnicas especificas de YOLO26S.

El conjunto de entrenamiento es el dataset HLAD (Himalayan Landslide Annotation Dataset), con 986 imagenes de 640x640 px y una caja por imagen, divididas en 690 de entrenamiento, 197 de validacion y 99 de test. El autor indica que la carpeta de entrenamiento original contenia 3.156 copias aumentadas de 690 imagenes y que se conservo solo una copia por imagen (2.466 eliminadas), aunque la copia conservada puede ser a su vez una version aumentada. Las mascaras de pixel mencionadas por la fuente no estan presentes en el archivo del dataset.

## Capacidades

- Deteccion de objetos de una sola clase: deslizamientos de tierra ("landslide") en imagenes de teledeteccion.
- Entrada de imagenes de 640x640 px con salida de cajas delimitadoras y puntuaciones de confianza.
- Inferencia mediante la API de Ultralytics (`model.predict`), compatible con el flujo estandar de YOLO.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluacion rapida de desastres: tras un evento de lluvias intensas o un terremoto en el Himalaya, el modelo permite procesar imagenes aereas o satelitales y localizar automaticamente zonas de deslizamiento para priorizar la respuesta de emergencia.
- Monitorizacion de infraestructura en zonas de montana: deteccion de deslizamientos cerca de carreteras, presas o lineas electricas en Butan, Nepal y Sikkim para activar alertas tempranas.
- Integracion en pipelines de teledeteccion: el formato Ultralytics y la resolucion fija de 640 px facilitan su inclusion en flujos que ya usan YOLO para procesar imagenes de satelite o drones.
- Analisis retrospectivo de riesgo: procesamiento de archivos historicos de imagenes para construir mapas de incidencia de deslizamientos y apoyar estudios de planificacion territorial.
- Prototipado en entornos con recursos limitados: al ser la variante "s" de YOLO26, el modelo es adecuado para pruebas en GPU de consumo o en estaciones de trabajo modestas antes de escalar a modelos mayores.
- Base para ajuste fino: el checkpoint puede servir como punto de partida para reentrenar sobre otras regiones montanosas o para ampliar a clases adicionales (por ejemplo, deslizamientos y flujos de escombros).
- Validacion de anotaciones: el modelo puede usarse como preetiquetador para asistir a anotadores humanos en la creacion de nuevos datasets de deslizamientos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 88,92 % |
| box mAP@50-95 | 58,24 % |
| Precision | 82,2 % |
| Recall | 87,3 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| landslide | 85,4 % | 84,0 % | 84,8 % |

Dataset de evaluacion: Himalayan landslide detection: Bhutan, Nepal and Sikkim (HLAD, 1 clase), identificador `berkimren/himalayan-landslide-hlad-yolo`. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de una variante "s" de YOLO26 con entrada de 640 px, se espera un consumo moderado, pero no se aportan cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una unica GPU en la plataforma EVREN sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Ultralytics (libreria oficial, con `YOLO(...).predict`), exportacion a otros formatos mediante Ultralytics (no detallada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, los modelos de la misma familia (YOLO26 en variantes n, s, m, l, x) difieren en tamano y precision, pero no se dispone de sus metricas en este contexto.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con imagenes del Himalaya (Butan, Nepal y Sikkim); su generalizacion a otras regiones o a imagenes con condiciones de iluminacion, resolucion o sensores distintos no esta verificada.
- Una sola clase ("landslide") y una caja por imagen en el dataset de entrenamiento: no detecta deslizamientos multiples ni otras clases de desastres.
- El dataset de entrenamiento contiene copias posiblemente aumentadas sin distincion clara, lo que puede afectar a la interpretacion de las metricas.
- Riesgo de falsos positivos y negativos en imagenes con nubes, nieve, sombras o vegetacion densa; no se documentan analisis de errores.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics segun la model card.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Bhutia y Sharma, 2026, Zenodo).
- Las metricas declaradas no estan verificadas (`verified: false` en el model-index).
- No se documentan sesgos especificos ni evaluaciones fuera del conjunto de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/himalayan-landslide-hlad-yolo26s-640-v1
- Dataset HLAD: https://huggingface.co/datasets/berkimren/himalayan-landslide-hlad-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22811448
- Pagina del entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/himalaya-heyelan-tespiti-bhutan-nepal-ve-sikk-yolo26s
