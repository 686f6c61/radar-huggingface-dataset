# bhavya777/Schemaquill-Synthetic-4B

## Resumen

Schemaquill-Synthetic-4B es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario bhavya777. El modelo está orientado a tareas de extracción de información estructurada a partir de entradas texto-imagen, e incluye en sus etiquetas las categorías extraction y structured-output. Se distribuye como un merge de un adaptador LoRA entrenado con Unsloth y TRL sobre las proyecciones q/k/v/o, con pesos exportados en BF16.

El modelo conserva la arquitectura y configuración de contexto del modelo base Qwen3.5-4B, del que hereda sus capacidades multimodales y de generación de texto. Con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones) según los pesos safetensors, se posiciona en la gama de modelos compactos desplegables en hardware de consumo, lo que resulta relevante para pipelines de extracción documental con requisitos de privacidad o de coste.

La relevancia actual del modelo radica en su especialización: en lugar de un modelo generalista, ofrece un ajuste orientado a producir salidas estructuradas verificables (JSON u otros esquemas) a partir de documentos, OCR y transcripciones. Su licencia Apache 2.0 facilita la integración en productos comerciales, aunque el entrenamiento se basa en un conjunto sintético de solo 3.800 ejemplos, lo que limita la evidencia empírica disponible sobre su robustez en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen3.5-4B), ajuste LoRA sobre proyecciones q/k/v/o |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se indica que retiene la configuración nativa del modelo base, sin cifra explícita) |
| Tipos de cuantización | BF16 en la exportación; QLoRA NF4 durante el entrenamiento; cuantizaciones posteriores (GGUF, AWQ, GPTQ) no publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text. Sobre él se aplicó un ajuste fino supervisado con adaptadores LoRA de rango 16 sobre las proyecciones q, k, v y o de la atención, entrenados con Unsloth y TRL. El entrenamiento utilizó QLoRA con cuantización NF4 de los pesos base y aplicó la pérdida únicamente sobre las respuestas (response-only SFT), lo que concentra el aprendizaje en la generación de la salida estructurada y no en la reproducción de la entrada.

El conjunto de entrenamiento consta de 3.800 ejemplos sintéticos generados de forma independiente, que cubren extracción sobre texto, OCR y transcripciones. El adaptador se guardó tras 175 pasos de optimizador y posteriormente se fusionó con los pesos base, exportando el resultado en BF16. No se documentan fases de RLHF o DPO, ni el volumen total de tokens de entrenamiento, ni la composición detallada del dataset más allá de las tres modalidades citadas. Tampoco se especifican innovaciones técnicas adicionales propias del ajuste.

## Capacidades

- Extracción de información estructurada a partir de texto, imágenes con OCR y transcripciones, con salida orientada a esquemas (structured-output).
- Procesamiento multimodal image-text-to-text heredado del modelo base Qwen3.5-4B.
- Generación de texto conversacional, dado que las etiquetas incluyen conversational.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara idiomas soportados.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de facturas y recibos: el modelo recibe la imagen del documento y devuelve un JSON con importes, fechas y emisores según un esquema predefinido, aprovechando el ajuste específico sobre ejemplos de OCR.
- Digitalización de formularios escaneados: conversión de documentos administrativos en registros estructurados para su carga en bases de datos, con la ventaja de que un modelo de 4,5B puede desplegarse en infraestructura propia.
- Procesamiento de transcripciones de reuniones: extracción de acuerdos, responsables y fechas límite a partir de texto transcrito, una de las modalidades cubiertas en el entrenamiento.
- Normalización de datos en pipelines ETL: uso del modelo como paso de extracción entre la captura documental y el almacenamiento, generando salidas conformes a un esquema fijo.
- Procesamiento local con requisitos de privacidad: al ser un modelo compacto con licencia Apache 2.0, puede ejecutarse en hardware propio para documentos sensibles sin enviar datos a servicios externos.
- Prototipado rápido de asistentes de captura documental: su tamaño permite iterar y evaluar en una sola GPU de consumo antes de escalar a modelos mayores.
- Extracción de entidades en textos largos: la herencia de la configuración de contexto de Qwen3.5-4B permite procesar documentos de cierta extensión, aunque la longitud exacta no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 12-16 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB para pesos; en 4 bits, alrededor de 3 GB, más overhead.
- GPU recomendadas: A100 o H100 para despliegues de producción con concurrencia; RTX 4090, RTX 3090 o L40S para inferencia individual en BF16.
- GPU de consumo: cabe en tarjetas con 16 GB o más en BF16 (RTX 4080, RTX 4090, RTX 5070 Ti y superiores); en cuantización de 4-8 bits podría ejecutarse en GPUs de 8-12 GB, aunque no se han publicado versiones cuantizadas oficiales.
- Opciones de despliegue: transformers (formato nativo del repositorio); vLLM, TGI, llama.cpp u Ollama requerirían conversión o soporte específico del modelo base, no documentado para este ajuste.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Schemaquill-Synthetic-4B | 4,54B | no disponible | Apache 2.0 | Extracción estructurada multimodal (SFT sintético) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible en la información | Modelo generalista multimodal | Hugging Face |
| Alternativas de extracción documental de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otras alternativas especializadas en extracción estructurada no puede completarse con la información disponible; el único punto de referencia documentado es el propio modelo base Qwen3.5-4B, del que este ajuste hereda arquitectura, contexto y licencia de uso subyacente.

## Limitaciones y advertencias

- El entrenamiento se basa en solo 3.800 ejemplos sintéticos, lo que reduce la diversidad real de los datos y puede provocar un rendimiento deficiente ante documentos con formatos, idiomas o ruidos no representados en la generación sintética.
- No se han publicado evaluaciones cuantitativas (benchmarks, métricas de exactitud de extracción), por lo que no existe evidencia empírica de su calidad frente al modelo base.
- El modelo no declara idiomas soportados; el comportamiento multilingüe es incierto y depende enteramente del modelo base.
- La longitud de contexto efectiva no está documentada, aunque se indica que se conserva la configuración nativa de Qwen3.5-4B.
- Riesgo de alucinación inherente a los modelos generativos: en tareas de extracción puede inventar campos o valores ausentes en el documento, por lo que se recomienda validación posterior contra el esquema.
- Sesgos conocidos: no disponibles; al no documentarse la composición del dataset sintético, no es posible evaluar sesgos de dominio, geográficos o lingüísticos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.5-4B y de las herramientas empleadas en el entrenamiento (Unsloth, TRL).
- El repositorio no registra descargas ni interacciones, y fue creado y actualizado en diciembre de 2026; se trata de una publicación sin validación por parte de la comunidad.
- No se ofrecen versiones cuantizadas oficiales ni garantías de compatibilidad con motores de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhavya777/Schemaquill-Synthetic-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Unsloth: no disponible en la información proporcionada
- TRL: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
