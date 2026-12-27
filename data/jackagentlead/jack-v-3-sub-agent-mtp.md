# JackAgentLead/Jack-v.3-Sub-Agent-MTP

## Resumen

Jack-v.3-Sub-Agent-MTP es un modelo derivado (fine-tune y reempaquetado en GGUF) del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, publicado por el desarrollador independiente Jonathan Michael Langford (usuario JackAgentLead) dentro del proyecto Jack Kernel. Se trata de un modelo multimodal de tipo imagen-texto-a-texto, orientado a flujos agénticos con soporte de tool calling y a la integración con llama.cpp, LM Studio y Jan.ai.

El interés principal del artefacto es su enfoque de calibración: según el autor, el modelo base está cuantizado de forma agresiva (2,25 bits por peso en la proyección de salida) y, aunque iguala las predicciones del modelo en precisión completa en más del 95 % de los casos en evaluación con teacher forcing, falla en bucles agénticos cerrados (auto-revisión circular, rupturas del protocolo de herramientas). Jack v.3 introduce un chat template sin etiquetas literales de razonamiento y ajusta a FP16 las escalas de bloque de 14 de las 248.320 filas (0,0056 %) de output.weight en el GGUF.

El modelo se apoya en una arquitectura de tipo transformer con una capa MTP (multi-token prediction) y un proyector multimodal separado, con 27 B de parámetros nominales según el nombre del modelo base. La ventana de contexto de 256.000 posiciones aparece de forma indirecta en el whitepaper del autor, que habla de 20 concurrencias a 256.000 de contexto en 16 GB de VRAM con caché KV Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa MTP (multi-token prediction) y proyector multimodal; 49 pares KV, 866 tensores segun el whitepaper del autor |
| Parametros totales | no disponible (el nombre del modelo base indica 27B, dato no verificado en el modelo final) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificacion oficial; el whitepaper menciona ejecuciones exitosas a 256.000 posiciones |
| Tipos de cuantizacion | GGUF cuantizado (se cita Q2_0 del modelo base y 2,25 bits/peso en output.weight); no se enumeran cuantizaciones del modelo final |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 8,8 GB; el whitepaper cita 7,37 GiB y 866 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base prism-ml/Ternary-Bonsai-2.5-27B, un transformer multimodal con un proyector de visión que debe cargarse junto al modelo para habilitar la modalidad VL completa. Incluye una capa MTP adicional (el whitepaper menciona que output.weight se comparte con blk.64.nextn.shared_head_norm.weight), lo que permite decodificación especulativa con el draft head de la MTP; el autor recomienda MTP Max 2 y MTP Min 0.

No se ofrecen detalles del dataset de entrenamiento del base ni datos de pre-entrenamiento (tokens, composición, RLHF/DPO). El trabajo diferencial de Jack v.3 es una calibración denominada Trace-Driven Anchor Calibration: eliminar las etiquetas literales de razonamiento del chat template y reescalar a FP16 las escalas de bloque de 14 filas de output.weight (SHA-256 del template: 3103d9d3f834b75a) para corregir bucles regresivos de auto-duda y fugas de texto antes de las llamadas a herramientas, sin alterar offsets de los 866 tensores ni la alineación del draft head MTP.

La validación reportada por el autor se hizo sobre un protocolo de 5 brazos y semillas (6, 523, 911), top_k = 20 y max_tokens = 32.768: 15/15 (100 %) de éxito con 49.972 tokens de razonamiento, 0 fugas de prosa en turnos de herramienta, 0 stub calls y 0 timeouts, frente a 14/15 y 10 fugas del base bloqueado y 13/15 y 79.572 tokens de razonamiento del template ligero sin filas ajustadas. Todos estos números provienen exclusivamente del whitepaper del autor y no están verificados de forma independiente.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Razonamiento con modo pensamiento ("thinking") y con etiquetas think gestionadas por el chat template sin etiquetas literales.
- Tool calling / function calling orientado a flujos agénticos y sesiones de tipo MCP.
- Capacidades de agente y razonamiento multi-paso, con énfasis en estabilidad de bucles y protocolo de llamadas.
- Multimodalidad imagen-texto-a-texto (visión) siempre que se cargue el proyector multimodal incluido.
- Decodificación especulativa mediante la capa MTP incluida.
- Compatibilidad declarada con endpoints y librería llama.cpp (LM Studio, llama.cpp, Jan.ai).
- Idiomas específicos: no disponibles en la información.

## Casos de uso

