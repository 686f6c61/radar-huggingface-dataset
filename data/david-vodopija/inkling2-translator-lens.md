# david-vodopija/inkling2-translator-lens

## Resumen

`david-vodopija/inkling2-translator-lens` es un repositorio de pesos auxiliares (no un modelo base) publicado por el usuario david-vodopija en Hugging Face, con fecha de creacion el 29 de noviembre de 2026 y ultima actualizacion el 28 de diciembre de 2026. El repositorio ocupa 83,8 GB y se distribuye bajo licencia MIT. Actua como una entrada a la "Looped Lens Challenge" y depende por completo de las activaciones de otro modelo: `thinkingmachines/Inkling-2-Mini`.

El contenido principal es `lens.safetensors`, que almacena, para las visitas 43-47 (mas una compuerta de enrutador en la visita 42), un gate de 6 vias en float32 y ocho traductores de rango 64 en float16: los regimenes 0-5, un regimen `gen` de respaldo y un regimen `0q` para preguntas de una sola palabra leidas en el ultimo signo de interrogacion. El repositorio incluye ademas lectores lineales y clasificadores de una capa oculta para tareas especificas (rimas en pareados, colores en parches de imagen, descripcion de imagen completa y edicion de estados ocultos de texto).

Su relevancia es metodologica: demuestra una tecnica de lectura y edicion de representaciones internas de un modelo concreto mediante mapas lineales o de bajo rango ajustados con el modelo congelado, en lugar de reentrenar el modelo base. No aporta pesos de un modelo generativo propio ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de interpretabilidad/lente: compuertas y traductores de rango 64 sobre visitas internas del modelo base `thinkingmachines/Inkling-2-Mini`; clasificadores de una capa oculta y regresiones lineales (ridge y softmax de bajo rango) para tareas auxiliares |
| Parametros totales | no disponible |
| Parametros activos | no aplicable (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No aplica al repositorio como modelo; internamente usa float32 (compuertas), float16 (traductores) y clasificadores de 8 bits |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`lens.safetensors`, `fb/edits/*.safetensors`) |

Metadatos del repositorio: 0 descargas, 0 likes, tamano 83,8 GB, pipeline no disponible. Tags: `license:mit`, `region:us`.

## Arquitectura y entrenamiento

El componente principal, `lens.safetensors`, contiene para las visitas 43-47 un gate de 6 vias en `v{v}.gate.w/b` (float32) y ocho traductores de rango 64 en `v{v}.{expert}.U/V/c` (float16), correspondientes a los regimenes 0-5, el regimen `gen` como respaldo y el regimen `0q` para preguntas de una palabra leidas en el ultimo `?`. El gate de la visita 42 solo decide la posicion de lectura. Segun la model card, estos pesos se entrenaron sobre prompts sinteticos y todas las activaciones provienen de `thinkingmachines/Inkling-2-Mini`.

Las fases adicionales comprenden: (`fb/edits/X4.safetensors` y `W*`) un clasificador de una capa oculta de 8 bits para visitas 34-47, con una comprobacion lineal que decide si la lectura esta al final de un verso, y que predice la palabra sobre la que rimara la linea siguiente, con claves `2:` para lecturas dentro de la linea siguiente; (`fb/edits/C3.safetensors`) una red pequena sobre el embedding de parche en el estado de bloque 0 que puntua 11 colores basicos; (`fb/edits/whole1`/`whole2.safetensors`) un lector lineal por visita para dos estados del token de imagen (estado de bloque 0 y estado en curso, cada uno dividido por su rms), con `size`, `L<visit>` para el ultimo parche, `R<visit>` para el resto y un `gate` lineal que reconoce el ultimo parche, ajustado por regresion ridge sobre unos 11.500 imagenes; y (`fb/edits/fam0`/`fam1.safetensors`) mapas lineales por visita hacia las palabras de hasta 72 respuestas por imagen, agrupadas por familia, con `fam1` como mezcla de ridge y softmax de bajo rango.

