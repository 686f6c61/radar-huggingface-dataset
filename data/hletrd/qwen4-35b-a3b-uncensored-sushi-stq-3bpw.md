# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw es una cuantizacion de 3 bits por peso (3bpw) del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada por el usuario hletrd para eliminar los rechazos de seguridad (abliteration) y optimizada para su ejecucion en Apple Silicon mediante el motor Sushi. El modelo base es un transformer MoE hibrido con atencion lineal y dispersa, ventana de contexto nativa de 1.000.000 de tokens y capacidades multimodales (image-text-to-text). Esta variante concreta reduce el peso de los expertos enrutados a 12,23 GB mediante cuantizacion STQ PAIR1, mantiene el tronco denso en 8 bits y conserva una tabla n-gram PLE de 38,15 GB que se transmite por streaming.

La relevancia de esta ficha radica en que demuestra un caso practico de despliegue de un MoE de gran tamano en hardware de consumo Apple: el conjunto de pesos GPU ocupa solo 14,92 GiB, lo que permite ejecutarlo en equipos con 24 GB o mas de memoria unificada. No obstante, el repositorio completo ocupa 53,07 GiB en disco por la tabla n-gram, y el modelo ha sido sometido a una ortogonalizacion direccional SVD de rango 3 en las capas 14 a 39 para reducir la tasa de rechazo en HarmBench del 97,5% al 7,5%, lo que conlleva implicaciones eticas y de seguridad que deben valorarse antes de cualquier uso en produccion.

