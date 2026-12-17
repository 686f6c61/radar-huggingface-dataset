# flintglass/PrismProto-9B-GGUF

## Resumen

PrismProto-9B-GGUF es una cuantización standalone en formato GGUF `Q4_K_M` del modelo `flintglass/PrismProto-9B`, un fine-tune especializado en la generación de esquemas Protocol Buffers (proto3), contratos gRPC y ficheros `.proto` compatibles con `protoc`. El modelo parte de la base `Qwen/Qwen3.5-9B` y ha sido ajustado sobre el corpus sintético `flintglass/PrismProto-Hard-Corpus`, orientado a dominios de sistemas distribuidos. Lo publica el usuario `flintglass` bajo licencia Apache 2.0.

Su relevancia radica en el nicho tan concreto que cubre: según la model card, el checkpoint fusionado en BF16 alcanza un 91,00 % de All-Pass@1 en el conjunto `hard_test` (n = 500), frente al 12,60 % del modelo base `Qwen/Qwen3.5-9B`, una mejora de +78,40 puntos. Además, reduce la longitud media de salida un 31,0 % (826,8 tokens frente a 1197,8), lo que abarata la inferencia en producción para tareas de generación de contratos RPC.

El repositorio contiene un único fichero `PrismProto-9B-Q4_K_M.gguf` de 5,29 GB (tamaño total del repo: 5,7 GB), listo para ejecutarse con `llama.cpp` u Ollama sin necesidad de fusionar adaptadores ni convertir pesos. El modelo es solo de texto y está etiquetado únicamente para inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-9B`; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el repo) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `PrismProto-9B-Q4_K_M.gguf`, 5,29 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `Qwen/Qwen3.5-9B`, por lo que hereda la arquitectura transformer densa del modelo base, con 8.953.803.264 parámetros. No se dispone de información sobre el número de capas, dimensión de los estados ocultos, cabezas de atención ni longitud de contexto nativa, ya que la model card no las detalla. El ajuste se realizó sobre el dataset sintético `flintglass/PrismProto-Hard-Corpus`, centrado en dominios de sistemas distribuidos, y la model card indica que las métricas se midieron sobre el checkpoint fusionado en BF16 antes de la cuantización.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. La innovación principal es el propio proceso de especialización: el modelo base pasa de un 12,60 % de All-Pass@1 a un 91,00 % en el test reservado `hard_test` (n = 500), con un 96,40 % de salidas válidas para `protoc` y un 93,20 % de cumplimiento de contrato RPC. La model card incluye una nota de transparencia indicando que las métricas se obtuvieron sobre dominios sintéticos de sistemas distribuidos estrictamente disjuntos del conjunto de entrenamiento.

## Capacidades

- Generación de esquemas Protocol Buffers proto3 y ficheros `.proto` válidos para `protoc`.
- Generación de contratos de servicio gRPC (definiciones de RPC, mensajes y tipos).
- Cumplimiento de estilo Buf (Buf Style) y seguridad de cableado (Wire Safety) en los esquemas generados.
- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido. Tampoco se menciona soporte multilingüe más allá del inglés.

## Casos de uso

- Generación de esquemas `.proto` en pipelines de desarrollo: el modelo produce ficheros proto3 que pasan la validación de `protoc` en el 96,40 % de los casos según la model card, lo que permite integrarlo como paso previo a la compilación en un flujo de CI/CD.
- Creación de contratos gRPC para microservicios: con un 93,20 % de cumplimiento de contrato RPC en el conjunto de evaluación, es adecuado para definir servicios y mensajes entre componentes de una arquitectura distribuida.
- Revisión y normalización de estilo Buf: el 95,60 % de cumplimiento de Buf Style lo hace útil para homogeneizar esquemas existentes y aplicar convenciones de nomenclatura y estructura.
- Generación de código de integración a partir de especificaciones: al partir de un modelo conversacional en inglés, puede recibir una descripción en lenguaje natural de un servicio y devolver el esquema proto correspondiente.
- Asistencia en entornos de desarrollo con inferencia local: al distribuirse como GGUF `Q4_K_M` de 5,29 GB, puede ejecutarse en estaciones de trabajo con `llama.cpp` u Ollama sin depender de APIs externas.
- Prototipado rápido de APIs internas: la reducción del 31,0 % en tokens de salida frente al modelo base (826,8 frente a 1197,8 de media) abarata la generación repetida de esquemas durante iteraciones de diseño.
- Evaluación comparativa de generadores de esquemas: sirve como referencia especializada para medir la calidad de otros modelos en tareas de proto3 y gRPC dentro de un banco de pruebas propio.

## Benchmarks y rendimiento

Métricas del checkpoint fusionado en BF16 sobre `hard_test` (n = 500), según la model card:

| Modelo | All-Pass@1 | `protoc` válido | Contrato RPC | Buf Style | Wire Safety | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/PrismProto-9B` (BF16 fusionado) | 91,00 % | 96,40 % | 93,20 % | 95,60 % | 94,40 % | 826,8 |
| `Qwen/Qwen3.5-9B` (base) | 12,60 % | 50,20 % | 20,20 % | 47,40 % | 32,80 % | 1197,8 |
| `DeepSeek-V3.2` | 86,60 % | 93,80 % | 88,20 % | 92,60 % | 93,20 % | 707,4 |
| `Qwen3.8-27B` | 60,60 % | 79,60 % | 62,20 % | 78,80 % | 78,60 % | 980,4 |
| `Gemma-4-31B-IT` | 54,40 % | 98,40 % | 54,60 % | 98,00 % | 98,00 % | 738,9 |
| `GPT-OSS-120B` | 43,60 % | 85,80 % | 44,00 % | 85,20 % | 85,60 % | 884,5 |
| `Qwen3.6-35B-A3B` | 17,80 % | 76,20 % | 19,00 % | 71,00 % | 73,80 % | 1077,2 |

