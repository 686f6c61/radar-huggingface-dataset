# digitalpresso/floorplan-dfine-spa

## Resumen

floorplan-dfine-spa es un detector de objetos especializado en planos arquitectonicos, concretamente en la capa de espacios y habitaciones (SPA, *spaces/rooms layer*). Lo desarrolla digitalpresso y se basa en la arquitectura D-FINE-M (HGNetv2-B2), con 19,9 millones de parametros y 128 queries de deteccion. Su proposito es localizar y clasificar estancias (salon, dormitorio, cocina, bano, balcon, etc.) dentro de dibujos de planta a resolucion completa, un problema donde los simbolos son pequenos y las paginas grandes, por lo que requiere un protocolo de inferencia por mosaicos.

Forma parte de una familia de tres modelos hermanos (objetos, espacios y estructura) que comparten una taxonomia de clases comun, de modo que sus salidas pueden fusionarse en un unico analisis de pagina. Se inicializa desde el checkpoint oficial D-FINE-M entrenado solo con COCO y se afina con planos de apartamentos coreanos (AI-Hub 71465) y suizos (Swiss Dwellings), ademas de datos sinteticos. La licencia es Apache-2.0 y el repositorio pesa unos 0,1 GB.

Es relevante para pipelines de digitalizacion de documentacion tecnica y arquitectonica, donde un detector ligero (80 MB en safetensors) capaz de ejecutarse en CPU en pocos segundos por pagina de 2048 px ofrece una alternativa practica a modelos genericos de vision. Su punto debil conocido es el rendimiento sobre el benchmark suizo, lastrado por ambiguedad de etiquetas y clases raras mas que por la localizacion en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-M (HGNetv2-B2), transformer de deteccion con 128 queries |
| Parametros totales | 19.932.061 (19,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de deteccion de imagenes); entrada por mosaicos de 1920 x 1920 px con 25 % de solapamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga en el codigo fuente D-FINE con `strict=True`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura D-FINE-M, un detector basado en transformer con backbone HGNetv2-B2 y 128 queries, que aplica refinamiento iterativo de las cajas delimitadoras. Se inicializa desde el checkpoint oficial D-FINE-M entrenado exclusivamente con COCO (sin linaje Objects365) y se afina para la tarea de deteccion de espacios en planos. La salida son cajas con etiqueta, `category_id` y puntuacion, en pixeles de la pagina.

El entrenamiento combina el conjunto AI-Hub 71465 (apartamentos coreanos, no redistribuido), Swiss Dwellings v3.0.0 (Zenodo, CC BY 4.0) y edificios sinteticos (SYNBUILD). La evaluacion se hace sobre tres semillas de entrenamiento; este repositorio contiene la semilla 0. La inferencia debe reproducir el protocolo de entrenamiento: teselado de 1920 px con 25 % de solapamiento, deteccion por mosaico y NMS por clase entre mosaicos, con umbral de puntuacion 0,3 y NMS IoU 0,6 por defecto.

## Capacidades

- Deteccion de espacios y habitaciones en planos arquitectonicos con 18 clases: living, bedroom, kitchen, bathroom, balcony, entry, closet, corridor, dining, utility, storage, multipurpose, outdoor_unit, stairs, elevator, elevator_hall, outdoor y room_generic.
- Localizacion de cajas delimitadoras a resolucion completa mediante teselado con solapamiento y NMS entre mosaicos.
- Taxonomia compartida con los modelos hermanos floorplan-dfine-obj y floorplan-dfine-str, lo que permite fusionar salidas en un unico analisis de pagina.
- Salida estructurada en JSON con etiqueta, `category_id`, `bbox` y `score`, lista para postprocesado.
- Opcion `--drop-truncated` para eliminar fragmentos cortados en los bordes interiores de los mosaicos.
- Ejecucion en CPU o GPU (`--device cpu` / `cuda:0`); una pagina de 2048 px tarda unos pocos segundos en CPU.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modo de pensamiento: es un detector de vision puro.

## Casos de uso

- Digitalizacion de archivos de planos: procesar lotes de imagenes de plantas y extraer un inventario estructurado de estancias por vivienda, usando el JSON de detecciones como base para una base de datos.
- Analisis de vivienda y tasacion: calcular el numero y tipo de habitaciones de un plano para alimentar modelos de valoracion o informes automaticos, aprovechando la deteccion de living, bedroom, kitchen y bathroom.
- Verificacion de cumplimiento normativo: comprobar que una planta incluye las estancias minimas exigidas (bano, cocina, dormitorio) detectando su presencia mediante las cajas y puntuaciones del modelo.
- Extraccion de estructura para CAD/BIM: convertir las cajas detectadas en regiones etiquetadas que sirvan de punto de partida para la vectorizacion o el modelado posterior.
- Enriquecimiento de buscadores inmobiliarios: etiquetar automaticamente imagenes de planos con los tipos de estancia presentes para mejorar la indexacion y los filtros de busqueda.
- Control de calidad de dibujos tecnicos: detectar planos incompletos o con estancias sin etiquetar comparando las detecciones con el listado esperado, gracias a la clase room_generic y a la taxonomia compartida.
- Preprocesado para pipelines multimodales: usar las cajas de estancias como regiones de interes para OCR o para modelos de vision-lenguaje que describan cada habitacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (media ± desviacion estandar sobre 3 semillas; columna de esta release, semilla 0):

