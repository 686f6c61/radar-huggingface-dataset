# calibress/DT-OCR-1.0-MLX-8bit

## Resumen

DT-OCR-1.0-MLX-8bit es una cuantización en 8 bits del modelo ocr DT-OCR-1.0 de Ant Digital Technologies (publicado bajo la cuenta inclusionAI), convertida por calibress mediante MLX-VLM 0.8.6 para su ejecución en Apple silicon. El modelo original es un sistema multimodal de tipo image-text-to-text especializado en extracción de texto de documentos: texto plano, tablas en formato OTSL y fórmulas matemáticas en LaTeX.

La conversión aplica cuantización afín de 8 bits con tamaño de grupo 64 al modelo de lenguaje, mientras que el codificador visual se mantiene en BF16. El resultado son aproximadamente 1.001,2 MB de pesos en safetensors, lo que permite ejecutar tareas de OCR de documentos en equipos con chip Apple (M1/M2/M3/M4) sin necesidad de GPU dedicada ni de conexión a servicios en la nube.

Es relevante porque demuestra que modelos de visión-lenguaje especializados en parsing documental pueden cuantizarse a 8 bits con verificación funcional (el autor reporta que original y cuantizado pasan las mismas seis pruebas sintéticas) y ejecutarse localmente con MLX, una alternativa práctica a los pipelines OCR tradicionales. La ficha se limita a los datos disponibles; el autor no publica arquitectura detallada, número de parámetros ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal visión-lenguaje (image-text-to-text); familia declarada qwen3_5; detalle de capas y atención no disponible |
| Parámetros totales | No disponible (el recuento del modelo base no está verificado; el autor no lo indica) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit afín con group size 64 en el modelo de lenguaje; codificador visual en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model.safetensors` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original DT-OCR-1.0. La ficha de la conversión indica que es un modelo multimodal de tipo image-text-to-text, etiquetado en la familia `qwen3_5`, con un pipeline de visión-lenguaje (mlx-vlm) y un codificador visual que se ha conservado en BF16. El componente de lenguaje se ha cuantizado en 8 bits con cuantización afín y tamaño de grupo 64.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional. La conversión fue realizada por calibress con MLX-VLM 0.8.6 a partir del commit `5013ff115d34528a2b99fe664cc7c03041f9bb15` del modelo `inclusionAI/DT-OCR-1.0`.

## Capacidades

- Extracción de texto OCR a partir de imágenes recortadas de bloques de texto, con soporte para inglés y chino.
- Parsing de tablas en formato OTSL (prompt recomendado: "Parse the table in the image into OTSL.").
- Identificación de fórmulas matemáticas y representación en LaTeX (prompt recomendado: "Identify the formula in the image and represent it using LATEX format.").
- Modelo conversacional (etiqueta `conversational`), con plantilla de chat incluida (`chat_template.jinja`).
- Ejecución local en Apple silicon mediante MLX-VLM 0.8.6.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multi-paso ni otros idiomas.

## Casos de uso

- Digitalización de facturas: el modelo puede extraer el texto y las tablas de una factura recortada por bloques; el autor incluye una prueba con una factura en inglés y la recomendación de usar temperatura 0 para obtener salida determinista.
- Extracción de tablas de informes financieros: con el prompt de OTSL, se obtiene una representación estructurada de la tabla para convertirla posteriormente a CSV o JSON en un pipeline propio.
- Conversión de fórmulas de artículos técnicos: permite pasar recortes de fórmulas a LaTeX para incluirlos en documentos académicos o en un repositorio con matemáticas.
- Pipeline de OCR para PDFs escaneados en inglés y chino: combinando un recortador de bloques con el modelo, se puede automatizar la extracción por regiones de la página.
- Aplicación local de escritorio en macOS: gracias a MLX, se puede integrar en una app que procese documentos sin subirlos a la nube, lo que resulta adecuado para datos sensibles.
- Procesamiento por lotes en un Mac: el tamaño reducido (aproximadamente 1 GB de pesos) permite procesar carpetas de recortes de documentos en un equipo portátil con chip Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente indica que el modelo original y la conversión pasan las mismas seis pruebas sobre recortes sintéticos: texto en inglés y chino, dos tablas en OTSL y dos fórmulas en LaTeX, con salida idéntica en una segunda ejecución de una factura en inglés.

## Requisitos de hardware

- Inferencia pensada para Apple silicon (mlx-vlm); GPU NVIDIA no soportadas por esta conversión.
- Tamaño de pesos: 1.001,2 MB (aproximadamente 1 GB); el peso en memoria es coherente con ese tamaño más el codificador visual en BF16.
- No se dispone de requisitos de VRAM para GPU dedicadas porque el modelo está empaquetado para MLX.
- No se dispone de datos sobre GPUs recomendadas ni sobre latencia y throughput medidos.
- El autor proporciona el comando de ejecución con `mlx_vlm.generate`, temperatura 0 y un límite de 128 tokens para porciones cortas; recomienda aumentarlo para salidas más largas.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables de la misma categoría, ni parámetros, contexto o rendimiento del modelo base.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de rendimiento en otros idiomas.
- No se han publicado resultados de benchmarks ni comparaciones numéricas con el modelo original.
- Está diseñado para recortes de bloques; el autor recomienda usar imágenes recortadas de un bloque de texto, una tabla o una fórmula, por lo que la precisión sobre páginas completas sin preprocesado no está documentada.
- No hay información sobre sesgos del modelo.
- Como todo modelo OCR, puede producir texto incorrecto en documentos de baja calidad, con tablas complejas o con tipografía irregular; no se dispone de tasa de alucinación documentada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base procede de inclusión de terceros: conviene verificar los términos del modelo original antes de redesplegar.
- Al ser una cuantización de 8 bits, es posible que se degrade la precisión frente al modelo en BF16; el autor solo reporta equivalencia en seis pruebas sintéticas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de adopción en producción.

## Enlaces

- Hugging Face: https://huggingface.co/calibress/DT-OCR-1.0-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Commit del modelo base usado en la conversión: https://huggingface.co/inclusionAI/DT-OCR-1.0/tree/5013ff115d34528a2b99fe664cc7c03041f9bb15
- Model card original: https://huggingface.co/inclusionAI/DT-OCR-1.0/blob/5013ff115d34528a2b99fe664cc7c03041f9bb15/README.md
- Licencia: https://huggingface.co/calibress/DT-OCR-1.0-MLX-8bit/blob/main/LICENSE
- Perfil del autor de la conversión: https://huggingface.co/calibress
