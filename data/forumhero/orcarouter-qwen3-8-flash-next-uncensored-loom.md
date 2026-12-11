# Forumhero/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom

## Resumen

Forumhero/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom es un paquete de despliegue para el runtime AMD Loom del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante "abliterated" (sin censura) de la arquitectura Qwen/Qwen3.8-Flash-Next desarrollada por Qwen. El paquete no contiene pesos nuevos: empaqueta los pesos GGUF en cuantización UD-Q4_K_XL publicados por johnlockejrr (5 shards de texto mas un mmproj F16 para vision) junto con el IR de programas de Loom extraido del catalogo loom-fun/unsloth-Qwen3.8-Flash-Next-loom en el commit 93d2bc98.

El objetivo del paquete es ofrecer una via de inferencia optimizada para hardware AMD Strix Halo (Radeon 8060S) mediante hrx-loom 0.3.0, incorporando decodificacion especulativa con un drafter MTP compartido en Q8_0 y soporte multimodal imagen-texto. Segun las mediciones del autor, Loom supera a llama.cpp (ROCm b12588) entre un 25 % y un 32 % en decodificacion de un solo stream y entre un 187 % y un 252 % en prefill, con una tasa de aceptacion de tokens drafted del 65,5 %.

La relevancia actual es doble: por un lado demuestra el rendimiento de un runtime alternativo (Loom) frente a llama.cpp sobre GPU integrada AMD; por otro, distribuye una variante sin censura de un modelo Qwen reciente con licencia MIT, lo que facilita su uso comercial aunque con las advertencias de seguridad que implica un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-Flash-Next), con decodificacion especulativa MTP; IR de Loom |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se miden escenarios de hasta 32k tokens en benchmarks) |
| Tipos de cuantizacion | UD-Q4_K_XL (5 shards de texto), F16 (mmproj de vision), Q8_0 (drafter MTP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (texto y vision) mas IR de Loom (model.json, program/**) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, de Qwen, sobre el que se ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) por parte de orcarouter para producir la variante Uncensored. El paquete Loom no modifica los pesos: los sirve en cuantizacion UD-Q4_K_XL y anade un cabezal de vision mediante mmproj F16, lo que habilita entrada imagen-texto. La decodificacion especulativa se apoya en un drafter MTP compartido (mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf) con profundidad 3, alineado con el IR 93d2bc98.

El IR de programas de Loom (grafted desde loom-fun/unsloth-Qwen3.8-Flash-Next-loom) incorpora carriles de prefill por expertos, decodificacion GDN fusionada y cache PLE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat compatible con la API OpenAI (`/v1/chat/completions`).
- Entrada multimodal imagen-texto mediante el mmproj F16 y partes `image_url` al estilo OpenAI.
- Modo thinking activable o desactivable mediante `chat_template_kwargs.enable_thinking`.
- Decodificacion especulativa con MTP compartido (profundidad 3) para acelerar la generacion.
- Prefill de documentos largos (hasta 32k tokens medidos) con throughput sostenido.
- Servicio concurrente de multiples streams (medido con 4 streams agregados).
- Comportamiento sin censura en las respuestas (variante abliterated), lo que incluye menor rechazo a peticiones que el modelo base rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con AMD Strix Halo: el paquete esta disenado especificamente para hrx-loom 0.3.0 sobre Radeon 8060S, con un rendimiento de decodificacion de 41-45 tok/s y prefill de 1.300-1.600 tok/s, lo que permite servir un asistente conversacional en hardware integrado sin GPU dedicada.
- Procesamiento de documentos largos: el prefill sostenido de aproximadamente 1.500 tok/s hasta 32k tokens hace viable resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Analisis de imagenes con descripcion textual: gracias al mmproj F16 y a las partes `image_url`, se puede usar para captioning, extraccion de datos de capturas o asistencia sobre diagramas.
- Despliegue de un endpoint compatible con OpenAI: el servidor Loom expone `/v1/chat/completions`, por lo que se puede integrar como backend en aplicaciones existentes que ya consuman la API de OpenAI sin cambios de codigo.
- Experimentacion con modelos sin censura en entornos controlados: util para investigacion sobre refusal, alineacion y comportamiento de modelos abliterated, siempre con las salvaguardas adecuadas.
- Benchmarking de runtimes de inferencia: el paquete incluye mediciones comparativas frente a llama.cpp y permite reproducir la metodologia (perf.py, c4_steady.py) para evaluar Loom en otros equipos.
- Servicio concurrente de baja latencia: con 4 streams agregando 72,2 tok/s, puede atender a varios usuarios simultaneos en un unico nodo Strix Halo.

## Benchmarks y rendimiento

Mediciones del autor sobre Strix Halo / Radeon 8060S (Pop!_OS 24.04), medianas de 3 sesiones, thinking off, sin cache de prefijo:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 34,6 | 45,5 | +32 % | 106,7 | 43 % |
| Decode tok/s, contexto 2k | 32,7 | 41,0 | +25 % | 105,9 | 39 % |
| Decode tok/s, contexto 32k | 25,9 | 41,6 | +61 % | 105,6 | 39 % |
| Prefill tok/s, documento 1k | 465,4 | 1336,4 | +187 % | 3584,9 | 37 % |
| Prefill tok/s, documento 2k | 496,9 | 1547,3 | +211 % | 3541,7 | 44 % |
| Prefill tok/s, documento 8k | 508,3 | 1592,4 | +213 % | 3452,9 | 46 % |
| Prefill tok/s, documento 16k | 480,4 | 1538,8 | +220 % | 3449,5 | 45 % |
| Prefill tok/s, documento 32k | 432,6 | 1522,3 | +252 % | 3442,9 | 44 % |
| 4 streams, decode agregado tok/s | 60,1 | 72,2 | +20 % | 143,4 | 50 % |
| Decodificacion especulativa, tokens aceptados | — | 65,5 % | — | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete usa 5 shards UD-Q4_K_XL mas un mmproj F16, lo que en conjunto ocupa varios gigabytes y esta pensado para memoria unificada de Strix Halo (hasta 228 GB/s de ancho de banda).
- GPU recomendadas: AMD Strix Halo / Radeon 8060S es el objetivo declarado. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en equipos con APU AMD Strix Halo (memoria unificada). No se confirma compatibilidad con GPUs consumer NVIDIA.
- Opciones de despliegue: hrx-loom >= 0.3.0 con `loom-fetch` y `loom-serve`, dispositivo `amdgpu://`, `pool_backing=fixed`. No se debe anadir `--parameter_mode=preload` en 0.3.x. Solo un servidor GPU-bound por equipo Strix Halo. Tambien existe la ruta llama.cpp (ROCm b12588) con el mismo GGUF.
- Latencia y throughput: decodificacion 41-45 tok/s en un stream, prefill 1.336-1.592 tok/s, 72,2 tok/s agregados con 4 streams, aceptacion MTP del 65,5 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orcarouter-Qwen3.8-Flash-Next-Uncensored-loom (este) | no disponible | no disponible (medido hasta 32k) | 45,5 tok/s decode, 1.592 tok/s prefill en Strix Halo | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Qwen) |
| johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF companion) |
| unsloth/Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (incluye drafter MTP) |

No se dispone de datos de parametros, contexto ni benchmarks de calidad de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: se ha eliminado deliberadamente parte del comportamiento de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o inseguro. No apto para exposicion publica sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una variante abliterated, la calibracion puede diferir del modelo base.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Longitud de contexto no declarada formalmente; los benchmarks solo cubren hasta 32k tokens.
- Requisitos de hardware muy especificos (Strix Halo + hrx-loom 0.3.0); no hay garantia de funcionamiento en otras plataformas.
- Restriccion operativa: no usar `--parameter_mode=preload` en hrx-loom 0.3.x y ejecutar un solo servidor GPU-bound por equipo.
- No servir pesos Q8_0 de texto en Strix Halo para esta familia; usar el companion UD-Q4_K_XL publicado.
- Licencia MIT permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad.
- La model card incluye enlaces de donacion (Ko-fi); no afectan al uso tecnico pero conviene ignorarlos en entornos corporativos.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Forumhero/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom
- Pesos sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Companion GGUF: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- IR de catalogo Loom: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- Drafter MTP compartido: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Runtime hrx-loom: https://github.com/ROCm/hrx-system
- Herramientas loom-skills: https://github.com/loom-fun/loom-skills
