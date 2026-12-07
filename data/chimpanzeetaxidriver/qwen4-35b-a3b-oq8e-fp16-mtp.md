# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-mtp es una cuantización mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.038B parámetros lógicos en el componente de lenguaje, 0.447B en el codificador visual y 0.859B en la cabeza MTP (multi-token prediction), lo que da un total de 56.823B parámetros contables en el checkpoint (incluyendo la tabla de embeddings N-gram de 20.480B). El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales de imagen y texto.

La particularidad de esta publicación es el esquema de cuantización mixta aplicado con la herramienta oQ de oMLX v0.8.5, que combina bloques afines de 8 bits (grupos de 128 y 64), una tabla N-gram cuantizada a 8 bits con grupo 32, y pequeñas porciones en FP16 y FP32 (0.023B y 0.447B respectivamente). El resultado es un peso efectivo medio de 8.862 bits por peso para el checkpoint completo, o 8.784 bits excluyendo la tabla de embeddings N-gram. El repositorio ocupa 63.0 GB y está empaquetado en formato MLX safetensors, orientado a ejecución en hardware Apple Silicon.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 35B parámetros activos con calidad cercana a FP16 en equipos con memoria unificada de gama alta, manteniendo la cabeza MTP para decodificación especulativa y el codificador visual intacto. La licencia Apache 2.0 facilita su uso comercial, aunque el requisito de Trust Remote Code introduce una consideración de seguridad importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabeza MTP y embeddings N-gram |
| Parametros totales | 56.823.261.843 (35.038B lenguaje + 20.480B N-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, N-gram affine 8-bit grupo 32, FP16, FP32; media efectiva 8.862 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 63.0 GB en repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atención transformer estándar, complementada por una cabeza de predicción multi-token (MTP) que permite decodificación especulativa y acelera la generación autoregresiva. El componente de lenguaje concentra 35.038B parámetros lógicos, mientras que el codificador visual aporta 0.447B parámetros para el procesamiento image-text-to-text. La tabla de embeddings N-gram suma 20.480B parámetros adicionales, lo que eleva el total del checkpoint a 56.823B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La cuantización aplicada con oMLX v0.8.5 distribuye los pesos en varios formatos: el 60.779% de los pesos lógicos (34.537B) usa affine 8-bit con grupo 64 a 8.50 bits/peso efectivos; el 36.042% (20.480B, la tabla N-gram) usa affine 8-bit con grupo 32 a 9.00 bits/peso; el 2.351% (1.336B) usa affine 8-bit con grupo 128 a 8.25 bits/peso; el 0.786% (0.447B, visión) permanece en FP32; y el 0.041% (0.023B) en FP16. Esta distribución preserva la precisión del codificador visual y de componentes sensibles mientras comprime agresivamente las capas de lenguaje y la tabla N-gram.

## Capacidades

- Generación de texto y razonamiento multi-turno en el componente de lenguaje del modelo base.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto y genera respuestas textuales.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint (0.859B parámetros).
- Capacidades de código y matemáticas heredadas del modelo base Qwen4 (no verificadas en la información disponible).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado en la model card).
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX safetensors y el tamaño de 63.0 GB permiten ejecutar el modelo en Macs con memoria unificada de 64 GB o superior, usando el runtime MLX nativo de Apple.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales para extraer información estructurada.
- Prototipado de asistentes multimodales: la licencia Apache 2.0 y la disponibilidad en safetensors MLX facilitan integrar el modelo en cuadernos de experimentación y demos internas sin coste de licencia.
- Evaluación de cuantización mixta: sirve como referencia para comparar la calidad de un checkpoint a 8.862 bits/peso frente al modelo base en FP16, útil para investigadores que estudian el impacto de la cuantización en modelos MoE.
- Generación acelerada con MTP: la cabeza de predicción multi-token permite implementar decodificación especulativa en pipelines de generación de texto largo, reduciendo el número de pasos autoregresivos.
- Investigación sobre embeddings N-gram: la tabla N-gram de 20.480B parámetros cuantizada a 8 bits con grupo 32 es un objeto de estudio para quienes analizan arquitecturas con memorización léxica explícita.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, los datos no salen del equipo, lo que encaja en flujos con información sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 58.624 GiB (62.947 GB) en almacenamiento; para inferencia se necesita memoria unificada suficiente para los pesos más el KV cache y activaciones, por lo que se recomienda un mínimo de 64 GB y preferiblemente 96 GB o más.
- Hardware objetivo: Apple Silicon con memoria unificada (series M2 Ultra, M3 Max/Ultra, M4 Max/Ultra), dado que el formato es MLX safetensors.
- GPU NVIDIA: no es el formato nativo; requeriría conversión a otro runtime, no soportada directamente por este checkpoint.
- Cabe en GPU de consumo: no en GPUs consumer de 24 GB (RTX 4090) por el tamaño del checkpoint; sí en configuraciones Apple con memoria unificada alta.
- Opciones de despliegue: runtime MLX (librería mlx), con Trust Remote Code activado obligatoriamente para el tokenizador y el renderizado de chat.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-mtp (este) | 56.823B totales (35.038B lenguaje) | no disponible | safetensors MLX, 8.862 bits/peso | Apache 2.0 | Cuantización mixta con MTP y visión en FP32 |
| Qwen/Qwen4-35B-A3B (base) | 35B lenguaje (A3B) | no disponible | safetensors FP16/BF16 | Apache 2.0 | Modelo original sin cuantizar; mayor huella de memoria |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas comparables en la información |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio; auditar el código antes de cargarlo en producción.
- Es una cuantización de terceros (usuario chimpanzeetaxidriver), no una publicación oficial de Qwen; la calidad puede diferir del modelo base.
- La cuantización a 8.862 bits/peso introduce pérdida de precisión respecto a FP16, especialmente en la tabla N-gram (9.00 bits/peso) y en las capas de lenguaje (8.50 bits/peso).
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de esta cuantización.
- Idiomas soportados no documentados en la model card; no asumir cobertura multilingüe sin verificación.
- Longitud de contexto no documentada en la información disponible.
- Compatibilidad limitada al ecosistema MLX; no es directamente utilizable en vLLM, TGI o llama.cpp sin conversión.
- Solo 289 descargas y 1 like en el momento de la consulta: baja validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el código de tokenizador incluido recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
