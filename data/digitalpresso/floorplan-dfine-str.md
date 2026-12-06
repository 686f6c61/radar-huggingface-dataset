# digitalpresso/floorplan-dfine-str

## Resumen

floorplan-dfine-str es un detector de objetos especializado en la capa estructural (STR) de planos arquitectonicos. Lo desarrolla digitalpresso y forma parte de una familia de tres modelos hermanos (str, obj y spa) que comparten una taxonomia de clases comun, de modo que sus salidas pueden fusionarse en un unico parseo de pagina. Resuelve un problema concreto: localizar muros, puertas, ventanas y barandillas en dibujos de planta a resolucion completa, algo que los detectores genericos no hacen bien porque los simbolos son pequenos y las laminas son enormes.

Tecnicamente es un D-FINE-M con backbone HGNetv2-B2, 19,9 millones de parametros, 256 queries y pesos en safetensors de unos 80 MB. Se inicializa desde el checkpoint oficial D-FINE-M entrenado solo con COCO (sin linaje Objects365) y se entrena con datos de AI-Hub 71465 (Corea), Swiss Dwellings v3.0.0, SYNBUILD-3D y Floorplan Synthetic 2500. La licencia es Apache-2.0 y el repo ocupa 0,1 GB.

Es relevante ahora porque la digitalizacion de planos sigue siendo un cuello de botella en arquitectura, inmobiliaria y facility management, y este modelo ofrece una pieza acotada y bien documentada de ese pipeline: deteccion pura, con metricas por clase y por semilla, reproducible con el codigo de inferencia incluido y sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-M (backbone HGNetv2-B2), detector transformer con 256 queries |
| Parametros totales | 19.904.323 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por objetos; entrada por teselas de 1920 x 1920 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no procesa texto; las clases son wall, door, window, railing) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga con strict=True en el codigo upstream D-FINE fijado al commit 956d170) |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos basado en transformer con un mecanismo de refinamiento de cajas (fine-grained distribution refinement) sobre 256 queries, apoyado en un backbone convolucional HGNetv2-B2. El modelo parte del checkpoint oficial D-FINE-M entrenado exclusivamente con COCO y se reentrena para la tarea de planos. La inferencia debe reproducir el protocolo de entrenamiento: teselas de 1920 px con 25 % de solapamiento, deteccion por tesela y NMS por clase entre teselas.

Los datos de entrenamiento combinan cuatro fuentes: AI-Hub 71465 (apartamentos coreanos, no redistribuido), Swiss Dwellings v3.0.0 (Zenodo, CC BY 4.0), SYNBUILD-3D (Stanford Digital Repository, CC BY 4.0) y Floorplan Synthetic 2500 (figshare, CC BY 4.0). Se aplica una augmentacion de degradacion tipo escaneo o reimpresion sobre la mitad de las teselas de entrenamiento (perdida de resolucion, desenfoque, cambios de nivel de papel y tinta, ruido y artefactos JPEG). Los muros suizos se rederivaron desde la geometria vectorial para ajustarse a la convencion de segmento entre huecos usada en AI-Hub. No se documenta el numero exacto de tokens ni el volumen total de imagenes de entrenamiento.

## Capacidades

- Deteccion de objetos en planos arquitectonicos para cuatro clases: wall (id 1), door (id 2), window (id 3) y railing (id 4).
- Salida en JSON con etiqueta, category_id, bbox [x, y, w, h] y score, en pixeles de pagina.
- Deteccion por teselas de 1920 px con 25 % de solapamiento y NMS por clase (score > 0,3 e IoU 0,6 por defecto, configurables en config.json).
- Opcion --drop-truncated para eliminar fragmentos cortados en los bordes interiores de tesela.
- Fusion con los modelos hermanos obj y spa gracias a la taxonomia compartida (id = indice de taxonomia + 1).
- Ejecucion en CPU (una pagina de 2048 px tarda unos segundos) o en GPU (--device cuda:0).
- No incluye OCR, lectura de cotas, poligonos de habitaciones ni deteccion de texto.

## Casos de uso

- Digitalizacion masiva de archivos de planos: procesar lotes de laminas escaneadas con el pipeline de teselado incluido y obtener un JSON de muros, puertas y ventanas por pagina para indexar el archivo.
- Inventario de huecos en edificios existentes: contar puertas y ventanas por planta a partir de PDF rasterizados, util para auditorias energeticas y estudios de rehabilitacion.
- Generacion de gemelos digitales preliminares: usar las cajas de muros y huecos como base geometrica antes de un modelado BIM mas fino, combinando la salida STR con la capa de objetos (obj) y espacios (spa).
- Control de calidad de planos CAD exportados: detectar simbolos de puerta o ventana ausentes o duplicados comparando la deteccion con la capa vectorial original.
- Investigacion en analisis de documentos tecnicos: el modelo sirve como baseline reproducible (tres semillas, conjuntos de validacion separados por edificio) para comparar metodos de parsing de planos.
- Preprocesado para pipelines de vision de planta completa: alimentar un modulo posterior de reconocimiento de estancias o de rutas de evacuacion con las cajas estructurales ya localizadas.
- Analisis de vivienda suiza: al estar entrenado con Swiss Dwellings, es adecuado para procesar planos de apartamentos suizos con la convencion de muro segmentado.

