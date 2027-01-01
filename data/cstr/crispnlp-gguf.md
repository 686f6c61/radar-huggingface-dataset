# cstr/CrispNLP-GGUF

## Resumen

CrispNLP-GGUF es una colección de modelos ligeros de PNL empaquetados en formato GGUF para cinco lenguas: árabe (`ar`), griego antiguo (`grc`), hebreo (`he`), persa (`fa`) y latín (`la`). Los publica el usuario `cstr` y se ejecutan fuera de línea mediante CrispEmbed o la biblioteca y CLI CrispNLP en C++17, una pila propia del autor. Resuelven tareas de tokenización, etiquetado contextual de partes de la oración (POS), árboles de dependencias de grano grueso, entidades nombradas y, en árabe, hebreo y persa, análisis de clíticos.

El problema que atacan es la disponibilidad de analizadores lingüísticos históricos y semíticos sin conexión, en un entorno local y determinista, sin depender de servicios en la nube. Su tamaño reducido (6.268.310 parámetros por archivo según los metadatos del Hub y un repositorio de 0,3 GB) permite ejecutarlos en CPU o GPU modesta con cuantización Q8_0, sin ventanas de contexto en el sentido de un LLM: son modelos de etiquetado a nivel de token y oración, no generadores.

La versión v3 se publicó el 26 de diciembre de 2026 y se actualizó el 1 de enero de 2027; acumula 9372 descargas. Es relevante para filología, humanidades digitales y eliminación de dependencias de procesamiento lingüístico de idiomas minoritarios, porque incluye variantes especializadas (árabe coránico, hebreo bíblico con clíticos, griego antiguo ponderado y latín de cartularios y crónicas). El autor la marca explícitamente como **experimental**.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM a nivel de carácter más dos capas bidireccionales a nivel de oración (según la model card) |
| Parametros totales | 6.268.310 (metadatos del Hub; no se desglosa por archivo en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un etiquetador por oración, no un modelo generativo con ventana) |
| Tipos de cuantizacion | Q8_0 (variantes publicadas con sufijo `-q8_0.gguf`) |
| Idiomas soportados | Árabe (`ar`), griego antiguo (`grc`), hebreo (`he`), persa (`fa`), latín (`la`) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Cada modelo usa una LSTM a nivel de carácter seguida de dos capas bidireccionales operando sobre la oración. La salida es secuencial: etiquetas POS, segmentos (clíticos), cabezas de dependencia y relaciones, además de spans de entidad. La model card no detalla la composición de los conjuntos de entrenamiento ni el número de tokens procesados; solo indica los corpus de evaluación empleados: PADT (árabe), Perseus (griego antiguo), IAHLT Knesset (hebreo), PerDT (persa) e ITTB (latín).

Las variantes de la serie v3 modifican el énfasis del entrenamiento según el dominio: árabe continuado (`ar_v3_continued`), griego expandido y ponderado (`grc_v3_expanded`, `grc-v3-weighted`), hebreo destilado (`he_v3_distilled`), persa destilado (`fa_v3_distilled`) y latín destilado y de ediciones (`la_v3_distilled`, `la-v3-editions`, `la-v3-editions-mixed`). También existen modelos específicos: un codificador contextual de árabe coránico (con 87,79 % en objetivos vocalizados y 88,36 % sin vocales breves sobre 8.560 objetivos en 22 suras reservadas) y un modelo de hebreo bíblico con clíticos (94,77 % de POS en palabra vocalizada, 96,60 % de F1 de división y 93,63 % de F1 de componente en cinco libros reservados). No se indica si hubo RLHF o DPO; por el tipo de tarea, no aplica.

## Capacidades

- Tokenización y alineación de offsets UTF-8 nativos, con la segmentación de tokens expuesta en el JSON de salida.
- Etiquetado contextual de partes de la oración (POS) en las cinco lenguas.
- Predicción de árboles de dependencias de grano grueso: cabeza (head) y relación (relation).
- Segmentación de clíticos en árabe, hebreo y persa.
- Reconocimiento de entidades nombradas (spans de entidad).
- Análisis de clíticos en hebreo bíblico manteniendo puntos vocálicos y cantilación en el texto devuelto, con POS por componente.
- Funcionalidades adicionales en el wrapper CrispNLP (no en los GGUF por sí solos): candidatos de diccionario, capas de lema y morfología ajustadas, grupos nominales (noun chunks) y exportación a CoNLL-U; requieren recursos separados.
- Empaquetado offline y ejecución local con bibliotecas C++17 y runtime CrispEmbed (también hay build de WASM para navegador).
- No incluye capacidades generativas, de razonamiento, de código, multilingüe fuera de las cinco lenguas listadas, ni de visión o audio.

## Casos de uso

