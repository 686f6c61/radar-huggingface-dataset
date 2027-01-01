# Inaloop/looped-lens-readers

## Resumen

`Inaloop/looped-lens-readers` es un conjunto de dos ficheros de pesos (un "text lens" y un "picture reader") presentados como entrada de Inaloop al Looped Lens Challenge de NDIF. No es un modelo generativo autonomo: es un artefacto de interpretabilidad mecanistica que se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un modelo multimodal con atencion "looped" (reutilizacion iterativa de capas), para leer estados ocultos intermedios en cada visita de capa y traducirlos a identificadores de token.

El text lens mapea el estado oculto en cada visita via una transformacion de rango 32 mas la capa de salida final del modelo, devolviendo los 10 tokens mas probables para la "respuesta oculta" de una pregunta. El picture reader, para preguntas sobre imagenes que se leen en la ultima casilla de la imagen, proyecta el estado hacia un vocabulario fijo de 9.366 palabras mediante regresion ridge por visita.

Su relevancia es acotada pero tecnica: documenta con detalle un metodo reproducible de lectura de representaciones intermedias en modelos con bucles, con validacion propia sobre WorkspaceBench y datos de accuratezza por dominio (51%-61% en imagenes no vistas). El repositorio ocupa 0,1 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de lectura de estados ocultos sobre un transformer con atencion looped (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible para el lens; el text lens usa mapas de rango 32 por visita y el picture reader mapas de rango 256 por visita mas un vocabulario de 9.366 palabras |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos de adaptador; no se documenta cuantizacion) |
| Idiomas soportados | El text lens se entreno con preguntas en cinco estilos de prompt, incluido el formato chat, pero no se declara lista de idiomas; el picture reader cubre vocabulario de palabras en ingles (`vocab` de 9.366 palabras) |
| Licencia | MIT |
| Formato de pesos | safetensors (`text_lens.safetensors`, `picture_reader.safetensors`) |

## Arquitectura y entrenamiento

El lens de texto implementa, para cada visita de capa `v`, la funcion `z = rms(h) + U_v (V_v^T rms(h)) + b_v` con rango 32, seguida de la normalizacion final y la capa de salida del propio modelo base. Sigue la forma de un tuned lens, partiendo del starter logit lens del challenge. Se entreno sobre 2.512 preguntas propias generadas a partir de plantillas en cinco estilos de prompt: 1.256 con paso oculto igual a la respuesta, 976 preguntas de dos pasos donde el paso oculto es un puente que el modelo nunca escribe, y 280 que formulan dos preguntas sobre un mismo contexto. La funcion de perdida exige al lens nombrar el paso oculto y ordenarlo por encima de las demas opciones. Ninguna pregunta del challenge ni item de WorkspaceBench para Inkling 2 Mini entro en el ajuste. Se probaron variantes entrenadas con unas 10.000 preguntas adicionales (descripciones de palabras en 30 idiomas, con y sin erratas, y preguntas sobre nombres inventados); ninguna supero al lens final por el margen fijado de antemano, por lo que se descartaron.

El picture reader se aplica en la ultima casilla de la imagen y proyecta `scores = (x A_v) B_v + c_v` con `x = [rms(h); rms(estado de bloque 0)]`, devolviendo el top 10 sobre un vocabulario fijo de 9.366 palabras. Se entrena para reproducir dos senales del modelo: su respuesta de una palabra a preguntas como "What is the main thing in this picture?" leida en las visitas 43-46, y el logit lens plano en esas mismas visitas sobre seis casillas de la imagen. Las entradas se estandarizan numero a numero (absorbido en `A` y `c`), el ajuste es regresion ridge y cada mapa por visita se recorta a rango 256. El conjunto de datos tiene 11.000 imagenes de cinco tipos: 5.000 fotos cotidianas de COCO 2017 val, 1.500 pinturas de WikiArt (`davanstrien/wikiart-resized`), 1.500 platos de Food-101 test (`clip-benchmark/wds_food101`), 1.500 monumentos de Google Landmarks v2 (`zguo0525/google-landmarks-v2-mini`) y 1.500 imagenes dibujadas con codigo (emoji, colores, formas, palabras y graficos). El discriminador entre imagen y texto usa la longitud de la norma del estado de bloque 0 (que es el embedding del token leido) y un vector `gate.grey` para casillas de gris medio uniforme.

