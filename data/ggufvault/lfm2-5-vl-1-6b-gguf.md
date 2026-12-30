# ggufvault/LFM2.5-VL-1.6B-GGUF

## Resumen

LFM2.5-VL-1.6B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM2.5-VL-1.6B, publicada por el usuario ggufvault. Se trata de un modelo de 1,6 mil millones de parametros (1.170.340.608 parametros en los pesos completos segun los metadatos del Hub) orientado a tareas image-text-to-text: recibe imagenes y texto y genera texto. La cuantizacion esta pensada para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con variantes estaticas de tipo K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

El modelo base pertenece a la familia LFM2.5 de Liquid AI, disenada para despliegue en el borde (edge), y deriva de la linea LFM2.5-1.2B-Base. Su interes inmediato reside en que ofrece capacidades de vision y comprension de documentos con un tamano que cabe en GPU de consumo, y en que la cuantizacion GGUF incluye el proyector multimodal (mmproj) necesario para que la entrada de imagen funcione en los runtimes locales.

La ficha describe tanto el modelo base (arquitectura, rendimiento y benchmarks copiados de la model card de LiquidAI) como los artefactos cuantizados de este repositorio. El repositorio ocupa 4,5 GB y fue creado el 30 de diciembre de 2026; no consta ninguna descarga ni valoracion en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2VlForConditionalGeneration (lfm2_vl), multimodal vision-lenguaje |
| Parametros totales | 1,60B en la model card; 1.170.340.608 parametros en los metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas, K-quants); variantes iQuant ponderadas (IQ4_NL, IQ4_XS, IQ3_M) en un repositorio separado |
| Idiomas soportados | en, ja, ko, fr, es, de, ar, zh |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la torre de vision; plantilla de chat ChatML embebida en tokenizer.chat_template |
| Modelo base | LiquidAI/LFM2.5-VL-1.6B |
| Linaje | LiquidAI/LFM2.5-1.2B-Base |
| Libreria declarada | transformers |
| Tamano del repositorio | 4,5 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Lfm2VlForConditionalGeneration` (identificador `lfm2_vl`), una arquitectura multimodal de la familia LFM2 de Liquid AI que combina un codificador de vision con un modelo de lenguaje. El repositorio cuantizado emplea la metodologia de cuantizacion estatica de llama.cpp con un archivo `mmproj` separado para el proyector de la torre de vision. Se distribuye con la plantilla de chat ChatML original (2.596 caracteres, compatible con `--jinja`) y tokens de parada `<|im_end|>` y `<|im_start|>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Lo que si se documenta es el corpus de calibracion empleado para la cuantizacion: `bartowski_v6`, descrito como mezcla hibrida de chat, tool calling, codigo y cadena de pensamiento, combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla Jinja de chat soporta listas de herramientas (tools) y un parametro `keep_past_thinking`, lo que indica que el formato de conversacion contempla razonamiento previo, aunque la model card no detalla el mecanismo.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion, respuesta a preguntas sobre imagenes y comprension de documentos.
- Comprension de documentos y lectura de texto en imagenes, segun se deduce de las metricas InfoVQA y OCRBench reportadas.
- Razonamiento multimodal evaluado en MMMU, MMStar, BLINK y RealWorldQA.
- Soporte de tool calling / function calling: la plantilla de chat incluye bloque de herramientas y salida estructurada `<tool_call>` con `{"name": ..., "arguments": ...}`.
- Conversacion multi-turno con plantilla ChatML y soporte de mensajes de sistema.
- Capacidad multilingue: ocho idiomas declarados (ingles, japones, coreano, frances, espanol, aleman, arabe y chino).
- Compatibilidad con ecosistema llama.cpp: Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles.
- Modo de razonamiento previo (parametro `keep_past_thinking` en la plantilla de chat); no se documenta si hay etiquetas think concretas.

## Casos de uso

- Atencion al cliente con imagenes adjuntas: el modelo puede recibir capturas de pantalla o fotografias enviadas por el usuario y responder en el mismo hilo conversacional gracias a la plantilla ChatML y al soporte de mensajes de sistema.
- Digitalizacion y consulta de documentos: con un modelo especializado en OCR e InfoVQA, se puede extraer informacion de facturas, formularios o billetes escaneados en local sin enviar datos a la nube.
- Asistente de accesibilidad: descripcion de imagenes y lectura en voz alta de texto contenido en fotografias, ejecutandose en portatiles o equipos sin GPU dedicada gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Clasificacion y moderacion de contenido visual: analisis de imagenes en pipelines por lotes con llama.cpp u Ollama, usando salidas estructuradas mediante el bloque `<tool_call>`.
- Automatizacion con agentes: el soporte de function calling permite encadenar el modelo con herramientas externas (busqueda, bases de datos, APIs) en flujos de varios pasos desde Open WebUI o Jan.
- Analisis de imagenes en el borde: despliegue en dispositivos con recursos limitados para tareas de inspeccion visual, agricultura, retail o mantenimiento industrial, donde el tamano de 1,6B y los ~4,5 GB del repositorio completo son manejables.
- Educacion y tutoria en varios idiomas: explicacion de diagramas, figuras o ejercicios escaneados en cualquiera de los ocho idiomas declarados.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base sin cuantizar, copiados por el autor de la cuantizacion desde la model card de LiquidAI/LFM2.5-VL-1.6B. No se han publicado resultados especificos para los archivos GGUF cuantizados.

