# evilaliv3/rectina

## Resumen

Rectina es una familia de lectores de tinta para la reconstruccion de papiros carbonizados de Herculano a partir de tomografias de rayos X (X-ray CT), en el marco del Vesuvius Challenge. El modelo recibe un volumen de superficie renderizado a lo largo de la normal de una superficie tifxyz y asigna a cada pixel de la superficie una puntuacion float32 entre 0 y 1 que indica la probabilidad relativa de contener tinta.

Lo desarrolla el usuario evilaliv3 y se publica bajo licencia MIT en un repositorio de 2,0 GB que contiene seis checkpoints: Rectina m1, m2, m3, m4, m5 y m6. Los dos primeros se entrenaron de forma secuencial (m1 tras el primer paso de entrenamiento y m2 tras dos pasos adicionales); m3 y m4 son una segunda familia reconstruida con representaciones bicubicas (m3 al final de la etapa 2 y m4 al final de la etapa 4).

Su relevancia reside en que mejora a los lectores de referencia Reader v2 y Reader v3 en la mayoria de las unidades de evaluacion: m1 supera a Reader v2 en 12 de 14 unidades (diferencia media de AUC +0,0192) y m2 supera a Reader v3 en 11 de 14 (diferencia media +0,0104). Los checkpoints son ficheros PyTorch con configuracion embebida que reconstruye la arquitectura `vesuvius_unet_3d_stem_2d`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `vesuvius_unet_3d_stem_2d` (U-Net 3D con stem 3D, imagen de entrada de 17 x P x P) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; parche de 128 px en m1 y de 384 px en m2) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: modelo de vision, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) con configuracion embebida |

## Arquitectura y entrenamiento

Rectina es una red U-Net 3D disenada para segmentar tinta sobre superficies de papiro. Recibe un volumen de superficie renderizado a lo largo de la normal de una superficie `tifxyz` y produce una puntuacion float32 por pixel entre 0 y 1. m1 trabaja con parches de 128 pixeles y m2 con parches de 384 pixeles, segun las configuraciones de sus checkpoints.

El entrenamiento utiliza los datos abiertos del Vesuvius Challenge. El primer paso (s1) muestrea lotes de 64 parches de ocho rollos con cuotas por rollo (0139: 12, 1667: 8, Paris4: 6, 0814: 7, 0009B: 8, 0343P: 5, 0500P2: 7, 0172: 11) sobre el conjunto de etiquetas 43965c9d120c de 103 unidades (74 con etiquetas desplazadas entre resoluciones de escaneo y colocadas con transformacion y desplazamiento registrados, 5 unidades nativas con desplazamiento medido y 24 unidades compuestas). Rectina m1 es el checkpoint de ese primer paso, y m2 continuo desde m1 a traves de dos pasos adicionales cuyas cuotas por rollo no figuran en la tabla publicada de la receta. La familia m3/m4 se entreno de nuevo con la rama principal de villa, usando renderizados bicubicos de las superficies de entrenamiento, el limite de revisita del muestreador y las etapas s1, ft116k y s2 para m3, seguidas de s3 y s4 para m4. Ambos se entrenaron una sola vez, con una unica semilla.

Una comprobacion de solapamiento de claves de segmento no encontro ninguna de las 14 unidades de evaluacion entre los segmentos de las configuraciones de entrenamiento, aunque la comparacion examina segmentos concretos y no areas vecinas de un mismo volumen.

## Capacidades

- Deteccion de tinta pixel a pixel sobre superficies de papiro renderizadas a partir de tomografias de rayos X.
- Generacion de mapas de puntuacion (score maps) float32 en el rango 0-1 que ordenan (rankean) los pixeles por probabilidad relativa de contener tinta; no son probabilidades calibradas.
- Procesamiento de superficies tifxyz y de volumenes renderizados a lo largo de su normal.
- Inferencia con dos tamanos de parche segun checkpoint: 128 pixeles (m1) y 384 pixeles (m2).
- No es un modelo de lenguaje: carece de generacion de texto, razonamiento, codigo, tool calling, agentes o capacidades multilingues.
- No dispone de modo de razonamiento (etiquetas think) ni soporte de audio.

