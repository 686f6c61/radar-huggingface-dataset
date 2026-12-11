# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5e-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-fp16-ngram-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente chimpanzeetaxidriver. Se trata de una conversion al formato MLX (Apple Silicon) mediante la herramienta oQ de oMLX v0.8.6rc1, que combina precisiones de 5, 6 y 8 bits con pesos en FP16 y FP32 para reducir el peso del checkpoint manteniendo la calidad en las capas sensibles. El modelo base es un MoE multimodal de tipo image-text-to-text, y esta version conserva intactas la tabla de embeddings n-gram (PLE) y las cabezas MTP actualizadas de Qwen4.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion poco habitual (precision mixta con preservacion de la tabla n-gram en FP16), y por otro advierte de que el checkpoint requiere Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio. El checkpoint completo ocupa 68,4 GB en disco, con un promedio efectivo de 9,623 bits por peso, aunque el modelo de lenguaje por si solo se queda en unos 25 GB.

El modelo tiene 56.823 millones de parametros totales segun los safetensors, de los cuales 35.038 millones corresponden al modelo de lenguaje, 20.480 millones a la tabla de embeddings n-gram, 447 millones al codificador visual y 859 millones a la cabeza MTP. No se dispone de informacion sobre longitud de contexto, idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con cabezas MTP y embeddings n-gram; pesos en formato MLX |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 68,4 GB de repositorio |
| Bits efectivos por peso | 6,029 excluyendo la tabla n-gram; 9,623 en el checkpoint completo |
| Tamano del modelo de lenguaje | 35.038B parametros logicos, 24.993 GB |
| Tamano de la tabla n-gram | 20.480B parametros logicos, 40.961 GB (FP16) |
| Vision | 0.447B parametros, 1.786 GB (FP32) |
| Cabeza MTP | 0.859B parametros, 0.611 GB |
| Requiere Trust Remote Code | Si |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto y salida texto. Esta cuantizacion anade dos elementos propios de la familia Qwen4: las cabezas MTP (multi-token prediction), que permiten decodificacion especulativa interna, y una tabla de embeddings n-gram (PLE) de gran tamano que se mantiene en FP16 en lugar de cuantizarse, presumiblemente porque su cuantizacion degradaria de forma desproporcionada la calidad. La tabla n-gram representa el 72 por ciento del almacenamiento del checkpoint pese a ser solo el 36 por ciento de los pesos logicos.

La receta de cuantizacion de oQ aplica 5 bits a la mayor parte de las capas lineales (33.018B pesos, 58,1 por ciento del total), reserva 6 bits para un subconjunto pequeno (0,690B) y 8 bits para capas mas sensibles (2,165B en total), dejando en FP16 los 20.504B de la tabla n-gram y las partes que el autor considera criticas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje subyacente.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta imagenes como entrada junto con prompts de texto.
- Decodificacion con cabezas MTP, que habilita prediccion multi-token y potencial decodificacion especulativa.
- Uso de embeddings n-gram preservados en FP16, lo que sugiere un mecanismo de memoria o recuperacion lexica integrado en el modelo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el reparto de precision estan pensados para ejecutarse en Macs con memoria unificada; un equipo con 64 GB o mas puede cargar el checkpoint completo, y con 32 GB se puede intentar offloading de la tabla n-gram a SSD, como sugiere el autor.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados en un entorno de desarrollo local.
- Evaluacion de recetas de cuantizacion: util para investigadores que quieran medir el impacto de preservar la tabla n-gram en FP16 frente a cuantizarla, comparando esta variante con otras versiones del mismo modelo base.
- Desarrollo de pipelines de decodificacion especulativa: las cabezas MTP incluidas permiten experimentar con generacion multi-token y medir aceleraciones frente a decodificacion autoregresiva clasica.
- Investigacion sobre embeddings n-gram: la tabla PLE de 20.480 millones de parametros en FP16 es un objeto de estudio para analizar como los modelos grandes integran memoria lexica y si el offloading a SSD degrada la latencia de forma aceptable.
- Despliegue en estaciones de trabajo con GPU unificada: aunque el formato es MLX, el checkpoint puede servir de referencia para conversiones a otros formatos (GGUF, safetensors estandar) en flujos de trabajo que necesiten reproducir la mezcla de precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 68,4 GB para cargar el checkpoint completo en memoria; unos 25 GB si solo se carga el modelo de lenguaje y se hace offloading de la tabla n-gram a SSD.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada). No es directamente compatible con CUDA sin conversion previa.
- Cabe en consumer GPU: en Mac con 64 GB o 96 GB de memoria unificada, si. En GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe el checkpoint completo; habria que convertir y cuantizar de nuevo.
- Opciones de despliegue: MLX (libreria nativa), oMLX para la cuantizacion; para otros entornos seria necesaria una conversion a GGUF o safetensors estandar y usar llama.cpp, vLLM o TGI, con el riesgo de perder la mezcla de precisiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5e-fp16-ngram-mtp (este) | 56,8B (35B LM + 20,5B n-gram) | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion mixta 5/6/8 bits con n-gram en FP16 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | GGUF, MLX, etc. | No se dispone de datos de variantes comparables en la informacion |

No se dispone de informacion sobre modelos alternativos de la misma categoria con la que comparar parametros, contexto o rendimiento de forma fiable.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita el codigo antes de cargarlo.
- Compatibilidad limitada: el formato MLX solo funciona de forma nativa en Apple Silicon; en otros entornos hay que convertir los pesos.
- Tamano elevado: 68,4 GB en disco y en memoria para el checkpoint completo, lo que excluye GPUs consumer de 24 GB sin offloading o reconversion.
- La tabla n-gram en FP16 es el 72 por ciento del almacenamiento; el offloading a SSD puede aumentar la latencia de forma notable segun el hardware.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo incluido deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por la comunidad.
- No se han publicado benchmarks de esta cuantizacion, por lo que se desconoce la perdida de calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5e-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de las cabezas MTP actualizadas: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
