# 1bit-MONSTER/Zamba2-VL-7B-GGUF

## Resumen

Zamba2-VL-7B-GGUF es la conversión a formato GGUF del modelo multimodal Zamba2-VL-7B desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. Combina un modelo de lenguaje Zamba2 (arquitectura híbrida Mamba2-transformer) con una torre de visión basada en Qwen2.5-VL, lo que permite procesar tanto texto como imágenes en un único modelo de aproximadamente 11.000 millones de parámetros totales. El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 y la torre de visión en F16.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue en formato GGUF para un modelo que originalmente se distribuye en safetensors, lo que facilita su ejecución en entornos con llama.cpp y motores compatibles. La conversión es propia del autor e incluye una plantilla de chat que replica el comportamiento de Zyphra para la inserción de imágenes. La licencia Apache 2.0 se hereda del modelo base.

No obstante, la model card documenta limitaciones importantes en el motor propietario del autor: en la versión 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error de cómputo por un nodo de copia de estado no soportado), y las peticiones con imágenes abortan en la torre de visión en esa misma GPU. El texto funciona sin problemas y las imágenes funcionan en la ruta de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2-transformer (Zamba2) con torre de visión Qwen2.5-VL |
| Parametros totales | 10.977.109.328 (aprox. 11B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0 y mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Zamba2-VL-7B de Zyphra emplea una arquitectura híbrida que combina capas Mamba2 (modelos de espacio de estados) con capas de atención transformer, un diseño orientado a reducir el coste computacional en secuencias largas manteniendo la capacidad de atención global. Sobre el modelo de lenguaje se acopla una torre de visión derivada de Qwen2.5-VL, que proyecta las representaciones visuales al espacio de embeddings del modelo lingüístico.

La model card de esta conversión no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La información disponible se limita al proceso de conversión: el autor desarrolló su propio convertidor (referenciado en los PRs #16 y #17 de su fork de llama.cpp) e incluyó una plantilla de chat que coloca las imágenes de la misma forma que el modelo original de Zyphra. La validación reportada compara los embeddings de visión contra transformers, con una similitud coseno por token de 0,99989 en CPU y 0,99944 en Vulkan.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes: descripción de contenido visual, incluyendo formas, colores y texto presente en la imagen.
- Procesamiento conjunto de texto e imagen en una sola petición mediante la plantilla de chat integrada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Descripción automática de imágenes: el modelo puede recibir una imagen y generar una descripción textual detallada, como demuestra la validación con una imagen sintética que contiene formas geométricas y texto. Adecuado para tareas de alt-text o catalogación.
- Extracción de texto en imágenes (OCR descriptivo): la validación muestra que el modelo lee y transcribe texto presente en la imagen ("HELLO 42"), lo que permite usarlo en pipelines de digitalización de documentos o capturas.
- Asistentes conversacionales multimodales: gracias a la plantilla de chat integrada y al soporte multi-turno, puede emplearse en interfaces donde el usuario adjunta imágenes y formula preguntas de seguimiento.
- Prototipado e investigación en arquitecturas híbridas: al estar en GGUF, permite a investigadores experimentar con un modelo Mamba2-transformer multimodal en hardware de consumo sin necesidad de infraestructura de servidores.
- Despliegue en CPU para tareas con imágenes: dado que la ruta de CPU funciona correctamente para visión según la model card, es viable en entornos sin GPU dedicada para procesamiento por lotes de imágenes.
- Evaluación comparativa de conversiones GGUF: útil para desarrolladores que necesitan medir la fidelidad de la cuantización Q8_0 frente al modelo original en safetensors, con métricas de similitud de embeddings ya reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación de la conversión: similitud coseno por token de 0,99989 (CPU) y 0,99944 (Vulkan) en los embeddings de visión frente a transformers, y una prueba cualitativa de descripción de una imagen sintética.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13,0 GB; el fichero de lenguaje en Q8_0 ronda los 11-12 GB y la torre de visión F16 añade aproximadamente 1 GB. Se necesita al menos 13-14 GB de memoria para cargar ambos ficheros.
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para la ruta GPU. La GPU HRX del motor 1bit OS v2026.49-rc1 no es compatible con esta arquitectura.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 3090). En tarjetas de 12 GB no cabe la cuantización Q8_0 completa con la torre de visión.
- Opciones de despliegue: motor 1bit (`1bit serve`), llama.cpp (fork del autor) con `--jinja` para usar la plantilla de chat embebida. Otras opciones como vLLM, Ollama o TGI no están documentadas para esta conversión.
- Latencia y throughput: no disponible. La model card no reporta mediciones de velocidad; solo indica que `llama-bench` se ejecuta correctamente en la GPU HRX pese al error de cómputo en peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Zamba2-VL-7B-GGUF (este) | ~11B | no disponible | Sí (Qwen2.5-VL) | Apache 2.0 | GGUF |
| Zyphra/Zamba2-VL-7B (base) | ~11B | no disponible | Sí (Qwen2.5-VL) | Apache 2.0 | safetensors |
| Qwen2.5-VL-7B | ~8B | no disponible | Sí | Apache 2.0 | safetensors, GGUF |

La comparación con otros modelos multimodales de tamaño similar no puede completarse con datos de rendimiento porque no se han publicado benchmarks en la información disponible. La diferencia principal frente al modelo base es el formato de pesos (GGUF frente a safetensors) y la inclusión de una plantilla de chat compatible con llama.cpp.

## Limitaciones y advertencias

- En 1bit OS v2026.49-rc1, la GPU HRX no puede servir esta arquitectura: todas las peticiones devuelven "Compute error" por un nodo de copia de estado no soportado (engine#3491). El problema se midió el 2026-11-27 sobre ficheros Zamba2-2.7B/7B-Instruct.
- Las peticiones con imágenes abortan en la torre de visión en la GPU HRX (engine#3549). Las imágenes solo funcionan en la ruta de CPU (`--device cpu`).
- La cuantización Q8_0 introduce una pérdida mínima pero no nula respecto al modelo original; la similitud coseno reportada es de 0,99989 en CPU.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de Zyphra/Zamba2-VL-7B.
- El repositorio tiene 0 likes y 1200 descargas, lo que sugiere una validación comunitaria limitada.
- La conversión es obra de un tercero (1bit-MONSTER) y no está respaldada oficialmente por Zyphra.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-7B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp del autor: https://github.com/1bit-MONSTER/llama.cpp
- PR del convertidor: https://github.com/1bit-MONSTER/llama.cpp/pull/16
- PR del convertidor: https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue del error de cómputo en GPU HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue del fallo de visión en GPU HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- PR de corrección del nodo de copia de estado: https://github.com/1bit-MONSTER/llama.cpp/pull/510
