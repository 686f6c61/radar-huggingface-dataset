# azadbilik/diacritics-restorer

## Resumen

`azadbilik/diacritics-restorer` es un modelo de clasificación de tokens desarrollado por azadbilik que restaura los signos diacríticos del azerbaiyano escrito en latín cuando se ha tecleado sin ellos. Concretamente, decide para cada una de las letras e, i, o, u, s, c, g (y sus mayúsculas) si debe llevar su marca: e→ə, i→ı, o→ö, u→ü, s→ş, c→ç, g→ğ, además de las variantes mayúsculas. No modifica ninguna otra cosa, por lo que la salida conserva exactamente la longitud, las palabras, los espacios y la puntuación de la entrada.

Se trata de un transformer a nivel de carácter muy pequeño: 10,7 millones de parámetros y 43 MB de pesos, con una variante `small/` de 3,2 millones de parámetros y 6 MB. Funciona en un portátil y está implementado con MLX, por lo que requiere Apple silicon. Es relevante porque resuelve un problema muy concreto del azerbaiyano escrito en teclados sin esas letras, donde la ambigüedad entre grafías reales (por ejemplo, `seher` → `səhər` o `şəhər`) no se puede resolver con una lista de palabras.

Forma parte del corpus abierto azerbaiyano de Azad Bilik (`azadbilik/korpus`) y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de caracter (clasificacion de tokens binaria por letra) |
| Parametros totales | 10,7 M (variante principal); 3,2 M en `small/` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 caracteres por trozo; textos mas largos se procesan en piezas de 512 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Azerbaiyano (az), solo escritura latina |
| Licencia | MIT |
| Formato de pesos | Pesos MLX (repositorio de 0,1 GB; 43 MB para el modelo principal y 6 MB para `small/`) |

## Arquitectura y entrenamiento

El modelo es un transformer a nivel de carácter que emite una decisión binaria para cada letra que puede llevar diacrítico (e, i, o, u, s, c, g y sus mayúsculas): aplicar la marca o no. La entrada es el texto con todas las marcas eliminadas y la función de pérdida es entropía cruzada binaria sobre las letras que podrían llevarla. Al no alterar ninguna otra posición, garantiza que la salida tenga la misma longitud y la misma estructura de palabras y puntuación que la entrada.

El entrenamiento se realizó el 2026-12-22 durante 12.000 pasos (batch 64, AdamW, tasa de aprendizaje 1e-3 con decaimiento coseno), en aproximadamente una hora y media sobre un M4 Pro, con 317 millones de caracteres del split de entrenamiento de `azadbilik/korpus`: literatura (repetida cuatro veces por ser la parte más pequeña), parlamento y leyes muestreadas al tamaño del parlamento. En fragmentos reservados acertó el 99,6 % de las letras que podían llevar marca. La versión principal actual es la tercera (2026-12-24); la pequeña es la segunda (2026-12-23).

## Capacidades

- Restauración de diacríticos en azerbaiyano latino: e→ə, i→ı, o→ö, u→ü, s→ş, c→ç, g→ğ, y sus mayúsculas (E→Ə, I→İ, O→Ö, U→Ü, S→Ş, C→Ç, G→Ğ).
- Clasificación de tokens binaria por letra, con salida de longitud idéntica a la entrada.
- Procesamiento de textos largos en fragmentos de 512 caracteres.
- Desambiguación contextual entre grafías reales (por ejemplo, `səhər` frente a `şəhər`) a partir de la oración completa.
- Ejecución local en Apple silicon mediante MLX, con una variante pequeña pensada para navegador y extensión de navegador.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es exclusivamente un restaurador de diacríticos.

## Casos de uso

- Normalización de corpus azerbaiyanos: aplicar el modelo a textos tecleados sin diacríticos para obtener una versión ortográficamente correcta antes de indexarlos o entrenar otros modelos.
- Corrección en editores y formularios web: integrar el modelo (o su variante `small/`) como paso de posprocesado en campos de texto para corregir lo que el usuario escribe con un teclado que no tiene ə, ı, ö, ü, ş, ç o ğ.
- Extensión de navegador: la variante pequeña ya se usa en el navegador de `azadbilik.org/herfler/` y en una extensión, donde el tamaño de descarga (6 MB) y la velocidad (unos 700 caracteres por segundo en un núcleo) son determinantes.
- Limpieza de documentos legales y parlamentarios: en texto oficial la precisión es muy alta (99,8 % en palabras y 97,6 % en oraciones completas en el conjunto de parlamento del primer set), lo que permite normalizar actas y leyes de forma automática.
- Preparación de datos para búsqueda y recuperación: restaurar los diacríticos antes de construir un índice para que las búsquedas coincidan con la ortografía correcta del azerbaiyano.
- Aplicaciones educativas de idioma: mostrar al estudiante la forma correcta con diacríticos de una frase escrita sin ellos, con la ventaja de que el modelo no cambia ninguna palabra ni puntuación.
- Posprocesado en pipelines de OCR o ASR: corregir la salida de sistemas que transcriben azerbaiyano sin diacríticos, manteniendo intacta la segmentación original.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los conjuntos de diacríticos del benchmark del korpus, construidos a partir de su split de prueba (no vistos en entrenamiento):