## Capacidades

- Lectura de estados ocultos por visita de capa en modelos con atencion looped, devolviendo 10 identificadores de token por visita.
- Text lens: prediccion del "paso oculto" de una pregunta, cubriendo respuestas directas, puentes intermedios en preguntas de dos pasos y preguntas dobles sobre un mismo contexto.
- Picture reader: lectura de la "respuesta" del modelo sobre una imagen en las visitas 43-46, con vocabulario de 9.366 palabras en ingles.
- Discriminacion automatica entre casillas de texto e imagen mediante dos reglas: longitud de la norma del estado de bloque 0 menor que 20 (en las pruebas, las imagenes dieron menos de 12 en 11.400 casos y el texto 39 o mas en 56.000 preguntas) o coseno con `gate.grey` superior a 0,5 (las casillas grises dieron 0,86 o mas, mientras que ningun token de texto paso de 0,12).
- No es un modelo generativo: no produce texto libre, no tiene tool calling ni capacidades de agente por si mismo.
- La salida esta restringida a los identificadores de token previstos; no incluye imagenes, leyendas ni estados capturados almacenados.

## Casos de uso

- Auditoria de razonamiento intermedio en modelos con bucles: aplicar el text lens sobre preguntas de dos pasos para inspeccionar el token puente que el modelo no escribe y detectar si razona o ataja. Adecuado porque el lens se entreno especificamente para nombrar y ordenar ese paso oculto.
- Investigacion de interpretabilidad mecanistica: usar las salidas por visita (43-46 en imagenes, todas las visitas en texto) para comparar representaciones entre capas y localizar el punto donde converge la prediccion.
- Evaluacion de modelos multimodales en tareas de grounding imagen-palabra: el picture reader permite comprobar, sin generar texto, que palabras de un vocabulario fijo emergen antes de la respuesta final, util para depurar fallos de grounding.
- Reproduccion de experimentos del Looped Lens Challenge en NDIF: el artefacto esta disenado para que el leaderboard llame al lens en la posicion de lectura de cada pregunta una vez por visita de capa, por lo que sirve como referencia reproducible del formato de entrega.
- Construccion de clasificadores rapidos sobre estados ocultos: la parte de picture reader, al ser una regresion ridge lineal sobre `[rms(h); rms(estado de bloque 0)]`, puede reutilizarse como sonda de clasificacion de bajo coste en pipelines de analisis.
- Analisis de robustez a la resolucion: el comportamiento documentado frente a reescalados (46% de acierto a 0,6x, 31% a 1,6x frente al 51% en fotos sin escalar) permite disenar pruebas de sensibilidad a la resolucion en modelos de vision.
- Inspeccion de preguntas multilingues: el lens se probo tambien con descripciones de palabras en 30 idiomas (variantes descartadas), lo que lo hace util como base para experimentos de sonda multilingue, aunque no se garantiza su cobertura final.

## Benchmarks y rendimiento

El picture reader evaluado en el 20% de imagenes reservado, en la visita 44, obtiene la siguiente cobertura: porcentaje de casos en que su top 10 contiene una de las tres palabras de respuesta principales del propio modelo.

| Tipo de imagen | Precisión (top 10 contiene top 3 del modelo) |
|---|---|
| Fotos (COCO 2017 val) | 51% |
| Pinturas (WikiArt) | 61% |
| Platos (Food-101) | 61% |
| Monumentos (Google Landmarks v2) | 47% |
| Imagenes dibujadas con codigo | 58% |
| Referencia: lista fija de las 10 palabras mas frecuentes | 12% |

