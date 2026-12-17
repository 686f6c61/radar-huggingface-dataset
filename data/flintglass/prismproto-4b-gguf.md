# flintglass/PrismProto-4B-GGUF

## Resumen

PrismProto-4B-GGUF es la distribución cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismProto-4B, un ajuste fino de Qwen/Qwen3.5-4B orientado específicamente a la generación de esquemas Protocol Buffers (proto3) y contratos gRPC. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache 2.0. El repositorio contiene un único archivo de pesos de 2,55 GB, pensado para su ejecución local con llama.cpp u Ollama.

El modelo resuelve un problema muy concreto: la generación de definiciones proto3 sintácticamente válidas y semánticamente coherentes para servicios gRPC, algo en lo que los modelos generalistas de 4B fallan con frecuencia. Según la model card, el checkpoint fusionado en BF16 alcanza un 93,60 % de All-Pass@1 en el conjunto de evaluación hard_test (n = 500), frente al 9,60 % del Qwen3.5-4B base, una mejora de +84,00 puntos porcentuales.

Con 4.205.751.296 parámetros totales y una ventana de contexto no especificada en la información disponible, el modelo está pensado para casos de uso de ingeniería de backend donde se necesita precisión sintáctica en IDL (Interface Definition Language) más que razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo PrismProto-4B-Q4_K_M.gguf, 2,55 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como base y se ajusta sobre el dataset flintglass/PrismProto-Hard-Corpus, un corpus sintético de dominios de sistemas distribuidos diseñado para la generación de esquemas proto3 y contratos gRPC. La model card indica que las métricas se midieron sobre el checkpoint fusionado en BF16 antes de la cuantización, y que el conjunto hard_test (n = 500) utiliza dominios sintéticos estrictamente disjuntos respecto al entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar. Tampoco se detallan innovaciones arquitectónicas propias: el modelo hereda la arquitectura del Qwen3.5-4B base y el ajuste se centra en la especialización de dominio. La cuantización Q4_K_M se aplica tras la fusión del checkpoint, de modo que las métricas publicadas corresponden al modelo en BF16 y no al GGUF cuantizado.

## Capacidades

- Generación de esquemas proto3: definición de mensajes, enums, servicios y RPCs con sintaxis válida para protoc.
- Generación de contratos gRPC: definición de métodos RPC, tipos de petición y respuesta, y streaming.
- Cumplimiento de estilo Buf: el modelo está evaluado en la métrica Buf Style (97,20 % en hard_test), lo que indica adherencia a las convenciones de estilo recomendadas por Buf.
- Seguridad de wire format: evaluado en Wire Safety (95,80 %), lo que sugiere corrección en la asignación de números de campo y tipos compatibles.
- Generación de texto en inglés: único idioma declarado en los metadatos.
- Compatibilidad con llama.cpp y Ollama mediante el formato GGUF.
- Soporte conversacional declarado en los tags del Hub (conversational), aunque no se detallan capacidades de tool calling, agentes o razonamiento multi-paso.
- No se documentan capacidades de visión, audio, modo thinking ni function calling.

## Casos de uso

- Generación de IDL en pipelines de backend: el modelo puede producir archivos .proto completos a partir de una descripción textual del servicio, reduciendo el tiempo de definición de contratos entre equipos. Su especialización en proto3 y su adherencia al estilo Buf lo hacen adecuado para integrarse en revisiones automáticas de PRs.
- Validación y corrección de esquemas existentes: dado un .proto con errores de sintaxis o de estilo, el modelo puede reescribirlo para que pase protoc y las reglas de Buf, aprovechando su métrica de protoc Valid del 97,40 % en el checkpoint BF16.
- Asistencia en migraciones de API: al generar contratos gRPC a partir de especificaciones existentes (por ejemplo, REST o documentación), el modelo puede producir definiciones proto3 coherentes con el wire format esperado.
- Ejecución local en estaciones de desarrollo: con 2,55 GB en Q4_K_M, el modelo cabe en GPUs de consumo y permite generar esquemas sin enviar información sensible a servicios en la nube, algo relevante en entornos con requisitos de confidencialidad.
- Integración en herramientas de IDE o CLI: mediante llama.cpp u Ollama, el modelo puede servir como backend local para plugins que autocompleten definiciones proto3 mientras el desarrollador escribe.
- Generación de stubs y documentación derivada: el modelo puede producir comentarios y anotaciones en los .proto que después alimentan generadores de código (protoc-gen-go, protoc-gen-java, etc.) en procesos de build automatizados.
- Evaluación comparativa de modelos de dominio: el dataset hard_test y las métricas publicadas permiten usar este modelo como referencia para medir la calidad de otros modelos en generación de proto3, aunque las métricas corresponden al checkpoint BF16 y no al GGUF.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al checkpoint fusionado en BF16 sobre hard_test (n = 500) de flintglass/PrismProto-Hard-Corpus:

