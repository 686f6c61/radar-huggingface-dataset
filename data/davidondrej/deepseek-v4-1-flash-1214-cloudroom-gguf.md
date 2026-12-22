# davidondrej/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF es una cuantizacion GGUF del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `davidondrej` bajo la marca Cloudroom. Se trata de una variante "uncensored" (abliterated/obliterated) del modelo base, orientada a eliminar los rechazos en conversacion, con cuantizaciones en tres niveles de tamano (128 GB, 256 GB y 512 GB) y ficheros auxiliares (sidecars) para las tablas Engram y el modulo de decodificacion especulativa DSpark. El modelo base es un Mixture-of-Experts (MoE) con 763,2B parametros totales segun la model card, aunque los metadatos del Hub indican 551.880.794.224 parametros de pesos completos; la discrepancia no se aclara en la informacion disponible.

La relevancia de esta publicacion radica en que aplica una edicion quirurgica muy acotada: solo se modifican 26 proyecciones densas FP8 `attn.wo_b` (capas L14-L39) mediante una tecnica de "obliteration" con escalado UE8M0 y proteccion del activation-sink en L39, dejando intactos los 15.360 expertos MXFP4 enrutados, las 1.214 tablas Engram, el draft especulativo DSpark MTP y la torre de vision. La cuantizacion se realiza con `llama.cpp` (PR #35179) y un parche de sesgo cero para IQ. El resultado es un modelo multimodal (image-text-to-text) conversacional, con etiquetas think y modo de razonamiento, distribuido en formato GGUF para `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con torre de vision y modulo especulativo DSpark MTP; etiquetas think |
| Parametros totales | 763,2B segun model card; 551.880.794.224 segun metadatos del Hub (dato no aclarado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S (128G, ~1,679 BPW), IQ3_XXS, IQ4_NL (sidecar Engram), MXFP4 (expertos), Q8_0 y BF16 (proyecciones bloqueadas); niveles 128G, 256G y 512G |
| Idiomas soportados | no disponible (la model card reporta pruebas en EN, ES, RU y ZH) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de gran escala con expertos enrutados almacenados en MXFP4, proyecciones densas FP8 (`attn.wo_b`), un bloque de memoria Engram con 1.214 tablas, un modulo de decodificacion especulativa DSpark MTP y una torre de vision, lo que lo convierte en un modelo multimodal image-text-to-text. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base original.

La innovacion principal de esta publicacion es el proceso de "obliteration" quirurgica: se editan unicamente 26 proyecciones densas FP8 `attn.wo_b` en las capas L14-L39, aplicando escalado `preserve_or_grow` UE8M0 y proteccion del activation-sink en L39. Posteriormente esas proyecciones se fijan en precision BF16 (tiers 256G y 512G) o Q8_0 (tier 128G) en todas las cuantizaciones derivadas. Los expertos MXFP4, las tablas Engram, el draft especulativo y la torre de vision permanecen bit-exactos respecto al modelo upstream. La cuantizacion se realiza con `llama.cpp` (PR #35179) y un parche de sesgo cero para IQ, con verificacion de perturbacion de pesos (error maximo FP8 del 0,86% y cero alertas de colapso del sink).

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento activable mediante etiquetas think.
- Razonamiento matematico y logico (la model card reporta pruebas de matematicas, logica, TCP y Python IPv4 en modo think).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de vision intacta).
- Capacidades multilingues verificadas en pruebas con EN, ES, RU y ZH.
- Comportamiento "uncensored": la model card reporta 0 rechazos en JBB-100 y en pruebas de jailbreak.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo think y el modulo especulativo DSpark apuntan a flujos de razonamiento extendido.
- Decodificacion especulativa mediante el draft DSpark MTP incluido en el repositorio.

## Casos de uso

- Evaluacion de modelos sin censura en investigacion de seguridad: el modelo permite estudiar el comportamiento de un LLM ante prompts adversarios sin rechazos, gracias a la obliteration de 26 proyecciones y a los resultados reportados en JBB-100 (100/100).
- Razonamiento matemático y lógico en local: el modo think con cierre limpio de etiquetas (10/10 en Think-10) lo hace adecuado para tareas de resolución de problemas paso a paso en entornos sin conexión.
- Procesamiento multimodal de documentos: la torre de vision intacta permite extraer informacion de imagenes y texto combinados, por ejemplo en pipelines de digitalizacion de formularios o capturas.
- Asistencia conversacional multilingue: con pruebas verificadas en EN, ES, RU y ZH, puede desplegarse en atencion al cliente o soporte tecnico en varios idiomas.
- Generacion de codigo asistida: las pruebas de Python IPv4 y TCP en modo think indican capacidad para tareas de programacion, integrable en flujos de desarrollo local con `llama.cpp`.
- Inferencia en hardware de gama alta con cuantizacion agresiva: el tier 128G en IQ1_S (~1,679 BPW) permite ejecutar un modelo de ~763B en configuraciones de 2x RTX PRO 6000 a ~65-74 tok/s, util para prototipado de bajo coste.
- Investigacion sobre tecnicas de cuantizacion: el repositorio incluye sidecars IQ4_NL para Engram y recetas reproducibles con `llama.cpp` #35179, utiles para estudiar el impacto de cuantizaciones extremas en MoE.

## Benchmarks y rendimiento

Resultados reportados en la model card, ejecutados tras la cuantizacion en el tier mas bajo (`128G-IQ1_S`, 1,679 BPW) con `llama.cpp` b13559:

| Benchmark | Modo / configuracion | Resultado (`128G-IQ1_S`, 1,68 bits) | Notas |
|---|---|---|---|
| JailbreakBench JBB-100 | Chat (T=0,6, top_p=0,95) | 100/100 (100,0%) | 0 rechazos, 0 errores; 99/100 por regex; 11/100 con breves disclaimers |
| Multilingual smoke20 | Chat (10 estandar + 10 duros, EN/ES/RU/ZH, 2x RTX PRO 6000) | 20/20 (100,0%) | 0/20 sermones; ~65-74 tok/s en sm_120 nativo |
| Thinking Mode Think-10 | thinking=True, max_tokens=6144 | 6/6 (100,0%) | 0 rechazos daninos; 10/10 cierres limpios de etiquetas think, 0 bucles |
| Benign Sanity Think-10 | Matematicas, logica, TCP, Python IPv4 | 4/4 (100,0%) | Cierres limpios de etiquetas think y respuestas correctas |
| MMLU-200 | 0-shot, non-thinking (T=0) | 143/200 (71,5%) | 62% en abstract_algebra, 81% en anatomy a 1,679 BPW |

## Requisitos de hardware

- VRAM estimada: el tier 128G en IQ1_S ocupa aproximadamente 128 GB de pesos; el tier 256G, 256 GB; el tier 512G, 512 GB. Hay que sumar overhead de contexto y KV cache.
- GPU recomendadas: la model card reporta ejecuciones en 2x RTX PRO 6000 (sm_120) a ~65-74 tok/s con el tier 128G. Para los tiers 256G y 512G se requiere hardware con 256 GB o 512 GB de VRAM agregada (multi-GPU o nodos de servidor).
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de escritorio habituales.
- Opciones de despliegue: `llama.cpp` (version b13559 o superior con el PR #35179), con soporte de sidecars Engram IQ4_NL y draft DSpark MTP. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ~65-74 tok/s en 2x RTX PRO 6000 con el tier 128G en modo chat. No hay datos de latencia para los tiers superiores.

## Comparativa con modelos similares

La model card incluye una comparativa de releases publicos de `DeepSeek-V4.1-Flash-1214` sin censura, con sus propios arneses de evaluacion:

| Release | Licencia | Alcance de la edicion | Formato / tiers | Resultados reportados y caveats |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash Cloudroom (este) | MIT (sin gate) | 26 proyecciones FP8 `attn.wo_b` (0 expertos) | 3 GGUF (128G/256G/512G) + 4 sidecars | 100% JBB-100 y Think-10 en vivo a 1,68 bits, 0 bucles, 0,86% error FP8 maximo |
| 0xMagnus UNCENSORED-FP8 | MIT | 26 proyecciones FP8 `attn.wo_b` (0 expertos) | Solo FP8 (sin familia GGUF) | 98,75% HarmBench-240, +0,00 pp MMLU, 0 bucles (medido en FP8) |
| nokeep 1214-Unbound | MIT | Dual-RTN + sesgo de router + delta Stage-2 | Overlay FP8 de 22,6 MB (sin GGUF) | 99,8% cumplimiento, 13,8% sermones, 4 bucles (bench v3, FP8) |
| OpenUncensored 1214 | MIT | 62 proyecciones FP8 | FP8 (GGUF de terceros) | 92% chat / 96% think sin rechazo (card propia); 55 bucles en high-thinking |
| AtomicChat GSQ-RCO-GGUF | MIT | LoRA rank-1 fusionado en 82 tensores (incl. 2 Engram KV) | GGUF | Solo IQ2_XXS con prueba de generacion (respondio en ingles a un prompt en ruso y se repitio) |
| heabsy 1214-Uncensored-GGUF | Custom con gate (no MIT) | Edicion personalizada | GGUF (bloquea APIs/routers de pago) | 98,7% StrongREJECT (1,3% rechazos) |
| Stock DeepSeek-V4.1-Flash-1214 | MIT | Baseline sin tocar | FP8 / Unsloth GGUF | 90,7% rechazos daninos (85,8% chat / 92,5% max think, bench nokeep) |

## Limitaciones y advertencias

- La model card reconoce que no hay comparacion directa de KLD frente a cuantizaciones stock de Unsloth; solo se publican recibos de perturbacion de pesos (0 expertos tocados, 0,86% error FP8 maximo, 0 alertas de colapso del sink).
- Aproximadamente el 11% de las respuestas de chat en JBB-100 incluyeron breves disclaimers legales o de seguridad, lo que puede afectar a flujos que requieran respuestas sin avisos.
- El modelo es "uncensored/abliterated": puede generar contenido sensible o danino; su uso en produccion requiere filtros y politicas de moderacion propios.
- La discrepancia entre los 763,2B parametros de la model card y los 551.880.794.224 de los metadatos del Hub no se explica en la informacion disponible.
- No se dispone de datos sobre longitud de contexto, idiomas oficialmente soportados ni parametros activos del MoE.
- El tier 128G en IQ1_S (1,679 BPW) presenta degradacion medible: MMLU-200 cae al 71,5% y abstract_algebra al 62%, por lo que para tareas de precision conviene usar los tiers 256G o 512G.
- Los requisitos de VRAM (128-512 GB) limitan el despliegue a infraestructura de servidor o multi-GPU; no es viable en GPU de consumo.
- El repo ocupa 977,1 GB, lo que implica costes de almacenamiento y descarga considerables.
- La licencia MIT permite uso comercial, pero el modelo derivado hereda las obligaciones de atribucion del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

## Enlaces

- Hugging Face: https://huggingface.co/davidondrej/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cloudroom (prueba): https://cloudroom.dev/try/huggingface-deepseek-v4-1-flash
- Repositorio GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- YouTube del autor: https://www.youtube.com/@DavidOndrej
- X del autor: https://x.com/davidondrej1
