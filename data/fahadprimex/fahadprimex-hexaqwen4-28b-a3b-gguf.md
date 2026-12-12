# FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B-GGUF

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de Qwen4-35B-A3B, publicado por el usuario FahadPrimeX. Se trata de una versión podada físicamente un 20 % (de 256 a 200 expertos por capa en las 40 capas del transformer, lo que supone una reducción de 7.051 mil millones de parámetros) sobre la que se aplicaron técnicas de refit y destilación para recuperar capacidad. El resultado es un modelo con 48.467 millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token, de ahí el sufijo A3B.

El modelo se distribuye en formato GGUF para su uso con llama.cpp y llama-server, con cuantizaciones Q4_K_M (29,09 GiB) y Q8_0 dividida en dos shards (32,44 GiB + 15,59 GiB). Declara una longitud de contexto nativa de 1.048.576 tokens (1M), vocabulario BPE completo de Qwen4 con 247.587 merges y soporte de plantilla de chat oficial. La model card menciona etiquetas think para alternar entre modo razonamiento y respuestas directas.

Es relevante para desarrolladores que necesiten desplegar un modelo MoE de gran contexto en hardware de consumo o en una sola GPU profesional, ya que la poda reduce el peso del checkpoint sin renunciar a la ventana de 1M tokens. La licencia Apache 2.0 facilita su uso comercial, aunque la información publicada sobre benchmarks y evaluación es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) derivado de Qwen4-35B-A3B; poda de 256 a 200 expertos por capa en 40 capas; menciona GatedDeltaNet congelado en la model card |
| Parametros totales | 48.467.047.552 (48,47 B) |
| Parametros activos | Aproximadamente 3 B por token (sufijo A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | Q4_K_M (29,09 GiB) y Q8_0 en dos shards (32,44 + 15,59 GiB) |
| Idiomas soportados | No disponible (la model card menciona tag arabic, pero no se detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original presumiblemente en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 40 capas y 256 expertos por capa. La intervención principal consiste en una poda física del 20 % de los expertos (de 256 a 200 por capa), eliminando 7.051 mil millones de parámetros del checkpoint original. Para compensar la pérdida de capacidad, el autor aplica un refit Ridge en forma cerrada con matrices de 512x512, un proceso de RL específico para código con el bloque GatedDeltaNet congelado, y una destilación KL desde un profesor Top-64 con enrutamiento quirúrgico (surgical router). La model card también menciona la exportación con el vocabulario BPE completo de Qwen4 (247.587 merges) y la plantilla de chat oficial.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO más allá del RL de código mencionado. Tampoco se detalla la innovación de decodificación especulativa ni mecanismos de atención lineal más allá de la referencia a GatedDeltaNet.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat oficial de Qwen4.
- Razonamiento con modo thinking activable mediante `chat_template_kwargs` (`effort: off` para respuestas directas).
- Generación de código, reforzada mediante RL específico de coding según la model card.
- Soporte de contexto largo: verificado en llama-server con prueba needle de 6K tokens según el autor; contexto nativo declarado de 1M.
- Capacidades multilingües: el tag `arabic` sugiere soporte de árabe, aunque no se detalla la cobertura.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en infraestructuras tipo API.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en estación de trabajo con GPU de 32 GB o más: la cuantización Q4_K_M (29,09 GiB) permite cargar el modelo completo en una RTX 5090 o A6000, habilitando inferencia local de un MoE de 48 B con contexto amplio.
- Procesamiento de documentación extensa: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada sin truncamiento, útil para resumen y extracción de entidades.
- Asistencia de programación en local: el RL de código y la integración con llama-server permiten montar un copiloto autohospedado que no envía código a servicios externos.
- Chatbot de atención al cliente con historial largo: la ventana de 1M tokens y el modo no-thinking (`effort: off`) reducen latencia en conversaciones multi-turno con mucho contexto acumulado.
- Investigación sobre poda de MoE: el checkpoint y la descripción del pipeline (poda + Ridge refit + destilación KL) sirven como referencia reproducible para estudiar técnicas de compresión de modelos.
- Servicio interno compatible con API OpenAI: el tag `endpoints_compatible` y llama-server con puerto HTTP permiten sustituir un endpoint remoto por uno local sin cambiar el cliente.
- Procesamiento de texto en árabe: el tag `arabic` sugiere uso en pipelines de NLP para ese idioma, aunque la calidad no está documentada con benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona una prueba needle de 6K tokens superada en llama-server, sin métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: ~29,1 GiB de pesos más overhead de contexto KV; con 32K de contexto se recomienda al menos 32 GB de VRAM o descarga parcial a RAM.
- VRAM estimada para Q8_0: ~48 GiB de pesos (dos shards), requiere GPU de 48 GB o superior (A6000, L40S, A100 80 GB) o descarga mixta GPU/CPU.
- GPU recomendadas: RTX 5090 (32 GB) o A6000 para Q4_K_M; A100 80 GB o H100 para Q8_0 con contexto largo.
- Cabe en GPU de consumo con Q4_K_M en tarjetas de 32 GB; en tarjetas de 24 GB (RTX 4090) requeriría offload parcial de capas a RAM.
- Opciones de despliegue: llama.cpp y llama-server (verificado por el autor); Ollama y otros frontends basados en llama.cpp son compatibles con GGUF aunque no se mencionan explícitamente.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3 B activos, se espera un throughput superior al de un denso de 48 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FahadPrimeX-HexaQwen4-28B-A3B | 48,47 B / ~3 B | 1M | Apache 2.0 | GGUF | Poda del 20 % sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (modelo base) | ~35 B / ~3 B (segun nomenclatura) | No disponible | No disponible | Safetensors | Referencia original sin poda |
| Modelos MoE densos comparables (p. ej. Qwen3-30B-A3B) | ~30 B / ~3 B | 32K-128K tipico | Apache 2.0 | Safetensors, GGUF | Alternativa de tamaño similar; contexto inferior |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La poda del 20 % de expertos puede degradar capacidades no cubiertas por el proceso de destilación; no hay benchmarks que cuantifiquen la pérdida frente al modelo base.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de evaluaciones publicadas.
- Idiomas soportados no detallados: el tag `arabic` sugiere cobertura, pero se desconoce la calidad en castellano y otros idiomas.
- El contexto de 1M tokens está declarado, pero la única verificación publicada es una prueba needle de 6K; el rendimiento real en contextos muy largos no está validado.
- El autor es un usuario individual (FahadPrimeX) sin historial público verificable; la reproducibilidad del pipeline de poda y destilación depende de la documentación disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las obligaciones heredadas del modelo base Qwen4 antes de uso comercial.
- El repositorio ocupa 114 GB, lo que implica requisitos de almacenamiento considerables para descargar ambos formatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs, repos adicionales ni demos en la información proporcionada.
