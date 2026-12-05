# FluidInference/gliner2-5-multi-coreml

## Resumen

GLiNER2.5 multilingual para Core ML es una exportación del modelo base `fastino/gliner2.5-multi-v1`, un extractor de información zero-shot de tipo token-classification desarrollado por Fastino. FluidInference ha convertido el checkpoint original de PyTorch (287.355.159 parámetros, licencia Apache-2.0) a formato Core ML con formas fijas, con el objetivo de ejecutarlo de forma nativa en Apple Silicon (CPU, GPU y Neural Engine) sin cargar pesos de PyTorch en tiempo de inferencia.

El modelo no es un generador de texto: es un motor de extracción estructurada que, a partir de un esquema declarativo (entidades, relaciones, atributos, opciones de enum y registros), devuelve estructuras tipadas sobre texto libre. La conversión incluye el encoder aprendido y las cinco cabeceras de extracción (clasificación, límites, relaciones, spans explícitos y registros), y mantiene el tokenizador y la semántica de decodificación originales mediante la librería `gliner2==2.0.0`.

La relevancia actual está en que permite ejecutar extracción de información multilingüe en local sobre hardware Apple con latencias de milisegundos (mediana de 10,56 ms en FP32 en un M5 Pro) y con una ruta opcional de compresión de pesos int8 (W8) que reduce el tamaño de los paquetes de 1,16 GB a 581 MB manteniendo paridad estructural 15/15 en el manifiesto de validación del autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeceras de extracción GLiNER2 (clasificación, límites, relaciones, spans explícitos, registros); exportado a Core ML con formas fijas |
| Parametros totales | 287.355.159 (checkpoint original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Bucket fijo de 128 subtokens combinados y 64 palabras de texto por petición |
| Tipos de cuantizacion | FP32, FP16 y W8 (int8 weight-only sobre el embedding de palabras, por canal); no hay cuantización de activaciones |
| Idiomas soportados | Multilingüe; el manifiesto de validación incluye español, francés, chino y alemán, sin lista completa publicada |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquetes Core ML (`.mlpackage`); el runtime usa tokenizador original y `gliner2==2.0.0`, sin pesos PyTorch |
| Tamano del repo | 4,3 GB |
| Entradas por petición | Hasta 8 consultas de extracción y 8 opciones de clasificación |
| Hardware objetivo | Apple Silicon (CPU, GPU, Neural Engine) |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer entrenado para extracción de información zero-shot: en lugar de clasificar tokens contra un conjunto fijo de etiquetas, recibe un esquema en lenguaje natural y proyecta las representaciones del texto contra las representaciones de las consultas del esquema. La exportación a Core ML separa el grafo en etapas de features y cinco cabeceras especializadas (clasificación, límites, relaciones, spans explícitos y asignación de registros), cada una con capacidades fijas codificadas en el nombre del paquete.

La conversión no reentrena el modelo: FluidInference parte del checkpoint en la revisión `a221b77a8baf4a613b8f8652661d41fa10a5641e` y preserva la semántica de selección de candidatos y decodificación del runtime original. La innovación técnica relevante es la compresión W8 weight-only del embedding de palabras, que reduce el paquete FP32 de 1,16 GB a 581 MB y el FP16 de 579 MB a 387 MB, con paridad estructural 15/15 en FP32 y 14/15 en FP16 autónomo (el fixture de registro latente difiere: 10 registros nativos frente a 9 en Core ML). El runtime adaptativo usa FP16 para esquemas sin registros latentes y FP32 para los que sí los contienen, alcanzando 15/15 con una diferencia máxima de confianza de 0,01639.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Extracción de entidades nombradas zero-shot a partir de un esquema declarativo (persona, organización, localización, etc.).
- Extracción de relaciones entre entidades y de atributos de entidad.
- Selección entre opciones de enum definidas en el esquema.
- Extracción de registros en tres modos: natural, latente y anchorless.
- Esquemas mixtos que combinan extracción y clasificación en una misma petición.
- Clasificación de texto con hasta 8 etiquetas por bucket (paquetes L128/K8 con entrada `runtime.py` independiente).
- Soporte multilingüe validado en español, francés, chino y alemán.
- Devolución de spans explícitos junto con las entidades (`include_spans=True`).
- Ejecución local en Apple Silicon con asignación automática de operaciones a CPU, GPU o Neural Engine.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni modalidad de visión o audio.

## Casos de uso

- Extracción de entidades en documentos en local: procesar contratos, facturas o informes en un Mac sin enviar datos a la nube, definiendo el esquema de entidades en tiempo de ejecución y obteniendo spans con offsets para resaltado en una interfaz.
- Anonimización previa a compartición de datos: detectar personas, organizaciones y localizaciones en textos multilingües antes de exportar un corpus, aprovechando la latencia de ~10 ms por petición para procesar lotes grandes en CPU+GPU.
- Estructuración de currículos y perfiles: usar registros naturales para mapear secciones no homogéneas (experiencia, formación, habilidades) a un JSON tipado, con el modo adaptativo para los esquemas que incluyan registros latentes.
- Enrutado y clasificación de tickets de soporte: los paquetes de clasificación L128/K8 permiten asignar hasta 8 etiquetas por petición con paridad 299/300 en FP16, suficiente para triaje en aplicaciones de escritorio.
- Enriquecimiento de bases de conocimiento internas: extraer relaciones entre entidades (por ejemplo, empleado-empresa) de notas y correos en varios idiomas, con la cabecera de relaciones incluida en el paquete.
- Aplicaciones de escritorio y notebooks con privacidad por diseño: al no cargar pesos PyTorch y ejecutarse sobre Core ML, el modelo encaja en apps macOS/iOS que requieren inferencia offline y cumplimiento estricto de residencia de datos.
- Preprocesado en pipelines de analítica documental: combinar extracción de entidades y clasificación en una sola llamada para generar features estructuradas antes de un paso de agregación o indexación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son de paridad de conversión y latencia local:

| Prueba | Resultado |
|---|---|
| Paridad estructural FP32 (manifiesto de 15 fixtures) | 15/15 |
| Diferencia máxima de confianza FP32 | 0,00000489 |
| Paridad estructural FP16 autónomo | 14/15 (falla el fixture de registro latente) |
| Paridad W8 FP32 | 15/15, diferencia máxima 0,02455 |
| Paridad runtime adaptativo FP16 + FP32 | 15/15, diferencia máxima 0,01639 |
| Clasificación FP16 (L128/K8) | 299/300 opciones coincidentes |
| Latencia FP32 extremo a extremo, M5 Pro, macOS 27.0 (All) | 10,56 ms de mediana (200 llamadas, 20 warmups) |
| Latencia FP32 CPU+GPU | 10,02 ms de mediana |
| Latencia FP32 CPU+Neural Engine | 36,08 ms de mediana |
| Latencia W8 adaptativa (ruta FP16) | 9,61 ms de mediana (100 llamadas, 10 warmups) |
| Operaciones en ANE con W8 FP16 forzado | 620/652 (32 en CPU: indexación entera, `cumsum` y una constante de descompresión) |

Estas cifras son mediciones locales del autor para una forma concreta de petición (tres etiquetas de entidad), no benchmarks de dispositivo ni comparaciones de velocidad emparejadas.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon exclusivamente (CPU, GPU y Neural Engine); no hay ruta CUDA ni CPU x86 documentada.
- VRAM/unified memory: el paquete FP32 de extracción ocupa 1,16 GB y el FP16 579 MB en disco; el repo completo son 4,3 GB. La memoria residente no está publicada, pero el orden de magnitud es de unos pocos GB de memoria unificada.
- Cabe en cualquier Mac con Apple Silicon; las mediciones se hicieron en un M5 Pro con macOS 27.0.
- Despliegue: Core ML mediante `coremltools` y los runtimes incluidos (`extraction_runtime.py`, `runtime.py`); no se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~10 ms por petición de extracción de tres etiquetas en FP32 (All o CPU+GPU); ~36 ms si se fuerza CPU+Neural Engine en FP32; ~9,6 ms con la ruta W8 adaptativa en FP16.
- Limitación de forma: las peticiones que excedan 128 subtokens, 64 palabras, 8 consultas u 8 opciones lanzan `ValueError` y requieren un bucket exportado mayor.
- El cambio entre precisiones en el runtime adaptativo implica una carga en frío del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/forma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FluidInference/gliner2-5-multi-coreml | 287 M | 128 subtokens / 64 palabras fijas | Apache-2.0 | Core ML (Apple Silicon) | Conversión con paridad validada y ruta W8 |
| fastino/gliner2.5-multi-v1 | 287 M | no disponible | Apache-2.0 | PyTorch (Hugging Face) | Modelo fuente; requiere PyTorch |
| Otros extractores NER zero-shot | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Formas fijas: 128 subtokens, 64 palabras, 8 consultas y 8 opciones por petición; superar estos límites requiere reexportar el bucket.
- El FP16 autónomo no alcanza paridad completa en el fixture de registro latente; para paridad total hay que usar el runtime adaptativo o FP32.
- La validación de paridad se basa en manifiestos seleccionados de 15 y 300 casos, no en una evaluación completa sobre datasets; no debe interpretarse como una medida de calidad del modelo.
- El intento de cuantización LUT8 sobre la fuente FP32 se detuvo en k-means con avisos numéricos; esa ruta no está disponible.
- W8 es weight-only: no implica aritmética int8 en activaciones ni en matrices.
- Dependencia de plataforma: solo Apple Silicon y macOS/iOS recientes; sin soporte CUDA.
- No se publica evaluación de sesgos, tasas de alucinación ni cobertura idiomática completa; el multilingüismo está validado solo en los cuatro idiomas del manifiesto.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones del modelo fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/gliner2-5-multi-coreml
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Revisión del checkpoint fuente: `a221b77a8baf4a613b8f8652661d41fa10a5641e`
- Librería `gliner2` (versión 2.0.0 referenciada en el runtime)
- Scripts incluidos en el repo: `verify-full-extraction.py`, `quantize-extraction-coreml.py`, `verify-adaptive-extraction.py`
- Informe de validación: `reports/extraction-w8-validation.json`
- Bloqueo de assets: `extraction-w8-assets.lock.json`
