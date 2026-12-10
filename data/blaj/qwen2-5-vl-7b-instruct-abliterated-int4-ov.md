# blaj/Qwen2.5-VL-7B-Instruct-abliterated-int4-ov

## Resumen

Qwen2.5-VL-7B-Instruct-abliterated-int4-ov es una exportación a OpenVINO IR en cuantización int4 del modelo multimodal Qwen2.5-VL-7B-Instruct en su variante "abliterated" (descensurada) publicada por huihui-ai. El autor de esta conversión es el usuario blaj, y el objetivo es ofrecer un VLM completo (torre de visión, merger visión-lenguaje, embeddings de texto y modelo de lenguaje) ejecutable de forma eficiente sobre hardware Intel, incluidos iGPU Arc integradas en procesadores Core Ultra.

El modelo resuelve el problema de desplegar un VLM de 7B parámetros en equipos sin GPU dedicada de gran VRAM: gracias a la cuantización int4 asimétrica con grupo 128, el repositorio ocupa 6,4 GB y alcanza 22,6 tokens/s en decodificación sobre una Arc 130V/140V, frente a 13,0 tokens/s de la variante int8. La arquitectura subyacente es Qwen2_5_VLForConditionalGeneration, con 28 capas de texto y dimensión oculta 3584.

Es relevante ahora porque combina tres tendencias: la demanda de VLMs ligeros para inferencia en el borde, la adopción de OpenVINO como runtime para hardware Intel y la existencia de builds "abliterated" que eliminan el comportamiento de rechazo del modelo original. La licencia Apache-2.0 facilita su uso comercial, aunque la naturaleza descensurada exige evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (transformer multimodal, 28 capas de texto, hidden 3584) |
| Parámetros totales | 7B (según denominación del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | int4 asimétrica grupo 128 (esta build); int8 disponible en build hermana |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (grafo descompuesto: visión, merger, embeddings de texto, LM, tokenizer y detokenizer) |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. La arquitectura corresponde a Qwen2.5-VL, un transformer multimodal con torre de visión independiente, módulo de fusión visión-lenguaje (merger) y un modelo de lenguaje de 28 capas con dimensión oculta 3584. La exportación descompone el VLM en grafos separados (visión, merger, embeddings de texto y LM), lo que permite cargarlo mediante `VLMPipeline` o servirlo con OpenVINO Model Server (OVMS), que despacha automáticamente.

El pipeline de conversión consta de dos etapas: primero una exportación con `optimum-cli export openvino --task image-text-to-text --weight-format fp16` y después una compresión de pesos con `nncf.compress_weights` sobre el IR del modelo de lenguaje, aplicando cuantización int4 asimétrica con grupo 128. Se requiere transformers 5.0 exactamente, ya que el exportador `qwen2_5_vl` rechaza versiones superiores mediante un gate de versión (`MAX_TRANSFORMERS_VERSION = "5.0"`). Las herramientas empleadas son optimum-intel 2.2.0 y OpenVINO 2026.4.0. No se dispone de información sobre los datos de entrenamiento originales ni sobre procesos de RLHF o DPO en la información proporcionada; la variante abliterated del modelo base implica una modificación de los pesos orientada a reducir el comportamiento de rechazo.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Comprensión de imágenes mediante torre de visión dedicada y fusión visión-lenguaje.
- Conversación multi-turno (tag conversational).
- Razonamiento y descripción de contenido visual.
- Comportamiento descensurado: la variante abliterated reduce los rechazos del modelo original.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Descripción y etiquetado automático de imágenes en local: el modelo puede procesar lotes de imágenes y generar descripciones textuales ejecutándose sobre iGPU Intel, sin necesidad de GPU dedicada, gracias a su tamaño de 6,4 GB en int4.
- Asistencia visual en el borde (edge computing): integrable en equipos con Core Ultra y Arc integrada para tareas de inspección visual o accesibilidad, con 22,6 tokens/s de decodificación suficientes para respuestas interactivas.
- Prototipado de aplicaciones VLM sin infraestructura cloud: el formato OpenVINO IR y la compatibilidad con OVMS permiten levantar un endpoint REST en hardware de escritorio para validar productos antes de escalar.
- Extracción de información de documentos escaneados: al combinar visión y lenguaje, puede transcribir y resumir contenido de capturas o formularios en flujos de digitalización locales.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar diferencias de comportamiento respecto al modelo original en tareas de rechazo y moderación.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre hardware Intel, evita enviar imágenes sensibles a servicios externos.
- Servicio de inferencia con OVMS: la configuración incluida (nireq 8, PERFORMANCE_HINT throughput, NUM_STREAMS 2) permite atender varias peticiones concurrentes en una sola máquina.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card: Intel Core Ultra 7 258V (Arc 130V/140V iGPU), 30 GB de RAM, OpenVINO Model Server 2026.4.0 sobre GPU, decodificación greedy, 128 tokens nuevos máximos, media de 3 ejecuciones.

| Build | Throughput (tok/s) |
|---|---|
| int4 (esta build) | 22,6 |
| int8 | 13,0 |

El autor indica que la decodificación está limitada por ancho de banda de memoria, por lo que el throughput sigue de cerca el tamaño del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,4 GB en int4; se requiere espacio adicional para el contexto y los búferes de inferencia. La build int8 es más grande y más lenta (13,0 tok/s frente a 22,6).
- GPU recomendadas: iGPU Intel Arc 130V/140V integradas en Core Ultra (probado), además de GPU Intel Arc dedicadas y GPUs integradas compatibles con OpenVINO.
- Cabe en hardware consumer: sí, en equipos con Core Ultra 7 258V y 30 GB de RAM según la medición del autor; no requiere GPU dedicada.
- Opciones de despliegue: OpenVINO Model Server (OVMS) con configuración REST, o Python mediante `VLMPipeline` (no `LLMPipeline`, porque el grafo de texto tiene más de dos entradas). Es necesaria la presencia de `graph.pbtxt` en el directorio del modelo.
- Latencia y throughput: 22,6 tok/s en decodificación con 128 tokens nuevos sobre Arc 130V/140V; no se dispone de datos de latencia de prefill ni de throughput con prompts largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct-abliterated-int4-ov (este) | 7B | no disponible | OpenVINO IR int4 | Apache-2.0 | 22,6 tok/s en Arc 130V/140V |
| Qwen2.5-VL-7B-Instruct-abliterated-int8-ov | 7B | no disponible | OpenVINO IR int8 | Apache-2.0 | 13,0 tok/s en el mismo hardware |
| huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated | 7B | no disponible | safetensors (presumible) | Apache-2.0 | Modelo base sin cuantizar ni convertir |
| Qwen2.5-VL-7B-Instruct (original) | 7B | no disponible | safetensors | Apache-2.0 | Variante con comportamiento de rechazo estándar |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- Modelo abliterated: presenta un comportamiento de rechazo reducido; es imprescindible evaluar las salidas antes de cualquier despliegue en producción.
- Cuantización int4: puede degradar la precisión respecto a fp16; el autor recomienda reexportar con un grupo de cuantización menor o en fp16 si se busca máxima exactitud.
- El throughput depende de los kernels del runtime, el hardware y la distribución de los prompts, por lo que las cifras publicadas no son extrapolables a otros equipos.
- La exportación no incluye metadatos `hidden_states_decoder_layers`, por lo que no puede usarse como objetivo de DFlash ni emparejarse con un modelo draft para decodificación especulativa.
- Requiere transformers 5.0 exactamente para la conversión; versiones superiores fallan por el gate de versión del exportador.
- No se dispone de información sobre sesgos, riesgo de alucinación específico, cobertura idiomática ni longitud de contexto en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante descensurada recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen2.5-VL-7B-Instruct-abliterated-int4-ov
- Build int8 hermana: https://huggingface.co/blaj/Qwen2.5-VL-7B-Instruct-abliterated-int8-ov
- Modelo base abliterated: https://huggingface.co/huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
