# halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin

## Resumen
Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin es una version cuantizada en INT4 del modelo vision-lenguaje NVIDIA Nemotron 3.5 Super VL (120B-A12B), un MoE multimodal de arquitectura hibrida Mamba-2 + atencion + capas MoE. Ha sido publicada por el usuario halt95 como derivado independiente (no avalado por NVIDIA) y empaquetada para el motor de inferencia Merlin 3.0.3.4.

El problema que resuelve es el coste de memoria del checkpoint original: la cuantizacion W4A16 reduce el modelo de BF16 (232 GiB) a aproximadamente 68 GiB, permitiendo servir la ventana de 1M de tokens en apenas cuatro GPUs de 24 GB (validado con 4x RTX 3090). Incluye soporte de decodificacion especulativa mediante una capa MTP y caché KV en FP8 E4M3 gestionada por el motor.

Es relevante ahora porque demuestra que un modelo MoE multimodal de 120B parametros totales con contexto de un millon de tokens puede ejecutarse en hardware Ampere (sm86) de gama consumidor-profesional, con throughput reportado de 178/145 tok/s en decodificacion y 5,141 tok/s de prefill sobre 4x RTX 3090.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: capas Mamba-2, atencion y MoE (nemotron_h_omni); vision encoder + projector |
| Parametros totales | 120B (modelo base); los pesos presentes en el repo suman 19.958.603.272 parametros efectivos cuantizados |
| Parametros activos | 12B (denominacion A12B del modelo base) |
| Longitud de contexto | 1M de tokens |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128 simetrico, proyecciones Mamba-2 INT8 por canal, proyecciones latentes/atencion MTP INT8 g128, resto BF16; KV cache FP8 E4M3 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | safetensors (compressed-tensors), vllm, custom_code |

## Arquitectura y entrenamiento
El modelo base de NVIDIA combina capas Mamba-2 (state space model), capas de atencion y capas MoE con 512 expertos enrutados por capa en 40 capas. La cuantizacion de halt95 mantiene en BF16 la atencion principal (8 capas), las proyecciones latentes, los expertos compartidos, los routers, convoluciones, embeddings, lm_head (que actua tambien como draft head), el vision encoder y el projector. Los expertos enrutados y la capa MTP se cuantizan a INT4 g128 simetrico, y las proyecciones Mamba-2 y la atencion MTP a INT8.

Incluye una capa MTP (multi-token prediction) que habilita decodificacion especulativa. La model card menciona el modo thinking (etiquetas think) activo en los benchmarks y una ventana de contexto de 1M con un pool KV de 1,856,367 tokens en 4x RTX 3090. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF/DPO.

## Capacidades
- Generacion de texto y razonamiento en modo thinking (etiquetas think activadas durante las pruebas).
- Comprension de imagenes: pipeline image-text-to-text con vision encoder y projector, apto para tareas visuales descriptivas.
- Procesamiento de contexto largo: ventana de 1M de tokens, con pruebas reportadas sobre prompts de 107K tokens.
- Capacidades conversacionales multi-turno.
- Multiidioma: ingles, castellano, frances, aleman, italiano y japones.
- Decodificacion especulativa via capa MTP impulsada por el motor Merlin.
- Integracion con servidor OpenAI-compatible del motor Merlin.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso
- Analisis de documentos largos con imagenes: procesar manuales tecnicos o contratos de cientos de paginas con graficos incrustados, aprovechando el 1M de contexto y la rama vision para razonar sobre tablas y diagramas en una sola ventana.
- Atencion al cliente multimodal: conversaciones multi-turno con capturas o fotos adjuntas; el modo thinking y el multilingue (6 idiomas) permiten atender consultas de usuarios europeos y japoneses con un mismo checkpoint.
- Despliegue en hardware Ampere de gama consumidor-profesional: servir el modelo en 4x RTX 3090 o 4x RTX 4090 para equipos que no disponen de A100/H100, con throughput documentado de 178 tok/s en decodificacion (un stream) y 603 tok/s agregados a 8 peticiones concurrentes.
- Auditoria y analisis de codigo con contexto de repositorio: cargar repositorios grandes y documentacion tecnica para preguntas de arquitectura o revisiones; el contexto 1M evita trocear agresivamente el material.
- Resumen y Q&A de bibliotecas de imagenes: indexar lotes de imagenes con descripciones y realizar preguntas cruzadas varias imagenes dentro de la misma conversacion con la ventana KV de 1.85M tokens.
- Investigacion en interpretabilidad y evaluacion de cuantizacion: comparar este W4A16 frente al BF16 base con el mismo prompt set para medir degradacion de calidad en tareas visuales y long-context.
- Prototipado de pipelines VLM en I+D: usar Merlin + vllm para pruebas rapidas sin recursos de datacenter, con servidor OpenAI-compatible y arranque automatizado via setup.sh.

