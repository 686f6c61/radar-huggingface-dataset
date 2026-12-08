# foliokestrel/folio-antiqua-line-ranker

## Resumen

Folio Antiqua line ranker es un modelo ONNX de muy pequeno tamano (403 KB) desarrollado por el usuario foliokestrel, disenado para una tarea muy especifica dentro de las humanidades digitales: identificar lineas de texto impreso en tipos romanos (Antiqua) dentro de libros suecos antiguos predominantemente compuestos en letra gotica (Fraktur). El modelo puntua recortes de lineas a partir de sus pixeles y devuelve una puntuacion que indica la probabilidad de que esa linea contenga texto en tipo romano, lo que permite priorizar que lineas revisar manualmente en busca de un cambio tipografico.

No se trata de un modelo de lenguaje generativo ni de un OCR completo, sino de un clasificador de imagenes de lineas de texto. Su relevancia radica en que automatiza una tarea de cribado (triage) sobre colecciones historicas digitalizadas: en lugar de que un investigador revise cientos de escaneos pagina a pagina, el modelo ordena las lineas candidatas para que la revision humana se concentre en las mas probables. Incluye ademas herramientas complementarias de CPU para localizar palabras y sugerir terminos de busqueda OCR.

El modelo esta entrenado y evaluado especificamente sobre corpus suecos (lengua `sv`), con ejemplos procedentes de publicaciones como *Then Swanska Argus* y libros gotemburgueses del siglo XVIII. Su licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de vision, clasificador de recortes de linea) |
| Parametros totales | no disponible (peso del artefacto: 403 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: imagen de recorte de linea) |
| Tipos de cuantizacion | no disponible (formato ONNX para CPU) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red ni el proceso de entrenamiento (composicion del dataset, numero de ejemplos, funcion de perdida). Lo que si se describe es su funcionamiento: el modelo recibe un recorte de una linea de texto y produce una puntuacion a partir de sus pixeles. La puntuacion pertenece a la linea completa, no a palabras individuales; es el revisor humano quien localiza la palabra concreta y decide como codificarla. El modelo puede realzar una linea predominantemente Fraktur si contiene una frase latina corta o una unica palabra en tipo romano.

El paquete se complementa con componentes auxiliares de CPU: un puntero opcional que devuelve una columna de pixeles horizontal como punto de partida de lectura, y un lector que localiza cajas de linea, propone palabras y genera hojas de revision imprimibles. Las evaluaciones publicadas miden el rendimiento de estos componentes sobre escaneos reales, no metricas de entrenamiento del clasificador.

## Capacidades

- Puntuacion de lineas: asigna una puntuacion a cada recorte de linea segun la probabilidad de contener tipo romano (Antiqua) frente a gotico (Fraktur).
- Ranking de recortes: ordena las lineas de una pagina o coleccion para priorizar la revision humana.
- Deteccion de palabras en tipo romano: mediante puntuacion de recortes de palabras OCR individuales, puede localizar palabras romanicas dentro de una linea.
- Sugerencia de terminos de busqueda OCR: propone una palabra o termino para usar como consulta de busqueda en el texto reconocido.
- Puntero de localizacion: devuelve una columna de pixeles horizontal como punto de inicio de lectura dentro de un recorte.
- Procesamiento en navegador: disponible como ranker web que funciona en el dispositivo del usuario.
- Kit offline: incluye scripts en Python para localizar lineas, proponer palabras y generar hojas de revision.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; no es un modelo de lenguaje.

## Casos de uso

- Cribado de colecciones historicas digitalizadas: dado un lote de escaneos de libros suecos antiguos, el modelo puntua y ordena las lineas para que el investigador revise primero las mas probables de contener tipo romano, reduciendo el volumen de revision manual.
- Estudio del cambio tipografico (Fraktur a Antiqua): permite localizar los primeros usos de tipo romano dentro de obras predominantemente goticas, un indicador relevante en historia de la imprenta y de la lengua sueca.
- Generacion de hojas de revision imprimibles: el kit offline produce un HTML con las palabras subrayadas sobre los pixeles originales, util para verificar grafias contra el escaneo fisico.
- Sugerencia de terminos de busqueda para OCR: en pipelines de reconocimiento de texto historico, el modelo propone un termino exacto que puede usarse como consulta para localizar ocurrencias en el corpus reconocido.
- Verificacion de grafias dudosas: con la comparacion opcional contra Tesseract en sueco, el modelo ofrece un segundo candidato en la misma columna (por ejemplo, *Fabriqueurens* frente a una lectura erronea), ayudando a validar transcripciones.
- Analisis de disposicion de pagina en prensa historica: con PAGE XML de archivo y un PNG correspondiente, el modelo ayuda a comparar disposiciones y detectar problemas como la fusion de columnas en el conteo automatico de lineas.
- Investigacion en humanidades digitales reproducible: los scripts y evaluaciones publicadas permiten replicar los estudios sobre corpus concretos (Argus, libros de Gotemburgo) con tiempos de procesado medidos en CPU.

## Benchmarks y rendimiento

La model card reporta resultados de evaluacion sobre tareas concretas (no benchmarks estandar de NLP). Se recogen a continuacion los datos publicados:

