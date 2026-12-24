# amado2020/islam-museum-embed-en-0.6b

## Resumen

`islam-museum-embed-en-0.6b` es un modelo de embeddings en inglés desarrollado por el usuario `amado2020`, consistente en un ajuste fino (finetune) del modelo base `microsoft/harrier-oss-v1-0.6b` (licencia MIT, ~0,6B parámetros, 28 capas, vectores de 1.024 dimensiones). Su objetivo es la búsqueda semántica de pasajes sobre el islam, su historia, personas, lugares y libros en texto en inglés, entrenado adicionalmente sobre el contenido en inglés de cuatro sitios públicos del proyecto islam.museum: `islam.museum`, `university.islam.museum`, `school.islam.museum` y `theory.islam.museum`. Se distribuye con licencia CC-BY-SA-4.0 y en formatos safetensors y GGUF, compatible con sentence-transformers y text-embeddings-inference.

El modelo resuelve un problema de recuperación de información (retrieval) para sistemas RAG y búsqueda semántica sobre contenido islámico en inglés. Su mejor rendimiento documentado se da en "review-card questions" (preguntas del tipo con el que fue entrenado), donde combinado con búsqueda por palabras alcanza un 87,2% de página correcta en el top 10, frente al 79,4% de la búsqueda por palabras sola y el 64,2% del modelo original. En cambio, en preguntas abiertas formuladas por personas reales queda igualado con el modelo original (MRR 0,666 frente a 0,667) y con menos páginas correctas en el top 10 (163 frente a 177).