## Casos de uso

- Reconstruccion de papiros carbonizados del Vesuvius Challenge: usar Rectina para puntuar las superficies segmentadas de un rollo y localizar regiones con tinta antes de su lectura o visualizacion, aprovechando que supera a Reader v2 en 12 de 14 unidades.
- Flujos de lectura con parches grandes: emplear Rectina m2, con parche de 384 px, sobre unidades donde Reader v3 es la linea base, dado que m2 supera a v3 en 11 de 14 unidades (AUC media +0,0104).
- Analisis comparativo de metodos de deteccion: usar m3 y m4, entrenados con renderizados bicubicos y la rama principal de villa, para contrastar el efecto de la representacion sobre la deteccion de tinta.
- Investigacion academica reproducible: los seis checkpoints y las recetas (cuotas por rollo, etapas, conjunto de etiquetas 43965c9d120c) permiten repetir pasos de entrenamiento y evaluar sobre las 14 unidades indicadas.
- Priorizacion de superficies para lectura manual: dado que las puntuaciones ordenan pixeles, se pueden seleccionar las regiones de mayor puntuacion de una superficie tifxyz y concentrar el esfuerzo de lectura en ellas.
- Evaluacion de variaciones de parche: comparar directamente m1 (parche 128) frente a m2 (parche 384) sobre la misma unidad, como muestra el ejemplo del autor con la unidad ag1 (AUC 0,8395 en m1 y 0,8466 en m2).
- Linea base para nuevos lectores: usar los resultados de AUC de Rectina frente a Reader v2 y Reader v3 como referencia para validar futuros detectores de tinta.

## Benchmarks y rendimiento

El autor presenta resultados en forma de diferencias medias de AUC sobre 14 unidades de evaluacion frente a Reader v2 y Reader v3:

| Modelo | Comparado con | Unidades donde gana | Diferencia media de AUC | Notas |
|---|---|---|---|---|
| Rectina m1 | Reader v2 | 12 de 14 | +0,0192 | — |
| Rectina m2 | Reader v3 | 11 de 14 | +0,0104 | — |
| Rectina m1 | Reader v3 | 6 de 8 en held-out y 3 de 6 en control | no disponible | — |
| Rectina m4 | Reader v3 | 10 de 14 | +0,0056 | — |
| Rectina m4 | Reader v2 | 11 de 14 | +0,0175 | — |
| Rectina m3 | Reader v2 | 9 de 14 | +0,0072 | — |
| Rectina m3 | Reader v3 | 6 de 14 | -0,0047 | por debajo de v3 |

Ejemplo concreto en la unidad ag1: AUC 0,8395 para Rectina m1 y AUC 0,8466 para Rectina m2. El autor advierte de que estas diferencias son pequenas frente a la variacion entre evaluaciones y de que no se muestra dispersion entre semillas (cada modelo es una unica ejecucion), ni correccion por comparaciones multiples, ni calibracion de las puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,0 GB e incluye seis checkpoints y figuras; el tamano por checkpoint es de centenares de MB, coherente con una U-Net 3D de escala media, pero no se publican cifras de memoria.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no documentada. Dado el tamano de checkpoint, es plausible en GPUs de consumo con memoria suficiente, pero el autor no lo confirma.
- Opciones de despliegue: inferencia mediante PyTorch y el codigo `ink_detection` de villa, con el programa lector, renderizado, lectura y conversion que el autor publicara junto a la carpeta de resultados del articulo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Rendimiento frente a Reader v2/v3 | Disponibilidad |
|---|---|---|---|---|
| Rectina m1 | Lector de tinta (U-Net 3D) | MIT | +0,0192 AUC vs v2 (12/14); 6/8 held-out vs v3 | Hugging Face, carpeta m1/ |
| Rectina m2 | Lector de tinta (U-Net 3D) | MIT | +0,0104 AUC vs v3 (11/14) | Hugging Face, carpeta m2/ |
| Rectina m3/m4 | Lector de tinta (U-Net 3D) | MIT | m4: +0,0056 AUC vs v3 (10/14) y +0,0175 vs v2 (11/14); m3: +0,0072 vs v2 (9/14) y -0,0047 vs v3 (6/14) | Hugging Face, carpetas m3/ y m4/ |
| Reader v2 | Lector de tinta de referencia | no disponible en la informacion | linea base | Vesuvius Challenge (no se indica enlace) |
| Reader v3 | Lector de tinta de referencia | no disponible en la informacion | linea base | Vesuvius Challenge (no se indica enlace) |