Advertencia: estas métricas corresponden al checkpoint BF16 fusionado, no al GGUF `Q4_K_M` publicado en este repositorio. No se han publicado resultados de benchmarks medidos directamente sobre la cuantización `Q4_K_M`.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `Q4_K_M` ocupa 5,29 GB, por lo que se necesita al menos ese espacio más el margen de la caché KV y buffers de contexto; con contexto moderado, un presupuesto de 6-8 GB de VRAM es razonable.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutar la cuantización `Q4_K_M`; en entornos de servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más; en tarjetas de 6 GB podría requerir reducir la longitud de contexto o usar offload parcial a CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/PrismProto-9B-GGUF:Q4_K_M`), Ollama y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (`hard_test`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismProto-9B-GGUF` | 8,95 B | no disponible | 91,00 % (BF16) | Apache 2.0 | GGUF en Hugging Face |
| `Qwen/Qwen3.5-9B` (base) | ~9 B | no disponible | 12,60 % | no disponible en esta ficha | Hugging Face |
| `DeepSeek-V3.2` | no disponible | no disponible | 86,60 % | no disponible en esta ficha | API (`deepseek/deepseek-v3.2`) |
| `Qwen3.8-27B` | 27 B | no disponible | 60,60 % | no disponible en esta ficha | API (`qwen/qwen3.8-27b`) |
| `Gemma-4-31B-IT` | 31 B | no disponible | 54,40 % | no disponible en esta ficha | API (`google/gemma-4-31b-it`) |
| `GPT-OSS-120B` | 120 B | no disponible | 43,60 % | no disponible en esta ficha | API (`openai/gpt-oss-120b`) |
| `Qwen3.6-35B-A3B` | 35 B (MoE, A3B) | no disponible | 17,80 % | no disponible en esta ficha | API (`qwen/qwen3.6-35b-a3b`) |

El modelo especializado supera en All-Pass@1 a alternativas de mayor tamaño en la tarea concreta de generación de proto3 y gRPC, aunque `DeepSeek-V3.2` queda cerca (86,60 %) con menos tokens medios de salida (707,4 frente a 826,8). La comparación se limita a la tarea evaluada y no debe extrapolarse a capacidades generales.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a proto3, gRPC y `protoc`; su rendimiento en tareas generales de texto, código o razonamiento no está documentado y probablemente herede el del modelo base sin mejoras.
- Idioma: solo inglés (`en`); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Métricas sobre datos sintéticos: la model card advierte de que las métricas se midieron sobre dominios sintéticos de sistemas distribuidos estrictamente disjuntos; el rendimiento en esquemas reales de producción puede diferir.
- Métricas del BF16, no del GGUF: los resultados publicados corresponden al checkpoint fusionado en BF16; la cuantización `Q4_K_M` puede degradar ligeramente la calidad y no se han publicado métricas específicas para ella.
- Riesgo de alucinación: como todo modelo generativo, puede producir campos, tipos o servicios inexistentes o inconsistentes; se recomienda validar siempre con `protoc` antes de usar la salida.
- Contexto no documentado: no se indica la longitud máxima de contexto, lo que dificulta planificar el dimensionamiento de la caché KV en producción.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución y aviso de cambios; conviene revisar también la licencia del modelo base `Qwen/Qwen3.5-9B`, no detallada en esta ficha.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismProto-9B-GGUF
- Modelo base del fine-tune: https://huggingface.co/flintglass/PrismProto-9B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