| Modelo | All-Pass@1 | protoc Valid | RPC Contract | Buf Style | Wire Safety | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismProto-4B (Merged BF16) | 93,60 % | 97,40 % | 95,00 % | 97,20 % | 95,80 % | 817,9 |
| Qwen/Qwen3.5-4B (Base) | 9,60 % | 44,60 % | 23,80 % | 42,60 % | 20,20 % | 827,7 |
| DeepSeek-V3.2 | 86,60 % | 93,80 % | 88,20 % | 92,60 % | 93,20 % | 707,4 |
| Qwen3.8-27B | 60,60 % | 79,60 % | 62,20 % | 78,80 % | 78,60 % | 980,4 |
| Gemma-4-31B-IT | 54,40 % | 98,40 % | 54,60 % | 98,00 % | 98,00 % | 738,9 |
| GPT-OSS-120B | 43,60 % | 85,80 % | 44,00 % | 85,20 % | 85,60 % | 884,5 |
| Qwen3.6-35B-A3B | 17,80 % | 76,20 % | 19,00 % | 71,00 % | 73,80 % | 1077,2 |

Nota: las métricas se midieron en BF16 antes de la cuantización; no se han publicado resultados específicos del archivo Q4_K_M incluido en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB para los pesos en Q4_K_M, más overhead de contexto KV cache (no cuantificado en la información disponible). En la práctica, entre 3 y 5 GB según la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares; en GPUs de gama alta el cuello de botella será la latencia de generación, no la memoria.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. La model card incluye un ejemplo con llama-cli -hf flintglass/PrismProto-4B-GGUF:Q4_K_M.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismProto-4B-GGUF | 4,2 B | no disponible | 93,60 % (BF16) | Apache 2.0 | GGUF, llama.cpp/Ollama |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | 9,60 % | no disponible en la información | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60 % | no disponible en la información | API / pesos según proveedor |
| Gemma-4-31B-IT | ~31 B | no disponible | 54,40 % | no disponible en la información | Hugging Face / API |

La comparativa se limita a la métrica All-Pass@1 sobre el conjunto hard_test de PrismProto, ya que no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo. PrismProto-4B supera en esa métrica específica a modelos mucho más grandes, lo que refleja la especialización de dominio del ajuste fino y no una superioridad general.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para proto3 y gRPC; su rendimiento en tareas generales de razonamiento, código fuera de IDL o conversación abierta no está documentado y probablemente sea inferior al del Qwen3.5-4B base.
- Idioma único: solo inglés declarado; no hay garantía de calidad en otros idiomas.
- Métricas sobre datos sintéticos: el conjunto hard_test es sintético y de dominios distribuidos; el rendimiento en esquemas proto3 reales de producción puede diferir.
- Métricas en BF16, no en Q4_K_M: la cuantización puede degradar ligeramente la precisión sintáctica (protoc Valid, Buf Style), aunque no se han publicado mediciones del GGUF.
- Riesgo de alucinación: como todo modelo generativo, puede inventar números de campo, tipos o nombres de RPC; se recomienda validar siempre con protoc y reglas de Buf antes de usar el resultado en producción.
- Sin datos de sesgos: no se ha publicado información sobre sesgos del modelo base ni del ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de redistribuir o usar comercialmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- Sin información sobre tool calling, agentes o contexto largo: no se debe asumir soporte para estas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismProto-4B-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/PrismProto-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
