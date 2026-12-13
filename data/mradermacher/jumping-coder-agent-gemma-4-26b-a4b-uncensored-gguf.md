# mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de la familia Gemma 4, con 25.233.142.046 parametros totales y una configuracion A4B (aproximadamente 4.000 millones de parametros activos por token). El modelo original fue publicado por el usuario master-is-six y esta orientado a tareas de programacion, uso como agente y tool calling, con un proceso de abliteration que elimina los mecanismos de rechazo (zero-refusal, dual-mode-uncensored). Esta ficha documenta la version GGUF cuantizada por mradermacher.

El repositorio ofrece cuantizaciones estaticas en formato GGUF desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), ademas de dos variantes del proyector multimodal (mmproj-Q8_0 y mmproj-f16) que confirman capacidad de vision. La licencia declarada es Apache 2.0 y los idiomas soportados segun la model card son ingles y chino.

Su relevancia practica radica en que permite desplegar un modelo de 26B con activacion de ~4B en hardware de consumo, manteniendo soporte de tool calling y vision, y sin las capas de rechazo tipicas de los modelos alineados, lo que lo hace atractivo para pipelines de agentes automatizados que requieren baja friccion en las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), variante Gemma 4 con configuracion A4B |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de la familia Gemma 4, identificado en los tags como gemma-4-26b-a4b. La nomenclatura A4B indica que, pese a los 25,2B parametros totales, solo se activan aproximadamente 4B por token, lo que reduce el coste computacional de inferencia de forma significativa frente a un modelo denso del mismo tamano. El modelo incorpora un proyector multimodal (mmproj) que habilita entrada de imagenes, y esta post-entrenado para tareas de coding, agentes y tool calling.

El proceso de alineacion incluye una fase de abliteration que elimina la direccion de rechazo en el espacio de activaciones, dando lugar a un comportamiento zero-refusal y dual-mode-uncensored. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion de mradermacher es estatica (quantize_version 2, output_tensor_quantised 1) y se ofrece tambien una version con quants ponderados/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Generacion de codigo y asistencia a programacion (tag coding).
- Tool calling y function calling, orientado a integracion con frameworks de agentes.
- Razonamiento multi-paso para flujos de agente.
- Capacidad multimodal de vision mediante el proyector mmproj (Q8_0 o f16).
- Comportamiento uncensored/abliterated: sin rechazos por defecto (zero-refusal).
- Modo dual de respuesta segun la configuracion de uncensored.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Agentes de codigo autonomos: el modelo puede ejecutar bucles de razonamiento multi-paso con tool calling para leer repositorios, ejecutar tests y proponer parches, aprovechando su entrenamiento especifico en coding y agentes.
- Asistente de programacion en IDE: con cuantizacion Q4_K_M (16,9 GB) se puede servir en una GPU de 24 GB para autocompletado y explicacion de codigo con baja latencia gracias a la activacion de solo ~4B parametros por token.
- Automatizacion de pipelines CI/CD: integrado via API compatible con endpoints, puede revisar diffs, generar mensajes de commit y clasificar fallos de build en un flujo automatizado.
- Procesamiento de documentacion tecnica con imagenes: el proyector mmproj permite extraer informacion de diagramas de arquitectura, capturas de error o esquemas en documentacion, combinando vision y texto.
- Agentes de atencion al cliente sin filtros de rechazo: util en entornos internos donde se requiere que el modelo responda a consultas tecnicas sensibles (por ejemplo, seguridad ofensiva autorizada) sin bloqueos.
- Generacion de codigo en produccion con despliegue local: al caber en GPUs de consumo con Q4, permite mantener el codigo y los prompts dentro de la infraestructura propia, evitando dependencias de APIs externas.
- Investigacion sobre alineacion y abliteration: sirve como objeto de estudio para comparar el comportamiento de un modelo abliterated frente a su version alineada en tareas de rechazo y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~11 GB con Q2_K hasta ~27 GB con Q8_0; Q4_K_M requiere ~17 GB y Q5_K_M ~19 GB. A estas cifras hay que sumar el espacio de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para Q8_0 y contextos largos; GPUs de 16 GB (RTX 4080, 4070 Ti Super) limitadas a Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB con Q2_K a Q3_K_L.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para el modelo base en safetensors; LM Studio para uso local; el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la activacion de ~4B parametros por token deberia reducir el coste frente a un modelo denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (esta ficha) | 25,2B | ~4B | no disponible | Apache 2.0 | GGUF, safetensors |
| Gemma 4 26B A4B (base alineado) | 25,2B | ~4B | no disponible | Apache 2.0 | safetensors |
| Modelos MoE de ~20-30B con ~4B activos de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la informacion proporcionada; la comparativa se limita al modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Al ser un modelo abliterated/zero-refusal, no aplica filtros de seguridad: puede generar contenido danino, ofensivo o ilegal si se le solicita; no es apto para exposicion directa a usuarios finales sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el proceso de abliteration puede aumentar la confianza en respuestas incorrectas al eliminar mecanismos de cautela.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en ventanas largas sin verificacion empirica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara la misma licencia; conviene verificar las condiciones del modelo original de master-is-six antes de un despliegue en produccion.
- La cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo dia (2026-12-10), lo que sugiere poca validacion comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.
- El tamano del repo (184,9 GB) incluye todas las cuantizaciones; la descarga debe hacerse archivo por archivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
