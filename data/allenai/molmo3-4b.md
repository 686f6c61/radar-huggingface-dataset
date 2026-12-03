# allenai/Molmo3-4B

## Resumen

Molmo3-4B es un modelo de visión-lenguaje (VLM) completamente abierto desarrollado por el Allen Institute for AI (Ai2), diseñado específicamente para comprensión espacial y 3D, así como para tareas de grounding. Forma parte de la familia Molmo3, que integra percepción geométrica, grounding 2D y 3D, razonamiento espacial y razonamiento encarnado (embodied reasoning) en un único modelo, manteniendo las capacidades generales de imagen, vídeo y multi-imagen de su predecesor Molmo2. La relevancia de este modelo radica en su enfoque hacia la comprensión espacial profunda, un área tradicionalmente infrarepresentada en los VLM de propósito general.

El modelo combina un backbone de lenguaje Qwen3-4B-Instruct-2507 con un codificador visual SigLIP2-so400m-patch14-384, dando lugar a un total de aproximadamente 4.876 millones de parámetros. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y está entrenado exclusivamente con datasets públicos de terceros más nuevos conjuntos de datos que Ai2 planea publicar. Está disponible en una variante de 8B parámetros para aquellos casos que requieran mayor capacidad.

La arquitectura emplea cabezas separadas para pointing y segmentación en lugar de generar coordenadas como texto, lo que permite una salida estructurada de elementos de grounding (puntos, máscaras, cajas 3D) junto con el texto generado. El modelo está orientado principalmente al idioma inglés y se distribuye en formato safetensors con código personalizado que requiere `trust_remote_code` para su ejecución en Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-4B-Instruct-2507 + SigLIP2-so400m-patch14-384) con cabezas de grounding |
| Parámetros totales | 4.876.182.016 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en bfloat16; repo de 29,3 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Molmo3-4B es un modelo multimodal que acopla un modelo de lenguaje Qwen3-4B-Instruct-2507 con un codificador visual SigLIP2-so400m-patch14-384. La innovación arquitectónica principal reside en el uso de cabezas dedicadas para pointing y segmentación, en lugar de emitir coordenadas como texto plano. La generación devuelve, junto con los tokens, una salida estructurada de grounding (`out.grounding`) que el procesador combina con metadatos de preprocesamiento para producir un documento JSON con los elementos de grounding (puntos, máscaras, cajas 3D). Esta separación entre decodificación textual y predicción espacial permite una representación más precisa y estructurada de la información geométrica.

El entrenamiento se realizó sobre datasets públicos de terceros junto con nuevos conjuntos de datos que Ai2 ha anunciado que publicará. El modelo se distribuye con código personalizado (`modeling_molmo3.py`, `processing_molmo3.py`, `configuration_molmo3.py`) que requiere `trust_remote_code=True`. Se ha probado con transformers 5.5.3 y PyTorch 2.11, y hay una implementación nativa en Transformers en desarrollo. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Estimación de propiedades 3D de bajo nivel: campo de visión de la cámara, profundidad métrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding en 2D y 3D: puntos, máscaras de segmentación, puntos con profundidad o normal de superficie, y cajas delimitadoras 3D, todo a partir de expresiones de referencia en lenguaje libre.
- Razonamiento sobre espacio y acciones: pointing de affordances, instrucciones paso a paso fundamentadas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y encarnado.
- Comprensión de imágenes, vídeos y múltiples imágenes: QA, captioning, conteo, pointing y tracking en vídeo.
- Generación de texto conversacional multimodal con salida estructurada de grounding.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque las capacidades de instrucciones paso a paso y trayectorias sugieren aplicabilidad en entornos encarnados.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Robótica y manipulación encarnada: el modelo puede generar instrucciones paso a paso fundamentadas en puntos y direcciones de movimiento (DoPoints), lo que permite a un robot seguir secuencias de acciones espacialmente ancladas a partir de una imagen del entorno.
- Anotación automática de datasets 3D: gracias a su capacidad de estimar profundidad métrica, normales de superficie y puntos correspondientes entre vistas, puede emplearse para pre-etiquetar datos de entrenamiento en pipelines de visión por computador.
- Realidad aumentada y reconstrucción 3D: la estimación de campo de visión de cámara y puntos correspondientes entre vistas facilita la calibración y el registro de imágenes en aplicaciones de AR y fotogrametría.
- Segmentación guiada por lenguaje: la generación de máscaras de segmentación a partir de expresiones de referencia en lenguaje libre permite interfaces de edición de imagen donde el usuario describe el objeto a aislar.
- Detección y grounding 3D en conducción autónoma o vigilancia: la predicción de cajas delimitadoras 3D a partir de expresiones de referencia permite localizar objetos en el espacio tridimensional en entornos industriales o de movilidad.
- Análisis de vídeo con tracking: el modelo puede realizar pointing y tracking de objetos en vídeo, útil para monitorización, análisis deportivo o seguimiento de inventario.
- Asistentes de accesibilidad visual: la combinación de QA sobre imágenes, conteo y descripción permite construir asistentes que respondan preguntas espaciales sobre el entorno del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 29,3 GB en bfloat16. Para inferencia en bfloat16 se requieren aproximadamente 10-12 GB de VRAM solo para los pesos (4.876 millones de parámetros × 2 bytes), más el overhead del codificador visual y las activaciones. Con cuantización a 8 bits podría reducirse a unos 6-7 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM para bfloat16. Una RTX 4090 (24 GB) sería suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más de VRAM (RTX 4080, 4090, 5080, etc.) en bfloat16. En GPUs de 8-12 GB requeriría cuantización, no disponible oficialmente.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (probado con transformers 5.5.3 y PyTorch 2.11). Existe un repositorio específico para vLLM (`allenai/molmo3-vllm`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidades espaciales/3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B | 4,88B | No disponible | Grounding 2D/3D, profundidad, normales, cajas 3D | Apache 2.0 | Hugging Face |
| Molmo3-8B | No disponible | No disponible | Mismas capacidades que 4B | Apache 2.0 | Hugging Face |
| Molmo2 | No disponible | No disponible | Grounding 2D, vídeo, multi-imagen (sin 3D) | No disponible | Hugging Face |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, especialmente en estimaciones métricas de profundidad y coordenadas 3D.
- La estimación de propiedades 3D (profundidad métrica, normales, campo de visión) puede tener errores acumulativos en escenas complejas o con oclusiones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; debe revisarse en entornos de producción.
- La implementación nativa en Transformers está en progreso; la versión actual depende de código personalizado y versiones específicas de transformers (>=5.2) y PyTorch.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento ni sobre el número de tokens utilizados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y Ai2 no ofrece soporte oficial para producción.
- El tamaño del repo (29,3 GB) y los requisitos de VRAM pueden ser prohibitivos para entornos con recursos limitados.
- No se dispone de información sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/Molmo3-4B
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Código: https://github.com/allenai/molmo3
- Repositorio vLLM: https://github.com/allenai/molmo3-vllm
- Demo (Ai2 Playground): https://playground.allenai.org/?model=molmo3-8b
- Colección Molmo3 en Hugging Face: https://huggingface.co/collections/allenai/molmo3
- Modelo Molmo3-8B: https://huggingface.co/allenai/Molmo3-8B
- Colección Molmo2: https://huggingface.co/collections/allenai/molmo2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
