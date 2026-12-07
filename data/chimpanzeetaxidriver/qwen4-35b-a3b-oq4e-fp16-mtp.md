# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-mtp es una cuantización mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chimpanzeetaxidriver. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros lógicos en el módulo de lenguaje y una tabla de embeddings N-gram de 20.480 millones de parámetros adicionales, lo que eleva el total del checkpoint a 56.823 millones de parámetros. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

La relevancia de esta publicación es práctica: reduce un checkpoint multimodal de gran tamaño a 33,6 GiB mediante cuantización mixta de precisión (oQ, oMLX v0.8.5), con un promedio efectivo de 5,084 bits por peso. Esto permite ejecutar el modelo en hardware Apple Silicon con memoria unificada relativamente modesta, algo inviable con los pesos originales en FP16. La mayor parte de los pesos del transformer se almacena en 4 bits afín (grupo 64), mientras que las capas sensibles se mantienen en 6, 8 o 16 bits.

El modelo está pensado para inferencia local en macOS mediante la librería MLX y requiere Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el autor no documenta idiomas soportados ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabecera MTP y embeddings N-gram |
| Parámetros totales | 56.823.261.843 (35.038B en el modelo de lenguaje, 20.480B en embeddings N-gram, 0.859B en cabecera MTP, 0.447B en visión) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: 4 bits afín grupo 64, 6 bits afín grupo 64, 8 bits afín grupos 64 y 128, FP16, FP32; N-gram en 4 bits afín grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos (MoE), según la etiqueta qwen4_moe del repositorio. La publicación añade dos componentes destacables: una cabecera MTP (multi-token prediction) de 0,859B parámetros, que permite decodificación especulativa y predicción de varios tokens por paso, y una tabla de embeddings N-gram de 20.480B parámetros cuantizada a 4 bits, que probablemente actúa como memoria asociativa para recuperación de secuencias frecuentes. El módulo de visión ocupa 0,447B parámetros en FP32 y habilita la entrada de imágenes.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó con oQ (oMLX v0.8.5), que asigna precisión según la sensibilidad de cada tensor: el 58,1% de los pesos lógicos quedan en 4 bits, el 36,0% en la tabla N-gram a 4 bits, y el resto se distribuye en 6 y 8 bits para preservar calidad. El resultado es un checkpoint de 36,1 GB en disco y 33,6 GiB en memoria.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que permite describir imágenes, responder preguntas sobre ellas y extraer información visual.
- Predicción multi-token mediante la cabecera MTP, que acelera la decodificación en inferencia.
- Recuperación de secuencias mediante la tabla de embeddings N-gram, orientada a contextos con patrones repetitivos.
- Ejecución local en Apple Silicon mediante MLX.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede procesar capturas de pantalla, fotografías o diagramas junto a preguntas en texto, ejecutándose íntegramente en un Mac con memoria unificada gracias a sus 33,6 GiB de pesos cuantizados.
- Análisis de documentos escaneados: combinando el módulo de visión con la generación de texto, se puede extraer y resumir información de facturas, formularios o informes en un flujo local sin enviar datos a la nube.
- Prototipado de aplicaciones de visión-lenguaje: investigadores pueden validar pipelines image-text-to-text en hardware de consumo antes de escalar a GPUs de datacenter, usando MLX como backend.
- Generación de descripciones y etiquetado de imágenes a escala: la tabla N-gram y la decodificación MTP reducen el coste por token en tareas repetitivas de captioning o clasificación visual.
- Experimentación con cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de distintas precisiones (4, 6, 8 bits) en la calidad de un MoE multimodal, comparando contra los pesos originales.
- Inferencia offline en entornos con requisitos de privacidad: al no requerir conexión, encaja en escenarios sanitarios, legales o industriales donde las imágenes no pueden salir del dispositivo.
- Evaluación de decodificación especulativa: la cabecera MTP permite medir ganancias de throughput frente a decodificación autoregresiva estándar en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 33,6 GiB solo para los pesos; con caché KV y overhead de runtime, se recomienda al menos 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 64 GB o más (M2 Ultra, M3 Max, M4 Max); el modelo usa MLX, por lo que no está orientado a GPUs NVIDIA.
- ¿Cabe en GPU de consumo? En equipos Apple con 48-64 GB de memoria unificada sí; en GPUs discretas de consumo (RTX 4090 con 24 GB) no cabe sin cuantización adicional, y además el formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: MLX (librería declarada), con soporte de Trust Remote Code obligatorio para tokenizador y chat template. vLLM, llama.cpp, Ollama y TGI no están confirmados para este checkpoint.
- Latencia y throughput: no disponibles. La cabecera MTP y la tabla N-gram están diseñadas para mejorar la velocidad de decodificación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-mtp (este) | 56,8B totales (35,0B LM) | no disponible | Apache 2.0 | safetensors MLX | Hugging Face, 145 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B LM (MoE) | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | safetensors MLX | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica un riesgo de seguridad si no se audita antes de cargar.
- Solo compatible con MLX: no se puede usar directamente en entornos CUDA, vLLM o llama.cpp sin conversión.
- La cuantización a 4 bits en la mayor parte de los pesos puede degradar la calidad frente al modelo base en tareas sensibles, especialmente razonamiento complejo y matemáticas.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de alucinación; se desconoce el comportamiento real fuera del inglés.
- El autor es un particular (chimpanzeetaxidriver), no el equipo oficial de Qwen; no hay garantías de mantenimiento ni soporte.
- Con 0 likes y 145 descargas, la validación comunitaria es mínima; conviene verificar la integridad del checkpoint antes de usarlo en producción.
- La licencia Apache 2.0 del checkpoint no exime de cumplir las condiciones del modelo base Qwen4-35B-A3B, que deben revisarse por separado.
- El tamaño de 33,6 GiB limita el despliegue a equipos con memoria unificada alta; no es apto para portátiles con 16 o 32 GB.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
