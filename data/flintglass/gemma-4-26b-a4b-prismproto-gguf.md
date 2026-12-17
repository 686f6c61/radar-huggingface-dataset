# flintglass/Gemma-4-26B-A4B-PrismProto-GGUF

## Resumen

Gemma-4-26B-A4B-PrismProto-GGUF es una cuantización GGUF en formato `Q4_K_M` del modelo ajustado `flintglass/Gemma-4-26B-A4B-PrismProto`, publicado por el usuario flintglass. Se trata de un fine-tuning del modelo base `google/gemma-4-26b-a4b-it` orientado a la generación de esquemas Protocol Buffers (proto3), contratos gRPC y definiciones de servicios RPC, entrenado sobre el corpus sintético `flintglass/PrismProto-Hard-Corpus`.

El modelo parte de una arquitectura Mixture of Experts con 25.233.142.046 parámetros totales y una activación aproximada de 4B parámetros por token (según la nomenclatura A4B del identificador). El ajuste se centra en la corrección sintáctica y semántica de esquemas proto3, un dominio donde los modelos generalistas suelen fallar en contratos RPC y convenciones de estilo. Según la model card, el checkpoint fusionado alcanza un 92,80 % de All-Pass@1 en el conjunto `hard_test` (n = 500), frente al 43,40 % del modelo base.

