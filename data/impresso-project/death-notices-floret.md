# impresso-project/death-notices-floret

## Resumen

`death-notices-floret` es un clasificador de texto supervisado desarrollado por el proyecto Impresso para detectar esquelas y obituarios en texto OCR de periódicos históricos. No es un modelo generativo ni un transformer: se trata de un clasificador `floret` (variante de fastText con embeddings de subpalabras basados en hashing) que opera sobre n-gramas de caracteres y de palabras, con un artefacto de solo 55 MiB que se ejecuta en CPU a más de 10.000 documentos por segundo sin dependencia de GPU ni de scikit-learn.

El modelo resuelve un problema muy concreto dentro del pipeline de humanidades digitales de Impresso: separar el contenido mortuorio (avisos privados y familiares, esquelas de empresas y asociaciones, agradecimientos, misas conmemorativas y listas oficiales de fallecimientos del registro civil) del resto del contenido periodístico. Cubre tres idiomas (alemán, francés y luxemburgués) y está entrenado sobre colecciones reconstruidas de periódicos históricos suizos y luxemburgueses.

Su relevancia actual radica en la combinación de un rendimiento muy alto en dominio (F1 de 0,9982 en validación) con un coste computacional mínimo, lo que lo hace adecuado para procesar corpus masivos de OCR histórico en infraestructura modesta. La versión publicada es `v1.3.0_compact`, resultado de tres rondas de limpieza de datos asistida por modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador supervisado `floret` (n-gramas de caracteres y palabras, embeddings con hash) |
| Parametros totales | no disponible (artefacto de 55,0 MiB; vocabulario de 306.689 entradas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador a nivel de documento, sin ventana definida) |
| Tipos de cuantizacion | no aplica (modelo `floret` nativo, sin pesos en coma flotante convencionales) |
| Idiomas soportados | de, fr, lb |
| Licencia | no disponible |
| Formato de pesos | `model.bin` (formato nativo de floret/fastText) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal con función de pérdida softmax sobre representaciones de n-gramas. Los hiperparámetros de la versión `v1.3.0_compact` son: `dim=32`, `minCount=10` (poda de 5,5 millones de palabras hapax del OCR hasta un vocabulario de 306.689 entradas), `bucket=100.000`, `hashCount=2`, `wordNgrams=2`, `minn=3`, `maxn=5`, `epoch=8`, `lr=0.25` y `loss=softmax`. El entrenamiento parte de un muestreo equilibrado de 398.957 ítems construido a partir de las colecciones reconstruidas de Impresso (`122-rebuilt-final`) y de inferencia temática multilingüe con MALLET v3.0.0.

El conjunto de datos se compone de aproximadamente 200.000 positivos (100.000 esquelas verificadas de BNL y 50.000 ítems alemanes más 50.000 franceses no pertenecientes a BNL con proporción temática de obituario superior a 0,50) y unos 200.000 negativos emparejados 1:1 por proveedor, periódico y año para evitar filtración de época u OCR. Los negativos se seleccionan estrictamente con probabilidad temática de obituario igual a cero, con un 50% de negativos duros (temas adyacentes como servicios religiosos, accidentes locales o avisos de guerra) y un 50% de negativos limpios. Se excluyeron temas de registro civil mixto (noticias civiles de Neuchâtel y registros vitales de Luxemburgo) y se garantizó ausencia de filtración entre entrenamiento y auditoría.

La innovación metodológica principal es el proceso de limpieza en tres rondas asistido por modelo: la ronda 1 puntuó los 398.957 ítems con `v1.0.0` (422 errores, 0,106%), la ronda 2 repuntuó con `v1.1.0` (291 errores, 0,073%) y la ronda 3 aplicó validación cruzada fuera de muestra en dos pliegues estratificados (198.897 ítems cada uno), con adjudicación manual de 823 desacuerdos y 379 correcciones confirmadas. El resultado es `v1.3`, con 397.794 registros (198.045 positivos y 199.749 negativos) procedentes de seis proveedores (BNL, SNL, LeTemps, NZZ, SUB y BCUL).

## Capacidades

- Clasificación binaria de documentos de periódico histórico en dos etiquetas: `__label__1` (obituario o esquela) y `__label__0` (no obituario).
- Detección de avisos privados y familiares de fallecimiento (*Todesanzeige*, *Avis mortuaire*, *Begriewnes*).
- Detección de esquelas de empresas, sindicatos y asociaciones.
- Detección de agradecimientos y condolencias (*Danksagung*, *Remerciements*).
- Detección de misas y servicios conmemorativos con nombre (*Jahrzeitgottesdienst*, *Service anniversaire*, *Sechswochemass*).
- Detección de listas oficiales de fallecimientos del registro civil (*Zivilstand: Todesfälle*, *État civil: Décès*, *Convois funèbres*).
- Procesamiento multilingüe simultáneo en alemán, francés y luxemburgués.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Digitalización masiva de archivos de prensa histórica: el clasificador permite etiquetar corpus completos de OCR a más de 10.000 documentos por segundo en CPU, filtrando las esquelas antes de un análisis posterior de entidades o de genealogía.
- Investigación genealógica y de historia familiar: identificar automáticamente avisos de fallecimiento en colecciones de periódicos suizos y luxemburgueses para extraer nombres, fechas y relaciones familiares en una fase posterior del pipeline.
- Construcción de corpus especializados para humanidades digitales: separar el contenido mortuorio del resto del periódico permite crear subcorpus temáticos sobre prácticas funerarias, redes sociales históricas o demografía.
- Enriquecimiento de metadatos en repositorios de bibliotecas: añadir una etiqueta de obituario a nivel de página o artículo en sistemas de gestión documental, mejorando la buscabilidad sin necesidad de GPU.
- Filtrado previo en pipelines de OCR a gran escala: eliminar o marcar páginas con contenido mortuorio antes de procesos costosos como reconocimiento de entidades nombradas o traducción automática.
- Análisis de la evolución de las prácticas funerarias y de la prensa: cuantificar la proporción de contenido mortuorio por periódico, año y región para estudios históricos comparados.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con un artefacto de 55 MiB, es viable en servidores modestos, contenedores ligeros o incluso dispositivos de borde, sin dependencia de bibliotecas de aprendizaje profundo.

