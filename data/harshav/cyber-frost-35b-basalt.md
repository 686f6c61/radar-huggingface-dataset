# harshav/Cyber-Frost-35B-Basalt

## Resumen

Cyber-Frost-35B-Basalt es una conversión no oficial del ajuste fino Cyber-Frost-35B de Blackfrost AI, empaquetada en el formato del runtime Basalt para GPUs NVIDIA Blackwell. El modelo subyacente es un Qwen4 de arquitectura MoE (mezcla de expertos) con capacidades de imagen-texto-a-texto, es decir, acepta tanto texto como imágenes como entrada y genera texto. El autor del paquete es el usuario de Hugging Face harshav, que no tiene relación con Blackfrost AI ni con Qwen.

La relevancia de esta release radica en que ofrece el modelo en dos formatos de cuantización específicos para hardware Blackwell: MXFP8 (expertos en MXFP8, proyecciones densas en Q8_0, cabeza de salida en INT8) y NVFP4 (expertos en NVFP4 de ModelOpt, proyecciones densas y cabeza en INT8 con escalas FP32). Ambos packs incluyen tokenizer, proyector de visión y un drafter DFlash 2 para decodificación especulativa, lo que permite servir el modelo con contexto de hasta 524.288 tokens en una RTX 5090 según la prueba de humo del autor.

