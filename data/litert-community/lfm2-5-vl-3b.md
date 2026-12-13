# litert-community/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B es un modelo de visión-lenguaje (VLM) desarrollado por Liquid AI, distribuido aquí en formato LiteRT-LM por la comunidad `litert-community` para inferencia en dispositivo (on-device) con el runtime de Google LiteRT (el nuevo nombre de TensorFlow Lite). El modelo base combina un backbone de texto híbrido propietario de Liquid AI con una torre de visión SigLIP2, y está empaquetado en ficheros `.litertlm` cuantizados a int8 e int4 para ejecutarse en GPUs y CPUs de móviles, portátiles y navegadores.

La relevancia de esta conversión radica en que permite ejecutar un VLM de 3B parámetros en hardware de consumo: según las mediciones incluidas en la model card, en un Galaxy S26 con LiteRT-LM 0.16.0 el modelo alcanza entre 20,15 y 20,23 tok/s de decodificación en GPU, con prefill de 670-744 tok/s y un TTFT de 0,33-0,36 s. En CPU del mismo dispositivo obtiene 18,77-19,87 tok/s de decodificación y 228-277 tok/s de prefill.

El repositorio incluye builds específicos para distintas versiones del runtime (`_v0200` para LiteRT-LM 0.20.0), una versión con los grafos de visión reparados (`_int4_fixB`) que corrige un fallo de posicionamiento en las respuestas, y una demo web ejecutable en navegador con el fichero int4 de 2,35 GB. La licencia es la LFM Open License v1.0, que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de texto con 22 bloques de convolución corta con compuertas (gated short-convolution) + 8 capas de atención con consultas agrupadas (GQA); torre de visión SigLIP2 de 27 capas |
| Parametros totales | 3B (aproximadamente, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (`LFM2.5-VL-3B_int8.litertlm`), int4 (`LFM2.5-VL-3B_int4.litertlm`, 2,35 GB), int4 con grafos de visión reparados (`_int4_fixB`) y variantes `_v0200` para LiteRT-LM 0.20.0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm-open-license-v1.0`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base original en safetensors está en `LiquidAI/LFM2.5-VL-3B` |

## Arquitectura y entrenamiento

El backbone de texto es híbrido: 22 bloques de convolución corta con compuertas más 8 capas de atención con consultas agrupadas (GQA), con un vocabulario de 128k tokens. Este diseño reduce el coste computacional frente a un transformer puramente atencional, lo que resulta clave para la inferencia en dispositivo. La parte visual es una torre SigLIP2 de 27 capas, conectada al backbone mediante un adaptador de visión que incluye el deshuffle de píxeles 2×2 y los metadatos de placeholders de imagen de LFM2. Cada fichero `.litertlm` del repositorio empaqueta el codificador de visión, el adaptador y el backbone de texto en un único artefacto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está incluida en la model card de esta conversión. La innovación técnica destacable es el propio pipeline de conversión: `litert-torch` (antes `ai-edge-torch`) convierte el modelo PyTorch sin modificaciones, y según la model card una conversión de referencia coincidió con el original con un error de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05). También es relevante la corrección del fallo de unshuffle de píxeles: la familia LFM2.5-VL realiza el deshuffle 2×2 en el adaptador de visión y no en el codificador, mientras que el runtime asumía lo contrario, lo que provocaba respuestas posicionales erróneas; el fichero `_int4_fixB` reexporta los grafos de visión para mover el deshuffle dentro del codificador.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`): descripción de imágenes, OCR de sujetos dominantes y preguntas sobre colores.
- Comprensión visual integrada: el codificador SigLIP2 y el adaptador van incluidos en cada fichero, de modo que `litert-lm run … --attachment photo.png` funciona de extremo a extremo.
- Ejecución en dispositivo: inferencia en GPU y CPU de móviles (Galaxy S26) y en GPU WebGPU de Mac (M4 Max).
- Ejecución en navegador mediante la demo web de LiteRT-LM con el fichero int4 de 2,35 GB.
- Razonamiento posicional sobre imágenes (localizar, contar, enumerar) siempre que se use un build con los grafos de visión reparados (`_int4_fixB` o los `_v0200` con LiteRT-LM 0.20.0).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en aplicaciones móviles: el modelo cabe en un teléfono y procesa una imagen adjunta con TTFT de 0,33-0,36 s en GPU, lo que permite generar pies de foto o descripciones al instante sin conexión a un servidor.
- OCR de sujetos dominantes en capturas y documentos: la model card confirma que el OCR de un sujeto grande y dominante funciona incluso con los grafos de visión estándar, útil para digitalizar tickets, carteles o pantallas.
- Asistente visual en el navegador: la demo web de LiteRT-LM carga el fichero int4 de 2,35 GB y permite conversar sobre imágenes sin instalar nada, adecuado para demos, prototipos y pruebas de concepto.
- Preguntas y respuestas sobre capturas de pantalla en un teléfono: con el build `_int4_fixB`, que según la model card puntuó 10/10 en la captura de 10 objetivos del issue LiteRT-LM#3246 (frente a 2/10 del fichero estándar en LiteRT-LM 0.16.0), el modelo sirve para localizar y enumerar elementos de una interfaz.
- Procesamiento de imágenes en el borde para privacidad: al ejecutarse íntegramente en el dispositivo con LiteRT-LM, las imágenes no salen del terminal, lo que encaja en escenarios sanitarios, industriales o de consumo con requisitos de confidencialidad.
- Clasificación y conteo visual en aplicaciones de campo: con los grafos de visión reparados, el modelo puede enumerar bandas, objetos o elementos de una imagen (la prueba de la regla de 512×512 con 16 bandas devolvió las 16 bandas en LiteRT-LM 0.16.1 y 0.17.0).
- Integración en pipelines de Mac para prototipado: el comando `uvx --from litert-lm==0.20.0 litert-lm run … --backend gpu` permite probar el modelo con WebGPU en un M4 Max sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y throughput en dispositivo, no benchmarks de calidad estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Medición | Dispositivo / runtime | Resultado |
|---|---|---|
| Decodificación (GPU) | Galaxy S26, LiteRT-LM 0.16.0, fichero int8, prompt solo texto | 20,15-20,23 tok/s |
| Prefill (GPU) | Galaxy S26, LiteRT-LM 0.16.0 | 670-744 tok/s |
| TTFT (GPU) | Galaxy S26, LiteRT-LM 0.16.0 | 0,33-0,36 s |
| Decodificación (CPU) | Galaxy S26, LiteRT-LM 0.16.0 | 18,77-19,87 tok/s |
| Prefill (CPU) | Galaxy S26, LiteRT-LM 0.16.0 | 228-277 tok/s |
| TTFT (CPU) | Galaxy S26, LiteRT-LM 0.16.0 | 0,79-0,95 s |
| Error de conversión | Galaxy S26, LiteRT 2.2.0, Android 16 | 4e-7 respecto al original |
| Prueba posicional (10 objetivos) | LiteRT-LM 0.16.0, `_int4_fixB` vs estándar | 10/10 vs 2/10 |

