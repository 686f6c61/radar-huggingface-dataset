# kazzy1337/Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF es una cuantización en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini-Base`, publicada por el usuario kazzy1337 en Hugging Face. El modelo original pertenece a la familia Inkling-2-Mini de Thinking Machines y cuenta con 26.070.385.152 parámetros según los metadatos del Hub. La variante aquí descrita está orientada a inferencia local y despliegue ligero mediante el formato GGUF, con cuantización generada por imatrix.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (acepta imagen y texto como entrada y genera texto). La model card pública no incluye información adicional sobre arquitectura, datos de entrenamiento, benchmarks ni licencia, por lo que gran parte de los detalles técnicos deben considerarse no disponibles en la información proporcionada.

La relevancia de esta ficha radica en que documenta una variante cuantizada de un modelo multimodal de ~26B parámetros, un tamaño que permite su despliegue en GPUs de consumo de gama alta (24 GB de VRAM) en cuantizaciones bajas, y en entornos de servidor con GPUs profesionales. El repositorio ocupa 12,7 GB, coherente con cuantizaciones de 4-5 bits de un modelo de 26B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 26.070.385.152 (~26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini-Base |
| Tamano del repositorio | 12,7 GB |
| Pipeline | image-text-to-text |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base en la información disponible. El pipeline `image-text-to-text` sugiere un modelo multimodal con codificador visual y decodificador de lenguaje, pero no se especifica si emplea transformer denso, MoE, arquitectura híbrida u otra variante. Tampoco se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada en esta variante es el uso de cuantización GGUF con imatrix (importance matrix), una técnica que calibra la cuantización por capas usando estadísticas de activaciones para reducir la pérdida de calidad en cuantizaciones de baja precisión. El sufijo "Heretic" en el nombre sugiere una modificación o ajuste no estándar respecto al modelo base, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline declarado `image-text-to-text`.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades de visión: presumibles por el pipeline, aunque no se detallan tareas concretas (VQA, captioning, OCR, etc.).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking mode), audio u otras capacidades especiales: no disponible.

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede procesar capturas de pantalla o imágenes enviadas por el usuario junto con texto para resolver dudas sobre productos, facturas o interfaces, aprovechando su naturaleza image-text-to-text.
- **Análisis de documentos con imágenes**: extracción de información de documentos escaneados, recibos o formularios combinando entrada visual y textual, con despliegue local gracias al formato GGUF.
- **Asistentes de accesibilidad**: descripción de imágenes y respuesta a preguntas sobre contenido visual para usuarios con discapacidad visual, ejecutándose en hardware de consumo.
- **Prototipado de aplicaciones multimodales**: desarrollo y prueba de pipelines de visión-lenguaje en entornos con recursos limitados usando llama.cpp u Ollama, sin necesidad de GPUs de centro de datos.
- **Generación de descripciones y metadatos**: etiquetado automático de imágenes en catálogos, archivos fotográficos o bases de datos multimedia mediante inferencia por lotes.
- **Educación y tutoría interactiva**: explicación de diagramas, gráficos o figuras científicas en un contexto conversacional, con la ventaja de poder ejecutarse en local para preservar privacidad.
- **Investigación en cuantización**: evaluación del impacto de la cuantización imatrix en modelos multimodales de ~26B, comparando la variante GGUF con el modelo base en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K, MMMU ni de ninguna otra evaluación en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repositorio ocupa 12,7 GB, lo que corresponde a cuantizaciones de aproximadamente 4 bits. La VRAM necesaria será de unos 14-16 GB incluyendo overhead de contexto y caché KV, dependiendo de la longitud de contexto configurada.
- **GPU recomendadas**: RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) para cuantizaciones de 4 bits; A100 40/80 GB, H100 o L40S para cuantizaciones mayores o contextos largos.
- **Cabe en GPU de consumo**: sí, en GPUs de 16 GB o más con cuantización de 4 bits; en GPUs de 8-12 GB requeriría cuantizaciones más agresivas (3 bits o inferiores) o descarga parcial a RAM.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; también puede servirse mediante endpoints compatibles (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- **Latencia y throughput estimados**: no disponibles. Dependerán de la GPU, la cuantización concreta y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. El modelo base es `thinkingmachines/Inkling-2-Mini-Base` (~26B, multimodal), pero no hay datos públicos en la información proporcionada sobre benchmarks, contexto o licencia que permitan compararlo con modelos como Qwen2.5-VL, Llama 3.2 Vision o InternVL.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF | ~26,07B | no disponible | no disponible | GGUF | Hugging Face |
| thinkingmachines/Inkling-2-Mini-Base | ~26,07B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no disponible**: no se especifica la licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base antes de desplegarlo en producción.
- **Riesgo de alucinación**: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinación del modelo base ni de la variante cuantizada.
- **Degradación por cuantización**: la cuantización GGUF de 4 bits puede introducir pérdida de precisión respecto al modelo base, especialmente en tareas de visión y razonamiento complejo. No hay evaluación comparativa publicada.
- **Sufijo "Heretic"**: sugiere una modificación no documentada del modelo base; se desconoce si implica cambios en el comportamiento, en la alineación o en los pesos.
- **Sin datos de idiomas**: no se confirma el soporte multilingüe ni la calidad en castellano.
- **Contexto desconocido**: al no conocerse la longitud de contexto, no se puede garantizar el rendimiento en conversaciones largas o documentos extensos.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- **Modelo base propietario o poco documentado**: la información pública sobre `thinkingmachines/Inkling-2-Mini-Base` es escasa, lo que limita la evaluación de riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kazzy1337/Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