## Benchmarks y rendimiento

| Benchmark | v1.0.0 | v1.1.0 | v1.2.0 | v1.3.0 (1,8 GB) | v1.3.0_compact (55 MiB) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| F1 en validación en dominio | 0,9972 | 0,9977 | 0,9985 | 0,9982 | 0,9982 (P=0,9990 / R=0,9974) |
| F1 en proveedor retenido `LeTemps` | 0,9991 | 0,9992 | 0,9993 | (en entrenamiento) | (en entrenamiento) |
| F1 en conjunto de auditoría (n=273) | 0,7907 | 0,7939 | 0,8000 | 0,8254 | 0,8320 (P=0,8525 / R=0,8125) |
| F1 en auditoría, alemán (n=100) | 0,7568 | 0,7368 | 0,7368 | 0,8000 | 0,8000 (P=0,9333 / R=0,7000) |
| F1 en auditoría, francés (n=73) | 0,9020 | 0,9020 | 0,9020 | 0,9020 | 0,9020 (P=0,8846 / R=0,9200) |
| F1 en auditoría, luxemburgués (n=100) | 0,6829 | 0,7143 | 0,7317 | 0,7500 | 0,7692 (P=0,7500 / R=0,7895) |

El conjunto de auditoría adversarial de 273 ítems contiene exclusivamente casos límite difíciles (proporción temática de obituario entre 0,10 y 0,50, o proporción de temas adyacentes igual o superior a 0,30). El rendimiento en luxemburgués es notablemente inferior al de francés y alemán, coherente con el menor volumen de datos disponibles en ese idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo se ejecuta íntegramente en CPU).
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier GPU consumer: no aplica, pero tampoco la necesita.
- Memoria RAM estimada: no disponible con precisión, aunque el artefacto de 55 MiB sugiere un consumo muy bajo (del orden de cientos de MiB incluyendo el runtime de floret).
- Opciones de despliegue: biblioteca `floret` (Python con binding C++), carga directa de `model.bin` mediante `floret.load_model`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: más de 10.000 documentos por segundo en CPU según la model card.
- Nota de compatibilidad: la model card recomienda usar el binding C++ directamente (`model.f.predict(...)`) para compatibilidad con NumPy 2.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `impresso-project/death-notices-floret` | Clasificador floret | no disponible (55 MiB) | no disponible | de, fr, lb | no disponible | F1 0,9982 en dominio; 0,8320 en auditoría |
| Clasificadores fastText genéricos | Clasificador fastText | variable | no disponible | multilingüe | BSD (fastText) | no disponible |
| Modelos transformer de clasificación (p. ej. XLM-R base) | Transformer encoder | ~278 M | 512 tokens | multilingüe | MIT (XLM-R) | no disponible en este dominio |
| MALLET topic modeling (usado como referencia en el pipeline) | Modelo temático | no disponible | no disponible | de, fr, lb | CDDL | usado para muestreo, no comparable directamente |

No se dispone de datos de benchmarks de modelos alternativos en este dominio específico de detección de esquelas en OCR histórico, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- El rendimiento cae de forma significativa en casos límite: el F1 en el conjunto de auditoría adversarial es de 0,8320, frente al 0,9982 en validación en dominio. Los casos ambiguos (avisos mortuorios mezclados con noticias, registros civiles mixtos) son propensos a error.
- El rendimiento en luxemburgués es el más bajo de los tres idiomas (F1 de 0,7692 en auditoría), con un recall de 0,7895 y una precisión de 0,7500.
- El recall en alemán en el conjunto de auditoría es bajo (0,7000) pese a una precisión alta (0,9333), lo que indica que el modelo tiende a omitir esquelas alemanas difíciles en lugar de clasificarlas erróneamente como positivas.
- El modelo está entrenado específicamente sobre OCR de periódicos históricos suizos y luxemburgueses; su generalización a otras fuentes, épocas o calidades de OCR no está garantizada.
- No es un modelo generativo: no puede extraer entidades, resumir ni responder preguntas; solo asigna una etiqueta binaria con una puntuación de confianza.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido.
- El modelo puede heredar sesgos presentes en el corpus de entrenamiento (por ejemplo, sobrerrepresentación de ciertos periódicos, regiones o épocas), aunque al ser un clasificador binario el riesgo de sesgo generativo es limitado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente en textos con ruido OCR o estructuras atípicas.
- La dependencia de la biblioteca `floret` y de su binding C++ puede suponer fricción de integración en entornos donde solo se dispone de frameworks de aprendizaje profundo estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/impresso-project/death-notices-floret
- Proyecto Impresso: https://impresso-project.ch/
- Biblioteca floret: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