Es relevante ahora porque demuestra un flujo de trabajo de ajuste fino de bajo coste (LoRA de rango 16, ~10M de parámetros, entrenado en un único Apple M4 Max con MLX) aplicado a un corpus de dominio especializado, publicando tanto los resultados positivos como los negativos de forma transparente. No es un modelo generativo: produce vectores de embedding y no redacta respuestas ni emite dictámenes religiosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings tipo transformer (base: microsoft/harrier-oss-v1-0.6b); 28 capas; vectores de 1.024 dimensiones |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/harrier-oss-v1-0.6b` (MIT, ~0,6B parámetros, 28 capas, vectores de 1.024 números), un modelo multilingüe de embeddings. Sobre él se aplicó un ajuste fino adicional mediante LoRA de rango 16 (unos 10 millones de parámetros) que posteriormente se fusionó en el modelo. El entrenamiento se realizó en dos rondas y luego se mezcló: los pesos publicados son el punto medio entre la primera ronda (tomada a media intensidad) y la segunda. Todo se ejecutó en un único Apple M4 Max (128 GB) con MLX, usando únicamente inglés para el entrenamiento añadido.

Los datos de entrenamiento provienen exclusivamente de páginas de entrenamiento de los cuatro sitios del proyecto: pares de pregunta de revisión y pasaje de lección o artículo que contiene la respuesta (emparejados automáticamente, nunca anotados por una persona: 4.558 por palabras exactas de respuesta, 24.981 por palabras compartidas, 1.427 descartados por demasiado débiles); preguntas y sus tarjetas de respuesta corta; un resumen de tarjeta y un pasaje de su página; y un título de página y un pasaje. La segunda ronda añadió preguntas construidas con frases fijas a partir de hechos registrados del museo, encabezados de sección y otras grafías de nombres; ninguna fue escrita por un modelo. Cada pregunta también vio una tarjeta de respuesta incorrecta del mismo curso o materia y pasajes erróneos que el propio modelo confundió con el correcto. Se compararon veinte candidatos en preguntas de validación, con un cuarto de las páginas de validación reservado sin leer para una evaluación final única.

## Capacidades

- Generación de embeddings de texto para similitud semántica (pipeline `sentence-similarity`) y extracción de características (`feature-extraction`).
- Búsqueda semántica de pasajes sobre el islam, su historia, personas, lugares, libros e ideas en inglés.
- Recuperación de información (information retrieval) y soporte para pipelines RAG.
- Funcionamiento conjunto con búsqueda por palabras (documentado como su mejor configuración en preguntas de revisión).
- Capacidad multilingüe: el modelo base conoce muchos idiomas, pero tras el ajuste fino solo se validó y entrenó en inglés; los demás idiomas no se probaron.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: "encuentra pasajes", no escribe respuestas, no verifica la veracidad de un pasaje y no emite dictámenes religiosos.

## Casos de uso

- Búsqueda semántica en una biblioteca digital islámica: indexar pasajes de libros y artículos del museo y recuperar los fragmentos relevantes para una consulta en inglés; el modelo está ajustado precisamente sobre ese tipo de texto y preguntas de revisión.
- Sistemas RAG de dominio: usar el embedding como retriever en un pipeline en el que un LLM generativo redacta la respuesta a partir de los pasajes recuperados; el modelo aporta la fase de recuperación, no la generación.
- Atención de consultas de estudiantes: las preguntas de revisión y las tarjetas de respuesta corta del corpus coinciden con el formato en que el modelo rinde mejor (87,2% de página correcta en el top 10 combinado con búsqueda por palabras).
- Recuperación de preguntas y respuestas en inglés sobre fiqh, hadith, tafsir, seerah e historia islámica: los tags del modelo cubren estas áreas y el entrenamiento incluyó tarjetas y lecciones de esos temas.
- Búsqueda de pasajes por nombre de persona, lugar o libro: la segunda ronda de entrenamiento añadió otras grafías de nombres y preguntas generadas a partir de encabezados de sección.
- Despliegue local en estaciones de trabajo: el modelo se entrenó en un solo equipo y se publica en safetensors y GGUF, lo que permite ejecutarlo en local con herramientas compatibles e integrarlo en un buscador personal.
- Evaluación comparativa interna: servir como referencia de ajuste fino de bajo coste (LoRA rango 16, ~10M de parámetros) sobre un modelo base multilingüe de 0,6B.

## Benchmarks y rendimiento

Los resultados publicados en la model card son las únicas métricas disponibles. Se expresan como porcentaje de página correcta en el top 10 para preguntas de revisión (mismo tipo que el entrenamiento) y como MRR para otras tareas.

| Prueba | islam-museum-embed-en-0.6b | Búsqueda por palabras | Modelo original (harrier 0.6B) | Modelo pequeño (word-table) |
|---|---|---|---|---|
| Preguntas de revisión + búsqueda por palabras (página correcta en top 10) | 87,2% | 79,4% | 64,2% | no disponible |
| Resúmenes de tarjeta (combinado) | 98,0% | 97,1% | 97,4% | no disponible |
| Resúmenes de tarjeta buscados en texto plano (MRR) | 0,847 | 0,905 | 0,895 | 0,873 |
| 201 preguntas de personas reales, externas al proyecto (MRR) | 0,666 | no disponible | 0,667 | no disponible |
| 201 preguntas de personas reales (páginas correctas en top 10) | 163 | no disponible | 177 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~596M de parámetros, la huella en precisión completa ronda los 2,4 GB de pesos, y el repositorio ocupa 3,0 GB en total (incluye safetensors y GGUF); las cuantizaciones GGUF reducen el consumo, pero no se especifican los tamaños concretos.
- GPU recomendadas: no disponible (no se documentan).
- GPU de consumo: no disponible; el modelo se entrenó en un Apple M4 Max (128 GB) con MLX, pero no se publican requisitos de VRAM ni compatibilidad con GPU de consumo concretas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`), y GGUF para ejecutores compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (preguntas de revisión, top 10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amado2020/islam-museum-embed-en-0.6b | ~596M | no disponible | 87,2% (combinado con búsqueda por palabras) | cc-by-sa-4.0 | Hugging Face (safetensors, GGUF) |
| microsoft/harrier-oss-v1-0.6b (base) | ~0,6B | no disponible | 64,2% (combinado) | MIT | Hugging Face |
| Modelo pequeño word-table del proyecto (DOI 10.5281/zenodo.25514855) | no disponible | no disponible | MRR 0,873 en resúmenes de tarjeta en texto plano | no disponible | DOI / Zenodo |
| 201 preguntas de personas reales: este modelo frente al original | — | — | MRR 0,666 frente a 0,667; top 10: 163 frente a 177 | — | — |

## Limitaciones y advertencias

- Solo inglés: se entrenó y validó únicamente en inglés; el modelo base es multilingüe, pero los demás idiomas no se probaron tras el ajuste.
- No genera respuestas ni verifica la veracidad de los pasajes; no emite dictámenes religiosos.
- No razona sobre varios pasajes; las preguntas largas que combinan muchas personas y lugares son su punto más débil.
- Rendimiento inferior al original en resúmenes de tarjeta buscados en texto plano (MRR 0,847 frente a 0,895).
- En preguntas reales externas al proyecto queda igualado con el original en MRR (0,666 frente a 0,667) pero con menos páginas correctas en el top 10 (163 frente a 177).
- El ajuste fino se hizo con emparejamientos automáticos (nunca anotados por personas): 4.558 por palabras exactas, 24.981 por palabras compartidas y 1.427 descartados; las preguntas sintéticas de la segunda ronda se construyeron con frases fijas, no con modelos.
- La evaluación comparó veinte candidatos, lo que aumenta la probabilidad de un ganador afortunado; un cuarto de las páginas de validación se reservó para una evaluación única final.
- Licencia CC-BY-SA-4.0 impuesta por el autor sobre el modelo ajustado: obliga a reconocimiento y a compartir bajo la misma licencia, y puede imponer restricciones en uso comercial; el modelo base era MIT.
- Se desconoce qué datos de entrenamiento originales usó el modelo base, más allá de lo que indica su página.
- Los sitios del proyecto crecen, de modo que el texto con el que se entrenó es más antiguo y más pequeño que el contenido actual de esos sitios.
- En la información disponible no se documentan sesgos conocidos ni riesgo de alucinación del motor de embeddings (al no ser generativo); aplica en todo caso el de los pasajes que devuelva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amado2020/islam-museum-embed-en-0.6b
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Sitio del proyecto: https://islam.museum
- Universidad: https://university.islam.museum
- Escuela: https://school.islam.museum
- The Theory of Islam: https://theory.islam.museum
- Página sobre los modelos: https://ask.islam.museum/#models
- Modelo pequeño word-table (DOI): https://doi.org/10.5281/zenodo.25514855
- Contadores del museo (API): https://api.islam.museum/api/v1/meta/counts.json