Para texto, `fb/edits/F4`, `fb/edits/P3` y `fb/edits/FP1` contienen una edicion afin del estado en curso por visita, con entradas de bajo rango desde los estados de bloque, ajustada con el modelo congelado sobre la verosimilitud de un intermedio del prompt; la receta sigue las model cards publicas de speediedan / interpretune. No hubo RLHF ni DPO. Fuentes de datos: Tatoeba (CC BY 2.0), Gutenberg Poetry Corpus y public-domain-poetry (CC0), pareados escritos por Inkling 2 Mini, CMU Pronouncing Dictionary, wordfreq, parches de COCO y ADE20K, 1.320 imagenes generadas con script propio y los conjuntos imagen de la lista de enlaces.

## Capacidades

- Lectura de activaciones internas del modelo base `thinkingmachines/Inkling-2-Mini` en visitas concretas (42-47 para la lente principal; 34-47 para los clasificadores de rima).
- Enrutamiento entre seis regimenes mas dos expertos de respaldo/consulta mediante un gate de 6 vias.
- Prediccion de la palabra de rima de la siguiente linea en pareados, con deteccion del final de verso y lectura en el ultimo signo de interrogacion.
- Puntuacion de 11 colores basicos sobre parches de imagen a partir del estado de bloque 0 del token de imagen.
- Estimacion del numero de parches de una imagen a partir del ultimo parche.
- Prediccion de respuestas del modelo base sobre la imagen completa (17 familias de pregunta en `whole1`/`whole2`, hasta 72 en `fam0`/`fam1`), incluyendo pais, escena, peligro, actividad, estacion, estado abierto/cerrado/roto/lleno y moneda del pais asociado.
- Edicion congelada de estados ocultos de texto (`F4`, `P3`, `FP1`) para intervenir antes de las capas restantes del modelo base.
- No se declaran capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues propias: el repositorio no es un modelo generativo.

## Casos de uso

- Interpretabilidad mecanistica en investigacion: cargar `lens.safetensors` junto con `thinkingmachines/Inkling-2-Mini` para leer los estados de las visitas 42-47 y comparar la activacion interna con la salida textual del modelo base.
- Deteccion de regimen de ejecucion: el gate de 6 vias de la visita 42 permite clasificar el modo en que el modelo base esta procesando una entrada, util en analisis de fallos y diagnosticos de comportamiento.
- Analisis de rimas en poesia generada: `fb/edits/X4.safetensors` identifica finales de verso y predice la palabra de rima de la linea siguiente, aplicable a evaluacion automatica de calidad de pareados.
- Extraccion de atributos visuales en pipelines de vision: `C3.safetensors` puntua 11 colores basicos por parche sobre embeddings del modelo base, sin necesidad de un clasificador de vision independiente.
- Etiquetado de imagenes a partir de las respuestas del modelo base: `whole2`/`fam1` permiten leer de forma lineal lo que el modelo responderia sobre una imagen (escena, pais, actividad, peligro) directamente de los estados internos.
- Recuento de parches para control de resolucion: `size` estima el numero de parches de una imagen a partir del ultimo parche, util para validar el preprocesado visual.
- Edicion controlada de representaciones en texto: `F4`/`P3`/`FP1` permiten desviar el estado en curso antes de las capas restantes, aplicable a experimentos de interpretacion causal y a la modificacion de la probabilidad de un intermedio del prompt.
- Reproducibilidad de la Looped Lens Challenge: como entrada de la competicion, permite a otros investigadores verificar y comparar tecnicas de lectura gated frente a implementaciones publicas previas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 83,8 GB, por lo que su almacenamiento ya exige un disco de al menos 100 GB libres; no es un cuantizador de un modelo, sino un conjunto de pesos auxiliares y editores.
- La inferencia requiere el modelo base `thinkingmachines/Inkling-2-Mini` cargado, ademas de los modulos de este repositorio; el requisito de VRAM del modelo base es no disponible.
- Los componentes `lens.safetensors` (float32 y float16), los clasificadores de 8 bits y las regresiones lineales son de tamano muy reducido en comparacion con el modelo base y pueden residir en memoria de sistema o GPU junto a las activaciones.
- El ajuste de `whole2`/`fam1` se realizo sobre unos 11.500 imagenes, lo que exige extraer activaciones del modelo base para todas ellas; el coste exacto de entrenamiento no se detalla.
- GPU recomendadas: no disponible.
- Opciones de despliegue: el formato safetensors es compatible con PyTorch/Hugging Face; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | inkling2-translator-lens | Modelos de interpretabilidad tipo lens lineal | Modelos de lente gated publicos |
|---|---|---|---|
| Tipo | Pesos auxiliares de interpretabilidad | Lectores lineales sobre activaciones | Lector gated para modelos de lenguaje |
| Modelo base | `thinkingmachines/Inkling-2-Mini` | Variable | `thinkingmachines/Inkling-2-Mini` (segun la card, inspirado en el gated reader de SabaPivot) |
| Tamano | 83,8 GB (repositorio) | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | no disponible | no disponible | no disponible |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | Hugging Face, sin descargas | Hugging Face | Referencia publica |

