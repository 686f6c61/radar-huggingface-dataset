# aquaduck/GLM-4.7-Flash-MLX

## Resumen

aquaduck/GLM-4.7-Flash-MLX es una redistribución en formato MLX de 4 bits del modelo GLM-4.7-Flash de Z.ai, empaquetada por Aquaduck para su uso en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer causal de arquitectura GLM-4.7-Flash con 31,2 mil millones de parámetros, 47 capas, GQA con 20 cabezas de consulta y 20 de clave/valor, y una ventana de contexto nativa de 202.752 tokens. Esta versión 4 bits ocupa aproximadamente 16,85 GB en un único archivo safetensors y está pensada para ejecución local en un solo nodo.

El repositorio añade, además del archivo completo, dos particiones por capas (capas 0-23 y 24-46) que no constituyen una nueva cuantización sino un empaquetado del mismo modelo en formato "aqd mlx-package-v1" para carga por etapas o en varios nodos. La licencia es MIT, heredada del modelo base.

Su relevancia radica en que permite ejecutar un modelo de 31,2B con contexto de 200K en hardware Apple Silicon con menos de 20 GB de pesos, algo difícil con cuantizaciones GGUF de modelos comparables de este tamaño y contexto. No obstante, no existe evaluación independiente de esta cuantización: las capacidades y riesgos son los del modelo base de Z.ai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal GLM-4.7-Flash (GQA, 20 Q / 20 KV heads, 47 capas, hidden dim 2048) |
| Parámetros totales | 31,2B |
| Parámetros activos | no disponible (la model card no indica si es MoE; la etiqueta de arquitectura es glm4_moe_lite) |
| Longitud de contexto | 202.752 tokens nativos |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | Multilingüe, según el modelo base (lista cerrada no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors MLX; archivo completo `model-00001-of-00004.safetensors` (~16,85 GB) y dos shards por capas (`layers-0-24` ~8,45 GB, `layers-24-47` ~8,58 GB) |
| Biblioteca | mlx (mlx-lm) |
| Formato de paquete | aqd mlx-package-v1 |
| Tamaño del repositorio | 34,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer causal de 47 capas con atención de consulta agrupada (GQA) de 20 cabezas de consulta y 20 de clave/valor y dimensión oculta de 2048. La etiqueta `glm4_moe_lite` en Hugging Face sugiere una variante MoE ligera, pero la model card no desglosa parámetros activos ni confirma el número de expertos, por lo que no se puede afinar una cifra de parámetros activos.

No hay entrenamiento propio en este repositorio. Los pesos provienen de Z.ai, la cuantización a 4 bits en MLX se ingestó de la cuenta de zai-org en Hugging Face y Aquaduck solo aloja el archivo completo y lo divide en dos paquetes contiguos de 24 y 23 capas para carga escalonada. La model card indica que la partición por capas no altera los pesos más allá del empaquetado y que las plantillas de chat, modos de pensamiento e instrucción deben tomarse del modelo base.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat del modelo base.
- Modo de pensamiento e instrucción del GLM-4.7-Flash original (etiquetas think documentadas en la model card del base).
- Razonamiento de múltiples pasos y conversaciones multi-turno, limitadas principalmente por la ventana de contexto de 202.752 tokens.
- Multilingüe, según la model card del base; el conjunto exacto de idiomas no está detallado.
- Capacidad de ejecución local en Apple Silicon mediante MLX, con carga completa o por etapas.
- Generación de código, matemáticas y uso de herramientas: no disponible en la documentación de este repositorio; debe consultarse la model card de zai-org/GLM-4.7-Flash.

## Casos de uso

- Asistente de chat local en un Mac con 32 GB de memoria unificada: el archivo completo de 16,85 GB en 4 bits cabe con overhead de KV cache para contextos moderados; se usa con mlx-lm o la CLI de Aquaduck.
- Análisis de documentos extensos: la ventana de 202.752 tokens permite cargar informes, contratos o bases de código largas en una sola pasada, siempre que la memoria disponible aguante el KV cache proyectado.
- Búsqueda semántica y resumen sobre corpus personales offline: el modelo corre sin conexión y sin enviar texto a terceros, lo que encaja con flujos de trabajo de privacidad.
- Prototipado rápido de aplicaciones conversacionales en macOS/iOS: MLX está optimizado para el framework de Apple y permite iterar con cuantización 4 bits antes de migrar a un despliegue en servidor.
- Carga por etapas en entornos con memoria limitada: los shards de 8,45 y 8,58 GB permiten cargar por mitades con clientes compatibles con aqd, útil para demostraciones en máquinas de menos de 24 GB de memoria unificada, aunque requieren el cliente adecuado.
- Evaluación comparativa de cuantizaciones: como 4 bits MLX del mismo modelo base, sirve para medir la degradación de calidad frente a pesos de mayor precisión en tareas de generación y razonamiento.
- Generación asistida por lotes en pipelines de datos: si el modelo base soporta tool calling o instrucciones estructuradas (no verificable en este repositorio), podría usarse en tareas de etiquetado o extracción sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluaciones separadas para esta cuantización ni para los shards y remite a la model card de zai-org/GLM-4.7-Flash.

## Requisitos de hardware

- VRAM/memoria unificada: el archivo 4 bits pesa ~16,85 GB, por lo que se necesita al menos ~18-20 GB de memoria para el modelo más KV cache y overhead de runtime; los shards de ~8,5 GB cada uno no son modelos completos y no sirven para inferencia por sí solos.
- Hardware objetivo: Apple Silicon (MLX), preferiblemente Mac con 32 GB de memoria unificada o más; no aplica a GPUs NVIDIA/AMD sin conversión previa a GGUF u otro formato.
- GPUs recomendadas: no disponibles para esta variante MLX. Para el modelo base fuera de Apple, la model card no proporciona requisitos; se remite a la documentación de zai-org/GLM-4.7-Flash.
- ¿Cabe en GPU de consumo? En Apple Silicon sí, en equipos con 24 GB o más de memoria unificada, siempre que el contexto no agote el KV cache. Con contextos cercanos al máximo de 202.752 tokens el KV cache puede requerir decenas de GB adicionales, por lo que en la práctica conviene reducir la ventana.
- Opciones de despliegue: mlx-lm, Aquaduck CLI y Aquaduck Desktop App para carga de paquetes aqd; lpipeline debe respetar la plantilla de chat del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue local | Notas |
|---|---|---|---|---|---|---|
| aquaduck/GLM-4.7-Flash-MLX | 31,2B | 202.752 | 4 bits MLX | MIT | Apple Silicon (mlx-lm, Aquaduck) | Cuantización redistribuida, sin benchmarks propios |
| zai-org/GLM-4.7-Flash | 31,2B | 202.752 | Original y 4 bits | MIT | Múltiple | Modelo base oficial; referencia para capacidades y evals |
| Alternativas de ~30B en MLX/GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la información proporcionada para comparar |

No se dispone de datos verificados de otros modelos de la misma categoría en esta información, por lo que la única comparación fiable es contra el propio modelo base de Z.ai.

## Limitaciones y advertencias

- Sin evaluaciones independientes: la model card declara que no hay benchmarks para esta cuantización ni para los shards; la calidad debe asumirse equivalente o inferior a la del base.
- Degradación por cuantización: la model card advierte de que 4 bits puede empeorar la calidad respecto a las versiones de mayor precisión del modelo original.
- Riesgos de sesgo y alucinación: los mismos que el modelo base zai-org/GLM-4.7-Flash; no se documentan mitigaciones específicas en este repositorio.
- Idioma: la model card solo indica "multilingüe"; no hay lista de idiomas ni evaluación en castellano disponible.
- Carga incorrecta de shards: los paquetes `layers-0-24` y `layers-24-47` no son modelos completos y no funcionan con mlx-lm estándar; requieren el cliente Aquaduck.
- Plantilla de chat obligatoria: usar una plantilla distinta a la del modelo base produce resultados incorrectos, según la propia model card.
- Licencia MIT: permisiva para uso comercial y redistribución, pero hereda cualquier restricción o aviso de la model card del base que Z.ai pudiera añadir en sus documentos; conviene revisar la ficha de zai-org/GLM-4.7-Flash.
- Repositorio de terceros: Aquaduck solo aloja y empaqueta; no es el autor del modelo ni ha participado en su entrenamiento o cuantización.
- El recuento de parámetros de Hugging Face figura como no verificado, por lo que conviene no inferir tamaño de pesos ni VRAM a partir de él.
- KV cache en contexto largo: con 202.752 tokens, el coste de memoria del KV cache puede exceder la propia del modelo en 4 bits; en producción hay que dimensionar la ventana efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/GLM-4.7-Flash-MLX
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Cuenta de Aquaduck en Hugging Face: https://huggingface.co/aquaduck
- Cliente Aquaduck: https://aquaduck.ai/download
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Cita del modelo base (BibTeX incluido en la model card): https://huggingface.co/zai-org/GLM-4.7-Flash