## Benchmarks y rendimiento

Media ± desviacion estandar sobre 3 semillas de entrenamiento; el repo contiene la semilla 0.

| Benchmark | Metrica | 3 semillas (media ± sd) | Esta release (semilla 0) |
|---|---|---|---|
| Test coreano retenido (1.453 planos, derivado de AI-Hub 71465) | mAP@0.5 | 0,952 ± 0,000 | 0,952 |
| Swiss Dwellings val | mAP@0.5 | 0,889 ± 0,001 | 0,890 |
| Swiss Dwellings val | mAP@0.5:0.95 | 0,761 ± 0,001 | 0,761 |
| SYNBUILD-3D val | mAP@0.5 | 0,989 ± 0,000 | 0,989 |
| SYNBUILD-3D val | mAP@0.5:0.95 | 0,970 ± 0,013 | 0,968 |
| Floorplan Synthetic 2500 val | mAP@0.5 | 0,993 ± 0,000 | 0,993 |
| Floorplan Synthetic 2500 val | mAP@0.5:0.95 | 0,991 ± 0,000 | 0,991 |

AP@0.5 por clase, semilla 0, Swiss Dwellings val:

| Clase | AP@0.5 | Cajas GT |
|---|---|---|
| wall | 0,813 | 166.331 |
| door | 0,928 | 50.358 |
| window | 0,987 | 23.249 |
| railing | 0,831 | 16.071 |

AP@0.5 por clase, semilla 0, test coreano retenido: wall 0,928, window 0,969, door 0,960. En SYNBUILD-3D val, semilla 0: wall 0,988, door 0,990, window 0,990.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 19,9 M de parametros y pesos de 80 MB, cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) o profesional (A100, H100); el modelo no aprovecha la capacidad de estas ultimas por su tamano.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas con soporte CUDA.
- CPU: viable; una pagina de 2048 px tarda unos segundos en CPU segun la model card.
- Opciones de despliegue: el codigo de inferencia propio (inference/infer.py) sobre el codigo upstream D-FINE fijado al commit 956d170; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no se publican cifras de throughput; solo la referencia cualitativa de "unos segundos por pagina de 2048 px en CPU".

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| floorplan-dfine-str (este) | 19,9 M | Deteccion estructural en planos (4 clases) | Teselas 1920 x 1920 px | Apache-2.0 | Hugging Face |
| D-FINE-M oficial (COCO) | ~19,9 M | Deteccion de objetos genericos (80 clases COCO) | Imagenes naturales | Apache-2.0 | GitHub Peterande/D-FINE |
| floorplan-dfine-obj | no disponible | Capa de objetos del mismo pipeline | Teselas 1920 x 1920 px | Apache-2.0 | Hugging Face |
| floorplan-dfine-spa | no disponible | Capa de espacios del mismo pipeline | Teselas 1920 x 1920 px | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos hermanos ni de comparativas con otros detectores de planos en la informacion proporcionada.

## Limitaciones y advertencias

- Convencion de muro: un muro es un segmento recto entre huecos (convencion AI-Hub); los muros no ortogonales se encajan en cajas axis-aligned, lo que produce cajas holgadas.
- El AP de muro en Swiss (0,81) es inferior al de puerta y ventana porque los segmentos son finos y estan muy juntos.
- La clase railing solo esta anotada en Swiss Dwellings y su AP (0,83) es menor que en una version interna previa con muros tipo blob (0,89), por confusion entre muros finos y barandillas.
- SYNBUILD-3D y Floorplan Synthetic 2500 son sinteticos y estan casi saturados (mAP@0.5 en torno a 0,99), por lo que dicen poco sobre planos reales.
- El modelo detecta segmentos de muro como cajas, no lineas centrales ni poligonos.
- Convenciones de dibujo muy distintas (tramados, esquemas de color CAD, bocetos a mano) quedan fuera de distribucion.
- Escala: en entrenamiento una puerta mide unos 60-70 px; los rasterizados de menor resolucion deben reescalarse antes de la inferencia.
- Escaneos muy degradados, sobre todo reescalados a la baja, aumentan los falsos negativos y positivos pese a la augmentacion de degradacion.
- Solo deteccion: no hay poligonos de habitaciones, OCR, lectura de cotas ni texto.
- Licencia Apache-2.0 permite uso comercial, pero los datos de AI-Hub 71465 no se redistribuyen y las condiciones de las fuentes de entrenamiento deben revisarse para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digitalpresso/floorplan-dfine-str
- Modelo hermano (objetos): https://huggingface.co/digitalpresso/floorplan-dfine-obj
- Modelo hermano (espacios): https://huggingface.co/digitalpresso/floorplan-dfine-spa
- Codigo upstream D-FINE (commit 956d170): https://github.com/Peterande/D-FINE
- Swiss Dwellings v3.0.0: https://doi.org/10.5281/zenodo.7788422
- SYNBUILD-3D (Stanford Digital Repository): https://purl.stanford.edu/kz908vb7844
- Paper SYNBUILD-3D: https://arxiv.org/abs/2508.21169
- Paper D-FINE: https://arxiv.org/abs/2410.13842
- Floorplan Synthetic 2500 (figshare): https://figshare.com/articles/28282802