Los parametros, contexto y formatos de Reader v2 y Reader v3 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones entre 0 y 1 son una puntuacion relativa de tinta, no una probabilidad calibrada; el propio autor lo hace constar (en linea con el README de Reader v3).
- Cada modelo es una unica ejecucion con una sola semilla; no se reporta dispersion entre semillas.
- No hay correccion por comparaciones multiples en la tabla de diferencias de AUC.
- Las diferencias de AUC frente a Reader v3 (especialmente en m3 y m4) son pequenas frente a la variacion entre evaluaciones.
- La comprobacion de solapamiento de segmentos no examina areas vecinas de un mismo volumen.
- m5 y m6 no se han comparado todavia con los lectores de referencia: m5 es una etapa intermedia (parche 128) y m6 la etapa final (parche 384).
- El programa lector, renderizado, lectura y conversion no esta publicado en este repositorio en el momento de la ficha; el autor indica que se publicara junto a la carpeta de resultados del articulo.
- No se documentan sesgos, capacidades multilingues ni idiomas: no aplica a un modelo de vision sobre datos de papiros.
- Licencia MIT: permite uso comercial y modificacion, con la advertencia habitual de ausencia de garantias.
- En produccion no se dispone de cifras de memoria, latencia ni throughput, lo que dificulta el dimensionamiento de infraestructura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/evilaliv3/rectina
- Carpeta m1 y su card: https://huggingface.co/evilaliv3/rectina/tree/main/m1 y https://huggingface.co/evilaliv3/rectina/blob/main/m1/README.md
- Carpeta m2 y su card: https://huggingface.co/evilaliv3/rectina/tree/main/m2 y https://huggingface.co/evilaliv3/rectina/blob/main/m2/README.md
- Carpeta m3 y su card: https://huggingface.co/evilaliv3/rectina/tree/main/m3 y https://huggingface.co/evilaliv3/rectina/blob/main/m3/README.md
- Carpeta m4 y su card: https://huggingface.co/evilaliv3/rectina/tree/main/m4 y https://huggingface.co/evilaliv3/rectina/blob/main/m4/README.md
- Carpeta m5 y su card: https://huggingface.co/evilaliv3/rectina/tree/main/m5 y https://huggingface.co/evilaliv3/rectina/blob/main/m5/README.md
- Carpeta m6 y su card: https://huggingface.co/evilaliv3/rectina/tree/main/m6 y https://huggingface.co/evilaliv3/rectina/blob/main/m6/README.md
- Vesuvius Challenge: https://scrollprize.org
- Repositorio de pipeline (commit de lanzamiento): https://github.com/evilaliv3/vesuvius-challenge-pipeline/commit/e4001d64956660fd5fe6c7a55e227d8eacccfdb1
- Articulo (PDF): https://github.com/evilaliv3/vesuvius-challenge-pipeline/blob/e4001d64956660fd5fe6c7a55e227d8eacccfdb1/article.pdf (enlace inferido a partir del commit citado; la URL completa no aparece literalmente en la informacion)
