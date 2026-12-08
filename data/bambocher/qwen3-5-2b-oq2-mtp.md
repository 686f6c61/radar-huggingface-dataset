# bambocher/Qwen3.5-2B-oQ2-mtp

## Resumen

Qwen3.5-2B-oQ2-mtp es una cuantizacion mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher mediante la herramienta oQ (oMLX v0.7.3). No se trata de un modelo entrenado desde cero, sino de una redistribucion del checkpoint original de Qwen con precisiones por capa que van desde 2 bits hasta BF16, con un promedio efectivo de 5,069 bits por peso. El objetivo es permitir la ejecucion del modelo en hardware Apple Silicon a traves de MLX con un consumo de almacenamiento muy reducido (1,342 GiB de pesos reales) manteniendo partes criticas en mayor precision.

El checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (1.882B parametros), un modulo de vision (0.331B) y una cabeza MTP (multi-token prediction, 0.061B). Esta ultima sugiere decodificacion especulativa nativa, orientada a acelerar la generacion en inferencia local. El total de parametros reales segun safetensors es de 2.274.069.824.

La relevancia de esta publicacion es practica: demuestra que un modelo multimodal de ~2,3B puede caber en menos de 1,5 GB de almacenamiento con una mezcla agresiva de cuantizacion, lo que lo hace apto para portatiles y equipos con memoria unificada limitada. La ficha se basa exclusivamente en los metadatos y la model card disponibles; los datos sobre entrenamiento, licencia o benchmarks del modelo base no se han publicado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP (multi-token prediction); familia Qwen3.5 |
| Parametros totales | 2.274.069.824 (1.882B lenguaje, 0.331B vision, 0.061B cabeza MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 2-bit grupo 64, 3-bit grupo 128 y 64, 4-bit, 5-bit, 8-bit y BF16; promedio 5,069 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors para MLX (libreria mlx); tamano del repo 2,9 GB, pesos reales 1,342 GiB |
| Fecha de publicacion | 2026-10-20 (actualizado 2026-11-12) |
| Descargas / likes | 35 / 0 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento. La arquitectura subyacente corresponde a Qwen3.5 en su variante de 2B, que segun la descomposicion de pesos incluye un modulo de vision (0,331B parametros) y una cabeza MTP (0,061B). La presencia de vision confirma que el modelo base es multimodal, y la cabeza MTP apunta a prediccion de multiples tokens por paso, una tecnica habitual para decodificacion especulativa y aceleracion de inferencia.

La cuantizacion se realizo con oQ de oMLX v0.7.3, que asigna precision por tensor: el 33,2% de los pesos logicos queda en 2 bits (grupo 64), el 46,2% en 3 bits (grupos 64 y 128), el 2,3% en 4 bits, el 3,3% en 5 bits y el 15% restante en BF16. Esta distribucion concentra la mayor precision en capas sensibles (probablemente embeddings, normas y componentes de vision) y reduce drasticamente el resto. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,331B parametros, por lo que se espera soporte de entrada multimodal imagen-texto.
- Prediccion multi-token mediante cabeza MTP, orientada a acelerar la generacion.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Razonamiento agentico multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Modo thinking o etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 1,342 GiB de pesos, por lo que puede cargarse en equipos Apple Silicon de 8 GB o 16 GB junto con el resto del runtime MLX, permitiendo asistentes de texto sin conexion.
- Procesamiento de imagenes en el dispositivo: el modulo de vision integrado permite clasificar, describir o extraer texto de capturas y documentos escaneados sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado rapido de pipelines multimodales: al ser un modelo pequeno y cuantizado, sirve para validar flujos de imagen mas texto antes de escalar a modelos mayores.
- Generacion asistida en aplicaciones de escritorio: integrable en apps macOS mediante MLX, con latencia baja gracias a la cabeza MTP y al bajo peso de los tensores en 2 y 3 bits.
- Educacion e investigacion: permite estudiar el efecto de la cuantizacion mixta por capa comparando esta version con el checkpoint BF16 original, dado que la model card detalla la distribucion exacta de bits.
- Demos y pruebas de concepto en hardware modesto: con 35 descargas y un repo de 2,9 GB, es adecuado para experimentar con decodificacion especulativa MTP en un portatil sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de cuantizacion y el almacenamiento, sin metricas de calidad (perplejidad, MMLU, HumanEval u otras) ni comparacion con el checkpoint original.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos ocupan 1,342 GiB; con overhead de runtime MLX y cache KV, un equipo con 8 GB de memoria unificada deberia ser suficiente para contexto moderado.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con soporte MLX. No es un formato para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas. En GPUs NVIDIA no se puede usar directamente por el formato MLX.
- Opciones de despliegue: libreria mlx y herramientas compatibles con MLX (por ejemplo, mlx-lm para texto y utilidades multimodales de MLX). No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ2-mtp (este) | 2,274B | no disponible | MLX safetensors, cuantizacion mixta 2-8 bits y BF16 | no disponible | Hugging Face, 35 descargas |
| Qwen3.5-2B original (BF16) | ~2,274B | no disponible | safetensors | no disponible | Referenciado como base, datos no incluidos en la informacion |
| Otras cuantizaciones GGUF de la familia Qwen | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion a 2 y 3 bits en dos tercios de los pesos puede degradar la calidad respecto al checkpoint BF16; no hay metricas publicadas que cuantifiquen esa perdida.
- El modelo solo es utilizable con MLX; no hay versiones GGUF ni compatibilidad con ecosistemas CUDA, lo que limita su despliegue en servidores tradicionales.
- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial. Es imprescindible verificar la licencia del modelo base Qwen3.5-2B antes de cualquier uso en produccion.
- Riesgo de alucinacion inherente a modelos de 2B parametros, agravado por la cuantizacion agresiva.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La model card advierte de que el checkpoint se re-cuantizo el 2026-11-12 con oMLX v0.7.3; copias anteriores pueden diferir y deberian descargarse de nuevo.
- Repositorio con 0 likes y 35 descargas: no hay evidencia de validacion por parte de la comunidad ni de mantenimiento a largo plazo.
- No se confirma soporte de tool calling ni de agentes; no asumir estas capacidades en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ2-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