| Evaluacion | Resultado |
|---|---|
| Palabras romanicas confirmadas visualmente en 8 escaneos de Argus | 17 palabras confirmadas en 24 sugerencias |
| Puntero en recortes de Argus (Antiqua de hasta la mitad del ancho) | acierto en 38 de 44 recortes |
| Puntero en 4 lineas de tipo mixto de cada uno de 8 libros de Gotemburgo | acierto en 31 de 32 recortes |
| Recuperacion de grafia marcada en 40 paginas de libro (una palabra de cada una de tres lineas) | 80 de 120 inspecciones; 18 selecciones en lineas sin coincidencia de origen |
| Tiempo mediano por pagina en benchmark de CPU (40 paginas) | de 0,71 s a 0,19 s con la opcion de tres lineas |
| Termino de busqueda OCR exacto en lineas de libro | 232 de 285 lineas |
| Termino de busqueda OCR exacto en detecciones de Argus | 20 de 40 detecciones mejor clasificadas |
| Palabra sugerida frente a termino marcado (285 lineas de tipo mixto) | 231 aciertos, frente a 74 de la palabra mas cercana al centro |
| Recuperacion de termino transcrito visualmente en 8 escaneos de Argus | 35 de 59 lineas positivas |
| Termino exacto entre las cinco lineas mejor clasificadas por escaneo (Argus) | 19 de 40 inspecciones |
| Intervalos marcados con hasta tres palabras por linea (59 detecciones de Argus) | 61 de 69 intervalos; 43 de 111 pares linea/termino exactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el modelo principal pesa 403 KB y esta en formato ONNX, disenado para ejecutarse en CPU sin GPU.
- VRAM: no requiere GPU; el consumo de memoria es minimo (orden de decenas de MB incluyendo el runtime).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: portatil, servidor modesto o incluso navegador (el ranker web funciona en el dispositivo).
- Despliegue: ONNX Runtime para el modelo; scripts Python incluidos en el kit offline (`rank_page_words.py`, `word_review_sheet.py`, `suggest_word.py`); version web estatica en Hugging Face Spaces.
- Latencia: mediana de 0,19 s por pagina en el benchmark de CPU de 40 paginas con la opcion de tres lineas (frente a 0,71 s con la opcion anterior).
- Throughput: no disponible de forma agregada; depende del numero de lineas por pagina y del componente de deteccion de lineas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos directamente comparables en la documentacion proporcionada. Se trata de un modelo especializado y de nicho (clasificador de lineas historicas suecas) sin equivalentes publicos identificados en la informacion disponible. Como referencia cualitativa, se menciona Tesseract en sueco como herramienta complementaria para comparacion de grafias, pero no como alternativa equivalente.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Antiqua line ranker | no disponible (403 KB) | no aplica | Clasificacion de lineas historicas | CC-BY-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ambito linguistico restringido: entrenado y evaluado sobre corpus suecos; no hay evidencia de generalizacion a otros idiomas o tradiciones tipograficas.
- Tarea acotada: no es un OCR ni un modelo de lenguaje; solo puntua lineas y propone palabras. La localizacion exacta de la palabra y su codificacion recaen en el revisor humano.
- Tasa de error no despreciable: en las evaluaciones publicadas hay falsos positivos y fallos (por ejemplo, 18 de 120 selecciones en lineas sin coincidencia de origen; 7 de 24 sugerencias de Argus no confirmadas).
- Dependencia de componentes externos: la deteccion de lineas y la segmentacion de palabras afectan al resultado; la model card advierte que un conteo automatico casi correcto puede fusionar columnas impresas.
- Riesgo de sesgo de dominio: el rendimiento puede degradarse en escaneos con calidad, tipografia o disposicion distintos a los corpus de evaluacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y la licencia.
- Sin garantias de produccion: el modelo parece ser un artefacto de investigacion con documentacion de evaluacion detallada, pero sin pipeline de soporte ni versionado formal.
- Fecha de creacion futura en los metadatos (2026-12-05): conviene verificar la vigencia y el mantenimiento del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-antiqua-line-ranker
- Ranker en navegador: https://foliokestrel-swedish-newspaper-lines.static.hf.space/antiqua/index.html
- Lector de pagina completa: https://foliokestrel-swedish-newspaper-lines.static.hf.space/antiqua/page.html
- Visor Argus (palabra *Hermline*): https://foliokestrel-swedish-newspaper-lines.static.hf.space/argus/type.html#68-11
- Kit offline (ZIP): https://huggingface.co/foliokestrel/folio-antiqua-line-ranker/resolve/main/antiqua-word-reader.zip
- Evaluacion de recortes Argus: evaluation/scan-only-argus/cards.md
- Evaluacion de disposicion en prensa: evaluation/newspaper-line-layout/README.md
- Evaluacion del puntero (Argus): evaluation/argus-location/README.md
- Evaluacion del puntero (libros): evaluation/book-location/README.md
- Evaluacion de cola de palabras por imagen: evaluation/image-word-queue/README.md
- Evaluacion de palabras en paginas de libro: evaluation/book-page-words/README.md
- Benchmark de velocidad en CPU: evaluation/page-word-speed/README.md
- Evaluacion de palabras en navegador: evaluation/browser-words/README.md
- Estudio de recuperacion de palabras: evaluation/word-recovery/README.md
- Evaluacion de palabras en Argus: evaluation/argus-words/README.md
- Evaluacion de palabras alternativas (Tesseract): evaluation/alternate-words/README.md