- Orquestación de subagentes: el perfil del modelo está diseñado para tareas de sub-agente con múltiples turnos de herramienta; según el autor es ejecutable con 20 concurrencias a 256.000 de contexto con caché KV Q4 en 16 GB de VRAM.
- Automatización de desarrollo con tool calling: integrar el modelo en un agente de código que invoque linters, compiladores o APIs mediante function calling, evitando las fugas de prosa antes de la llamada que el autor corrige con el template y la calibración.
- Análisis de imágenes en escritorio local: usando el proyector multimodal, clasificar o resumir capturas, diagramas o documentos escaneados sin salir del equipo.
- Asistente local en LM Studio o Jan.ai: cargar el GGUF junto al proyector de visión para conversaciones con razonamiento activado y ajustes recomendados (Repeat Penalty 1,1; Top K 20; MTP 0-2).
- Prototipado de agentes MCP: servidores de herramientas locales con protocolo MCP donde el autor reporta cero stub calls en el protocolo de validación del whitepaper.
- Inferencia especulativa en llama.cpp: aprovechar la capa MTP para reducir latencia en generación larga sobre hardware consumer.
- Evaluación comparativa de cuantizaciones extremas: servir como referencia de estudio de cómo el ajuste de salida aclimata modelos ternarios o de 2 bits para uso agéntico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único resultado reportado es el experimento propio del autor sobre su tarea de subagente/MCP:

| Brazo experimental | Exito | Tokens de razonamiento | Fugas de prosa | Stub calls | Timeouts |
|---|---|---|---|---|---|
| Jack-LeanTemplate + 14 filas FP16 | 15/15 (100 %) | 49.972 | 0 | 0 | 0 |
| Base bloqueado xhigh | 14/15 | 50.944 | 10 | no disponible | no disponible |
| Template ligero sin filas ajustadas | 13/15 | 79.572 | 0 | no disponible | no disponible |

El autor además incluye una "Benchmark Results: Trust Me, Bro: 110 %" que no debe interpretarse como métrica técnica real. Las condiciones del protocolo (3 semillas, 15 ejecuciones por brazo, top_k = 20, max_tokens = 32.768) son las declaradas en el whitepaper y no han sido replicadas de forma independiente.

## Requisitos de hardware

- El whitepaper reporta 20 concurrencias a 256.000 de contexto con caché KV Q4 en 16 GB de VRAM, en una mezcla de razonamiento activado y desactivado. No es una medición independiente.
- Tamaño del repo: 8,8 GB (el GGUF citado en el whitepaper: 7,37 GiB). Ese peso determina el presupuesto mínimo de VRAM o RAM; la caché KV a 256.000 posiciones dominará el consumo.
- GPU recomendadas: no disponibles en la información, mas allá de la referencia a un equipo de 16 GB VRAM usado por el autor. GPUs consumer de 16 GB o más (por ejemplo, clase RTX 4080/4090) serían el rango mínimo declarado, sin datos de throughput.
- Cabe en GPU consumer según el autor; no hay mediciones para GPUs de datacenter (A100, H100).
- Opciones de despliegue: llama.cpp (librería declarada), LM Studio, Jan.ai y, por compatibilidad GGUF, vLLM con backend llama.cpp; no confirmado para TGI ni Ollama.
- Latencia y throughput: no disponibles; la capa MTP está pensada para decodificación especulativa, pero no se publican cifras.
- Ajustes recomendados por el autor: Repeat Penalty 1,1; Top K 20; MTP Max 2; MTP Min 0; caché KV Q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Jack-v.3-Sub-Agent-MTP | 27B nominales (no verificado) | 256.000 reportado | Agéntico multimodal + MTP | Apache 2.0 | GGUF; calibración de salida FP16 en 14 filas |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B nominales (no verificado) | no disponible | Base cuantizado ternario/Q2 | no disponible | Modelo base; el autor reporta 14/15 con xhigh bloqueado |
| Modelos agénticos GGUF de tamaño similar (por ejemplo, familias Qwen 27B/32B) | no disponible | no disponible | Agéntico/tool calling | no disponible | Comparativas reales no disponibles en la información |

No hay comparaciones independientes con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de rendimiento provienen del whitepaper del autor; no hay replicación independiente ni benchmarks públicos.
- Las métricas de calidad por cuantización (2,25 bits/peso en la proyección de salida) implican un riesgo real de degradación que el ajuste de 14 filas no corrige en general; el propio autor describe el fallo del base en bucles agénticos.
- La calibración depende del chat template concreto (SHA-256 3103d9d3f834b75a); usar otro template o ignorar los ajustes de muestreo recomendados puede reproducir los bucles y las fugas de prosa.
- El proyector multimodal debe cargarse aparte; sin él, las capacidades de visión no están disponibles.
- Idiomas soportados no disponibles; la evaluación reportada es en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base del que deriva puede imponer condiciones adicionales que no figuran en la información disponible.
- No se han publicado datos de sesgos, alucinación o comportamiento fuera del dominio agéntico evaluado.
- Los parámetros totales y la ventana de contexto no están verificados en este repositorio: el tamaño de pesos no debe inferirse del recuento de parámetros.
- Publicación reciente (23 de diciembre de 2026) con 517 descargas y 1 like: comunidad mínima y poca evidencia externa.

## Enlaces

- Hugging Face: https://huggingface.co/JackAgentLead/Jack-v.3-Sub-Agent-MTP
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio del proyecto: https://github.com/mlangford75-lgtm/Jack-Kernel