| Benchmark | Metrica | 3 semillas, media ± sd | Esta release (semilla 0) |
|---|---|---|---|
| Test coreano retenido (1.204 planos, derivado de AI-Hub 71465) | mAP@0.5 | 0,954 ± 0,004 | 0,958 |
| Swiss Dwellings val | mAP@0.5 (macro por clase) | 0,498 ± 0,005 | 0,504 |
| Swiss Dwellings val | mAP@0.5:0.95 | 0,465 ± 0,005 | 0,471 |
| Swiss Dwellings val | mAP@0.5 ponderado por ground truth | 0,848 ± 0,005 | 0,850 |

AP@0.5 por clase, semilla 0, Swiss Dwellings val:

| Clase | AP@0.5 | Cajas GT |
|---|---|---|
| living | 0,753 | 2.864 |
| bedroom | 0,386 | 2.187 |
| kitchen | 0,948 | 4.356 |
| bathroom | 0,987 | 6.413 |
| balcony | 0,969 | 4.581 |
| entry | 0,012 | 16 |
| closet | 0,000 | 2 |
| corridor | 0,920 | 5.196 |
| dining | 0,042 | 145 |
| storage | 0,652 | 1.087 |
| multipurpose | 0,413 | 23 |
| stairs | 0,594 | 786 |
| elevator | 0,000 | 11 |
| outdoor | 0,074 | 83 |
| room_generic | 0,813 | 8.320 |

AP@0.5 por clase, semilla 0, test coreano retenido:

| Clase | AP@0.5 |
|---|---|
| other room (room_generic) | 0,968 |
| bedroom | 0,961 |
| bathroom | 0,981 |
| balcony | 0,948 |
| entry | 0,980 |
| kitchen | 0,955 |
| living | 0,896 |
| closet | 0,983 |
| outdoor_unit | 0,988 |
| stairs | 0,958 |
| elevator_hall | 0,914 |
| elevator | 0,974 |
| multipurpose | 0,949 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 19,9 M de parametros y 80 MB en safetensors, cabe holgadamente en cualquier GPU consumer (menos de 1 GB en FP32 para los pesos).
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no necesita VRAM significativa.
- Cabe en GPU consumer: si, en practicamente todas; tambien funciona en CPU, donde una pagina de 2048 px tarda unos pocos segundos.
- Opciones de despliegue: el codigo de inferencia propio (`inference/infer.py`) sobre el codigo fuente D-FINE fijado al commit `956d170`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de este tipo).
- Latencia y throughput: no se publican cifras de throughput; la model card solo indica que una pagina de 2048 px tarda unos pocos segundos en CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de deteccion de espacios en planos, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| floorplan-dfine-spa | 19,9 M | Deteccion de espacios/habitaciones | Mosaicos de 1920 x 1920 px | Apache-2.0 | Hugging Face |
| floorplan-dfine-obj | no disponible | Deteccion de objetos (capa hermana) | Mosaicos de 1920 x 1920 px | no disponible | Hugging Face |
| floorplan-dfine-str | no disponible | Deteccion de estructura (capa hermana) | Mosaicos de 1920 x 1920 px | no disponible | Hugging Face |

## Limitaciones y advertencias

- En Swiss Dwellings el mAP@0.5 macro es bajo (0,498 ± 0,005), dominado por ambiguedad de etiquetas y clases raras; conviene reportar tambien la media ponderada por ground truth (0,848 ± 0,005).
- Los renders suizos no incluyen mobiliario, por lo que bedroom, living y room_generic son a menudo indistinguibles; la confusion bedroom <-> room_generic es el error dominante (bedroom AP 0,39 frente a living 0,75).
- Varias clases casi no aparecen en la validacion suiza (closet 2, elevator 11, entry 16, multipurpose 23 cajas) y puntuan entre 0,00 y 0,41, lo que arrastra la media macro.
- Las etiquetas de escaleras en Swiss estan fragmentadas (escaleras de caracol como muchas cajas de peldaño), lo que limita stairs a unos 0,59 de AP.
- Las estancias de almacenamiento (storage, AP 0,65) suelen confundirse con room_generic.
- El modelo esta entrenado con planos de apartamentos coreanos, suizos y edificios sinteticos; convenciones de dibujo muy distintas (estilos de sombreado, etc.) pueden degradar el rendimiento.
- Riesgo de alucinacion de detecciones en zonas ambiguas del plano; se recomienda revisar umbrales de puntuacion y NMS segun el dominio.
- La inferencia debe reproducir el protocolo de teselado de 1920 px con 25 % de solapamiento; usar otra resolucion o sin solapamiento altera los resultados.
- La licencia Apache-2.0 permite uso comercial, pero el conjunto AI-Hub 71465 no se redistribuye y el modelo hermano depende del codigo fuente D-FINE (Apache-2.0) fijado a un commit concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digitalpresso/floorplan-dfine-spa
- Modelo hermano (objetos): https://huggingface.co/digitalpresso/floorplan-dfine-obj
- Modelo hermano (estructura): https://huggingface.co/digitalpresso/floorplan-dfine-str
- Codigo fuente D-FINE: https://github.com/Peterande/D-FINE
- Paper D-FINE (arXiv:2410.13842): https://arxiv.org/abs/2410.13842
- Dataset Swiss Dwellings v3.0.0 (Zenodo): https://doi.org/10.5281/zenodo.7788422
