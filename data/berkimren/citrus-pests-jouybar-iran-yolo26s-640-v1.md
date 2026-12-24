# berkimren/citrus-pests-jouybar-iran-yolo26s-640-v1

## Resumen

`citrus-pests-jouybar-iran-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, publicado por el usuario berkimren, especializado en la deteccion de plagas de citricos en huertos de Jouybar (Iran). El modelo distingue 10 clases de plagas (entre ellas *Dialeurodes citri*, *Planococcus citri*, *Aonidiella aurantii*, *Icerya purchasi*, pulgones, minadores de hojas y colonias densas de *Parlatoria ziziphi*) sobre imagenes de movil de 512x512 px.

Se trata de un baseline entrenado desde pesos preentrenados en COCO a resolucion de 640 px durante un maximo de 100 epocas en una sola GPU, sobre un conjunto de 468 imagenes y 2.160 cajas anotadas. Su relevancia es acotada pero util: permite prototipar sistemas de vision artificial para agricultura de precision con un coste de computo muy bajo, aunque el reducido tamano del dataset y el rendimiento irregular por clase limitan su uso en produccion sin reentrenamiento o validacion adicional en campo.

El repositorio no publica informacion sobre arquitectura interna, parametros ni contexto, por lo que las filas correspondientes de la tabla tecnica figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (familia de deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 para los pesos; dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | no disponible (la model card referencia `best.pt`, formato de Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26S de Ultralytics, variante pequena (sufijo `s`) del modelo YOLO26, orientada a deteccion de objetos en una sola etapa. Se entreno partiendo de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas, sobre una unica GPU en la plataforma EVREN. No se proporcionan detalles sobre el backbone concreto, el numero de parametros, las funciones de perdida ni si se aplicaron tecnicas adicionales de aumento de datos o reentrenamiento fino.

El conjunto de entrenamiento, `berkimren/citrus-pests-jouybar-iran-yolo`, consta de 468 imagenes de movil de 512x512 px con 2.160 cajas delimitadoras derivadas de 2.158 poligonos fuente. El reparto de datos se mantuvo a nivel de imagen con una division aleatoria 330/93/45 (entrenamiento/validacion/prueba). Se corrigieron dos nombres de clase segun el README original (Diaspididae pasa a *Aonidiella aurantii*, y "dens Parlatoria ziziphi" se trata como clase de colonia densa) y se eliminaron 12 imagenes sin etiquetas. La anotacion corrio a cargo de un unico anotador y, en las colonias densas, no todos los insectos estan etiquetados, lo que introduce ruido de etiquetado.

## Capacidades

- Deteccion de objetos en imagenes de campo con 10 clases de plagas de citricos: *Dialeurodes citri*, *Planococcus citri*, *Aonidiella aurantii*, *Parlatoria ziziphi*, *Lepidosaphes beckii*, *Icerya purchasi*, *Pulvinaria aurantii*, pulgones (aphids), minadores de hojas (leafminer) y colonia densa de *Parlatoria ziziphi*.
- Inferencia sobre imagenes individuales a 640 px mediante la libreria `ultralytics` (`model.predict`).
- Localizacion mediante cajas delimitadoras y etiquetado de clase con puntuaciones de confianza.
- Integrable en flujos de procesado por lotes con `huggingface_hub` y `ultralytics`.
- Sin capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- El modelo esta optimizado para el dominio especifico de huertos de Jouybar, Iran, con imagenes de movil en condiciones de campo.

## Casos de uso

- **Monitorizacion fitosanitaria en campo:** procesar imagenes de movil tomadas por tecnicos agricolas durante inspecciones y registrar automaticamente detecciones por parcela, aprovechando la resolucion de 640 px y la API de `ultralytics`.
- **Triage por severidad:** usar las cajas delimitadoras y sus confianzas para priorizar parcelas con mayor numero de detecciones o con clases de mayor riesgo fitosanitario antes de una visita presencial.
- **Prototipado de aplicaciones agricolas:** servir como punto de partida para construir un pipeline de deteccion de plagas en una aplicacion movil o dashboard, dado su bajo coste computacional y la simplicidad de la API.
- **Generacion de datos anotados y reentrenamiento:** usar el modelo como preetiquetador para acelerar la anotacion de nuevas imagenes de campo, especialmente en las clases con peor rendimiento (leafminer, *Pulvinaria aurantii*).
- **Investigacion en agricultura de precision:** emplear el modelo como baseline reproducible con pesos y dataset publicados para comparar arquitecturas o estrategias de aumento de datos en deteccion de plagas.
- **Integracion en sistemas de aviso local:** desplegar en un dispositivo de borde (edge) en campo para procesar imagenes capturadas periodicamente y enviar alertas cuando la confianza agregada supere un umbral configurado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados). Dataset: *Citrus pest detection in orchards of Jouybar, Iran (10 classes)*.

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,62524 (62,5 %) |
| box mAP@50-95 | 0,38407 (38,4 %) |
| Precision | 66,4 % |
| Recall | 56,7 % |

Rendimiento por clase (AP@50 / precision / recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Dialeurodes citri | 99,5 % | 100,0 % | 98,7 % |
| Planococcus citri | 72,8 % | 66,4 % | 76,2 % |
| Aonidiella aurantii | 72,2 % | 66,1 % | 57,5 % |
| Parlatoria ziziphi | 67,2 % | 71,2 % | 55,8 % |
| Lepidosaphes beckii | 67,1 % | 75,5 % | 56,0 % |
| aphids | 61,8 % | 69,8 % | 41,4 % |
| Parlatoria ziziphi dense colony | 61,8 % | 53,3 % | 63,1 % |
| Icerya purchasi | 59,0 % | 63,4 % | 54,5 % |
| Pulvinaria aurantii | 38,0 % | 53,8 % | 30,8 % |
| leafminer | 26,4 % | 44,7 % | 32,0 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para la familia YOLO26S a 640 px en `best.pt` (precision completa) el consumo tipico en GPU consumer es del orden de unos pocos GB, pero no hay dato publicado por el autor.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una sola GPU en la plataforma EVREN; la variante `s` de Ultralytics se usa habitualmente en GPUs consumer.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer recientes, dado el tamano `s` y la resolucion de 640 px, aunque no se aporta medicion exacta.
- Opciones de despliegue: `ultralytics` (API oficial de Python), exportacion a formatos ONNX, TensorRT, OpenVINO u otros soportados por Ultralytics; despliegue en CPU via `torch` o exportado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la documentacion del autor. La comparativa mas directa seria frente a otras variantes de la familia YOLO (YOLO26 de mayor o menor tamano) o frente a YOLOv8/YOLO11 entrenados sobre el mismo dataset, pero no hay resultados publicados para esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Metrica en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citrus-pests-jouybar-iran-yolo26s-640-v1 | no disponible | no disponible | mAP@50 = 62,5 % | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO sobre el mismo dataset | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dataset pequeno (468 imagenes, un solo anotador) y con ruido de etiquetado en colonias densas, donde no todos los insectos estan anotados.
- Rendimiento muy desigual por clase: *leafminer* (AP@50 26,4 %) y *Pulvinaria aurantii* (38,0 %) son muy bajos; el resto ronda entre el 59 % y el 99,5 %.
- Especificidad de dominio: entrenado solo con imagenes de movil de huertos de Jouybar, Iran; su generalizacion a otras camaras, iluminaciones o regiones no esta validada.
- El mAP@50-95 global de 38,4 % indica que las cajas delimitadoras no son muy precisas; puede ser insuficiente para aplicaciones que requieran localizacion fina.
- Licencia AGPL-3.0 en los pesos, impuesta por Ultralytics: el uso comercial requiere una licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0, por lo que se debe citar a sus autores (Yoosefi Lafooraki, E., & Shayanmehr, M., 2026, Zenodo) en cualquier uso derivado.
- Riesgo de falsos positivos y negativos en clases raras o en imagenes con condiciones distintas a las de entrenamiento; cualquier uso en produccion deberia incluir validacion en campo y umbrales de confianza calibrados.
- No se ha verificado el rendimiento declarado por el autor (metricas marcadas como `verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/citrus-pests-jouybar-iran-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/citrus-pests-jouybar-iran-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.25292487
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/narenciye-zararlisi-tespiti-jouybar-bahceleri-yolo26s