El repositorio ocupa 96,3 GB y contiene dos archivos `.basalt` (uno MXFP8 y otro NVFP4 de 34.384.262.145 bytes). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con proyector de visión y drafter DFlash 2 |
| Parametros totales | 35B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (límite configurado en la prueba de humo) |
| Tipos de cuantizacion | MXFP8 (expertos), Q8_0 (proyecciones densas y embeddings por capa), INT8 (cabeza de salida); NVFP4 (expertos), INT8 row-wise con escalas FP32 (densas y cabeza), IQ4_NL (embeddings por capa), Q8_0 (token embeddings), FP8 (hyper-connections) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del runtime Basalt); el checkpoint original está en safetensors BF16 y NVFP4 ModelOpt |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de 35B parámetros con arquitectura MoE, según las etiquetas del repositorio (`qwen4`, `moe`). El pack MXFP8 indica que las 40 capas usan expertos enrutados en MXFP8, con proyecciones densas y embeddings por capa en Q8_0 y cabeza de salida en INT8. El pack NVFP4 conserva los códigos y escalas NVFP4 originales de los expertos enrutados del checkpoint ModelOpt de Blackfrost AI, y convierte las proyecciones densas y la cabeza a INT8 row-wise con escalas FP32. También incluye pesos MTP (multi-token prediction) y hyper-connections en FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste fino de Blackfrost AI. La innovación técnica destacable de esta release es el empaquetado para Basalt con soporte de decodificación especulativa mediante el drafter DFlash 2 (parámetro `--spec 8`), que acelera la generación. El proyector de visión incluido habilita la entrada de imágenes. La conversión se realizó con la revisión `5bd63e6` de Basalt y 14 workers.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento y matemáticas: la prueba de humo del autor verificó una respuesta aritmética correcta con decodificación greedy.
- Decodificación especulativa mediante drafter DFlash 2 integrado, con factor de especulación configurable (`--spec 8`).
- Contexto largo de hasta 524.288 tokens (configurado en la prueba de humo, no verificado en contexto completo).
- Soporte multilingüe (etiqueta `multilingual`, sin lista detallada de idiomas).
- Capacidad de servir múltiples slots de petición concurrente (cuatro slots en la prueba de humo, no verificados en concurrencia real).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo acepta imagen y texto y tiene un límite de contexto de 524.288 tokens, lo que permite procesar informes extensos con figuras o capturas en una sola pasada sin trocear el documento.
- Generación de código asistida en local sobre Blackwell: el pack NVFP4 (34,4 GB) cabe en una RTX 5090 y permite servir el modelo con el runtime Basalt para autocompletado y generación de código en estaciones de trabajo con GPU consumer de gama alta.
- Atención al cliente multimodal: la combinación de entrada de imagen y contexto largo permite gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o documentos, manteniendo el historial completo en contexto.
- Inferencia de baja latencia con decodificación especulativa: el drafter DFlash 2 integrado en ambos packs reduce el coste por token en generación autoregresiva, adecuado para aplicaciones interactivas donde la latencia percibida es crítica.
- Procesamiento por lotes en servidores Blackwell: el pack MXFP8 con expertos en MXFP8 y caché de expertos automática (`--expert-cache auto`) está pensado para despliegues en GPUs Blackwell de centro de datos donde el ancho de banda de memoria y el formato de cuantización nativo importan.
- Evaluación y experimentación con cuantizaciones NVFP4/MXFP8: investigadores que necesiten comparar el impacto de distintas precisiones sobre el mismo modelo base pueden usar ambos packs del mismo repositorio con el mismo runtime y drafter.
- Extracción de información de imágenes y documentos técnicos: el pipeline image-text-to-text permite tareas de descripción, transcripción y respuesta a preguntas sobre imágenes en inglés y otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks del checkpoint upstream no establecen calidad ni velocidad para esta conversión, y que no se incluye ninguna ejecución reproducible de velocidad o calidad en esta release. La única verificación reportada es una prueba de humo en una RTX 5090 con KV en INT8, DFlash 2, límite de contexto de 524.288 tokens y cuatro slots de petición, donde una pregunta aritmética corta con decodificación greedy devolvió la respuesta correcta; el autor aclara que esto solo comprueba la generación y no prueba contexto completo ni peticiones concurrentes.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 ocupa 34.384.262.145 bytes (aproximadamente 32 GB) en disco; el pack MXFP8 no declara tamaño exacto, pero el repositorio completo ocupa 96,3 GB. La memoria en inferencia depende de la longitud de contexto, la colocación de expertos y la caché KV.
- GPU recomendadas: NVIDIA Blackwell, explícitamente RTX 5090 (probada por el autor) y GPUs de centro de datos Blackwell para los formatos MXFP8 y NVFP4 nativos.
- Cabe en GPU consumer: sí, en RTX 5090 según la prueba de humo del autor; no hay datos para RTX 4090 u otras consumer.
- Opciones de despliegue: runtime Basalt (`bin/basalt serve`) con soporte de Qwen4; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. El autor no incluye ejecuciones reproducibles de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-Basalt | 35B (MoE) | 524.288 tokens (configurado) | `.basalt` (MXFP8, NVFP4) | Apache 2.0 | Hugging Face (107 descargas) |
| Blackfrost-AI/Cyber-Frost-35B | 35B (MoE) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 | 35B (MoE) | no disponible | ModelOpt NVFP4 | Apache 2.0 | Hugging Face (modelo base) |

La comparativa se limita a los checkpoints de los que procede esta conversión, ya que no se dispone de datos de rendimiento ni de modelos alternativos de la misma categoría en la información proporcionada. La diferencia principal de esta release es el empaquetado para el runtime Basalt con drafter DFlash 2 y la conversión de precisión documentada.

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad: el autor no es Blackfrost AI ni Qwen, y la model card lo declara explícitamente como release independiente.
- No hay benchmarks reproducibles de calidad ni velocidad para esta conversión; los resultados del checkpoint upstream no son válidos para evaluar esta versión.
- La prueba de humo solo valida generación con una pregunta aritmética corta; no se ha verificado el contexto completo de 524.288 tokens ni peticiones concurrentes reales.
- El formato `.basalt` requiere el runtime Basalt con soporte de Qwen4 y una GPU NVIDIA Blackwell; no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama según la información disponible.
- Los requisitos de memoria dependen de la longitud de contexto, la colocación de expertos y la caché KV, y no se cuantifican en la model card.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una conversión de un modelo base de terceros conviene revisar las condiciones del checkpoint original de Blackfrost AI y de Qwen.
- Verificar el SHA-256 de cada pack antes de cargarlo, tal como recomienda el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harshav/Cyber-Frost-35B-Basalt
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
