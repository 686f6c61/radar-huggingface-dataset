# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral AI, realizada por el usuario hletrd. Se trata de una variante "uncensored" (abliterated) del modelo base, orientada a eliminar las capas de rechazo del modelo original y a permitir su ejecución en hardware Apple Silicon mediante la librería MLX. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La nomenclatura del modelo sugiere una arquitectura Mixture of Experts (MoE) con 95B parámetros totales y aproximadamente 7B parámetros activos por token, aunque estos datos no están verificados en la información disponible. El repositorio ocupa 48,2 GB, coherente con un modelo de esa escala cuantizado agresivamente a 3 bits, y cuenta con acceso restringido sujeto a la licencia Mistral-5-ecosystem-open-weight-license.

El interés de esta ficha radica en que combina tres elementos habitualmente incompatibles: escala MoE de gran tamaño, cuantización extrema para hardware de consumo Apple y una modificación de seguridad que altera el comportamiento de rechazo. Su carácter de preview y su escaso historial de uso (104 descargas, 0 likes, 12 días desde su publicación) lo convierten en un modelo a evaluar con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con componentes multimodales, según nomenclatura y pipeline image-text-to-text (no verificada) |
| Parametros totales | 95B según nomenclatura (recuento no verificado) |
| Parametros activos | ~7B según nomenclatura (recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (acceso restringido, requires aceptar condiciones) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura más allá del tag `mistral_large5` y la nomenclatura `95B-A7B`, que apunta a un modelo de mezcla de expertos con 95 mil millones de parámetros totales y aproximadamente 7 mil millones activos por token. El pipeline `image-text-to-text` indica que el modelo base incorpora un codificador de visión y es capaz de procesar imágenes junto con texto, lo que lo sitúa en la categoría de modelos multimodales. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas.

La peculiaridad de esta variante es doble. En primer lugar, ha sido cuantizada a 3 bits en el formato MLX de Apple, lo que reduce drásticamente la huella de memoria respecto al modelo en precisión completa. En segundo lugar, ha sido sometida a un proceso de abliteration para eliminar el comportamiento de rechazo, una técnica que modifica los pesos en la dirección que activa las respuestas negativas del modelo. El autor no documenta el método de abliteration ni el impacto en el rendimiento. Se trata además de una versión preview del modelo base, lo que implica que el modelo de referencia aún no se ha estabilizado.

## Capacidades

- Generación de texto y razonamiento general, con capacidad multimodal de visión por el pipeline image-text-to-text.
- Procesamiento de entradas de imagen y texto combinadas (image-text-to-text).
- Comportamiento sin filtraciones ni rechazos (uncensored/abliterated), lo que permite respuestas a peticiones que el modelo original rechazaría.
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles; no se especifican idiomas soportados.
- Modo de pensamiento (thinking): no disponible en la información.

## Casos de uso

- **Investigación en seguridad de IA**: evaluar hasta qué punto la abliteration elimina el comportamiento de rechazo y qué coste tiene en capacidad de razonamiento, usando el modelo como caso de estudio reproducible.
- **Desarrollo local en Apple Silicon**: dado que la cuantización MLX de 3 bits reduce la huella a unos 48 GB de repositorio, permite ejecutar un MoE de escala grande en Mac con memoria unificada amplia (por ejemplo, Mac Studio o MacBook Pro de gama alta) mediante la librería MLX sin GPU dedicada.
- **Prototipado de aplicaciones multimodales**: el pipeline image-text-to-text permite alimentar el modelo con pares imagen-texto para experimentar con cuestiones sobre imágenes, aunque sin garantías de calidad al ser una cuantización extrema de un preview.
- **Generación de contenido creativo sin restricciones**: el carácter uncensored lo orienta a tareas de escritura libre donde el modelo base podría rechazar peticiones, siempre que el uso cumpla la licencia y la legislación aplicable.
- **Evaluación de cuantizaciones agresivas**: como referencia para medir la degradación de calidad al pasar un MoE de 95B a 3 bits con MLX frente a otras cuantizaciones (4, 8 bits) o formatos (GGUF).
- **Estudio de la disociación seguridad-capacidad**: comparar este modelo frente a su base para cuantificar qué tareas concretas empeoran tras la abliteration (por ejemplo, código, matemáticas o razonamiento lógico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 48,2 GB, por lo que la inferencia requiere del orden de 48-50 GB de memoria unificada o VRAM para cargar los pesos remapeados en MLX a 3 bits, más overhead de contexto y KV cache.
- **GPU recomendadas**: hardware Apple Silicon con memoria unificada amplia (Mac Studio M2/M3 Ultra con 96 GB o más; MacBook Pro M3/M4 Max con 64 GB o más), ya que MLX está diseñado para Apple Silicon. No es compatible por defecto con GPU NVIDIA/AMD sin conversiones adicionales.
- **¿Cabe en consumer GPU?** En GPU de consumo convencional con 24 GB (RTX 4090) no cabe en el formato MLX. En Apple Silicon de gama alta con 64-96 GB unificados es viable con margen limitado.
- **Opciones de despliegue**: MLX (librería nativa Apple), mlx-lm para texto, y pipelines de MLX para vision-lenguaje. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible, dado el formato MLX.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit (este) | 95B (7B activos, no verificado) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, acceso restringido, 104 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B (7B activos, no verificado) | no disponible | Mistral (según modelo base) | Hugging Face, acceso restringido |
| Cuantizaciones MLX 4-bit y 8-bit del mismo modelo | 95B (7B activos) | no disponible | misma | no disponibles en la información proporcionada |

No se dispone de modelos comparables alternativos con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- **Estado preview**: es una versión preview del modelo base, con 12 días de antigüedad y solo 104 descargas, por lo que no hay evidencia comunitaria sobre su estabilidad.
- **Cuantización extrema a 3 bits**: la pérdida de precisión respecto a un modelo de 95B en FP16 o BF16 puede ser significativa, especialmente en tareas de razonamiento, matemáticas y código, aunque no se han publicado benchmarks que cuantifiquen la degradación.
- **Abliteration**: la eliminación del comportamiento de rechazo puede degradar el rendimiento en tareas benignas y aumenta el riesgo de generar contenido dañino, sensible o ilegal. No hay auditorías publicadas.
- **Acceso restringido**: requiere aceptar las condiciones de la licencia `mistral-5-ecosystem-open-weight-license` en Hugging Face antes de descargar.
- **Licencia**: `mistral-5-ecosystem-open-weight-license` con condiciones de acceso restringido; es imprescindible revisar los términos para uso comercial y redistribución.
- **Formato propietario Apple**: MLX solo funciona en Apple Silicon; no es portable a CUDA sin conversión y las herramientas comunes (vLLM, Ollama) no lo soportan directamente.
- **Idiomas y contexto desconocidos**: no se documentan idiomas soportados ni longitud de contexto máxima, lo que impide planificar aplicaciones multi-turno o multilingües con garantías.
- **Sesgos**: no hay evaluación de sesgos publicada; la abliteration puede agravar sesgos y la cuantización puede amplificar artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en tags)
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