No se proporcionan datos comparativos cuantitativos con alternativas concretas en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: todos los pesos dependen de las activaciones de `thinkingmachines/Inkling-2-Mini`; sin ese modelo y su version exacta, los pesos no son utilizables.
- Sin resultados de benchmarks ni evaluacion cuantitativa publicada en el repositorio; las afirmaciones de la model card sobre calidad no estan verificadas.
- Los datos de entrenamiento son mayoritariamente sinteticos o derivados de activaciones del propio modelo base, por lo que los lectores heredan sesgos del modelo base y de los conjuntos indicados (Tatoeba, COCO, ADE20K, cc12m-wds, wit_base, country211, food101, landmarks, inaturalist, wikiart, movie posters, book covers, MIS_Train, bongard-rwr-plus).
- Las etiquetas de `whole2`/`fam1` provienen de las propias respuestas del modelo base, no de anotacion humana; pueden propagar alucinaciones del modelo base.
- Algunos conjuntos auxiliares tienen condiciones propias (por ejemplo, `wikimedia/wit_base` con CC BY-SA 4.0 y `Tuwhy/MIS_Train` con Apache-2.0); la licencia MIT del repositorio no sustituye las obligaciones de las fuentes.
- El repositorio no contiene imagenes, textos ni preguntas de la competicion; la model card indica que no se usaron preguntas del reto.
- El dato `pipeline: no disponible`, 0 descargas y 0 likes indican ausencia de validacion por la comunidad.
- La edicion de estados de texto (`F4`, `P3`, `FP1`) sigue la receta de speediedan / interpretune, por lo que su validez depende de esa implementacion concreta.
- No hay informacion sobre idiomas soportados, longitud de contexto ni tipos de cuantizacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/david-vodopija/inkling2-translator-lens
- Modelo base referenciado: `thinkingmachines/Inkling-2-Mini` (no se aporta URL en la informacion)
- Tatoeba: https://tatoeba.org
- Gutenberg Poetry Corpus: https://github.com/aparrish/gutenberg-poetry-corpus
- public-domain-poetry: https://huggingface.co/datasets/DanFosing/public-domain-poetry
- wordfreq: https://github.com/rspeer/wordfreq
- pixparse/cc12m-wds: https://huggingface.co/datasets/pixparse/cc12m-wds
- wikimedia/wit_base: https://huggingface.co/datasets/wikimedia/wit_base
- clip-benchmark/wds_country211: https://huggingface.co/datasets/clip-benchmark/wds_country211
- clip-benchmark/wds_food101: https://huggingface.co/datasets/clip-benchmark/wds_food101
- zguo0525/google-landmarks-v2-mini: https://huggingface.co/datasets/zguo0525/google-landmarks-v2-mini
- philipp-zettl/inaturalist-enriched: https://huggingface.co/datasets/philipp-zettl/inaturalist-enriched
- davanstrien/wikiart-resized: https://huggingface.co/datasets/davanstrien/wikiart-resized
- skvarre/movie_posters-100k: https://huggingface.co/datasets/skvarre/movie_posters-100k
- tomaviktor/amazon-book-cover: https://huggingface.co/datasets/tomaviktor/amazon-book-cover
- Tuwhy/MIS_Train: https://huggingface.co/datasets/Tuwhy/MIS_Train
- bongard-rwr-plus: https://huggingface.co/datasets/bongard-rwr-plus/bongard-rwr-plus
- speediedan / interpretune: referencia publica citada en la model card (sin URL)