La relevancia práctica reside en que ofrece una alternativa local, ejecutable con `llama.cpp` u Ollama, para tareas de generación de IDL de gRPC sin depender de APIs externas. El repositorio contiene un único archivo GGUF de 15,64 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de `google/gemma-4-26b-a4b-it`; detalles internos no disponibles |
| Parámetros totales | 25.233.142.046 (~25,2B) |
| Parámetros activos | ~4B (según nomenclatura A4B del identificador; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `Q4_K_M` (única incluida en el repo) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismProto-Q4_K_M.gguf`, 15,64 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26b-a4b-it`, un transformer con mezcla de expertos de aproximadamente 25,2B parámetros totales y unos 4B activos por token. La model card no detalla el número de capas, dimensión oculta, número de expertos ni la ventana de contexto del modelo base.

El ajuste se realizó sobre el dataset sintético `flintglass/PrismProto-Hard-Corpus`, orientado a dominios de sistemas distribuidos. La model card indica que las métricas se midieron sobre el checkpoint fusionado en BF16 antes de la cuantización, con conjuntos de evaluación estrictamente disjuntos respecto a los dominios sintéticos de entrenamiento. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá del propio ajuste de dominio.

## Capacidades

- Generación de esquemas Protocol Buffers en sintaxis proto3, incluyendo mensajes, enums, servicios y paquetes.
- Generación de contratos gRPC y definiciones de servicios RPC con métodos unarios y de streaming (según el dominio de evaluación "RPC Contract").
- Cumplimiento de convenciones de estilo Buf (métrica "Buf Style" en la evaluación).
- Consideración de seguridad de serialización en el cable (métrica "Wire Safety").
- Validación sintáctica mediante `protoc` (métrica "protoc Valid").
- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con `llama.cpp`, Ollama y endpoints compatibles con la API de Hugging Face.
- Capacidades de tool calling o agentes: no documentadas en la model card.
- Capacidades multimodales (visión, audio): no documentadas.

## Casos de uso

- Generación de contratos gRPC en pipelines de microservicios: el modelo produce definiciones proto3 completas y válidas para `protoc`, reduciendo el tiempo de escritura manual de IDL en equipos backend que definen decenas de servicios.
- Revisión automatizada de esquemas existentes: dado un `.proto`, el modelo puede proponer correcciones de estilo Buf y detectar contratos RPC mal definidos, aprovechando su ajuste específico en "Buf Style" y "RPC Contract".
- Integración en CI/CD para validación de IDL: al ejecutarse localmente con `llama.cpp`, puede formar parte de un paso de generación o corrección de esquemas antes de invocar `protoc` en el pipeline.
- Asistentes de desarrollo en IDE para equipos de plataforma: completar definiciones de servicios y mensajes en editores sin enviar código a APIs externas, gracias a la ejecución local del GGUF.
- Generación de código cliente/servidor a partir de especificaciones en lenguaje natural: el modelo traduce descripciones de dominio (por ejemplo, "servicio de pedidos con paginación y streaming de eventos") a esquemas proto3 listos para compilar.
- Prototipado rápido de APIs internas: en fases tempranas de diseño de sistemas distribuidos, permite iterar sobre contratos RPC con menor coste que redactarlos manualmente, con una tasa de validez `protoc` reportada del 98,20 %.
- Evaluación comparativa de modelos en tareas de IDL: sirve como referencia local para medir la calidad de otros modelos en generación de proto3 dentro de un banco de pruebas propio.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `flintglass/PrismProto-Hard-Corpus` `hard_test` (n = 500), medidos sobre el checkpoint fusionado en BF16 antes de la cuantización:

| Modelo | All-Pass@1 | `protoc` Valid | RPC Contract | Buf Style | Wire Safety | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismProto` (BF16 fusionado) | 92,80 % | 98,20 % | 93,60 % | 98,20 % | 97,40 % | 881,8 |
| `google/gemma-4-26b-a4b-it` (base) | 43,40 % | 85,60 % | 44,00 % | 83,60 % | 85,60 % | 933,8 |
| `DeepSeek-V3.2` | 86,60 % | 93,80 % | 88,20 % | 92,60 % | 93,20 % | 707,4 |
| `Qwen3.8-27B` | 60,60 % | 79,60 % | 62,20 % | 78,80 % | 78,60 % | 980,4 |
| `Gemma-4-31B-IT` | 54,40 % | 98,40 % | 54,60 % | 98,00 % | 98,00 % | 738,9 |
| `GPT-OSS-120B` | 43,60 % | 85,80 % | 44,00 % | 85,20 % | 85,60 % | 884,5 |
| `Qwen3.6-35B-A3B` | 17,80 % | 76,20 % | 19,00 % | 71,00 % | 73,80 % | 1077,2 |

La model card advierte que estas métricas corresponden al checkpoint en BF16, no al GGUF `Q4_K_M` publicado, y que la evaluación se realizó sobre dominios sintéticos de sistemas distribuidos estrictamente disjuntos del entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF `Q4_K_M` ocupa 15,64 GB; se recomienda al menos 16 GB de VRAM para cargarlo completo en GPU, o más si se desea margen para el contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB), RTX 3090 (24 GB) o GPUs con 16 GB o más para carga completa del cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más; en GPUs de 12 GB requeriría descarga parcial a RAM o cuantizaciones más agresivas no incluidas en el repo.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/Gemma-4-26B-A4B-PrismProto-GGUF:Q4_K_M`), Ollama y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismProto (GGUF Q4_K_M) | ~25,2B totales / ~4B activos | no disponible | 92,80 % (BF16) | Apache 2.0 | GGUF en HF |
| `google/gemma-4-26b-a4b-it` | ~25,2B totales / ~4B activos | no disponible | 43,40 % | Apache 2.0 (según base) | HF |
| `DeepSeek-V3.2` | no disponible | no disponible | 86,60 % | no disponible | no disponible |
| `Gemma-4-31B-IT` | ~31B | no disponible | 54,40 % | no disponible | HF |
| `Qwen3.6-35B-A3B` | ~35B totales / ~3B activos | no disponible | 17,80 % | no disponible | HF |

La comparativa se limita al benchmark de la model card; no hay datos de contexto, licencia ni disponibilidad para todos los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar ajustado sobre un corpus sintético de sistemas distribuidos, el modelo puede degradar su comportamiento general fuera de ese dominio.
- Riesgo de alucinación: los benchmarks reportados corresponden a un dominio sintético concreto; fuera de proto3/gRPC no hay evidencia de calidad y el modelo puede generar esquemas plausibles pero incorrectos.
- Limitaciones de contexto o idioma: el modelo solo declara inglés (`en`); la longitud de contexto no está documentada, lo que impide garantizar el manejo de esquemas extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `google/gemma-4-26b-a4b-it` y las condiciones de Gemma, ya que la model card declara Apache 2.0 sin detallar la compatibilidad con la licencia del base.
- Caveat de cuantización: las métricas publicadas se midieron en BF16; el rendimiento real del GGUF `Q4_K_M` puede ser inferior y no se reporta evaluación tras cuantizar.
- Advertencia sobre el dataset: el propio autor indica que el corpus de evaluación es sintético y de dominios disjuntos; los resultados no garantizan generalización a esquemas proto3 reales de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismProto-GGUF
- Modelo fusionado BF16: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismProto
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
