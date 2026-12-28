# berkimren/flounder-retina-nuclei-yolo11s-seg-640-v1

## Resumen

Flounder-retina-nuclei-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, ajustado para detectar y segmentar núcleos celulares en montajes completos de retina de lenguado (rodaballo) mediante imágenes de microscopía confocal con tinción DAPI. Lo publica el usuario de Hugging Face berkimren y resuelve un problema acotado: la cuantificación y morfometría automatizada de núcleos en preparaciones histológicas de retina, una tarea que tradicionalmente se realiza a mano o con pipelines de visión clásica.

El modelo se entrenó desde pesos preentrenados en COCO, a una resolución de entrada de 640 píxeles, durante un máximo de 100 épocas y en una única GPU. El conjunto de datos asociado contiene 200 teselas de 512x512 píxeles con 6.937 polígonos extraídos de 50 campos anotados de 1024x1024 píxeles con 6.602 núcleos. Se trata de un modelo monocategoría ("cell nucleus") cuyo interés radica en servir como línea base reproducible para segmentación celular en imágenes biológicas, con métricas declaradas de caja del 95,2 % de mAP@50 y del 55,1 % de mAP@50-95.

No es un modelo de lenguaje ni multimodal general: es un detector-segmentador de imagen específico de dominio, con un repositorio de tamaño declarado de 0,0 GB y licencia AGPL-3.0 heredada del framework Ultralytics, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), segmentacion de instancias en una etapa |
| Parametros totales | no disponible (clase "S" de la familia YOLO11-SEG; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `.pt`; no se citan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no aplica (entrada de imagen, salida de mascaras y cajas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

YOLO11S-SEG es un modelo de segmentacion de instancias en una sola etapa: una red troncal y cuello de tipo convolucional con agregacion multi-escala, seguida de cabezas que predicen simultaneamente cajas delimitadoras y prototipos de mascara por instancia. El ajuste parte de pesos preentrenados en COCO, se ejecuta a 640 px de resolucion y con un limite de 100 epocas sobre una sola GPU. El autor no detalla hiperparametros, funcion de perdida, aumento de datos ni si hubo fases adicionales de refinamiento.

Los datos de entrenamiento proceden del dataset `berkimren/flounder-retina-nuclei-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.23250454): 200 teselas de 512x512 px y 6.937 poligonos, recortadas de 50 campos anotados de 1024x1024 px que contienen 6.602 nucleos. La division se realizo por especimen (128 / 44 / 28), lo que evita fuga de informacion entre conjuntos. Se excluyeron 272 fragmentos de borde muy pequenos, y los nucleos cruzados por una linea de corte pueden aparecer duplicados en dos teselas. El entrenamiento se llevo a cabo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de nucleos celulares (mascara por objeto y caja delimitadora) en imagenes de microscopia confocal con tincion DAPI.
- Deteccion en una unica clase: "cell nucleus".
- Inferencia sobre teselas o imagenes de al menos 640 px, con escalado interno a `imgsz=640`.
- Salida compatible con el API de `ultralytics` (`model.predict(...)`, `results[0].show()`), por lo que se obtienen cajas, scores, mascaras y conteos por imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision.
- No se declaran capacidades multilingues, de audio, de video ni de modo de razonamiento.
- No se documenta soporte de entrenamiento continuado, destilacion ni variantes de clasificacion adicionales.

## Casos de uso

- Cuantificacion automatizada de densidad de nucleos en montajes de retina: el modelo predice mascaras individuales, lo que permite contar nucleos por campo y calcular densidades celulares por region sin anotacion manual.
- Morfometria celular en estudios de neurobiologia: a partir de las mascaras se extraen area, perimetro, excentricidad y orientacion de cada nucleo, utiles para comparar condiciones experimentales o grupos de especimenes.
- Pipelines de analisis histologico en CPU: el entrenamiento y el uso documentados estan orientados a ejecucion ligera; el modelo YOLO11-S puede desplegarse en estaciones de laboratorio sin GPU dedicada, segun el flujo descrito en el dataset de origen.
- Control de calidad de tincion y adquisicion: detectar campos con baja densidad de nucleos o con artefactos de foco, usando el numero y el score medio de detecciones como indicador.
- Etiquetado asistido (pre-anotacion) para nuevos lotes de imagenes: las mascaras predichas sirven como inicializacion que un biologo revisa y corrige antes de reentrenar.
- Segmentacion previa a analisis de expresion o colocalizacion: las mascaras de nucleos actuan como regiones de interes para medir intensidades de otros canales de fluorescencia.
- Reproducibilidad de estudios: al estar publicados el dataset, el DOI y los pesos, se puede replicar el pipeline de conteo y morfometria de nucleos en retinas de lenguado con trazabilidad completa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), sobre el dataset "Cell nucleus segmentation in flounder retinal wholemounts (DAPI, confocal, 1 class)":

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 95,216 % (0,95216) | 95,2 % |
| mAP@50-95 | 55,099 % (0,55099) | 54,7 % |
| Precision | 92,4 % | 92,0 % |
| Recall | 88,0 % | 88,1 % |

Desglose por clase (declarado en la model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| cell nucleus | 95,2 % | 92,5 % | 87,9 % |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la clase "S" de YOLO11-SEG y la resolucion de 640 px, el modelo es de tamano reducido y cabe con holgura en GPU de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles en la documentacion; el entrenamiento se realizo en 1 GPU sin especificar modelo.
- GPU de consumo: no se confirma compatibilidad concreta, si bien el modelo de origen del dataset se describe como ejecutable integramente en CPU.
- Opciones de despliegue: libreria `ultralytics` (flujo oficial mostrado con `huggingface_hub` + `YOLO(...)`), y exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) que el autor no documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flounder-retina-nuclei-yolo11s-seg-640-v1 | no disponible (YOLO11S-SEG) | 640 px de entrada | 95,2 % (caja) | AGPL-3.0 | Hugging Face, 0 descargas, 1 like |
| YOLO11S-SEG preentrenado en COCO (base) | no disponible | 640 px | no disponible en la informacion | AGPL-3.0 | Ultralytics |
| Otros segmentadores de nucleos (Cellpose, StarDist) | no disponible en la informacion | variable | no disponible en la informacion | no disponible | no disponible |

No se han proporcionado datos comparativos de terceros, por lo que la comparativa se limita a la relacion con el modelo base de Ultralytics del que derivan los pesos.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente en retinas de lenguado con tincion DAPI y microscopia confocal; el rendimiento en otras especies, tejidos, canales o modalidades de microscopia no esta validado.
- Una unica clase: no distingue tipos celulares ni estados del nucleo.
- Fragmentos de borde: la teselacion puede duplicar nucleos cortados por la linea de corte y se excluyeron 272 fragmentos muy pequenos, lo que sesga la sensibilidad hacia objetos pequenos en los bordes.
- Division pequena: 28 teselas de test, lo que implica alta varianza en las metricas; las cifras son declaradas por el autor y no estan verificadas (`verified: false` en el model-index).
- Riesgo de falsos positivos y negativos en campos con baja relacion senal-ruido, desenfoque o solapamiento de nucleos, no cuantificado en la informacion disponible.
- Licencia AGPL-3.0 en los pesos por usar Ultralytics: el uso comercial exige una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y conllevan obligacion de citar a los autores.
- El dataset de origen se declara "research use only", lo que debe verificarse antes de cualquier aplicacion clinica o comercial.
- No hay informacion sobre sesgos por lotes, calibracion de umbrales de confianza ni sobre estabilidad de la mascara a distintas resoluciones de entrada.
- Uso en produccion: sin cifras de latencia, sin formatos exportados documentados y con 0 descargas registradas, por lo que debe validarse internamente antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/flounder-retina-nuclei-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/flounder-retina-nuclei-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23250454
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/pisi-baligi-retinasinda-hucre-cekirdegi-bolut-yolo11s-seg
- Referencia a citar (Usatov, I., & Pushchin, I., 2026): https://doi.org/10.5281/zenodo.23250454
