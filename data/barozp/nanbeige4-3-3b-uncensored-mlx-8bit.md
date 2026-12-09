# barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Nanbeige/Nanbeige4.3-3B, un modelo de lenguaje de aproximadamente 4.170 millones de parámetros (según los pesos en safetensors) desarrollado originalmente por Nanbeige. Esta versión, publicada por el usuario barozp, aplica una técnica de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir drásticamente las respuestas de negativa ante peticiones consideradas dañinas, y posteriormente la cuantiza con un esquema mixto de precisión para su uso eficiente en hardware Apple Silicon mediante la librería MLX.

El interés de esta ficha radica en que combina tres transformaciones sobre el modelo base: un proceso de desbloqueo (uncensoring) mediante "Loop-Aware Norm-Preserving Projected Orthogonal Abliteration" con dos iteraciones sobre 44 capas efectivas, una cuantización sensible a la sensibilidad de cada proyección (manteniendo 11 proyecciones en BF16 y el resto en 8 bits afín con group_size=64), y un empaquetado específico para MLX. El resultado es un modelo de 4,29 GiB que preserva la coherencia del original (perplejidad en WikiText-2 de 43,2498 frente a 43,7390 del BF16 sin cuantizar) mientras reduce los rechazos dañinos de 97/100 a 6/100.

Es relevante ahora porque ofrece una vía práctica para ejecutar un modelo de ~4B parámetros con contexto conversacional en equipos con memoria unificada de Apple, manteniendo una calidad cercana al BF16 y eliminando las restricciones de alineación del modelo original. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones éticas del desbloqueo deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura base Nanbeige4.3-3B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.169.800.704 (~4,17B) segun safetensors |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con group_size=64; 11 proyecciones sensibles en BF16 (layers.0, 1, 5); embed_tokens y lm_head en 8-bit |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 4,6 GB (pesos cuantizados: 4,290 GiB) |
| Libreria | mlx (mlx-lm) |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Metodo de desbloqueo | Loop-Aware Norm-Preserving Projected Orthogonal Abliteration (num_loops=2, 44 capas efectivas) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Nanbeige4.3-3B, un transformer decoder-only de aproximadamente 4,17 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento original, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. Lo que sí se documenta es el proceso de post-procesado aplicado por barozp: una abliteration ortogonal proyectada con preservación de norma y conciencia de bucles (num_loops=2), que opera sobre 44 capas efectivas identificadas mediante SVD (svd_mid_L4_21_a1.0). Este método proyecta fuera la dirección de rechazo en el espacio de activaciones sin destruir la norma de los vectores, lo que permite eliminar la conducta de negativa manteniendo la fluidez.

La cuantización MLX es sensible a la sensibilidad: sigue el mapa oficial de sensibilidad INT8 de Nanbeige, manteniendo en BF16 las 11 proyecciones más sensibles (capas 0, 1 y 5) y cuantizando el resto de capas más embed_tokens y lm_head a 8 bits afín con group_size=64. El resultado medido en WikiText-2 (16.352 tokens evaluados) muestra una perplejidad de 43,2498 frente a 43,7390 del BF16 desbloqueado de referencia, con un KLD de 0,008113 respecto a ese mismo BF16. No se documentan innovaciones como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Respuestas sin rechazo ante peticiones que el modelo base rechazaría (reducción de 97/100 a 6/100 en pruebas de rechazo dañino, con fluidez 100/100).
- Razonamiento y generación de código: capacidades heredadas del modelo base Nanbeige4.3-3B, aunque no se detallan en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los tags del modelo.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y desbloqueo: el modelo permite estudiar cómo la abliteration afecta a la distribución de respuestas y a la coherencia (PPL y KLD medidos), sirviendo como banco de pruebas controlado frente al modelo base.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que requiera explorar temas sensibles sin las negativas del modelo alineado, ejecutándose localmente en un Mac con MLX.
- Prototipado en Apple Silicon: desarrolladores que trabajan en equipos Mac pueden desplegar el modelo con `mlx_lm.generate` para pruebas de concepto conversacionales sin depender de GPU NVIDIA.
- Evaluación de cuantización: comparar el comportamiento del 8-bit MLX frente al BF16 y al 4-bit (los datos de PPL y KLD permiten analizar el compromiso entre tamaño y calidad) en pipelines de investigación de compresión de modelos.
- Asistente conversacional local para inglés y chino: dado su tamaño de 4,29 GiB, cabe en memoria unificada de equipos Apple con 16 GB o más, permitiendo un asistente privado sin conexión.
- Análisis de sesgos y seguridad: al eliminar los rechazos, el modelo es útil para auditar qué contenidos genera un modelo sin alineación y diseñar filtros externos o salvaguardas a nivel de aplicación.

## Benchmarks y rendimiento

Los únicos datos publicados en la información proporcionada son métricas de calidad de la cuantización y del desbloqueo sobre WikiText-2, medidas en Colab A100 (CUDA):

| Modelo | Tamano (GiB) | KLD vs Uncensored BF16 (menor es mejor) | WikiText-2 PPL (menor es mejor) | Delta PPL |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B-Uncensored (BF16 ref) | 7,767 | 0,000000 | 43,7390 | 0,0000 |
| Uncensored-MLX-8bit | 4,290 | 0,008113 | 43,2498 | -0,4892 |
| Uncensored-MLX-4bit | 2,975 | 0,181628 | 50,5822 | +6,8433 |

Métricas del proceso de desbloqueo: rechazos dañinos reducidos de 97/100 a 6/100, respuestas fluidas 100/100, PPL BF16 de 45,0267 a 43,7153 y KLD frente al base BF16 de 0,043937.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se han medido velocidad ni memoria en hardware Mac según la model card.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 4,290 GiB; se recomienda al menos 8 GB de memoria unificada libre para inferencia, y 16 GB para trabajar con comodidad junto al sistema.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) por el uso de MLX; la model card indica que las métricas se midieron en A100 CUDA, pero no se reportan velocidades en Mac.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA de consumo en su formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se midieron memoria ni velocidad en un Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-MLX-8bit | ~4,17B | no disponible | apache-2.0 | safetensors MLX, 8-bit | Objeto de esta ficha; 4,29 GiB; PPL 43,2498 |
| Nanbeige4.3-3B-Uncensored (BF16) | ~4,17B | no disponible | apache-2.0 (heredada) | safetensors BF16 | Referencia sin cuantizar; 7,767 GiB; PPL 43,7390 |
| Nanbeige4.3-3B-Uncensored-MLX-4bit | ~4,17B | no disponible | apache-2.0 (heredada) | safetensors MLX, 4-bit | 2,975 GiB; PPL 50,5822; mayor degradación |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | no disponible | apache-2.0 | safetensors | Modelo alineado original, con rechazos |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo ha sido desbloqueado deliberadamente: genera contenido que el modelo base rechazaría, lo que puede incluir material dañino, ofensivo o inexacto. No debe desplegarse en producción orientada al público sin salvaguardas externas.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, agravado por la eliminación de la dirección de rechazo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el comportamiento del modelo desbloqueado; la responsabilidad legal y ética del uso recae en el desplegador.
- Solo funciona con la librería MLX; no es directamente compatible con ecosistemas CUDA como vLLM o TGI sin conversión adicional.
- No se han medido latencia, throughput ni consumo de memoria en hardware Mac, por lo que las estimaciones de rendimiento en producción son inciertas.
- El proceso de abliteration puede degradar sutilmente capacidades específicas no medidas (razonamiento, código); solo se reportan métricas de perplejidad y KLD.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Colección del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