| Modelo | MMStar | MM-IFEval | BLINK | InfoVQA (Val) | OCRBench (v2) | RealWorldQA | MMMU (Val) | MMMB (avg) | Multilingual MMBench (avg) |
|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-VL-1.6B | 50,67 | 52,29 | 48,82 | 62,71 | 41,44 | 64,84 | 40,56 | 76,96 | 65,90 |
| LFM2-VL-1.6B | 49,87 | 46,35 | 44,50 | 58,35 | 35,11 | 65,75 | 39,67 | 72,13 | 60,57 |
| InternVL3.5-1B | 50,27 | 36,17 | 44,19 | 60,99 | 33,53 | 57,12 | 41,89 | 68,93 | 58,32 |
| FastVLM-1.5B | 53,13 | 24,99 | 43,29 | 23,92 | 26,61 | 61,56 | 38,78 | 64,84 | 50,89 |

## Requisitos de hardware

- VRAM estimada: con Q8_0, en torno a 1,7-1,9 GB para los pesos mas la cache KV y el proyector de vision; con Q6_K, aproximadamente 1,3-1,5 GB; con Q5_K_M, ~1,1-1,3 GB; con Q4_K_M, ~0,9-1,1 GB. Son estimaciones basadas en el tamano declarado de 1,6B parametros; el repositorio completo ocupa 4,5 GB porque incluye todas las variantes.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM funciona con comodidad en Q4_K_M y Q5_K_M. Para Q8_0 se recomienda al menos 4-6 GB. GPUs de datacenter como A100, H100 o L4 no son necesarias para este tamano, pero pueden usarse para alto throughput.
- GPU de consumo: cabe en tarjetas de gama media y baja como RTX 3050 8GB, RTX 3060, RTX 4060 o RTX 4090 con margen amplio. Tambien puede ejecutarse integramente en CPU via llama.cpp, a menor velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Requiere cargar el archivo `mmproj` junto al GGUF para las funciones de vision. La etiqueta `endpoints_compatible` indica compatibilidad con APIs al estilo OpenAI.
- Latencia y throughput: no disponible. No se han publicado mediciones para las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMStar | OCRBench (v2) | MMMB (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (este) | 1,60B | no disponible | 50,67 | 41,44 | 76,96 | other | LiquidAI/LFM2.5-VL-1.6B y GGUF de terceros |
| LFM2-VL-1.6B | 1,6B (generacion anterior) | no disponible | 49,87 | 35,11 | 72,13 | no disponible | Hugging Face, LiquidAI |
| InternVL3.5-1B | ~1B | no disponible | 50,27 | 33,53 | 68,93 | no disponible | Hugging Face, OpenGVLab |
| FastVLM-1.5B | 1,5B | no disponible | 53,13 | 26,61 | 64,84 | no disponible | Hugging Face, Apple |

LFM2.5-VL-1.6B destaca sobre todo en OCR e InfoVQA (41,44 y 62,71), muy por encima de InternVL3.5-1B y FastVLM-1.5B, y en el promedio multilingue de MMMBench (65,90). FastVLM-1.5B obtiene mejor MMStar (53,13) pero cae de forma marcada en tareas de texto en imagen.

## Limitaciones y advertencias

- Licencia `other`: no se detalla en la informacion disponible la naturaleza exacta de los terminos (por ejemplo, si existe una licencia comunitaria de Liquid AI con restricciones de uso comercial por encima de un umbral de ingresos). Conviene revisar la licencia del modelo base antes de desplegarlo en produccion.
- Riesgo de alucinacion propio de un modelo de 1,6B: puede generar descripciones de imagenes o respuestas sobre documentos que no se correspondan con el contenido real, especialmente en escenarios de OCR con ruido o baja resolucion.
- Tamano reducido: los resultados en MMMU (40,56) y MMStar (50,67) reflejan un rendimiento por debajo de modelos multimodales de mayor escala; no es adecuado para razonamiento visual complejo.
- Longitud de contexto no documentada, lo que impide garantizar conversaciones o documentos largos.
- Las cifras de benchmarks corresponden al modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente la precision, especialmente en tareas de OCR.
- El autor de la cuantizacion es un tercero (ggufvault), no Liquid AI; no se documentan pruebas de regresion de las variantes cuantizadas ni del archivo mmproj.
- El repositorio aparece con 0 descargas y 0 valoraciones, por lo que no hay validacion de la comunidad sobre la calidad de la cuantizacion.
- Para usar la entrada de imagen en llama.cpp o Ollama es imprescindible cargar correctamente el archivo mmproj; sin el, el modelo solo funciona como texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-VL-1.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Linea base de texto: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Cuantizaciones iQuant ponderadas: https://huggingface.co/ggufvault/LFM2.5-VL-1.6B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
