# Lucasgitguy-co/Ultimate-OCR-5

## Resumen

Ultimate-OCR-5 es un modelo de lectura de documentos (image-text-to-text) publicado por el desarrollador independiente Lucasgitguy-co. Se construye como un ajuste fino de Ultimate-OCR-4, del mismo autor, y su objetivo declarado es corregir un fallo frecuente de los clientes de chat con imagenes, en los que una pagina de documento acababa descrita con una sola linea de texto en lugar de transcribirse. El modelo prioriza la transcripcion literal, conservando incluso las faltas de ortografia del original.

Tecnicamente es un modelo pequeno: 852.985.920 parametros segun los pesos en safetensors, con un repositorio de 2,5 GB que incluye pesos en safetensors y una cuantizacion GGUF Q5_K_M junto con su proyector multimodal (mmproj.gguf). La etiqueta de familia es qwen3_5, lo que sugiere una base Qwen 3.5, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

Su relevancia es limitada pero concreta: se trata de un experimento de bajo coste orientado a transcripcion de documentos cortos con preservacion de la grafia original, entrenado en local sobre CPU Apple silicon y validado con un conjunto sintetico muy reducido. No es un modelo de OCR de proposito general y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia qwen3_5, detalle no disponible) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (incluida en el repo); safetensors en BF16 |
| Idiomas soportados | no disponible (los datos de entrenamiento usan neerlandes e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (modelo + mmproj.gguf) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura mas alla de la etiqueta qwen3_5 y la tarea image-text-to-text, por lo que se asume un transformer multimodal con codificador de vision y decodificador de lenguaje, pero el detalle de capas, atencion y dimensiones no esta disponible. El ajuste se realizo mediante residuales de rango 8 (LoRA de rango 8) que actualizaron 450.560 parametros en los ultimos ocho bloques de lenguaje, posteriormente fusionados en pesos BF16.

El entrenamiento se ejecuto localmente en una CPU Apple silicon con 128 mini documentos generados sinteticamente. Las entradas combinan texto corto en neerlandes e ingles, precios, fechas, codigos y lineas de cabecera y pie, con tres prompts distintos. La entropia cruzada media en modo teacher-forced sobre 12 ejemplos generados adicionales paso de 0,5310 a 0,1037. No se usaron documentos personales ni se publicaron. La validacion emplea el mismo generador que el entrenamiento, lo que limita la extrapolacion de los resultados.

## Capacidades

- Transcripcion de texto en imagenes de documentos, con instruccion recomendada "Extract the text in the image." y decodificacion greedy.
- Preservacion de la ortografia original, incluidas faltas de ortografia deliberadas o presentes en el documento.
- Generacion de descripciones en Markdown de documentos completos cuando se usa el runner de Python del autor.
- Procesamiento de documentos con texto corto en neerlandes e ingles, incluyendo precios, fechas, codigos y lineas de cabecera y pie.
- Integracion con clientes de chat de imagenes mediante los pesos safetensors y Transformers.
- Inferencia local con llama.cpp usando el GGUF y el proyector mmproj.gguf.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues generales: no disponible; el entrenamiento se limita a neerlandes e ingles.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Digitalizacion de tickets y recibos simples: el modelo transcribe lineas de precio, fecha y codigo en documentos cortos, un escenario alineado con los datos de entrenamiento (precios, fechas y codigos en neerlandes e ingles).
- Extraccion de texto de formularios escaneados de baja densidad: con recortes por pagina o por linea, puede transcribir campos y etiquetas, aunque requiere revision manual por el riesgo de omision o invencion de texto.
- Preprocesado en pipelines de OCR hibrido: el runner del autor combina extraccion nativa de texto, Tesseract para maquetas impresas y un captioner opcional VisionPsy2, de modo que el modelo actua como capa de transcripcion dentro de un flujo mayor.
- Prototipado rapido en local sin GPU: al caber en un GGUF Q5_K_M de un modelo de menos de mil millones de parametros, se puede ejecutar en portatiles y estaciones de trabajo modestas con llama.cpp.
- Preservacion de grafia en corpus historicos o literarios: su enfoque en mantener la ortografia original, incluidas faltas, resulta util para transcripcion fiel de textos donde la normalizacion seria indeseable.
- Evaluacion y docencia sobre ajuste fino multimodal: sirve como ejemplo reproducible de ajuste con LoRA de rango 8 sobre un modelo base pequeno, con codigo de runner publico en GitHub.
- Atencion al cliente con capturas de documentos: puede transcribir capturas de facturas o justificantes enviados por usuarios en un chat, siempre con validacion posterior.

## Benchmarks y rendimiento

| Prueba | Ultimate-OCR-5 | Ultimate-OCR-4 | Notas |
|---|---|---|---|
| Ediciones de caracteres sobre 4 imagenes sinteticas (174 caracteres de referencia) | 0 | 1547 | Prompt "What is in this picture?", decodificacion greedy, builds Q5_K_M, espacios en blanco normalizados |
| Entropia cruzada media teacher-forced (12 ejemplos generados) | 0,1037 | 0,5310 | Mismo generador que el entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni suites OCR como FUNSD o IAM) en la informacion disponible. El propio autor califica la prueba de ediciones como un test de regresion de prompt que no establece precision OCR general ni calidad de escritura manual.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizacion Q5_K_M para los pesos del modelo, mas el proyector mmproj.gguf; en BF16, alrededor de 1,7 GB solo para pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: llama.cpp mediante llama-mtmd-cli con el GGUF y mmproj.gguf; Transformers con model.safetensors; endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en CPU Apple silicon, lo que sugiere que la inferencia en CPU es viable, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-5 | 852.985.920 | no disponible | OCR de documentos cortos, preservacion de grafia | Apache 2.0 | Hugging Face, GGUF incluido |
| Ultimate-OCR-4 | no disponible | no disponible | Version anterior del mismo linaje | Apache 2.0 (segun el repositorio base) | Hugging Face |
| Alternativas OCR de proposito general (p. ej. modelos dedicados tipo Donut o TrOCR) | no disponible en esta ficha | no disponible | OCR entrenado sobre corpus estandar | variable | Hugging Face |

No se dispone de datos de rendimiento comparables con alternativas de la misma categoria en la informacion proporcionada; la unica comparacion publicada es contra Ultimate-OCR-4.

## Limitaciones y advertencias

- El autor advierte de posibles omisiones, duplicaciones, invenciones y reescrituras de texto; requiere revision humana en produccion.
- Riesgo elevado en letra pequena, fechas, identificadores, orden de tablas, nombres, palabras manuscritas, texto tachado y documentos con varios idiomas.
- Para documentos largos o densos se recomienda usar recortes separados por pagina o por linea.
- El entrenamiento usa solo 128 mini documentos sinteticos y la validacion emplea el mismo generador, por lo que la generalizacion a documentos reales no esta demostrada.
- El linaje de entrenamiento incluye IAM, GNHK y FUNSD; el aviso NOTICE del repositorio recoge los terminos de datos anteriores, incluidos los terminos no comerciales de investigacion de IAM. Aunque la licencia del modelo es Apache 2.0, conviene revisar NOTICE antes de un uso comercial.
- Idiomas no declarados formalmente; los datos de entrenamiento son en neerlandes e ingles, por lo que el rendimiento en castellano no esta verificado.
- No hay soporte documentado de tool calling, agentes ni modo thinking.
- El modelo no incluye el captioner VisionPsy2; es una dependencia externa opcional del runner.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-5
- Modelo base Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Runner de Python en GitHub: https://github.com/Gitguy268/Ultimate-OCR-5