- **Tutor de árabe y análisis de vocalización:** usar el modelo de POS y el segmentador para dar información gramatical por palabra en oraciones introducidas por el usuario. Se apoya en la arquitectura LSTM bidireccional y en la segmentación de clíticos; la restauración de vocales se delega a Ichkil o CrispTashkeel.
- **Estudio de corpus coránicos:** el codificador `arabic-tafsir-encoder` ha medido 87,79 % en objetivos vocalizados y 88,36 % sin vocales breves sobre 8.560 puntos en 22 suras reservadas, adecuado para anotación preliminar de concordancia nominal-verbal a escala de corpus.
- **Filología clásica sobre textos latinos:** las variantes `la_v3_distilled` y `la-v3-editions` dan 96,07 % de POS en ITTB y 79,96 % en LLCT, con F1 de nombre propio de 60,67 % en 49 nombres anotados; útil para generar esbozos CoNLL-U antes de revisión humana en cartularios y crónicas.
- **Análisis de griego antiguo en corpus Perseus:** el modelo `grc_v3_expanded` alcanza 87,50 % de POS y 48,92 % de coincidencia de cabeza y relación; sirve para preanotar morfosintaxis en flujos de filología clásica, con un aumento medido de +1,16 puntos al usar la variante ponderada sobre Perseus.
- **Procesamiento de hebreo bíblico con clíticos:** el modelo específico conserva puntos vocálicos y cantilación y devuelve componentes con POS, lo que facilita tareas de lematización y segmentación a nivel de componente (96,60 % de F1 de división en cinco libros reservados).
- **PNL offline para persa:** `fa_v3_distilled` obtiene 93,10 % de POS y 63,50 % de coincidencia de cabeza y relación en PerDT, indicado para herramientas de búsqueda y anotación en entornos sin conexión.
- **Análisis de texto en apps de escritorio:** CrispFolio y CrispOffice incorporan selectores `ar-tafsir` y `he-biblical` en sus vistas previas de Linux, además de `nlp-grc-v3-weighted`, `nlp-la-v3-editions` y `nlp-la-v3-editions-mixed` para las variantes especializadas.
- **Clasificación y etiquetado en pipelines locales de terceros:** la salida JSON incluye offsets, POS, segmentos, cabezas, relaciones y spans de entidad; al no depender de red, encaja en procesos deterministas de verificación de traducciones o normalización de citas bíblicas.

## Benchmarks y rendimiento

Los resultados publicados en la model card (protocolo POS con tokens de superficie y pruebas de adjunción con conjunto reducido de relaciones) son:

| Modelo | Corpus | POS | Cabeza correcta | Cabeza y relación correctas |
|---|---|---:|---:|---:|
| Árabe (`ar_v3_continued`) | PADT | 94,79 % | 55,73 % | 39,25 % |
| Griego antiguo (`grc_v3_expanded`) | Perseus | 87,50 % | 58,43 % | 48,92 % |
| Hebreo (`he_v3_distilled`) | IAHLT Knesset | 91,81 % | 65,75 % | 55,79 % |
| Persa (`fa_v3_distilled`) | PerDT | 93,10 % | 71,18 % | 63,50 % |
| Latín (`la_v3_distilled`) | ITTB | 96,07 % | 63,84 % | 56,28 % |

Resultados adicionales informados:

| Variante / tarea | Medición | Alcance |
|---|---|---|
| Codificador contextual de árabe coránico | 87,79 % vocalizado, 88,36 % sin vocales breves | 8.560 objetivos en 22 suras reservadas; una segunda semilla alcanzó 88,04 % vocalizado |
| Hebreo bíblico con clíticos | 94,77 % POS en palabra vocalizada; 96,60 % F1 división; 93,63 % F1 componente | cinco libros reservados, 12.037 objetivos |
| Mismo hebreo bíblico | 96,34 % POS; 95,44 % F1 componente | panel Judges y Malachi, 9.889 objetivos |
| Griego antiguo ponderado | +1,16 puntos sobre griego expandido en Perseus | una segunda semilla perdió 0,52 puntos frente a su propio control; PROIEL mostró cambio pequeño |
| Latín de ediciones | 96,18 % ITTB; 79,96 % LLCT POS | F1 de nombre propio en ITTB bajó de 65,91 % a 60,67 % en 49 nombres |
| Modelo `arabic-tafsir` anterior | 77,10 % en los mismos objetivos vocalizados | comparación con el codificador |

No se han publicado resultados de benchmarks en la información disponible más allá de esos corpus.

## Requisitos de hardware