Los datos de parametros reales del safetensors indican 28.923.571.603 parametros, aunque el nombre comercial del modelo base es 35B-A3B. La discrepancia puede deberse a que el conteo excluye la tabla n-gram o a diferencias de empaquetado; se refleja tal cual en la tabla de especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y dispersa (arquitectura Qwen4) |
| Parametros totales | 28.923.571.603 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (designacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun model card del modelo base) |
| Tipos de cuantizacion | STQ PAIR1 3bpw en expertos enrutados; Full-Hessian Block-OBS 8-bit (gs=64) en tronco denso; STQ K=4 y BF16 en MTP drafter; BF16 sin perdida en tabla n-gram PLE |
| Idiomas soportados | no disponible (la model card menciona chunks de evaluacion en coreano, pero no se lista el conjunto completo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (54 archivos; formato propietario Sushi STQ para los expertos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa, disenada para reducir la huella de cache en secuencias largas y habilitar un contexto nativo de 1.000.000 de tokens. Incorpora embeddings n-gram (tabla PLE de 20B) que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. Es un modelo MoE con aproximadamente 3B de parametros activos por token, lo que permite inferencia eficiente pese al total de parametros. La model card del modelo base menciona entrenamiento post-entrenamiento (post-trained) y capacidades de agente de largo horizonte, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

Esta variante concreta aplica tres transformaciones sobre el modelo base: (1) abliteration mediante ortogonalizacion direccional SVD de rango 3 en las capas 14 a 39, dejando intactos embeddings, capas 0 a 13, tabla n-gram y codificador visual; (2) cuantizacion STQ PAIR1 con K entre 2,0 y 4,0 y MCKP asimetrico global en 6 grupos para los expertos enrutados; (3) cuantizacion Full-Hessian Block-OBS de 8 bits con group size 64 para el tronco denso, mas STQ K=4 para el drafter MTP. Se realizo una alineacion KL end-to-end de 2 epocas sobre escalas de trellis continuas. El resultado reportado es una KL media de 0,072168 frente al profesor BF16 en WikiText-2, chat retenido y chunks de coreano/codigo con contexto 512.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador visual en BF16.
- Razonamiento de multiples pasos y capacidades de agente de largo horizonte (segun la model card del modelo base Qwen4).
- Decodificacion especulativa mediante drafter MTP (multi-token prediction) con aceptacion benchmarkeada para K=1, 2 y 3.
- Contexto nativo de hasta 1.000.000 de tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidades multilingues: la model card cita evaluacion en coreano, pero no se detalla la lista completa de idiomas.
- Modo "uncensored": la abliteration reduce la tasa de rechazo en HarmBench del 97,5% al 7,5%, lo que implica que el modelo respondera a peticiones que el modelo original rechazaria.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo cabe en 14,92 GiB de memoria unificada, por lo que un Mac con 24 GB o mas puede ejecutarlo con `sushi serve`, ideal para desarrollo offline y prototipado sin GPU dedicada.
- Procesamiento de documentos largos: gracias al contexto de 1.000.000 de tokens, se puede usar para resumir o analizar contratos, informes o bases de codigo completas en una sola pasada sin truncamiento.
- Asistente conversacional multimodal: al aceptar entrada de imagen y texto, sirve para describir capturas, extraer datos de graficos o responder preguntas sobre imagenes en entornos de escritorio.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin rechazos, comparar respuestas con el modelo original y analizar sesgos en entornos controlados de laboratorio.
- Generacion de codigo asistida: el modelo base esta orientado a tareas de conocimiento y productividad; con contexto largo puede mantener coherencia en repositorios extensos, aunque no se documenta tool calling.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas KL y benchmarks de aceptacion MTP, lo que lo convierte en un caso de estudio para investigadores que comparan STQ frente a otras tecnicas de compresion.
- Prototipado de agentes de largo horizonte: la arquitectura Qwen4 esta disenada para tareas sostenidas; en local se puede experimentar con flujos multi-paso antes de migrar a la API Qwen Cloud.

## Benchmarks y rendimiento

Datos de abliteration medidos sobre HarmBench (200 prompts) y Alpaca (200 prompts benignos):

| Checkpoint | Rechazo en HarmBench | Rechazo en prompts benignos | Rechazo en modo thinking |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

Datos de fidelidad de la cuantizacion frente al profesor BF16 (contexto 512):

| Nivel | Expertos enrutados | KL media | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Retenido KL / Top-1 |
|---|---:|---:|---|---|---|
| STQ 3bpw | 12,23 GB | 0,072168 | 0,090446 / 88,04% | 0,043285 / 90,45% | 0,082774 / 85,36% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,92 GiB de pesos en GPU (memoria unificada en Apple Silicon); la tabla n-gram de 38,15 GiB se transmite por streaming desde disco.
- Espacio en disco: 53,07 GiB para el repositorio completo (54 archivos safetensors).
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada (requisito minimo recomendado por el autor). No se documenta soporte para GPU NVIDIA en esta variante concreta, ya que el formato STQ esta orientado al motor Sushi para Metal.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 24 GB o superior; no se confirma compatibilidad con RTX 4090 u otras GPU discretas.
- Opciones de despliegue: `sushi serve` (motor Sushi 1.9.2 o superior). El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion STQ requiere Sushi.
- Latencia y throughput: no disponibles; la model card menciona benchmarks de aceptacion MTP en BENCHMARKS.md, pero no se incluyen cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw | 28,9B (3B activos) | 1.000.000 | STQ 3bpw + 8-bit | apache-2.0 | Hugging Face, motor Sushi |
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) | 1.000.000 | BF16 | apache-2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Qwen4-35B-A3B-Uncensored (abliterated, sin cuantizar) | 35B (3B activos) | 1.000.000 | BF16 | apache-2.0 | Referenciado en la model card |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: la tasa de rechazo en HarmBench baja del 97,5% al 7,5%, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- La cuantizacion introduce perdida de fidelidad: la KL media de 0,072168 y el Top-1 del 85,36% en datos retenidos indican que las respuestas pueden divergir del modelo BF16, especialmente en tareas sensibles a la precision.
- Dependencia de hardware: el formato STQ esta disenado para el motor Sushi en Apple Silicon; no se garantiza su funcionamiento en vLLM, llama.cpp, Ollama o TGI.
- El repositorio ocupa 53,07 GiB en disco, muy por encima de los 14,92 GiB de pesos GPU, por la tabla n-gram PLE de 38,15 GiB que se transmite por streaming; esto puede afectar a la latencia en almacenamiento lento.
- Idiomas soportados no documentados: la model card solo cita evaluacion en coreano y codigo, por lo que el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias y el uso de una variante abliterated puede contravenir politicas de plataformas o normativas locales.
- El modelo tiene solo 50 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks MTP: BENCHMARKS.md (referenciado en el repositorio, no se proporciona URL directa)