## Benchmarks y rendimiento
| Metrica | Valor | Hardware |
|---|---|---|
| Decodificacion, un stream (4K) | 178 tok/s | 4x RTX 3090 |
| Decodificacion, un stream (262K) | 145 tok/s | 4x RTX 3090 |
| Decodificacion agregada, 8 concurrentes | 603 tok/s | 4x RTX 3090 |
| Prefill (prompt de 107K) | 5,141 tok/s | 4x RTX 3090 |
| Contexto maximo | 1M (pool KV 1,856,367 tokens) | 4x RTX 3090 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 68 GiB en disco y repartidas entre GPUs; reparto tipico de 17 GiB por GPU en 4x 24 GB segun el checkpoint.
- Configuracion validada: 4x RTX 3090 (24 GB) con contexto 1M y pool KV 1,856,367 tokens.
- Configuracion en pruebas: 4x RTX 4090 (24 GB).
- Cabe en GPUs consumer/prosumer: si, en 4x RTX 3090 (Ampere, sm86) y previsiblemente 4x RTX 4090; no cabe en una sola GPU de 24 GB por tamano del checkpoint.
- Opciones de despliegue: motor Merlin 3.0.3.4 (setup.sh con flag --model nemotron-super-vl, servidor OpenAI-compatible en 127.0.0.1:8000), vllm; llama.cpp, Ollama y TGI no figuran como soportados en la informacion disponible.
- Host RAM: no medida segun la model card.
- Disco: aproximadamente 68 GiB mas el motor y caches.
- Latencia y throughput: ver tabla de benchmarks (decodificacion 178/145 tok/s, 603 tok/s agregados a 8, prefill 5,141 tok/s a 107K).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin | 120B totales / 12B activos | 1M | OpenMDW 1.1 | Merlin 3.0.3.4, vllm | Cuantizado INT4/INT8; 4x RTX 3090 |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B / 12B activos | 1M | OpenMDW 1.1 | no disponible en la ficha | Sin cuantizar; ~232 GiB segun la card |
| 4x RTX 4090 (variante) | N/A | 1M | N/A | En pruebas | No confirmada todavia |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (MoE multimodal con contexto 1M y cuantizacion W4A16).

## Limitaciones y advertencias
- Derivado independiente de halt95; no esta avalado por NVIDIA ni por el equipo de Nemotron.
- La cuantizacion W4A16 puede inducir degradacion de calidad frente al BF16 base; no se publican metricas de degradacion en la informacion disponible.
- Riesgo de alucinacion no cuantificado; el modo thinking puede incrementar latencia y no se documenta el efecto en calidad.
- Cobertura idiomatica limitada a los seis idiomas listados; no se garantiza rendimiento fuera de ellos.
- Licencia OpenMDW 1.1: revisar terminos concretos antes de uso comercial productivo; la model card lo marca como license: other con enlace al archivo LICENSE.
- Requiere multiples GPUs; no cabe en una sola tarjeta de 24 GB.
- Requiere el motor Merlin 3.0.3.4 especificamente; el despliegue con vllm o aceleradores alternativos no esta documentado en esta version.
- La RAM de host no se ha medido y puede ser un cuello de botella en maquinas pequeñas al cargar 68 GiB de checkpoint.
- No se documenta soporte de tool calling ni agentes; validar antes de integrar en pipelines automatizados.
- Estado de la configuracion en 4x RTX 4090: en pruebas, no confirmada.

## Enlaces
- Hugging Face: https://huggingface.co/halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Motor Merlin: https://github.com/halt95/merlin-engine
- Motor Merlin (rama merlin-v3.0.3.4): https://github.com/halt95/merlin-engine/tree/merlin-v3.0.3.4
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Super-VL-BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Hardware matrix: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Licencia OpenMDW 1.1: https://huggingface.co/halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin/blob/main/LICENSE