- Cada archivo Q8_0 tiene aproximadamente 6,3 millones de parámetros y el repositorio completo ocupa 0,3 GB; la inferencia cabe con holgura en CPU (memoria del orden de centenas de MB por modelo).
- Al ser un modelo tan pequeño y no generativo, no necesita GPU: funciona en CPU de consumo y también compilado a WASM para navegador, con el ejemplo `crispstrobe.github.io/CrispEmbed/nlp`.
- GPU recomendadas: no se especifican en la model card; cualquier GPU con soporte ggml (por ejemplo, gráficas de consumo con soporte CUDA/Metal) es suficiente.
- Opciones de despliegue: el runtime CrispEmbed o la biblioteca y CLI CrispNLP en C++17, con compilación mediante CMake (`cmake -S tools/arabic_nlp -B build-nlp -DCMAKE_BUILD_TYPE=Release`), además de la distribución WASM offline del release `crispnlp-wasm-v3`. La compatibilidad con llama.cpp, Ollama, vLLM o TGI no está documentada en la información disponible.
- Latencia y throughput: no disponibles en la model card; en la práctica son modelos de etiquetado por oración y su coste dominante es la vectorización del texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución | Observaciones |
|---|---|---|---|---|---|
| CrispNLP-GGUF v3 | 6.268.310 | no disponible | MIT | C++17 nativo, CrispEmbed, WASM | Cinco lenguas semíticas, clásicas e históricas, sin conexión |
| CrispNLP `arabic-tafsir` (versión anterior) | no disponible | no disponible | MIT (según la ficha) | C++17, CrispEmbed | 77,10 % en vocalizados frente a 87,79 % del codificador coránico |
| Ichkil-GGUF | no disponible | no disponible | no disponible en la ficha | GGUF | Restauración de vocales en árabe, tarea distinta |
| CrispTashkeel-GGUF | no disponible | no disponible | no disponible en la ficha | GGUF | Restauración de vocales en árabe, versión más pequeña |

No se dispone de información de modelos comparables de terceros dentro de la información proporcionada.

## Limitaciones y advertencias

- El autor etiqueta la serie como **experimental**; conviene validar en el corpus propio antes de producción.
- Los modelos producen etiquetas de dependencia de grano grueso y un conjunto reducido de relaciones; los porcentajes de "cabeza y relación correctas" en los benchmarks están entre el 39 % y el 64 %, lo que exige revisión humana en tareas de anotación fina.
- Es un etiquetador por oración: no hay ventana de contexto larga ni coherencia entre oraciones; no es un modelo generativo y no puede responder preguntas ni redactar texto.
- Tareas cercanas pero distintas no están cubiertas: la restauración de vocales árabes exige Ichkil o CrispTashkeel, y el lema, la morfología, los grupos nominales y la exportación CoNLL-U requieren recursos adicionales no incluidos en los GGUF.
- Diferencias por dominio: el modelo de latín de ediciones baja el F1 de nombre propio de 65,91 % a 60,67 % en ITTB; el griego ponderado perdió 0,52 puntos en una segunda semilla frente a su control; los resultados de شهرética de latín moderno y griego antiguo no están cubiertos.
- Riesgo de alucinación en el sentido de etiquetas erróneas: al ser un clasificador, los fallos se manifiestan como POS o relaciones incorrectas, no como texto inventado.
- Sesgos: los modelos se evalúan sobre corpus concretos (PADT, Perseus, IAHLT Knesset, PerDT, ITTB, LLCT) y no se documenta su comportamiento fuera de esos dominios; la información sobre sesgos no está disponible.
- La licencia MIT es permisiva; no se documentan restricciones adicionales para uso comercial en la ficha.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/cstr/CrispNLP-GGUF
- Modelos de restauración de vocales en árabe: https://huggingface.co/cstr/ichkil-GGUF y https://huggingface.co/cstr/CrispTashkeel-GGUF
- Explorador de oraciones: https://crispstrobe.github.io/CrispEmbed/nlp/
- Ejemplo en navegador del codificador coránico: https://crispstrobe.github.io/CrispEmbed/nlp/#ar-tafsir-encoder
- Demo de clíticos en hebreo bíblico: https://crispstrobe.github.io/CrispEmbed/nlp/#he-biblical-clitics
- Paquete WASM offline: https://github.com/CrispStrobe/CrispEmbed/releases/tag/crispnlp-wasm-v3
- Manifiesto de modelos con hashes: https://github.com/CrispStrobe/CrispNLP/blob/9860e43928a9392fd11cdf570f5f920495cd266a/data/models.tsv
- Biblioteca y CLI CrispNLP: https://github.com/CrispStrobe/CrispNLP
- Runtime CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Protocolo POS: https://github.com/CrispStrobe/CrispEmbed/blob/f27e00e5d/docs/validation/nlp/context/README.md
- Pruebas de adjunción: https://github.com/CrispStrobe/CrispEmbed/blob/f27e00e5d/docs/validation/nlp/trees/README.md
- Sumas de verificación: `followup/SHA256SUMS`, `refinement/SHA256SUMS` y `distilled/SHA256SUMS` dentro del repositorio
- Vistas previas de CrispFolio y CrispOffice: https://github.com/CrispStrobe/CrispFolio/releases/tag/nlp-linux-preview-4 y https://github.com/CrispStrobe/CrispOffice/releases/tag/nlp-linux-preview-4
