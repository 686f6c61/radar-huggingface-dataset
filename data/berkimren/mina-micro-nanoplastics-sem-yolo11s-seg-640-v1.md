# berkimren/mina-micro-nanoplastics-sem-yolo11s-seg-640-v1

## Resumen

mina-micro-nanoplastics-sem-yolo11s-seg-640-v1 es un modelo de segmentacion de instancias basado en la arquitectura YOLO11S-SEG de Ultralytics, desarrollado por el usuario berkimren. Su proposito es detectar y segmentar particulas de micro y nanoplasticos en imagenes de microscopia electronica de barrido (SEM), clasificandolas en cuatro tipos de polimero: PS, PE, PP y PET.

Se trata de un baseline entrenado desde pesos preentrenados en COCO, a resolucion de 640 px y durante un maximo de 100 epocas sobre una unica GPU. El autor advierte explicitamente en la model card que las metricas obtenidas son bajas y que el modelo debe considerarse un punto de partida, no un detector finalizado.

Su relevancia radica en el caracter especializado del dominio: la segmentacion automatizada de microplasticos por tipo de polimero en imagenes SEM es una tarea con pocos modelos publicos, y este checkpoint proporciona una referencia reproducible junto con el dataset asociado (MiNa, 4 clases, licencia CC BY 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), red de segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | best.pt (PyTorch, libreria Ultralytics) |
| Resolucion de entrada | 640 px |
| Tarea | Segmentacion de instancias (image-segmentation) |
| Clases | 4 (PS, PE, PP, PET) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red de deteccion y segmentacion de instancias de una sola etapa. Se inicializo desde pesos preentrenados en COCO y se ajusto durante hasta 100 epocas a 640 px en una sola GPU sobre la plataforma EVREN.

El dataset de entrenamiento es MiNa (berkimren/mina-micro-nanoplastics-sem-yoloseg, CC BY 4.0, DOI 10.5281/zenodo.24760961), compuesto por 92 imagenes SEM de 1280x960 px con aumentos de 100X a 10000X y 22.933 poligonos anotados: PE 624, PET 3.976, PP 7.997 y PS 10.336. Se eliminaron 10 imagenes de la carpeta PET cuyo nombre de archivo empezaba por "PS" por etiqueta de polimero ambigua, y se omitieron 3 entradas de anotacion sin archivo de imagen. El split se realizo de forma aleatoria 80/20 por polimero (74/18, semilla 42), sin separacion por muestra completa, por lo que distintas magnificaciones de una misma muestra pueden caer en ambos conjuntos. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Segmentacion de instancias de particulas de micro y nanoplasticos en imagenes SEM.
- Clasificacion en cuatro clases de polimero: PS (poliestireno), PE (polietileno), PP (polipropileno) y PET (tereftalato de polietileno).
- Generacion de mascaras de instancia y cajas delimitadoras por particula.
- Inferencia sobre imagenes a 640 px mediante la API de Ultralytics.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Monitorizacion de contaminacion por microplasticos en muestras ambientales: el modelo segmenta particulas en imagenes SEM y las clasifica por polimero, lo que permite cuantificar la composicion (PS, PE, PP, PET) de una muestra de forma semiautomatica.
- Investigacion academica en ciencias ambientales: sirve como baseline reproducible para comparar tecnicas de segmentacion (por ejemplo, variantes de YOLO, Mask R-CNN o modelos de segmentacion basados en transformers) sobre el dataset MiNa.
- Preetiquetado asistido para anotacion: las mascaras generadas pueden usarse como propuesta inicial que un experto revisa y corrige antes de incorporarlas al dataset, reduciendo el tiempo de etiquetado manual de poligonos.
- Analisis de calidad de agua y sedimentos: en laboratorios que ya capturan imagenes SEM de filtros, el modelo puede automatizar el conteo y la clasificacion preliminar de particulas para informes de rutina.
- Control de procesos en reciclaje de plasticos: la identificacion por tipo de polimero en imagenes de microscopia puede apoyar la caracterizacion de residuos, siempre que se valide el rendimiento en el dominio concreto de produccion.
- Educacion y demostraciones de vision por computador: el checkpoint y su dataset asociado permiten ilustrar un flujo completo de segmentacion de instancias con Ultralytics en un dominio cientifico real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 31.0% | 25.0% |
| mAP@50-95 | 19.5% | 11.4% |
| Precision | 44.9% | 38.0% |
| Recall | 42.2% | 34.2% |

Desglose por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| PS | 44.7% | 73.2% | 27.4% |
| PE | 33.2% | 34.1% | 41.8% |
| PP | 24.4% | 52.0% | 25.6% |
| PET | 21.9% | 22.1% | 77.8% |

En el model-index oficial figuran unicamente las metricas de caja: mAP@50 = 0.31048 y mAP@50-95 = 0.19536. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante S de YOLO11-SEG y la resolucion de 640 px, es un modelo ligero apto para GPU de consumo, aunque el dato exacto no figura en la informacion proporcionada.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU (modelo no especificado) durante hasta 100 epocas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de la variante S y el formato .pt de Ultralytics, aunque no se confirma con datos de la ficha.
- Opciones de despliegue: libreria Ultralytics (Python), con exportacion potencial a formatos soportados por Ultralytics (ONNX, TensorRT, etc.), aunque no se indica en la informacion disponible que se hayan publicado pesos exportados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mina-micro-nanoplastics-sem-yolo11s-seg-640-v1 | no disponible | 640 px | box mAP@50 31.0%, mask mAP@50 25.0% | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| Otros modelos de segmentacion de microplasticos en SEM | no disponible | no disponible | no disponible | no disponible | no disponible |
| YOLO11S-SEG preentrenado en COCO (Ultralytics) | no disponible | 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics |

No se dispone en la informacion proporcionada de modelos comparables especificos para segmentacion de microplasticos en imagenes SEM con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El propio autor califica las metricas como bajas y recomienda tratar el modelo como baseline, no como detector finalizado.
- Riesgo elevado de falsos positivos y negativos: precision de caja 44.9% y recall de caja 42.2%.
- Desequilibrio notable entre clases: PET presenta recall alto (77.8%) pero precision muy baja (22.1%), mientras que PS tiene precision alta (73.2%) y recall bajo (27.4%).
- El split aleatorio 80/20 por polimero no separa por muestra completa, por lo que distintas magnificaciones de una misma muestra pueden aparecer en entrenamiento y validacion, lo que puede inflar las metricas de validacion.
- Se eliminaron 10 imagenes con etiqueta de polimero ambigua y 3 anotaciones sin imagen; el dataset resultante puede no representar toda la variabilidad del dominio original.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset MiNa en caso de uso.
- No se han publicado datos sobre sesgos, comportamiento fuera de dominio (otras tecnicas de microscopia, otras resoluciones) ni cuantizaciones validadas.
- Al ser un modelo de vision, no aplica soporte multilingue ni de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/mina-micro-nanoplastics-sem-yolo11s-seg-640-v1
- Dataset MiNa: https://huggingface.co/datasets/berkimren/mina-micro-nanoplastics-sem-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24760961
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/sem-goruntulerinde-mikro-ve-nanoplastik-parca-yolo11s-seg
- Ultralytics YOLO (libreria): https://github.com/ultralytics/ultralytics
