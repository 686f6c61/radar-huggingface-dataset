# chatpig/granite-docling-v2-2b-gguf

## Resumen

Granite-docling-v2-2b es un modelo de IBM Research especializado en comprensión y conversión de documentos, distribuido en formato GGUF por el usuario chatpig. Se trata de una evolución del modelo Granite-Docling orientada a tareas de document AI: convertir páginas de PDF, imágenes de documentos o capturas en representaciones estructuradas (markdown, tablas, fórmulas, layout). El modelo base es `ibm-granite/granite-docling-v2-2b`, con 2.008.595.792 parámetros totales (aproximadamente 2B) y licencia Apache 2.0.

El repositorio que nos ocupa es una cuantización GGUF del modelo original, publicada con el objetivo de permitir su ejecución en hardware de consumo y en entornos de inferencia local. Incluye además artefactos auxiliares: un módulo de visión (`pig_docling_vision_bf16.gguf`) y un adaptador opcional (`mtp_docling_bf16.gguf`) que, según la model card, duplica la velocidad de inferencia. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

La relevancia de este lanzamiento radica en que pone al alcance de desarrolladores un modelo de document parsing de 2B parámetros ejecutable con herramientas GGUF, sin necesidad de GPUs de datacenter. La información pública del repositorio es sin embargo muy escasa: no se detallan arquitectura interna, datos de entrenamiento, benchmarks ni idiomas soportados más allá de lo que se deduce del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de IBM Granite, orientado a document AI; detalles no publicados en la informacion disponible) |
| Parametros totales | 2.008.595.792 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, con variantes f8_e4m3 y nvfp4 mencionadas en la model card; vision tower en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base: 2.008.595.792 parametros) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. Por el nombre y la naturaleza de la tarea (document conversion) y por la presencia de un módulo de visión separado (`pig_docling_vision_bf16.gguf`), se trata de un modelo multimodal con un encoder visual y un decoder de lenguaje, orientado a la transcripción estructurada de documentos. El tamaño de 2B parámetros sugiere un transformer compacto, pero no se confirma en la documentación disponible.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) ni innovaciones técnicas concretas. La model card únicamente menciona un adaptador opcional denominado `mtp_docling_bf16.gguf`, descrito como "mtp accelerator clip", que según el autor duplica la velocidad de inferencia. No se especifica qué técnica implementa (posiblemente multi-token prediction o un adaptador de decodificación especulativa), por lo que no puede confirmarse.

## Capacidades

- Conversión de documentos a texto estructurado: la model card muestra el uso con `--ref-image paper.png -o out.txt`, lo que indica capacidad de tomar una imagen de documento y producir una salida de texto.
- Procesamiento multimodal: requiere un módulo de visión separado, por lo que integra entrada de imagen y generación de texto.
- Document parsing orientado a layout: por el nombre "docling" y el ecosistema IBM Docling, se espera soporte de tablas, fórmulas, listas y estructura de página, aunque no se detalla explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Aceleración opcional mediante adaptador MTP: mencionada en la model card como opción para duplicar velocidad.

## Casos de uso

- Digitalización de archivos PDF escaneados: el modelo puede procesar imágenes de páginas y generar texto plano o estructurado, lo que permite pipelines de OCR semántico sobre documentos históricos o administrativos.
- Extracción de tablas y fórmulas de artículos científicos: con el flag `--ref-image` sobre capturas de papers, el modelo puede transcribir contenido técnico a markdown, útil para bases de conocimiento de investigación.
- Enriquecimiento de bases documentales RAG: convertir documentos heterogéneos (facturas, contratos, informes) a texto limpio antes de indexarlos en un sistema de recuperación aumentada.
- Procesamiento por lotes en local: al ser un GGUF de 2B, puede ejecutarse en estaciones de trabajo sin GPU dedicada, adecuado para equipos que necesitan procesar documentos confidenciales sin enviarlos a la nube.
- Automatización de back-office: extracción de campos de formularios y documentos administrativos en entornos con requisitos de soberanía de datos, aprovechando la licencia Apache 2.0.
- Integración en herramientas de escritorio: el formato GGUF y la CLI mostrada (`ggk`) permiten empaquetar el modelo en aplicaciones locales de conversión de documentos.
- Aceleración en producción con el adaptador MTP: en escenarios de alto volumen, el adaptador opcional permite reducir latencia a costa de un pequeño componente adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 2B parámetros en GGUF, una cuantización de 4 bits ocuparía aproximadamente 1,2-1,5 GB de pesos, más el módulo de visión en bf16 (tamaño no especificado). En f8_e4m3 se estima en torno a 2 GB de pesos.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría esperar ejecución en GPUs consumer con 8 GB o más de VRAM, aunque no se confirma.
- GPU de consumo: probablemente compatible con RTX 3060/4060 y superiores, así como con Apple Silicon, dado el formato GGUF; no confirmado por el autor.
- Opciones de despliegue: la model card muestra una CLI denominada `ggk` con flags `--clip_vision`, `--ref-image`, `--adapter`. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita, aunque el formato GGUF sugiere compatibilidad con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles. El autor afirma que el adaptador MTP duplica la velocidad, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| chatpig/granite-docling-v2-2b-gguf | ~2B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria del modelo IBM |
| ibm-granite/granite-docling-v2-2b | ~2B | no disponible | Apache 2.0 | safetensors | Modelo base original de IBM |
| Alternativas de document AI de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (por ejemplo, otros modelos de document parsing de tamaño similar) sin recurrir a datos no verificados.

## Limitaciones y advertencias

- Información pública muy limitada: la model card del repositorio GGUF es mínima y no documenta arquitectura, datos de entrenamiento ni evaluación.
- Es una cuantización comunitaria: la calidad puede diferir del modelo original en safetensors; conviene validar contra el modelo base antes de usarla en producción.
- Dependencia de artefactos adicionales: requiere el módulo de visión `pig_docling_vision_bf16.gguf` para entrada de imagen; sin él, la funcionalidad multimodal no está disponible.
- Riesgo de alucinación: como todo modelo generativo aplicado a transcripción, puede inventar contenido en tablas o fórmulas complejas; se recomienda verificación humana en dominios críticos.
- Idiomas: no se especifican los idiomas soportados, por lo que no puede garantizarse cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los artefactos auxiliares.
- Herramienta `ggk`: no se documenta su origen ni su compatibilidad con otros runners GGUF; el flujo de uso mostrado es específico del autor.
- Fecha de creación del repositorio (2026-12-03) posterior a la fecha actual de referencia habitual; conviene verificar la vigencia de los artefactos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/chatpig/granite-docling-v2-2b-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales en la información proporcionada.
