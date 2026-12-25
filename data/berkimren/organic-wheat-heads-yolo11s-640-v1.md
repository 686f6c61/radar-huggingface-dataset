# berkimren/organic-wheat-heads-yolo11s-640-v1

## Resumen

`organic-wheat-heads-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, especializado en la deteccion y el conteo de espigas de trigo en cultivo ecologico. Lo publica el usuario berkimren en Hugging Face y se ha entrenado sobre el dataset propio `berkimren/organic-wheat-heads-yolo`, con imagenes nadir de 1000x1000 px capturadas en plena floracion (BBCH 65) en Brandeburgo, Alemania. El modelo resuelve una unica clase (`wheat head`) y su salida permite cuantificar la densidad de espigas por superficie, un dato directamente util para estimar el rendimiento del cultivo.

Se trata de un baseline entrenado desde pesos preentrenados en COCO, a resolucion de 640 px y durante un maximo de 100 epoch en una sola GPU. El repositorio ocupa 0,0 GB y los pesos se distribuyen en formato `.pt` de Ultralytics. Su interes practico es acotado pero muy concreto: ofrece un punto de partida reproducible y ligero para pipelines de fenotipado vegetal, con metricas declaradas de mAP@50 del 92,5 % y mAP@50-95 del 64,3 %.

La relevancia de este tipo de modelos radica en que el conteo de espigas es una de las medidas fenotipicas mas costosas de realizar manualmente en campo, y una red de deteccion de rango medio como YOLO11S puede ejecutarse en hardware modesto (GPU de consumo o incluso CPU), lo que facilita su despliegue en flujos de trabajo agricola y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `.pt`; la libreria Ultralytics permite exportar a otros formatos, no documentado en la ficha) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 para los pesos (uso comercial requiere licencia enterprise de Ultralytics); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics YOLO), archivo `best.pt` |
| Resolucion de inferencia | 640 px |
| Numero de clases | 1 (`wheat head`) |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S de Ultralytics, un detector de una etapa con backbone y cabeza acoplados orientados a la deteccion rapida de cajas delimitadoras. Se inicializa desde pesos preentrenados en COCO y se ajusta con un entrenamiento de hasta 100 epoch a 640 px sobre una unica GPU. La ficha no detalla la composicion exacta del backbone, el uso de tecnicas como attention lineal o decodificacion especulativa, ni la presencia de aumentos de datos especificos.

Los datos de entrenamiento provienen de `berkimren/organic-wheat-heads-yolo` (CC BY 4.0, DOI 10.5281/zenodo.23503648): 104 imagenes nadir de 1000x1000 px adquiridas en plena floracion (BBCH 65), con 7.722 cajas anotadas, cada imagen cubriendo 0,25 m². Las etiquetas originales proceden de software de deteccion con anotacion manual adicional. El conjunto no traia una particion definida, por lo que se realizo una division aleatoria por punto de muestreo (73 / 16 / 15) manteniendo juntas las fotos de un mismo punto; ambos campos pueden aparecer en cualquier particion. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una unica clase: espigas de trigo (`wheat head`).
- Conteo derivado del numero de cajas detectadas, aplicable a estimacion de densidad de espigas por unidad de superficie.
- Inferencia sobre imagenes nadir a 640 px con la API estandar de Ultralytics (`model.predict`).
- Integracion directa con la libreria `ultralytics` y descarga desde Hugging Face mediante `huggingface_hub`.
- No incluye soporte de tool calling, agentes, razonamiento multietapa ni capacidades multilingues.
- No dispone de modo thinking ni de capacidades de vision multimodal (clasificacion o VQA); su unica modalidad es deteccion sobre imagen.

## Casos de uso

- Conteo automatizado de espigas en parcelas experimentales: el modelo detecta cada espiga y permite calcular densidad por metro cuadrado a partir de la superficie conocida de la imagen (0,25 m² en el conjunto original), reduciendo el recuento manual en ensayos agronomicos.
- Estimacion temprana de rendimiento: la densidad de espigas obtenida mediante deteccion sirve como variable predictora en modelos de rendimiento para cultivo ecologico, combinable con datos meteorologicos y de fenologia.
- Monitorizacion con dron sobre cultivo ecologico: al operar a 640 px y sobre imagenes nadir, es adecuado para vuelos de dron con camara multiespectral o RGB y permite procesar lotes de imagenes en backend.
- Fenotipado en investigacion de mejora vegetal: el modelo puede integrarse en pipelines de analisis de imanes para comparar genotipos y practicas agronomicas, dado que la division del dataset es reproducible.
- Baseline para reentrenamiento: los autores presentan el modelo como baseline; un equipo puede tomar `best.pt` como punto de partida y ajustarlo con nuevas imagenes de sus propios campos o variedades.
- Control de calidad de anotaciones: el detector puede utilizarse como preetiquetador en herramientas de etiquetado para acelerar la creacion de nuevos conjuntos de datos de espigas.
- Despliegue en campo con hardware modesto: al ser YOLO11S a 640 px y con pesos ligeros, puede ejecutarse en estaciones de campo con GPU de gama media o en CPU, aunque no se documentan latencias medidas en la ficha.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) se obtuvieron sobre el dataset `berkimren/organic-wheat-heads-yolo`:

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 92,5 % (0,92501) |
| mAP@50-95 (box) | 64,3 % (0,64272) |
| Precision (box) | 89,8 % |
| Recall (box) | 85,8 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wheat head | 92,7 % | 90,0 % | 85,9 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO11S a 640 px en FP32 se suele requerir un rango de 1-2 GB en inferencia, pero la ficha no aporta cifras medidas.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una unica GPU en la plataforma EVREN sin detallar el modelo de GPU.
- Compatibilidad con GPU de consumo: por el tamano de la red (YOLO11S) y la resolucion, es previsible que quepa en GPU de consumo, aunque no se documento ningun caso concreto.
- Opciones de despliegue: inferencia nativa con `ultralytics` (`YOLO` y `model.predict`), descarga mediante `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: no disponibles; la ficha no incluye mediciones de tiempo de inferencia ni FPS.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. La ficha no incluye referencias a otros detectores de espigas de trigo, como variantes de la Global Wheat Head Detection (GWHD) o modelos YOLO de mayor/menor tamano, por lo que la comparativa cuantitativa queda como "no disponible".