## Requisitos de hardware

- VRAM estimada: el fichero int4 ocupa 2,35 GB, por lo que la inferencia requiere del orden de 2,5-3 GB de memoria; el fichero int8 es mayor (el repositorio completo pesa 37,5 GB, incluyendo todas las variantes).
- GPU recomendadas: GPU integrada de un Galaxy S26 (mediciones oficiales), GPU WebGPU de un Mac M4 Max (LiteRT-LM 0.20.0 desde PyPI); no se especifican requisitos para A100, H100 o RTX 4090, ya que el objetivo es el borde.
- Cabe en hardware de consumo: sí, en un teléfono de gama alta (Galaxy S26) y en un Mac con GPU WebGPU. No hay datos sobre otras GPU de consumo.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm`, Python 3.10 o superior), demo web de LiteRT-LM en navegador, y conversión desde PyTorch con `litert-torch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks. En GPU de Galaxy S26, 20 tok/s de decodificación y TTFT inferior a 0,4 s; en CPU del mismo dispositivo, unos 19 tok/s y TTFT de hasta 0,95 s.
- Nota de compatibilidad: en la GPU de LiteRT-LM 0.19.2 los ficheros `_v0200` producen texto corrupto sin error; deben usarse con LiteRT-LM 0.20.0. Los ficheros `_v0200` no se han probado en teléfono.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación se limita a lo que consta.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-3B (LiteRT-LM) | 3B | no disponible | `.litertlm` (int4/int8) | LFM Open License v1.0 | Hugging Face, demo web |
| LiquidAI/LFM2.5-VL-3B (original) | 3B | no disponible | safetensors | LFM Open License v1.0 | Hugging Face |
| Otros VLM de 3B (p. ej. familia Qwen-VL) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Fallo posicional en los grafos de visión estándar: en LiteRT-LM 0.16.0 y 0.17.0 solo llega al modelo el cuarto superior de la imagen, lo que produce respuestas erróneas de localización, conteo y enumeración sin emitir ningún error. Afecta a todos los ficheros LFM2.5-VL con grafos estándar (issue LiteRT-LM#3246). Usar `_int4_fixB` o los `_v0200` con LiteRT-LM 0.20.0.
- Incompatibilidad de versiones: los ficheros `_v0200` generan texto corrupto en la GPU de LiteRT-LM 0.19.2, con salida bien formada y código de salida 0; deben usarse con LiteRT-LM 0.20.0.
- Descargas incompletas: el CLI de litert-lm (0.14.0 a 0.20.0) puede conservar un fichero incompleto en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-3B/` y reutilizarlo sin comprobar el tamaño, provocando errores de bus (código 138 en Mac) o el mensaje `too large for file size`. Hay que borrar el fichero y repetir la descarga.
- En la demo web puede aparecer el error "Failed to modify graph with delegate"; la solución indicada es poner Vision en CPU en la sección Experimental y enviar un mensaje de texto para recargar.
- Licencia LFM Open License v1.0: es una licencia "other" con condiciones específicas; hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Longitud de contexto no documentada en esta conversión: no se puede planificar el uso con documentos o conversaciones largas sin medirla.
- Riesgo de alucinación: no hay datos específicos publicados para este modelo; como en cualquier VLM, las descripciones de imágenes pueden contener detalles inventados, especialmente con los grafos de visión estándar.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Los ficheros `_v0200` no se han probado en teléfono; su validación se limita a Mac M4 Max.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-3B
- Issue LiteRT-LM#3246: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Ficha de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Script de reexportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