| Conjunto | Palabras ambiguas | Todas las palabras | Oraciones completas |
|---|---:|---:|---:|
| Primer set, todo (626 oraciones) | 92,6 % | 98,9 % | 89,5 % |
| Primer set, parlamento | 98,4 % | 99,8 % | 97,6 % |
| Primer set, literatura | 86,3 % | 96,7 % | 72,9 % |
| Conjunto difícil (304 oraciones) | 76,9 % | 95,6 % | 50,0 % |

Variante pequeña (`small/`):

| Conjunto | Palabras ambiguas | Todas las palabras | Oraciones completas |
|---|---:|---:|---:|
| Primer set, todo | 93,4 % | 98,9 % | 89,3 % |
| Primer set, parlamento | 100,0 % | 99,9 % | 99,0 % |
| Primer set, literatura | 86,3 % | 96,4 % | 69,6 % |
| Conjunto difícil | 74,5 % | 94,8 % | 46,1 % |

El autor advierte que la fila de parlamento de la variante pequeña está favorecida porque 162 de esas oraciones aparecían literalmente en su texto de entrenamiento; el modelo grande las excluyó en sus dos últimas ejecuciones. En las 373 oraciones del primer set que no aparecen en el split de entrenamiento, ambos empatan en palabras ambiguas (90,5 %) y el grande gana en oraciones completas (83,4 % frente a 82,0 %).

En un corte más amplio de literatura del split de prueba (4.849 pasajes, 7.228 palabras ambiguas):

| Metrica | Grande | Pequeno |
|---|---:|---:|
| Palabras ambiguas | 82,3 % | 78,3 % |
| Donde la grafia mas comun es correcta (5.587) | 86,5 % | 81,9 % |
| Donde la grafia menos comun es correcta (1.641) | 67,9 % | 65,8 % |
| Pasajes completos | 59,4 % | 55,4 % |

Referencias citadas por el autor en palabras ambiguas del primer set: Claude Opus 5.5 97,1 %, el mejor modelo abierto probado (gemma3:27b) 69,8 %, y elegir siempre la grafía más común 83,1 %.

## Requisitos de hardware

- Inferencia en CPU/GPU de Apple silicon: requiere MLX; el modelo principal ocupa 43 MB y la variante pequeña 6 MB, por lo que cabe en cualquier Mac con Apple silicon.
- Memoria: el tamaño de pesos es mínimo; no se publican requisitos de VRAM (no aplica para MLX en Apple silicon).
- GPU compatibles: el modelo no está distribuido para CUDA; las GPUs NVIDIA (A100, H100, RTX 4090) no son compatibles con el formato MLX sin conversión ni reimplementación.
- Rendimiento publicado: en la versión de navegador, el modelo grande procesa unos 230 caracteres por segundo en un núcleo; el pequeño, unos 700.
- Despliegue: librería MLX (`mlx` y `huggingface_hub`), con scripts `restore.py` y `model.py` incluidos en el repositorio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no disponible más allá de las cifras de caracteres por segundo indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Palabras ambiguas (primer set) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azadbilik/diacritics-restorer (grande) | 10,7 M | 512 caracteres | 92,6 % | MIT | Hugging Face, MLX |
| azadbilik/diacritics-restorer `small/` | 3,2 M | 512 caracteres | 93,4 % (favorecido por fuga) | MIT | Hugging Face, MLX |
| claude opus 5.5 (referencia citada) | No disponible | No disponible | 97,1 % | Propietaria | API |
| gemma3:27b (referencia citada) | 27 B | No disponible | 69,8 % | No disponible en la informacion | Local/API |

No se dispone de datos de otros restauradores de diacríticos específicos para azerbaiyano en la información proporcionada.

## Limitaciones y advertencias

- Solo restaura las siete letras indicadas y solo desde sus formas simples: hábitos como escribir `sh` por ş, `ch` por ç o `a` por ə no se corrigen (`ushaqlar` permanece `ushaqlar`).
- Sesgo hacia la grafía más común: en el conjunto difícil, donde la grafía menos común es la correcta, acierta el 76,9 % de las palabras ambiguas (74,5 % la variante pequeña). La desambiguación por significado de la oración completa sigue siendo mejor con modelos de lenguaje grandes.
- La literatura es más difícil que el texto oficial, especialmente por ortografías antiguas y poesía (72,9 % de oraciones completas en el primer set de literatura).
- Fuga de datos en el benchmark: 164 de las 626 oraciones del primer set y 3 de las 304 del conjunto difícil aparecían literalmente en texto de entrenamiento; las filas de literatura, el conjunto difícil y el test ampliado de literatura son medidas más limpias.
- El modelo grande es más lento y pesado que el pequeño (unos 230 frente a 700 caracteres por segundo en navegador; 21 MB frente a 6 MB de pesos).
- Solo escritura latina: el azerbaiyano en cirílico o árabe pasa sin cambios.
- No es un generador de texto ni un sistema de razonamiento: solo decide marcas diacríticas letra a letra.
- La licencia MIT permite uso comercial, pero el modelo depende de MLX, lo que limita su uso a Apple silicon salvo conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azadbilik/diacritics-restorer
- Dataset del corpus: https://huggingface.co/datasets/azadbilik/korpus
- Proyecto Azad Bilik: https://azadbilik.org
- Demo en navegador: https://azadbilik.org/herfler/
- MLX (repositorio de Apple): https://github.com/ml-explore/mlx
- Dataset card del korpus: https://huggingface.co/datasets/azadbilik/korpus
