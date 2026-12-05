# cometadata/reference-segmentation-qwen3-4b

## Resumen

COMET Multilingual Reference Segmenter es un ajuste fino de Qwen/Qwen3-4B desarrollado por cometadata, orientado a una tarea muy concreta dentro del procesamiento de documentos academicos: localizar y segmentar la lista de referencias bibliograficas en PDFs cientificos multilingues. El modelo recibe bloques de texto numerados extraidos con PyMuPDF (a partir del 65% final del articulo) y devuelve un JSON compacto con el rango de bloques que contiene la bibliografia y los indices donde empieza cada referencia individual.

El problema que resuelve es el de la extraccion fiable de metadatos academicos a escala: los sistemas basados en expresiones regulares fallan con frecuencia ante variaciones de formato, idiomas y maquetacion, mientras que este modelo aprende a identificar los limites semanticos de la seccion de referencias. Se trata de un fine-tune con LoRA (r=32, alpha=64) fusionado en los pesos raiz del modelo base y operado en modo no-thinking (enable_thinking=False), con 4.022 millones de parametros y licencia Apache 2.0.

Su relevancia actual radica en que demuestra que un modelo denso de 4B ajustado de forma ligera puede alcanzar resultados casi perfectos (F1 de presencia de referencias de 1.0000 e IoU medio de 0.9841 en el conjunto de evaluacion) en una tarea de extraccion estructurada, superando claramente al Qwen3-4B sin ajustar. El repositorio ocupa 8.1 GB e incluye pesos en safetensors listos para transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tune con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | Multilingue (no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Modo de inferencia | No-thinking (enable_thinking=False) |
| Hiperparametros LoRA | r=32, alpha=64 (fusionados en pesos raiz) |
| Tamano del repositorio | 8.1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parametros, sobre el que se aplico un ajuste fino supervisado con LoRA de rango 32 y alpha 64, posteriormente fusionado en los pesos raiz para producir un checkpoint standalone. La inferencia se realiza en modo no-thinking, lo que evita la generacion de etiquetas think y reduce la latencia al producir directamente el JSON de salida.

El conjunto de entrenamiento consta de 1.060 PDFs academicos multilingues de OJS (Open Journal Systems), procedentes de aproximadamente 700 revistas y validados como "certain", etiquetados con un modelo denominado gemini-4-hydrogen. La evaluacion se realizo sobre 131 PDFs retenidos de revistas OJS estrictamente no vistas (batch_0002), estratificados entre articulos que las expresiones regulares detectaban y articulos que no. La tarea se formula como una generacion estructurada: dado un listado de bloques numerados, el modelo emite un objeto JSON con los campos start, end y ref_starts.

## Capacidades

- Segmentacion de listas de referencias bibliograficas en PDFs academicos multilingues, delimitando el rango de bloques que contiene la bibliografia.
- Extraccion de los indices de inicio de cada referencia individual (ref_starts), fusionando bloques partidos por saltos de linea o columnas.
- Exposicion de los limites como JSON compacto y valido, adecuado para su consumo directo por pipelines de extraccion.
- Exclusion explicita de cabeceras de seccion, biografias de autores, declaraciones de financiacion o etica, apendices y guias para autores.
- Manejo de idiomas multiples en los documentos de entrada, segun el conjunto de entrenamiento multilingue.
- Capacidad de conversacion heredada del modelo base, aunque el ajuste esta especializado en la tarea de segmentacion.
- Soporte de tool calling y function calling: no documentado especificamente para este fine-tune.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Indexacion de revistas cientificas a gran escala: el modelo permite localizar la seccion de referencias en lotes de PDFs de cientos de revistas OJS distintas, alimentando un pipeline posterior de extraccion de citas y metadatos sin depender de plantillas regex por publicacion.
- Construccion de grafos de citacion: al obtener los indices ref_starts, un sistema aguas abajo puede reconstruir cada cadena de referencia verbatim y enlazarla con bases como Crossref o OpenAlex para generar redes de citas.
- Enriquecimiento de repositorios institucionales: bibliotecas y repositorios academicos pueden procesar PDFs multilingues para extraer bibliografias y poblar registros de metadatos de forma automatizada.
- Validacion de integridad editorial: editoriales y plataformas OJS pueden comprobar que la seccion de referencias esta correctamente delimitada y que no se mezcla con apendices o biografias antes de publicar.
- Extraccion de datos para revisiones sistematicas: equipos de investigacion pueden segmentar automaticamente las bibliografias de cientos de articulos para analizar patrones de citacion o recuperar referencias de forma masiva.
- Preprocesamiento para modelos de extraccion de citas: el JSON de salida (start, end, ref_starts) sirve como entrada estructurada a modelos especializados en parsear campos bibliograficos (autores, titulo, DOI), reduciendo el ruido de entrada.
- Limpieza de corpus academicos: al filtrar cabeceras, numeros de pagina y secciones no bibliograficas, el modelo mejora la calidad de corpus destinados a entrenamiento o analisis bibliometrico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluacion retenido de 131 PDFs de revistas OJS no vistas:

| Metrica (N=131) | Qwen3-4B zero-shot | Fine-tuned Qwen3-4B |
|---|---:|---:|
| JSON valido | 97,71% | 100,0% |
| F1 de presencia de referencias | 0,9593 | 1,0000 |
| IoU medio del span [start, end] | 0,8050 | 0,9841 |
| F1 exacto medio de limites ref_starts | 0,7316 | 0,9719 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 8 GB en precision original (bf16/fp16). Con cuantizacion a 8 bits se reduce a unos 4-5 GB y a 4 bits a unos 2,5-3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o L40S para servir en bf16 con margen de sobra.
- GPU de consumo: cabe en tarjetas con 8-12 GB de VRAM en bf16 (RTX 3080, RTX 4070, RTX 4060 Ti 16 GB); en cuantizacion 4 bits podria ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: transformers, text-generation-inference (el modelo incluye la etiqueta endpoints_compatible) y, previsiblemente, vLLM y llama.cpp/Ollama si se generan conversiones GGUF, aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles. Al operar en modo no-thinking y generar salidas JSON cortas, la latencia por documento deberia ser baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cometadata/reference-segmentation-qwen3-4b | 4,02B | No disponible | Segmentacion de referencias | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02B | No disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |
| Otros segmentadores de referencias especializados | No disponible | No disponible | Segmentacion de referencias | No disponible | No disponible |

La comparacion directa mas relevante es con el modelo base sin ajustar: el fine-tune eleva el F1 de limites de 0,7316 a 0,9719 y el IoU de span de 0,8050 a 0,9841 sobre el mismo conjunto de evaluacion. No se dispone de informacion sobre modelos alternativos especializados en la misma tarea.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en segmentacion de referencias; su uso como generador de texto general no esta validado y probablemente degrade respecto al Qwen3-4B original.
- El ajuste se entreno sobre PDFs de OJS y con etiquetas generadas por gemini-4-hydrogen; puede presentar sesgos hacia los formatos y convenciones de esas revistas y fallar en maquetaciones atipicas (preprints, libros, actas).
- La entrada asume bloques de texto numerados extraidos con PyMuPDF del 65% final del articulo; otros extractores o rangos de paginas pueden alterar el rendimiento.
- Riesgo de alucinacion en los indices: aunque el JSON valido alcanza el 100% en evaluacion, nada garantiza que los limites emitidos sean correctos en documentos fuera de distribucion.
- La lista de idiomas soportados no se detalla; el soporte multilingue se infiere del conjunto de entrenamiento, pero su cobertura real por idioma es desconocida.
- La longitud de contexto no esta documentada, lo que dificulta planificar articulos con bibliografias muy extensas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B y de los datos de entrenamiento.
- No se documentan cuantizaciones oficiales ni formatos GGUF; su despliegue en entornos ligeros requerira conversiones propias.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cometadata/reference-segmentation-qwen3-4b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
