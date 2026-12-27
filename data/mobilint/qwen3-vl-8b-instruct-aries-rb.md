# mobilint/Qwen3-VL-8B-Instruct-aries-rb

## Resumen

Qwen3-VL-8B-Instruct-aries-rb es una compilación del modelo multimodal Qwen3-VL-8B-Instruct de Qwen (Alibaba) realizada por Mobilint para su acelerador NPU aries-rb. El repositorio no contiene los pesos originales en formato estándar, sino los artefactos compilados (`decoder.mxq`, `encoder.mxq`) y los ficheros de configuración que carga el runtime de Mobilint (`transformers-mblt`). El modelo resuelve tareas de image-text-to-text, es decir, comprensión conjunta de imágenes y texto con generación de respuestas conversacionales.

La relevancia de esta ficha radica en que es un ejemplo de despliegue cuantizado y compilado para hardware específico: no se puede ejecutar en GPU convencional con el stack estándar, sino que requiere el runtime de Mobilint y el dispositivo aries-rb. El checkpoint base es Qwen3-VL-8B-Instruct (commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`), con licencia Apache-2.0 heredada. La compilación fija una longitud de contexto efectiva de 1024 tokens de entrada y una caché máxima de 16384 tokens, lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (vision encoder + decoder tipo transformer), compilada para NPU aries-rb |
| Parametros totales | 8B nominales en el modelo base; 624.984.064 en los metadatos del Hub de este repo (artefacto compilado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens de secuencia máxima (`maxSequenceLength`); caché máxima 16384 tokens (`maxCacheLength`) |
| Tipos de cuantizacion | Mixta por proyección: decoder con pesos de 4 y 8 bits y activaciones de 8 y 16 bits; vision con pesos y activaciones de 8 bits (16 bits en output y FFN) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (parcial, `model.safetensors`) y compilado propietario `.mxq` (decoder y encoder) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un modelo multimodal de la familia Qwen3-VL con un codificador de visión y un decoder de lenguaje. En esta versión, Mobilint ha compilado ambos componentes para su NPU aries-rb: el decoder se ejecuta con esquema de inferencia `all`, modo de núcleo `global4`, tamaño de chunk de prefill de 256 tokens y longitudes de caché de prefill en [4096, 8192, 12288]. El componente de visión usa `global8` y clusters `["0:0", "0:1"]`. La cuantización es heterogénea: proyecciones query, key, output, head y FFN del decoder usan pesos de 4 bits, mientras que value y router usan 8 bits; las activaciones van de 8 a 16 bits.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron RLHF o DPO en el modelo base. La calibración para la cuantización se realizó con el dataset `mobilint/Qwen3-VL-8B-Instruct_CalibrationDataset` (commit `8a89267118d8bee20f2740510a16ff93c163b5d6`). El run de compilación es `20261222T152441Z-83c1c7de` y la variante es `llm-s1024-c16k-cut3-all-visdef`.

## Capacidades

- Generación de texto conversacional a partir de imágenes y texto (pipeline image-text-to-text).
- Comprensión visual: el codificador de visión procesa imágenes y las integra en la secuencia de entrada.
- Razonamiento multimodal evaluado con MMMU (acc 0.5478 en NPU frente a 0.5667 en float, retención del 96,67%).
- Soporte de prompt conversacional mediante `chat_template.json`.
- Procesamiento de vídeo: el repo incluye `video_preprocessor_config.json`, lo que indica soporte de entrada de vídeo en el preprocesador.
- Ejecución en NPU aries-rb con `transformers-mblt` 0.1.0.

## Casos de uso

- Clasificación y respuesta sobre imágenes en dispositivos embebidos: el modelo se ejecuta en el NPU aries-rb, por lo que encaja en escenarios de borde donde no hay GPU, atendiendo consultas visuales con respuestas cortas dentro de la ventana de 1024 tokens.
- Análisis de documentos escaneados con extracción de texto y preguntas asociadas: el encoder de visión procesa la imagen y el decoder genera la respuesta conversacional; la caché de 16384 tokens permite mantener historial acotado.
- Asistencia visual interactiva con turnos cortos: la ventana de 1024 tokens de entrada limita conversaciones multi-turno, pero es suficiente para diálogos de pocos intercambios sobre una imagen.
- Verificación de calidad de imagen o inspección visual automatizada: se pueden lanzar prompts de clasificación o descripción sobre capturas de cámara en un pipeline de borde.
- Moderación o etiquetado de contenido visual: el modelo genera descripciones y respuestas sobre imágenes, útil como paso previo a filtros automáticos.
- Integración en aplicaciones con `transformers` mediante `AutoModelForImageTextToText` y `AutoProcessor`, usando el runtime de Mobilint para desplegar en el dispositivo aries-rb.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| MMMU | mmmu/mmmu-val-choice-loglikelihood@1 | mmmu/validation/all-847 | 847 | Acc | 0.5478 | 0.5667 | 96,67% |

No se han publicado más resultados de benchmarks en la información disponible. La evaluación compara la versión compilada para NPU con el modelo en precisión float sobre el mismo conjunto y protocolo; la retención del 96,67% indica una pérdida de precisión de 1,89 puntos porcentuales en MMMU.

## Requisitos de hardware

- El modelo está compilado exclusivamente para el NPU Mobilint aries-rb; no está pensado para ejecutarse en GPU convencional con el stack estándar de transformers.
- VRAM estimada: no aplica en GPU; el despliegue es en NPU aries-rb. Los artefactos compilados ocupan aproximadamente 4,14 GB (`decoder.mxq`) y 710,5 MB (`encoder.mxq`), además de `model.safetensors` con 2,5 GB; el repo completo ocupa 52,6 GB.
- GPU recomendadas: no disponible; el destino es el acelerador aries-rb.
- No cabe en consumer GPU con el runtime de Mobilint; para ejecutar el modelo base Qwen3-VL-8B-Instruct en GPU sería necesario el checkpoint original de Qwen, no este repositorio.
- Opciones de despliegue: `transformers` con `transformers-mblt` 0.1.0 (`pip install transformers-mblt`) y `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados para este artefacto.
- Latencia y throughput: no disponibles. El runtime fija batch size 1 y chunk de prefill 256, lo que sugiere un diseño orientado a inferencia de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-aries-rb (este) | 8B nominales; 624.984.064 en metadatos del repo compilado | 1024 entrada / 16384 caché | Apache-2.0 | Hugging Face, runtime Mobilint | Compilado para NPU aries-rb |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en la información | Apache-2.0 | Hugging Face | Modelo base en precisión float; MMMU 0.5667 |
| Mobilint aries-rb (otros modelos compilados) | no disponible | no disponible | según modelo base | Hugging Face (organización mobilint) | Misma plataforma NPU; no se detallan otros modelos en la información |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La ventana de entrada efectiva es de 1024 tokens (`maxSequenceLength`), muy inferior a la del modelo base; prompts largos o imágenes con muchas descripciones se truncarán.
- La compilación impone batch size 1, lo que limita el throughput en producción.
- La cuantización mixta de 4 y 8 bits introduce una pérdida medible: retención del 96,67% en MMMU (0.5478 frente a 0.5667 en float).
- Requiere hardware específico (NPU aries-rb) y el paquete `transformers-mblt`; no es portable a GPU ni a otros runtimes sin recompilación.
- Riesgo de alucinación inherente a los modelos de lenguaje multimodales; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no los detalla.
- Licencia Apache-2.0 heredada del modelo base; el repositorio no concede derechos adicionales. Verificar las condiciones del modelo base para uso comercial.
- El uso de `trust_remote_code=True` implica ejecutar código del repositorio (`proxy_qwen3_vl.py`); revisar su contenido antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-8B-Instruct-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Commit del checkpoint base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-VL-8B-Instruct_CalibrationDataset/tree/8a89267118d8bee20f2740510a16ff93c163b5d6
