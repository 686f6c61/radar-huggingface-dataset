# Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF

## Resumen

Qwen4-35B-A3B-256K-16GB-GGUF es un empaquetado de cuantización de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado originalmente por el equipo Qwen. El autor de este repositorio, Jfish123, no modifica los pesos: distribuye las cuantizaciones dinámicas de Unsloth (UD-IQ1_M) junto con una configuración medida y verificada que permite ejecutar el modelo con una ventana de contexto de 262.144 tokens en una única GPU de 16 GB, concretamente una RTX 5080.

El problema que resuelve es práctico: Qwen4-35B-A3B es un modelo MoE de gran tamaño nominal (el nombre comercial indica 35B, aunque el recuento real de parámetros en safetensors es de 20.480.458.752, es decir, unos 20,5B) y ejecutarlo con contexto largo requiere una gestión cuidadosa de la memoria. Este repositorio aporta los parámetros exactos de llama.cpp —offload de la tabla de embeddings n-gram a CPU, caché KV cuantizada a q4_0 en solo 10 de 40 capas— que hacen viable la inferencia completa en VRAM con un rendimiento medido de aproximadamente 89 tokens/s de generación y 3.900 tokens/s de procesamiento de prompt.

Es relevante para desarrolladores e investigadores que quieran evaluar modelos MoE de contexto largo en hardware de consumo sin renunciar a la ventana completa de 256K. La licencia Apache-2.0 del modelo base facilita su uso comercial, y el formato GGUF lo hace desplegable con llama.cpp. No obstante, conviene subrayar que se trata de una cuantización de clase 1 bit (IQ1_M), pensada para maximizar contexto a costa de calidad de respuesta; el propio autor remite a otra variante suya para quienes prioricen calidad a 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; soporte de engramas n-gram (tabla de embeddings per_layer_token_embd) |
| Parametros totales | 20.480.458.752 (~20,5B en safetensors; el nombre comercial indica 35B) |
| Parametros activos | no disponible (etiqueta A3B sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | UD-IQ1_M (pesos del modelo) y IQ4_NL (tabla de engramas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo de 10,8 GB y tabla de engramas de 11,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), según la etiqueta `qwen4_moe` del repositorio. Un detalle técnico destacable es la presencia de una tabla de embeddings n-gram independiente (`per_layer_token_embd`), de 11,5 GB, que se carga mediante el flag `--ple` de llama.cpp y que el autor recomienda mantener en CPU o disco en lugar de en GPU. El modelo conserva caché KV únicamente en 10 de sus 40 capas, decisión que resulta clave para que la ventana de 262.144 tokens quepa en 16 GB de VRAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card original de Qwen y no están incluidos en la información proporcionada. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal más allá de la mencionada tabla de engramas y la caché KV parcial.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp.
- Procesamiento de contexto largo: ventana efectiva de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de plantillas de chat mediante `--jinja`, lo que permite aplicar el formato de conversación del modelo base.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, si bien no se detallan en la información disponible.
- Soporte multilingüe: no disponible (los idiomas no están declarados en el repositorio).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes anuales o expedientes completos en una sola pasada sin fragmentación, lo que reduce la pérdida de información entre trozos.
- Asistentes de código sobre repositorios medianos: la ventana larga permite incluir varios ficheros fuente y su contexto de dependencias en el prompt, útil para revisión de código o generación de parches coherentes.
- Investigación académica y lectura de papers: el modelo puede resumir y comparar múltiples artículos dentro de la misma ventana, manteniendo referencias cruzadas entre secciones.
- Prototipado en hardware de consumo: al caber en una RTX 5080 de 16 GB, sirve para validar pipelines de inferencia MoE y de contexto largo sin acceso a GPUs de datacenter.
- Atención al cliente con historial largo: la ventana de 256K permite conservar conversaciones multi-turno muy extensas y documentación de producto en el mismo contexto, aunque la cuantización de 1 bit puede degradar la precisión en respuestas factuales.
- Evaluación comparativa de cuantizaciones: el repositorio incluye una variante alternativa (Smart-16GB) orientada a calidad a 128K, lo que facilita experimentos controlados sobre el compromiso entre contexto, cuantización y calidad.
- Procesamiento por lotes en local: con un throughput de prompt de ~3.900 tokens/s, es viable preprocesar lotes de documentos largos en una estación de trabajo equipada con una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta métricas de rendimiento de inferencia medidas en una RTX 5080 de 16 GB con llama.cpp b12973:

| Metrica | Valor |
|---|---|
| VRAM por proceso (tras prompt de 15k tokens) | 12,6 GB |
| Velocidad de generacion | ~89 tok/s |
| Procesamiento de prompt | ~3.900 tok/s |
| Contexto | 262.144 tokens |

## Requisitos de hardware

- VRAM estimada: 12,6 GB por proceso tras un prompt de 15.000 tokens, según medición del autor; el modelo de 10,8 GB se carga íntegro en GPU.
- GPU recomendadas: RTX 5080 de 16 GB (probada por el autor); cualquier GPU con al menos 16 GB de VRAM debería ser suficiente en teoría, aunque no se han publicado pruebas en otros modelos.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más; no se garantiza en GPUs de 12 GB o menos.
- Almacenamiento: se recomienda SSD, ya que la tabla de engramas de 11,5 GB se lee de disco bajo demanda con `--lazy-mode auto`.
- Opciones de despliegue: llama.cpp (versión b12969 o superior) mediante `llama-server`. Ollama no está soportado todavía porque requiere el flag `--ple` y soporte específico de Qwen4.
- Flags críticos: `-ot per_layer_token_embd=CPU` (obligatorio para evitar que la tabla de engramas se cargue en GPU), `-c 262144`, `-ctk q4_0 -ctv q4_0`, `-fa on`, `--jinja`.
- Latencia y throughput: ~89 tok/s de generación y ~3.900 tok/s de procesamiento de prompt en RTX 5080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-256K-16GB (este repo) | ~20,5B (MoE) | 262.144 | UD-IQ1_M + IQ4_NL | Apache-2.0 | GGUF, llama.cpp |
| Qwen4-35B-A3B-Smart-16GB (mismo autor) | ~20,5B (MoE) | 128K (segun descripcion) | no especificada | Apache-2.0 | GGUF, llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | ~20,5B (MoE) | no disponible | safetensors originales | Apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | ~20,5B (MoE) | no disponible | varias cuantizaciones Unsloth | Apache-2.0 | GGUF |

No se dispone de datos de rendimiento comparativo (benchmarks de calidad) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización UD-IQ1_M es de clase 1 bit: el propio autor advierte que, para mejores respuestas a 128K, conviene usar su variante Smart-16GB. La calidad factual y la coherencia en tareas complejas pueden degradarse frente al modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en cuantizaciones tan agresivas el riesgo suele aumentar, por lo que se recomienda validación humana en producción.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingüe homogéneo.
- Sin soporte en Ollama: requiere llama.cpp b12969 o superior y el flag `--ple`; esto limita la integración con herramientas que dependen de Ollama.
- Dependencia de SSD: la tabla de engramas se lee de disco bajo demanda; un HDD introducirá latencia significativa.
- Sin benchmarks de calidad publicados: no hay evidencia verificable de rendimiento en MMLU, HumanEval u otras pruebas estándar.
- Repositorio sin descargas ni likes en el momento de la consulta: se trata de un artefacto reciente (creado el 4 de diciembre de 2026) y con escasa validación comunitaria.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de las cuantizaciones de Unsloth por si añaden requisitos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF
- Variante Smart-16GB del mismo autor: https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth Dynamic: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