Robustez a reescalado en fotos: 46% a 0,6 veces el tamano original y 31% a 1,6 veces. Generalizacion cruzada entre dominios (entrenando solo con un subconjunto de tipos): 4% en pinturas entrenando solo con fotos; 3% en platos entrenando con fotos y pinturas; 9% en monumentos entrenando con esos tres tipos ya incluidos. El texto del autor indica que el lens de texto final no fue superado por las variantes con ~10.000 preguntas adicionales, segun la metrica propia sobre las preguntas publicas de WorkspaceBench para Inkling 2 Mini, pero no se publican cifras numericas de esa comparacion.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB; los pesos son adaptadores safetensors, no un modelo completo.
- VRAM precisa para el lens: no disponible. No obstante, al ser mapas de rango 32 (text lens) y rango 256 (picture reader) sobre estados del modelo base, el coste anadido es despreciable frente al modelo base; la VRAM dominante la determina `thinkingmachines/Inkling-2-Mini`.
- GPU recomendadas para el conjunto (lens mas modelo base): no disponibles. El lens en si puede ejecutarse en cualquier GPU que aloje el modelo base, incluida una consumer con memoria suficiente para Inkling 2 Mini, o en NDIF si se usa el flujo del challenge.
- Opciones de despliegue: invocacion via NDIF (el leaderboard llama al lens en la posicion de lectura de cada pregunta, una vez por visita de capa) o ejecucion local con librerias de safetensors y el codigo del repositorio `prajvalrasik/looped-lens-experiments`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros del adaptador | Vocabulario de salida | Licencia |
|---|---|---|---|---|---|
| `Inaloop/looped-lens-readers` | Text lens + picture reader | Inkling-2-Mini | Rango 32 por visita (texto), rango 256 por visita (imagen) | 10 tokens por visita; 9.366 palabras en imagen | MIT |
| `speediedan/looped-lens-*` (interpretune) | Lenses para el challenge | Inkling-2-Mini | No disponible | No disponible | No disponible |
| `david-vodopija/inkling2-translator-lens` | Translator lens | Inkling-2-Mini | No disponible | No disponible | No disponible |

Los dos ultimos se citan en la model card como fuente de las zonas de lectura para las preguntas sobre imagenes; no se documentan en la informacion disponible sus especificaciones concretas. No hay otros lenses publicados comparables en los datos proporcionados.

## Limitaciones y advertencias

- Es un artefacto de interpretabilidad, no un generador: no debe desplegarse como sustituto de un modelo de lenguaje; su utilidad depende del modelo base Inkling 2 Mini y de la version de atencion looped con la que se entrene.
- El picture reader solo reconoce los tipos de imagen vistos en entrenamiento: entrenado en un dominio, generaliza muy mal a otros (4% en pinturas con solo fotos; 3% en platos con fotos y pinturas; 9% en monumentos con esos tres tipos).
- Sensibilidad a la escala de la imagen: el acierto cae de 51% a 46% con 0,6x y a 31% con 1,6x en fotos.
- Discriminador texto/imagen con casos borde: las casillas de gris medio uniforme tienen longitudes de 21 a 57, dentro de un rango que no cumple ni la regla de longitud (menor que 20) ni, en algunos casos, la del coseno con `gate.grey` (0,86 o mas); se documenta la regla de coseno superior a 0,5 para cubrirlos, pero cualquier imagen fuera de esos patrones podria misclasificarse.
- Las preguntas evaluadas del challenge no se publican, por lo que el rendimiento en el conjunto oficial es desconocido.
- Vocabulario del picture reader limitado a 9.366 palabras en ingles; no cubre otros idiomas ni palabras fuera de la lista.
- Text lens entrenado solo en cinco estilos de prompt y en preguntas generadas por plantillas: el rendimiento fuera de ese formato no esta evaluado.
- Riesgo de alucinacion del lens: es una sonda estadistica; sus tokens no son verificaciones fidedignas del "razonamiento" real del modelo.
- Licencia MIT del repositorio, pero el uso en produccion esta sujeto a la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no disponible en los datos proporcionados.
- Repositorio recien creado (29 de diciembre de 2026), con 0 descargas y 1 like: no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inaloop/looped-lens-readers
- Challenge: https://ndif.us/looped-lens-challenge/
- Codigo y notas: https://github.com/prajvalrasik/looped-lens-experiments
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Lenses referenciados: `speediedan/looped-lens-*` y `david-vodopija/inkling2-translator-lens` (repositorios de Hugging Face)
- Datasets de imagenes usados: cocodataset.org (COCO 2017 val), `davanstrien/wikiart-resized`, `clip-benchmark/wds_food101`, `zguo0525/google-landmarks-v2-mini`
