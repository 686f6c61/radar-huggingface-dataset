# kiel2/Kiel-2-VQA

## Resumen

Kiel-2-VQA es un modelo multimodal de visión y lenguaje desarrollado por KielTech y publicado en Hugging Face bajo el identificador `kiel2/Kiel-2-VQA`. Se trata de un ajuste fino del modelo Qwen2.5-VL de 7.000 millones de parámetros, partiendo concretamente de la variante cuantizada en 4 bits de Unsloth (`unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit`). El modelo está orientado a tareas de respuesta visual a preguntas (VQA), análisis de documentos, tablas y gráficos, extracción OCR densa y localización espacial de elementos dentro de imágenes.

La relevancia de este modelo radica en su especialización: en lugar de ofrecer un asistente multimodal genérico, Kiel-2-VQA se presenta como un motor de comprensión de imagen de alta precisión integrado en la suite Kiel AI, con soporte para flujos de chat multimodal y extracción estructurada de datos. Su licencia Apache 2.0 facilita su adopción tanto en investigación como en productos comerciales, y su disponibilidad en formatos `safetensors` y GGUF permite desplegarlo en entornos con distintos presupuestos de memoria.

El repositorio ocupa 84,8 GB y acumula unas 1.500 descargas, con etiquetas que indican compatibilidad con `transformers`, `text-generation-inference`, `unsloth` y pipelines de `image-text-to-text`. El modelo declara soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal causal, `Qwen2_5_VLForConditionalGeneration`) |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-VL-7B; no verificado en el recuento del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit BNB NF4 (modelo base); pesos publicados en safetensors y GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2-VQA hereda la arquitectura Qwen2.5-VL, un transformer multimodal causal que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto de forma conjunta. El modelo se ha obtenido mediante ajuste fino supervisado sobre la variante de Qwen2.5-VL-7B-Instruct cuantizada en 4 bits (BNB NF4) de Unsloth, lo que reduce el coste de entrenamiento y de inferencia. La model card no detalla el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es la combinación de la arquitectura Qwen2.5-VL con una cuantización de 4 bits optimizada para alto rendimiento y bajo consumo de memoria, junto con la especialización en tareas de VQA, parsing de documentos y localización espacial. El modelo se distribuye con soporte para `transformers`, `bitsandbytes` y `text-generation-inference`, y la model card incluye un ejemplo de carga con `Qwen2_5_VLForConditionalGeneration` y `AutoProcessor`.

## Capacidades

- Respuesta visual a preguntas (VQA) y razonamiento sobre fotografías, diagramas, interfaces de usuario e ilustraciones.
- Parsing de documentos, tablas y gráficos: comprensión de layout para extracción de datos estructurados de facturas, recibos, gráficos y documentos técnicos.
- OCR de alta precisión sobre múltiples fuentes, orientaciones y escalas.
- Localización espacial: identificación de coordenadas de objetos y elementos visuales dentro de imágenes.
- Conversación multimodal multi-turno con plantilla de chat (`apply_chat_template`).
- Generación de texto a partir de entradas imagen-texto (`image-text-to-text`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo puede procesar imágenes de documentos y devolver campos estructurados (importes, fechas, proveedores) gracias a su capacidad de parsing de layout y OCR, lo que lo hace adecuado para pipelines de contabilidad automatizada.
- Análisis de gráficos y tablas en informes: permite responder preguntas sobre tendencias y valores concretos en gráficos e imágenes de tablas, útil para herramientas de business intelligence que ingieren capturas de paneles.
- Atención al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, respondiendo en inglés con contexto visual.
- Digitalización de documentos técnicos: su OCR robusto y la comprensión de layout permiten extraer texto y estructura de manuales, planos o documentación escaneada en distintos tamaños y orientaciones.
- Localización de elementos en interfaces: la capacidad de identificar coordenadas de objetos y elementos visuales facilita tareas de automatización de UI, anotación de datasets y control de calidad visual.
- Asistencia en comercio electrónico: descripción detallada de productos a partir de imágenes y respuesta a preguntas sobre características visuales, aprovechando la generación de texto condicionada por imagen.
- Moderación y análisis de contenido visual: clasificación y descripción de imágenes para revisión de contenido, con respuestas en inglés y soporte para lotes mediante `padding=True`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base está cuantizado en 4 bits (BNB NF4) y el repositorio ocupa 84,8 GB, por lo que el tamaño real de pesos y la VRAM necesaria no pueden inferirse con fiabilidad a partir de esos datos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; la cuantización de 4 bits del modelo base sugiere que podría ejecutarse en GPU de consumo con suficiente VRAM, pero no hay datos verificados.
- Opciones de despliegue: `transformers` con `bitsandbytes`, `text-generation-inference`, y formato GGUF (compatible con runners como llama.cpp u Ollama, aunque no se detalla en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-VQA | 7B (base Qwen2.5-VL-7B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (`kiel2/Kiel-2-VQA`) |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit | 7B (4-bit) | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos directamente relacionados con el base declarado; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un ajuste fino de Qwen2.5-VL, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no se documenta una evaluación específica; en tareas de VQA y OCR conviene validar las salidas en producción.
- Limitaciones de contexto o idioma: el modelo declara soporte únicamente para inglés, lo que restringe su uso en entornos en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio ocupa 84,8 GB, un tamaño elevado que puede complicar la descarga y el almacenamiento en entornos locales.
- La model card no documenta el dataset de ajuste, el número de tokens de entrenamiento ni si hubo RLHF/DPO, lo que limita la reproducibilidad.
- No hay benchmarks publicados que permitan validar las capacidades declaradas de VQA, OCR y parsing de documentos.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-VQA
- Modelo base: https://huggingface.co/unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit
- Repositorio alternativo citado en la model card: https://huggingface.co/kieltech-models/Kiel-2-VQA
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/transformers/tasks/car.jpg
