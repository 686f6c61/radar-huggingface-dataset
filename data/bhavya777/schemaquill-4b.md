# bhavya777/Schemaquill-4B

## Resumen

Schemaquill-4B es un ajuste fino (fine-tune) supervisado del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario bhavya777 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en extracción de información estructurada: recibe una entrada multimodal (texto, documentos escaneados o transcripciones de audio) y produce una salida JSON normalizada conforme a un esquema predefinido. Se trata, por tanto, de un modelo orientado a tareas de *structured output* y extracción de datos, no de un modelo de propósito general.

Técnicamente, el checkpoint conserva la arquitectura y el procesador nativos de Qwen3.5-4B, con 4.539.265.536 parámetros totales y una ventana de contexto configurada de 262.144 tokens, aunque el entrenamiento se realizó con una secuencia máxima de 4.096 tokens. El ajuste se hizo mediante LoRA de rango 16 y alpha 32 sobre las proyecciones q/k/v/o, fusionado posteriormente en pesos BF16, durante una única época sobre 10.000 ejemplos de extracción normalizados.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se posiciona como una herramienta para pipelines de extracción documental y transcripción, con métricas publicadas específicas por modalidad. No obstante, se trata de un modelo con nula tracción en la plataforma (0 descargas, 0 likes en el momento de la consulta) y sin documentación sobre idiomas soportados, lo que exige cautela antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens en configuración nativa; entrenado con secuencias de hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible (repo en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto, y conserva tanto su configuración nativa de 262.144 tokens de contexto como su procesador. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con TRL SFTTrainer durante una época, empleando 10.000 ejemplos de extracción normalizados. La pérdida se calcula únicamente sobre la completación JSON, lo que concentra el aprendizaje en la generación de la estructura de salida y no en la reproducción de la entrada.

El ajuste se implementó como LoRA de rango 16 y alpha 32 sobre las proyecciones q/k/v/o, y posteriormente se fusionó en pesos BF16, dando lugar al checkpoint publicado. La secuencia de entrenamiento se limitó a 4.096 tokens, de modo que, aunque el modelo pueda servirse con ventanas mucho mayores, no fue entrenado con ejemplos de 256K tokens. No se documenta el uso de RLHF o DPO, ni la composición detallada del dataset más allá de su naturaleza extractiva.

## Capacidades

- Extracción de información estructurada: genera JSON normalizado conforme a un esquema a partir de texto, documentos con OCR y transcripciones de audio.
- Procesamiento multimodal de entrada: pipeline image-text-to-text, lo que permite alimentar imágenes de documentos junto con instrucciones textuales.
- Salida estructurada (*structured output*): el entrenamiento con pérdida sobre la completación JSON favorece respuestas conformes al esquema solicitado.
- Conversación multi-turno: etiquetado como conversacional en la librería de transformers.
- Compatibilidad con endpoints: etiqueta endpoints_compatible, orientada a despliegue como servicio.
- Modo de razonamiento desactivable: la model card indica que, para replicar el comportamiento sin razonamiento, se pase chat_template_kwargs={"enable_thinking": false} donde esté soportado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos en facturas y albaranes: el modelo recibe la imagen del documento (vía OCR) y devuelve un JSON con importes, fechas y proveedores conforme al esquema definido, aprovechando su ajuste específico sobre completaciones JSON.
- Digitalización de formularios escaneados: en pipelines de gestión documental, se le pasa la imagen del formulario y el esquema de campos, y el modelo produce la estructura rellenada, reduciendo la necesidad de reglas ad hoc.
- Normalización de transcripciones de reuniones: a partir de una transcripción de audio, extrae acuerdos, asistentes y fechas en un JSON estructurado; conviene validar esta modalidad, dado que es la de menor rendimiento publicado.
- Enriquecimiento de bases de datos de contactos: extrae nombres, cargos y organizaciones de correos o documentos y los inserta en un esquema CRM, con validación posterior contra el JSON Schema.
- Procesamiento de contratos y pólizas: extrae cláusulas clave, partes y vigencias de documentos legales escaneados, apoyándose en la ventana de contexto nativa para documentos largos.
- Generación de datasets estructurados a partir de corpus heterogéneos: se usa como extractor por lotes para convertir texto libre en registros tabulares normalizados antes de su carga en un almacén de datos.
- Integración como paso de extracción en pipelines RAG: tras recuperar fragmentos, el modelo los convierte en JSON canónico que alimenta el índice o la capa de agregación.

## Benchmarks y rendimiento

La model card reporta tasas de coincidencia exacta de valores hoja ponderadas por complejidad del esquema, evaluadas sobre 1.000 registros públicos SOB retenidos (676 de texto, 209 de OCR y 115 de transcripción de audio), con el scorer oficial fijado. No existe un agregado oficial completo de SOB para esta muestra.

| Modalidad | Base (Qwen3.5-4B) | Schemaquill-4B (SFT) |
|---|---:|---:|
| Texto | 78,28 % | 81,33 % |
| Documentos OCR | 53,49 % | 53,14 % |
| Transcripciones de audio | 18,80 % | 16,47 % |

La evaluación de inferencia se realizó con temperatura 0, razonamiento desactivado, 8.192 tokens nuevos como máximo y un límite de servicio de 262.144 tokens. Los resultados muestran una mejora clara en texto (+3,05 puntos), un rendimiento prácticamente plano en OCR (-0,35 puntos) y un deterioro en transcripciones de audio (-2,33 puntos), lo que sugiere que el ajuste benefició principalmente la modalidad textual.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4.539 millones de parámetros × 2 bytes), más memoria para el procesador multimodal y la caché KV; en la práctica, se recomienda al menos 16-24 GB para secuencias cortas y bastante más para contextos largos.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, aproximadamente 3 GB de pesos, aunque no se publican versiones GGUF ni cuantizadas en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para servir la ventana completa de 262.144 tokens; L40S o A10G para despliegues con contextos moderados; RTX 4090 (24 GB) para inferencia en BF16 con secuencias cortas.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 8-12 GB, siempre que se genere una versión cuantizada, que no está disponible en el repositorio.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schemaquill-4B | 4.539 M | 262.144 (entrenado a 4.096) | Extracción estructurada multimodal | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | ~4.500 M | 262.144 | Propósito general multimodal | No disponible en la información | Hugging Face (modelo base) |
| Alternativas de extracción estructurada de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con su propio modelo base, Qwen3.5-4B, sobre el que mejora en texto pero no en OCR ni audio. No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Deterioro en audio: la tasa de coincidencia exacta en transcripciones cae del 18,80 % al 16,47 %, por lo que esta modalidad no es fiable para producción sin validación adicional.
- Rendimiento moderado en OCR: en torno al 53 %, lo que implica que aproximadamente la mitad de los valores hoja no coinciden exactamente; requiere validación contra el esquema y revisión humana.
- Contexto de entrenamiento limitado: aunque se sirve con 262.144 tokens, el ajuste se hizo con secuencias de 4.096 tokens; el comportamiento en contextos muy largos no está validado.
- Idiomas no documentados: la model card no especifica qué lenguas soporta, lo que impide garantizar calidad fuera del inglés sin pruebas propias.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; en extracción estructurada puede manifestarse como valores inventados que cumplan el esquema pero no estén en la fuente, por lo que se recomienda verificación contra el documento original.
- Tracción nula: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide los resultados reportados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que conviene revisar por separado.
- Ausencia de cuantizaciones publicadas: no hay GGUF ni versiones de 4/8 bits en el repositorio, lo que dificulta el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhavya777/Schemaquill-4B
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio TRL (SFTTrainer): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
