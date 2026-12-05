# Level5Tech/clef-FP8

## Resumen

clef-FP8 es una compilación cuantizada en FP8 (W8A8) del modelo Clef de Cloudflare, un modelo multimodal de 27.000 millones de parámetros (27,36 B reales según safetensors) orientado a tareas de decisión y conversación sobre entradas de imagen y texto. La cuantización la ha realizado Level5Tech con la herramienta llm-compressor y está optimizada para su despliegue en vLLM. No se trata de un lanzamiento oficial de Cloudflare, sino de un artefacto de investigación asociado al artículo «The Noise Floor of a Quantization Comparison» de Aleks Blagojevich y Trevor Sunderland.

El modelo hereda la arquitectura del base (etiquetada como `qwen3_5` en los metadatos de Hugging Face), que combina atención con compuertas tipo Gated DeltaNet y un torre de visión, y conserva en BF16 componentes sensibles a la cuantización: la cabeza de esquema conjunto (joint schema head), el vision tower, las normas y las proyecciones de compuerta del Gated DeltaNet. Solo las capas lineales principales se han cuantizado a FP8, lo que reduce el peso del repositorio a 30,7 GB frente a los aproximadamente 54 GB que ocuparía el modelo en BF16.

Su relevancia es doble: por un lado, ofrece una vía práctica de desplegar un modelo multimodal de 27 B con requisitos de VRAM notablemente menores; por otro, sirve como referencia metodológica para medir el impacto real de la cuantización de 8 y 4 bits en modelos de decisión, con recetas y salidas por registro publicadas en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención Gated DeltaNet (etiqueta `qwen3_5`), torre de visión y cabeza de esquema conjunto |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (capas lineales); BF16 en vision tower, normas, Gated DeltaNet y joint schema head |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base Cloudflare/clef) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

Clef es un modelo multimodal de tipo image-text-to-text con 27,36 B de parámetros. Los metadatos lo etiquetan como `qwen3_5`, lo que sugiere una arquitectura derivada de la familia Qwen 3.5, con capas de atención híbrida que incluyen Gated DeltaNet (una variante de atención lineal con compuertas) junto con atención estándar, más un codificador visual para procesar imágenes. La model card del build cuantizado no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

La contribución técnica de esta ficha no es el entrenamiento, sino la cuantización: Level5Tech aplica FP8 W8A8 mediante llm-compressor, manteniendo en BF16 las partes más sensibles (torre de visión, normas, proyecciones de compuerta del Gated DeltaNet y la cabeza de esquema conjunto). Las recetas exactas de cuantización están publicadas en el repositorio de GitHub del proyecto. El artículo asociado (arXiv:2611.15671) estudia el «ruido de fondo» de las comparaciones de cuantización, midiendo la deriva introducida por el motor de inferencia, los reinicios, el tamaño de batch y las variaciones de kernel frente a los efectos reales de 8 y 4 bits en dos modelos de decisión.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat.
- Procesamiento conjunto de imagen y texto (image-text-to-text): descripción, razonamiento sobre imágenes y respuestas condicionadas por contenido visual.
- Modelo orientado a decisión (decision-model): diseñado para tareas de clasificación, selección de acciones o salidas estructuradas mediante la cabeza de esquema conjunto.
- Razonamiento multi-paso y agentes: la preservación de la joint schema head en BF16 sugiere soporte para salidas con esquema estructurado, útil en pipelines de agentes.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en producción con VRAM reducida: al ocupar unos 30,7 GB en FP8, el modelo cabe en una sola GPU de 40 GB (A100 40GB, L40S) o en dos GPUs de 24 GB, lo que abarata el coste por instancia frente al BF16.
- Clasificación y enrutamiento de documentos con imagen: la cabeza de esquema conjunto permite obtener etiquetas estructuradas a partir de capturas, formularios o tickets, integrándose en pipelines de extracción de datos.
- Atención al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta imágenes (capturas de error, fotos de producto) y el modelo responde en contexto.
- Evaluación comparativa de cuantizaciones: investigadores pueden reproducir los experimentos del paper usando las recetas publicadas y las salidas por registro del repositorio, midiendo la deriva del motor frente al efecto de la cuantización.
- Servicio de inferencia en vLLM: al estar construido con llm-compressor y formato compressed-tensors, se integra directamente en despliegues vLLM con kernels FP8 en GPUs Hopper o Ada.
- Prototipado de agentes visuales: la combinación de visión y salida estructurada permite construir agentes que interpretan pantallas o documentos y emiten acciones en formato de esquema.
- Investigación sobre robustez de cuantización: el modelo sirve como caso de estudio de cómo afecta FP8 a un modelo de decisión multimodal, con métricas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las mediciones, recetas y salidas por registro del repositorio de GitHub del proyecto y al artículo arXiv:2611.15671, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 31 GB solo para pesos en FP8; con caché KV y overhead de runtime, se recomienda al menos 40 GB para contexto moderado.
- GPU recomendadas: NVIDIA H100, H200 o L40S para kernels FP8 nativos; A100 80GB como alternativa (soporte FP8 limitado en Ampere, se ejecutaría con conversión a BF16 o kernels emulados).
- Consumer GPU: no cabe en una RTX 4090 (24 GB) en FP8 sin offloading o paralelismo entre dos GPUs; dos RTX 4090 con tensor parallelism podrían alojarlo, aunque el rendimiento FP8 no está optimizado en Ada para este tamaño.
- Opciones de despliegue: vLLM (recomendado por el autor, con compressed-tensors), transformers con aceleración, TGI si soporta compressed-tensors; llama.cpp y Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-FP8 (este) | 27,36 B | no disponible | imagen + texto | Apache-2.0 | Hugging Face, 130 descargas |
| Cloudflare/clef (base) | 27,36 B | no disponible | imagen + texto | Apache-2.0 | Hugging Face |
| Otras compilaciones FP8 del mismo modelo (colección Level5Tech) | 27,36 B | no disponible | imagen + texto | Apache-2.0 | Hugging Face (colección) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Cloudflare: los pesos han sido modificados por cuantización, como indica el NOTICE incluido.
- La cuantización FP8 puede introducir degradación en tareas sensibles a precisión; el paper asociado mide esta deriva, pero no se ofrecen cifras en la información disponible.
- Sesgos conocidos: no disponibles; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento, no documentados en esta ficha.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de fidelidad para esta compilación.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Longitud de contexto: no disponible; planificar el dimensionamiento de la caché KV es complicado sin este dato.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el LICENSE y el NOTICE de modificación.
- Compatibilidad: el formato compressed-tensors está pensado para vLLM; otros runtimes pueden requerir conversión.
- El artículo asociado tiene fecha de 2026 y el repositorio se creó en noviembre de 2026; verificar la vigencia de las recetas y resultados antes de reproducir experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Level5Tech/clef-FP8
- Modelo base: https://huggingface.co/Cloudflare/clef
- Artículo (arXiv): https://arxiv.org/abs/2611.15671
- Repositorio de benchmarks y recetas: https://github.com/Level5Tech/clef-quant-bench
- Colección con las seis compilaciones: https://huggingface.co/collections/Level5Tech/the-noise-floor-of-a-quantization-comparison-6afd62e8288cc5e14becefaf
- Release archivada (Zenodo): https://doi.org/10.5281/zenodo.24184497
