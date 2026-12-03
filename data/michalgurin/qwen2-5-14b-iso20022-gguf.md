# MichalGurin/Qwen2.5-14B-ISO20022-GGUF

## Resumen

Qwen2.5-14B-ISO20022-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo MichalGurin/Qwen2.5-14B-ISO20022, un ajuste fino del Qwen2.5-14B de Alibaba orientado a la extraccion de transacciones de pago estructuradas en JSON a partir de narrativas de remesas bancarias en texto libre, con enfasis en el estandar ISO 20022 y en mensajes tipo SWIFT. El modelo lo publica el desarrollador independiente MichalGurin y esta pensado para inferencia local en CPU o GPU mediante Ollama, llama.cpp o LM Studio.

El modelo base Qwen2.5-14B es un transformer denso de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) con una ventana de contexto de 32.768 tokens en su configuracion original. El ajuste fino se realizo sobre el dataset sintetico MichalGurin/eu-remittance-notes-iso20022 y se distribuye tanto como adaptador PEFT LoRA como en pesos fusionados en FP16; esta ficha cubre la variante GGUF cuantizada, que ocupa unos 9,0 GB en el repositorio.

Su relevancia actual reside en la migracion de la industria financiera hacia ISO 20022, que exige convertir mensajes de pago heredados (MT103 y similares) en estructuras de datos mas ricas. Un modelo local de 14B que realice esta extraccion de forma determinista y sin salida a la nube resulta atractivo para entidades que manejan datos de pago sensibles y necesitan control sobre la residencia de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-14B soporta 32.768 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | en, fr, es, cs (segun metadatos; la model card menciona extraccion en ingles, frances y espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 9,0 GB); el modelo base fusionado se distribuye en FP16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B original: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y sesgo de atencion QKV. El ajuste fino se realizo mediante PEFT LoRA sobre el modelo base, segun se deduce de la existencia del repositorio MichalGurin/Qwen2.5-14B-ISO20022-LoRA, y posteriormente se fusionaron los pesos para producir la version FP16 completa que sirve de origen a esta cuantizacion GGUF.

El entrenamiento se apoya en el dataset sintetico MichalGurin/eu-remittance-notes-iso20022, compuesto por narrativas de remesas europeas en estilo SWIFT/ISO 20022. La model card no detalla el volumen de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. La innovacion principal no es arquitectonica sino de dominio: el modelo esta especializado en mapear texto libre de pagos a arrays JSON de transacciones estructuradas, una tarea donde los modelos generalistas suelen producir salidas inconsistentes o campos alucinados.

## Capacidades

- Extraccion de transacciones de pago estructuradas en JSON a partir de narrativas de remesas en texto libre, en estilo SWIFT e ISO 20022.
- Generacion de texto conversacional heredada del Qwen2.5-14B base.
- Soporte multilingue limitado a ingles, frances, espanol y checo segun metadatos; la model card solo garantiza extraccion en ingles, frances y espanol.
- Inferencia local en CPU y GPU mediante Ollama, llama.cpp y LM Studio.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite exponerlo como servicio compatible con la API de chat.
- Modo conversacional (tag conversational).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de campos de remesas en back office bancario: el modelo recibe una narrativa como "SWIFT wire transfer of EUR 14,250.00 to IBAN DE89370400440532013000 (Acme GmbH) for Invoice INV-2026-884" y devuelve un JSON con importe, IBAN, beneficiario y referencia, reduciendo el trabajo manual de conciliacion.
- Migracion de mensajes MT103 a ISO 20022: se usa como paso de normalizacion para convertir campos de texto libre de mensajes heredados en estructuras compatibles con el nuevo estandar, antes de validaciones formales con esquemas XSD.
- Conciliacion de pagos en tesoreria: extraccion por lotes de referencias de factura e identificadores de contraparte para cruzar remesas entrantes con facturas pendientes en el ERP.
- Procesamiento en local por requisitos regulatorios: al ejecutarse con llama.cpp u Ollama sobre hardware propio, los datos de pago no salen de la infraestructura de la entidad, lo que facilita el cumplimiento de politicas de residencia de datos.
- Enriquecimiento de logs y colas de mensajes: integrado en un pipeline que consume mensajes de un broker y anade la representacion JSON estructurada como campo adicional para analitica posterior.
- Prototipado rapido en equipos de fraude y AML: generar transacciones estructuradas a partir de narrativas sospechosas para alimentar reglas de deteccion o modelos de scoring sin depender de parsers manuales.
- Despliegue en estaciones de trabajo de analistas: al caber en cuantizacion Q4_K_M en GPUs de consumo, permite que analistas financieros ejecuten extracciones puntuales en su propio equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud de extraccion, F1 por campo, MMLU, HumanEval ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 9-10 GB de VRAM para cargar los pesos completos en GPU; con offloading parcial puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia completa en GPU; A100 o H100 para despliegues concurrentes con mayor throughput; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) pueden alojar el modelo en Q4_K_M con margen limitado para el contexto.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM en cuantizacion Q4_K_M; en CPU puede ejecutarse con llama.cpp aunque con latencia mayor.
- Opciones de despliegue: Ollama (incluye Modelfile en el repo), llama.cpp (llama-cli), LM Studio y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo API.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-14B-ISO20022-GGUF | 14,77 B | no disponible (base: 32.768) | Extraccion ISO 20022 / SWIFT | apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-14B (base) | 14,77 B | 32.768 | Proposito general | apache-2.0 | safetensors, GGUF |
| Qwen2.5-14B-Instruct | 14,77 B | 32.768 | Instrucciones generales | apache-2.0 | safetensors, GGUF |
| MichalGurin/Qwen2.5-14B-ISO20022 (FP16) | 14,77 B | no disponible | Extraccion ISO 20022 / SWIFT | apache-2.0 | safetensors |

La comparativa se limita a variantes del mismo linaje Qwen2.5, ya que la informacion disponible no incluye modelos de dominio financiero comparables con datos verificables. No se dispone de metricas de rendimiento para contrastar la calidad de extraccion frente a alternativas.

## Limitaciones y advertencias

- El ajuste fino se realizo sobre un dataset sintetico; el comportamiento sobre narrativas reales de produccion puede degradarse respecto a los datos de entrenamiento.
- Riesgo de alucinacion de campos: al generar JSON, el modelo puede inventar IBAN, importes o referencias no presentes en el texto de entrada; se recomienda validacion posterior contra esquemas y reglas de negocio.
- Cobertura idiomatica limitada: aunque los metadatos listan checo, la model card solo garantiza extraccion en ingles, frances y espanol; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion Q4_K_M puede introducir perdida de precision respecto al modelo FP16, especialmente en tareas de extraccion estricta de campos numericos.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5 hereda los sesgos del corpus de entrenamiento original.
- No se documenta soporte de tool calling ni de agentes, por lo que su uso en pipelines agenticos requeriria envoltorios externos.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de benchmarks y de validacion independiente hace recomendable una evaluacion propia antes de desplegarlo en produccion financiera.
- El repositorio tiene 958 descargas y 0 likes, lo que indica una adopcion muy limitada y escasa validacion por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/MichalGurin/Qwen2.5-14B-ISO20022-GGUF
- Modelo completo FP16: https://huggingface.co/MichalGurin/Qwen2.5-14B-ISO20022
- Adaptador PEFT LoRA: https://huggingface.co/MichalGurin/Qwen2.5-14B-ISO20022-LoRA
- Dataset sintetico: https://huggingface.co/MichalGurin/eu-remittance-notes-iso20022
- Repositorio GitHub: https://github.com/MichalGurin/slm-fine-tune-banking
