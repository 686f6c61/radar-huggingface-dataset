# FINAL-Bench/Darwin-397B-ZTC

## Resumen

Darwin-397B-ZTC es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por FINAL-Bench (VIDRAFT) y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre el backbone `Qwen/Qwen3.5-397B-A17B`, un MoE de aproximadamente 397.000 millones de parametros totales con unos 17.000 millones activos por token, y le aplica la metodologia propietaria Darwin V9: trasplante de expertos FFN y fusion evolutiva ponderada por confianza en lugar de entrenamiento desde cero. El resultado es un modelo de razonamiento orientado a tareas STEM, matematicas y ciencia, con una ventana de contexto de 262.000 tokens y atencion hibrida (lineal + completa).

Su rasgo diferencial es ZTC (Zero-Token Confidence), un mecanismo de lectura de confianza que se distribuye junto al modelo en el directorio `ztc/` y que pretende estimar la incertidumbre del modelo antes de emitir la respuesta, sin coste adicional de tokens y sin depender de un modelo juez externo. Esto lo orienta a casos de uso donde la deteccion temprana de alucinaciones y el gating previo a la accion son criticos: agentes, routers de LLM y guardarrailes.

El modelo declara un 93,43 % de accuracy en GPQA Diamond (evaluacion greedy, muestra unica), un resultado que el autor situa en la parte alta de los rankings abiertos para esa prueba. El repositorio ocupa 418,7 GB en precision FP8 (W8A8 via compressed-tensors) y esta pensado para despliegue multi-GPU en hardware H100, con soporte declarado para vLLM, SGLang y API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE) con atencion hibrida (lineal + atencion completa), derivado de `qwen3_5_moe` |
| Parametros totales | 403.586.672.624 (dato real de safetensors; el autor lo denomina "397B") |
| Parametros activos | ~17B (denominacion A17B del backbone) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | FP8 W8A8 (compressed-tensors); no se detallan otras variantes en la informacion disponible |
| Idiomas soportados | Ingles, coreano, chino, japones y multilingue (segun metadatos); la model card enfatiza coreano + ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con artefactos compressed-tensors para FP8 |

## Arquitectura y entrenamiento

El modelo parte de un backbone MoE de Qwen 3.5 con 397B de parametros totales y unos 17B activos, e incorpora atencion hibrida que combina capas de atencion lineal con atencion completa para sostener contextos de 262K tokens con coste computacional reducido. Sobre esa base, la metodologia Darwin V9 selecciona expertos FFN de alto rendimiento procedentes de varios modelos y los trasplanta al backbone, fusionandolos mediante merging evolutivo ponderado por confianza. Segun la model card, no se entrena desde cero: se injerta capacidad ya demostrada, lo que explica que el mismo metodo se aplique a lo largo de toda la familia Darwin (desde 4B hasta 397B).