| Modelo | Parametros | Contexto | Rendimiento (mAP@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| organic-wheat-heads-yolo11s-640-v1 | no disponible | no aplica | 92,5 % | AGPL-3.0 (comercial requiere enterprise) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso comercial restringido: los pesos son AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia enterprise de Ultralytics, lo que limita su adopcion en productos propietarios.
- Licencia de datos: el conjunto de entrenamiento es CC BY 4.0; cualquier uso derivado debe citar a los autores del dataset (Donat, M., 2026, DOI 10.5281/zenodo.23503648).
- Conjunto de datos pequeno y de un solo dominio: 104 imagenes de 1000x1000 px en plena floracion (BBCH 65) en Brandeburgo, Alemania, con una unica clase. El modelo puede degradarse con otras variedades, condiciones de iluminacion, resoluciones, densidades de cultivo o paises.
- Riesgo de sobreajuste: entrenamiento de hasta 100 epoch con solo 104 imagenes, aunque parte de pesos COCO. Los autores no reportan curvas de validacion ni tecnicas de regularizacion.
- Particion debil: la division 73/16/15 es aleatoria por punto de muestreo y ambos campos aparecen en todas las particiones, lo que puede inflar ligeramente las metricas de validacion por correlacion espacial.
- Metricas no verificadas: los valores de mAP@50 y mAP@50-95 aparecen con `verified: false` en el model-index.
- Limitaciones de idioma: no aplica como modelo de vision; no procesa texto.
- Alucinacion: no procede en sentido generativo, pero si puede producir falsas detecciones o conteos erroneos en imagenes fuera de dominio; conviene umbralizar las confidencias.
- Contexto agronomico limitado: no detecta otras estructuras de la planta (hojas, tallos, espigas verdes o enfermedades); su salida es exclusivamente cajas de espigas.
- Repositorio sin trafico: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de uso comunitario y de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/organic-wheat-heads-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/organic-wheat-heads-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.23503648
- Pagina de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/organik-bugdayda-basak-tespiti-ve-sayimi-bran-yolo11s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
