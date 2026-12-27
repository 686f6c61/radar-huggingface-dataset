# gfejer/tuck-qwen3-4b-v6-q6g32

## Resumen

Tuck naming model es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 desarrollado por el autor independiente gfejer como modelo por defecto de Tuck, una aplicación de barra de menú para macOS que renombra y archiva documentos descargados a partir de su contenido, íntegramente en el equipo del usuario. El modelo recibe un resumen del archivo (nombre, URL de origen, metadatos y hasta 2.000 caracteres de texto) y devuelve un objeto JSON con tres campos: tipo de documento, título e emisor.

Sobre la base se aplicó un ajuste fino QLoRA con mlx-lm sobre la versión cuantizada a 4 bits (rango 16, las 36 capas, proyecciones de atención y MLP, unas 2 épocas de 5.451 ejemplos), y las etiquetas se destilaron de DeepSeek V4.1-Flash con votación mayoritaria de tres pasadas. El adaptador se fusionó y se recuantizó a 6 bits con tamaño de grupo 32, ocupando 3,3 GB en un repositorio de 3,5 GB.

Su relevancia es práctica: demuestra un caso de destilación supervisada sobre un modelo de 4.000 millones de parámetros para una tarea cerrada de clasificación documental con salida JSON restringida, ejecutable en local con unas décimas de segundo por documento (aproximadamente 0,83 s de mediana y 4,4 GB de pico en un M5 Pro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino QLoRA con mlx-lm sobre la base en 4 bits; adaptador fusionado y recuantizado a 6 bits |
| Parametros totales | 4B declarados en el nombre del modelo y en el modelo base; no se especifica el recuento exacto del checkpoint publicado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la entrada de la tarea se limita a 2.000 caracteres de texto del documento) |
| Tipos de cuantizacion | 6 bits con tamaño de grupo 32 (formato MLX); la base se entrenó a partir de una cuantización de 4 bits |
| Idiomas soportados | Inglés (mejor cubierto); otros idiomas apenas probados. La model card declara `en` en la etiqueta de idioma, pero el Hub lista `hu` y `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX), 3,3 GB empaquetados en un repositorio de 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y se adapta mediante QLoRA con mlx-lm: rango 16, todas las 36 capas, todas las proyecciones de atención y MLP, aprendizaje 5e-5 con decaimiento coseno, 80 pasos de calentamiento, lote 8 y 1.360 pasos, con la pérdida calculada únicamente sobre la respuesta. El adaptador resultante se fusiona con la base y se recuantiza a 6 bits con tamaño de grupo 32.

Los datos de entrenamiento son unos 5.500 documentos (5.451 ejemplos efectivos): PDFs reales del corpus CC-MAIN-2021-31 de Digital Corpora, ficheros de Office de Common Crawl (muchos de sitios escolares y universitarios), documentos sintéticos generados por el modelo profesor (facturas, recibos, extractos, billetes, reservas, cartas, contratos, formularios y material de curso, algunos simulados como escaneos y fotos) y capturas de páginas web públicas. Alrededor de un tercio son en inglés y parte del conjunto pasó por Apple Vision OCR para introducir ruido de OCR realista. Las etiquetas provienen de DeepSeek V4.1-Flash con tres pasadas y voto mayoritario. No se utilizaron archivos personales del autor en entrenamiento ni etiquetado, solo en evaluación.

Una particularidad estructural relevante es que el formato de prompt está fijado por un fichero `tuck-model.json` que define marcadores de chat, versión de prompt y longitud de entrada; el bloque de razonamiento vacío forma parte del sufijo tras el mensaje de usuario, de modo que las etiquetas think quedan cerradas sin generar contenido. En la aplicación la decodificación es codiciosa y con restricción a esquema JSON (`title` de hasta 80 caracteres, `issuer` de hasta 60).

## Capacidades

- Clasificación documental en un conjunto cerrado de tipos: invoice, statement, contract, ticket, booking, certificate, form, letter, guide, lecture, notes, exercise, exam, homework, essay, presentation, book, article, whitepaper, datasheet, manual, spec, spreadsheet, screenshot, photo, image y other.
- Extracción de título y emisor en JSON estricto, pensada para construir nombres de fichero y carpetas mediante código determinista en la aplicación.
- Robustez ante ruido de OCR y ante truncado del texto (hasta 2.000 caracteres, marcado explícitamente cuando se corta).
- Manejo de entradas con metadatos de documento (título, asunto, autor, empresa) además de nombre de fichero, URL de origen y tipo de fichero.
- Generación de texto conversacional en el sentido técnico del pipeline, pero sin soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento activo.
- Multilingüe limitado: el inglés es el idioma mejor evaluado; el resto apenas está probado, aunque los títulos se mantienen en el idioma del documento.

## Casos de uso

- Renombrado automático de descargas en el escritorio: la aplicación Tuck pasa al modelo el nombre del fichero, la URL de origen y las primeras 2.000 letras del texto, y con la salida JSON construye el nombre y la carpeta finales; la fecha se toma de la descarga, nunca del modelo.
- Archivo sistemático de facturas y recibos: la clase `invoice` junto con el campo `issuer` permite agrupar por proveedor (por ejemplo, "Electricity supply" de "Example Energy") sin heurísticas de expresiones regulares.
- Organización de material académico y docente: los tipos lecture, notes, exam, homework y essay, entrenados con ficheros de Common Crawl de sitios escolares y universitarios, permiten separar apuntes de exámenes y ejercicios en una carpeta de estudios.
- Gestión documental de RRHH o administración en local: con extracción de `docType`, `title` e `issuer` sobre contratos, certificados y formularios, se puede construir un índice estructurado sin enviar contenido sensible a servicios en la nube, ya que el modelo corre en el Mac del usuario.
- Clasificación previa en un pipeline de ingestión: al devolver JSON restringido por esquema, la salida se puede validar y encaminar por tipo de documento (por ejemplo, `statement` a contabilidad y `contract` a revisión legal) antes de un procesamiento más costoso.
- Extracción de campos para indexación o búsqueda: el par título/emisor sirve como metadatos mínimos para un buscador local sobre documentos personales, sin necesidad de OCR adicional si el PDF ya tiene capa de texto.
- Procesamiento de documentos con ruido de OCR: el entrenamiento incluyó texto pasado por Apple Vision OCR y documentos simulados como escaneos, de modo que extractos con caracteres corruptos siguen produciendo etiquetas utilizables.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la model card son de la tarea propia (290 documentos reales con etiquetas de oro revisadas, de los cuales 137 documentos públicos reservados nunca usados para ajuste):

| Conjunto | Métrica | Resultado |
|---|---|---|
| Reservado de 137 documentos públicos | Tipo, título (comparación laxa) e emisor correctos | 58 % (modelo profesor: 64 %) |
| Ficheros personales y públicos | Tipo, título e emisor correctos | 54 % |
| Revisión manual de fallos en el conjunto público | Propuestas utilizables tal cual | ~70 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- Repositorio de 3,5 GB con pesos de 6 bits (3,3 GB); el pico de memoria medido en la aplicación es de 4,4 GB.
- Pensado para Apple Silicon mediante MLX: la medición de velocidad es de aproximadamente 0,83 s por documento (mediana) en un M5 Pro.
- No cabe en GPU consumer gestionadas por CUDA en su formato actual: los pesos están en formato MLX, no en GGUF, por lo que su despliegue con llama.cpp, Ollama o vLLM no está soportado tal cual sin una conversión adicional.
- Opciones de despliegue documentadas: el runtime de MLX y mlx-lm, cargando el directorio descargado con `snapshot_download` y `mlx_lm.load`.
- No se han publicado mediciones de VRAM para GPU discreta ni de throughput más allá de la latencia por documento indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gfejer/tuck-qwen3-4b-v6-q6g32 | 4B (base Qwen3-4B-Instruct-2507) | no disponible para el modelo; entrada limitada a 2.000 caracteres | 58 % en el conjunto reservado; ~70 % de propuestas usables en el conjunto público | Apache 2.0 | Hugging Face, formato MLX, 343 descargas |
| gfejer/tuck-qwen3-1.7b-v7s-q4 | 1,7B | no disponible | no disponible en la información proporcionada; descrito por el autor como variante más pequeña y rápida | Apache 2.0 | Hugging Face, 4 bits |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la información proporcionada | no disponible; es un modelo instructivo general, no ajustado a la tarea | Apache 2.0 | Hugging Face |
| DeepSeek V4.1-Flash (profesor de destilación) | no disponible | no disponible | 64 % en el conjunto reservado | condiciones propias que permiten destilación según la model card | no disponible |

## Limitaciones y advertencias

- Solo funciona con el prompt y el formato de entrada de Tuck definidos en `tuck-model.json`; no es un modelo de chat general y no debe usarse fuera de esa plantilla.
- El inglés es el idioma mejor evaluado; el resto de idiomas apenas se ha probado y se esperan más errores. Aunque los títulos se mantienen en el idioma del documento, la calidad fuera del inglés no está medida.
- Precisión imperfecta: 58 % de aciertos completos en el conjunto reservado y 54 % en ficheros personales y públicos; cerca del 30 % de propuestas del conjunto público no son utilizables tal cual.
- Riesgo de alucinación en el campo `issuer`, que en ocasiones devuelve el sitio desde el que se descargó el fichero en lugar de la organización emisora; la aplicación descarta un emisor que el documento no menciona, mitigación que no aplica a otros usuarios del modelo.
- Los títulos pueden resultar demasiado genéricos o demasiado detallados.
- Los tipos screenshot, photo e image siguen en el vocabulario, pero la aplicación no procesa imágenes; no hay capacidades de visión.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, por lo que el uso comercial está permitido con atribución y sin garantías. La destilación desde DeepSeek V4.1-Flash se ampara en que sus términos lo permiten según la model card, no es una verificación independiente.
- El recuento de parámetros del Hub está marcado como no verificado; no debe derivarse el tamaño en VRAM del número 4B sin comprobar los pesos.
- Formato MLX: los usuarios fuera de Apple Silicon tendrían que convertir los pesos a otro runtime, algo no documentado ni validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/tuck-qwen3-4b-v6-q6g32
- Aplicación Tuck (GitHub): https://github.com/gfejer/tuck
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante más pequeña: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v7s-q4
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Qwen3: https://github.com/QwenLM/Qwen3
- Digital Corpora (CC-MAIN-2021-31): https://digitalcorpora.org
- Common Crawl: https://commoncrawl.org