La precision de despliegue es FP8 W8A8 mediante compressed-tensors, lo que reduce el repositorio a 418,7 GB. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacada es ZTC (Zero-Token Confidence): un modulo de lectura de confianza que, segun el autor, permite estimar la probabilidad de error antes de generar la respuesta, a diferencia de los enfoques que requieren un modelo juez externo o una segunda pasada sobre el texto ya producido. La model card describe ZTC como un componente que se distribuye en el directorio `ztc/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento de cadena de pensamiento (modo thinking, con etiquetas think), orientado a STEM, matematicas y ciencia.
- Generacion y comprension de codigo, con soporte declarado para tareas de ingenieria de software.
- Tool calling y function calling, con etiquetas explicitas de agentic en los metadatos.
- Razonamiento multi-paso y flujos de agente, incluyendo gating previo a la accion (pre-action gating) mediante ZTC.
- Estimacion de confianza e incertidumbre (uncertainty quantification), calibracion y deteccion de alucinaciones.
- Prediccion selectiva (selective prediction): el modelo puede abstenerse o marcar respuestas de baja confianza.
- Capacidades multilingues con enfasis en coreano e ingles, y soporte declarado de chino, japones y otros idiomas.
- Entrada image-text-to-text segun el pipeline declarado, aunque la model card no detalla el modulo de vision.
- Integracion como router de LLM y como capa de guardarrailes en pipelines de agentes.

## Casos de uso

- **Atencion al cliente automatizada de alta precision**: con 262K tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales largos y documentacion de producto adjunta, y usar ZTC para derivar a un humano cuando la confianza cae por debajo de un umbral.
- **Razonamiento cientifico y asistencia a investigadores**: resolucion de problemas de nivel graduado en fisica, quimica y biologia (GPQA Diamond 93,43 %), util para revision de hipotesis, generacion de explicaciones tecnicas y contraste de resultados experimentales.
- **Generacion de codigo en produccion**: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, escribir tests y revisar diffs; el modo thinking permite trazar el razonamiento antes de aplicar cambios.
- **Agentes autonomos con gating de seguridad**: el mecanismo ZTC permite bloquear acciones (llamadas a APIs, escrituras en bases de datos, transacciones) cuando la confianza del modelo es baja, reduciendo el riesgo de acciones erroneas en produccion.
- **Router de LLM y guardarrailes**: el modelo puede actuar como clasificador de confianza para decidir si una consulta se resuelve con un modelo pequeno o se escala a uno mayor, o para filtrar respuestas antes de mostrarlas al usuario.
- **Analisis de documentacion tecnica y legal de gran volumen**: con 262K de contexto puede procesar contratos, papers o manuales completos en una sola pasada y responder preguntas con citas, marcando explicitamente las respuestas de baja confianza.
- **Evaluacion y benchmarking interno**: el framework FINAL Bench y los artefactos del modelo permiten reproducir evaluaciones de razonamiento y calibracion en entornos corporativos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| GPQA Diamond | Accuracy (greedy, muestra unica) | 93,43 % |

No se han publicado en la informacion disponible resultados de MMLU, MMLU-Pro, HumanEval, GSM8K ni de otras pruebas, pese a que las etiquetas del repositorio mencionan MMLU-Pro. Tampoco se ofrecen datos de latencia o throughput.

## Requisitos de hardware

- **VRAM estimada**: el repositorio FP8 ocupa 418,7 GB, por lo que la inferencia en FP8 requiere al menos 420-450 GB de memoria agregada, incluyendo overhead de KV cache para contextos largos.
- **GPU recomendadas**: multiples H100 (8x H100 80 GB es el escenario natural para FP8), o configuraciones equivalentes con A100 80 GB. El tag `h100` y `multi-gpu` confirman este enfoque.
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090, 3090, etc.) en ninguna configuracion razonable; se requeriria cuantizacion agresiva a 4 bits (no publicada en la informacion disponible) y aun asi superaria los 200 GB.
- **Opciones de despliegue**: vLLM y SGLang (declarados), servidor compatible con OpenAI, transformers con compressed-tensors. No se menciona soporte GGUF ni Ollama para este tamano.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-397B-ZTC | 403,6B totales / ~17B activos | 262K | 93,43 % (declarado) | Apache 2.0 | Hugging Face |
| Darwin-398B-JGOS | 397B MoE (bf16) | no disponible | 90,9 % (declarado) | Apache 2.0 | Hugging Face |
| Darwin-180B-RSI | 180B | no disponible | 94,44 % (declarado, #1 segun autor) | Apache 2.0 | Hugging Face |
| Qwen3.5-397B-A17B (backbone) | 397B / ~17B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Darwin y al backbone, ya que la informacion proporcionada no incluye resultados de modelos de terceros en GPQA Diamond. El autor afirma que Darwin ocupa el primer y tercer puesto del ranking de GPQA Diamond, pero no se aportan fuentes independientes que lo verifiquen.

## Limitaciones y advertencias

- **Resultados no verificados**: el 93,43 % de GPQA Diamond esta marcado como `verified: false` en el model-index; procede del propio autor y no ha sido replicado de forma independiente.
- **Riesgo de alucinacion**: aunque ZTC pretende mitigarlo, no elimina el problema; la calibracion del umbral de confianza requiere validacion en el dominio concreto de despliegue.
- **Idiomas**: el soporte esta optimizado para coreano e ingles; el rendimiento en castellano no esta documentado y podria ser inferior.
- **Coste de infraestructura**: 418,7 GB en FP8 implican un despliegue multi-GPU costoso; no es viable en entornos con una sola GPU o en edge.
- **Cobertura de benchmarks limitada**: solo se publica GPQA Diamond; no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de sesgo o toxicidad.
- **Documentacion incompleta**: no se detallan datos de entrenamiento, composicion del dataset, ni el funcionamiento interno de ZTC mas alla de la descripcion de marketing de la model card.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del backbone Qwen 3.5 y de los modelos de origen de los expertos trasplantados, ya que la model card no detalla la procedencia exacta de cada experto.
- **Fecha de creacion futura**: el repositorio figura creado el 2026-06-25, lo que conviene contrastar antes de asumir la madurez del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-397B-ZTC
- Sucesor Darwin-180B-RSI: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- Darwin-398B-JGOS: no disponible como enlace directo en la informacion proporcionada
- POCKET-35B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Darwin-36B-Opus: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Darwin-4B-Genesis: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Darwin-9B-NEG: https://huggingface.co/FINAL-Bench/Darwin-9B-NEG
- Darwin-28B-REASON: https://huggingface.co/FINAL-Bench/Darwin-28B-REASON
- Ourbox-35B-JGOS-GGUF: https://huggingface.co/FINAL-Bench/Ourbox-35B-JGOS-GGUF
- POCKET-EN-GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- POCKET-KR-GGUF: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- Sitio del autor (VIDRAFT): https://vidraft.net
- Backbone Qwen 3.5: no disponible como enlace directo en la informacion proporcionada
