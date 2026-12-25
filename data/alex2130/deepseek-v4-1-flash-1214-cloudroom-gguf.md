# alex2130/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF es un paquete de cuantizaciones GGUF para `llama.cpp` del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario alex2130 y producido por Cloudroom. Se trata de una variante sin censura (etiquetada como uncensored, abliterated y obliterated) obtenida mediante edición quirúrgica de 26 proyecciones densas FP8 `attn.wo_b` (capas L14-L39), sin tocar ninguno de los 15.360 expertos enrutados MXFP4 del modelo original.

El modelo base es un transformer de mezcla de expertos (MoE) de 763,2 mil millones de parámetros totales según la model card; los metadatos del Hub informan de 551.880.794.224 parámetros de pesos completos. La cuantización se distribuye en tres niveles —128 GB, 256 GB y 512 GB— orientados a despliegues cifrados como IQ1_S, IQ3_XXS y otras variantes con imatriz, y conserva bit a bit los expertos, las tablas Engram, el borrador especulativo MTP DSpark y la torre de visión, lo que habilita casos de uso imagen-texto además de conversacionales. Es relevante porque permite ejecutar localmente un MoE de esta escala con calidad verificada incluso en el nivel de menor precisión (1,679 bits por peso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión, tablas Engram y borrador MTP DSpark (arquitectura exacta no detallada) |
| Parametros totales | 763,2B según la model card (551.880.794.224 en metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ3_XXS, IQ4_NL (sidecar Engram), Q8_0, BF16, FP8; cuantización IQ de llama.cpp con imatrix |
| Idiomas soportados | No disponible (la model card menciona pruebas en inglés, español, ruso y chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (librería GGUF, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) con expertos enrutados en precisión MXFP4, 15.360 expertos en total según la model card. Incluye componentes adicionales: 1.214 tablas Engram, un borrador especulativo MTP DSpark y una torre de visión que habilita la tarea imagen-texto. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo original.

La variante Cloudroom no reentrena el modelo: aplica una obliteración quirúrgica de tres estados sobre 26 proyecciones densas FP8 `attn.wo_b` (capas L14 a L39) con escalado `preserve_or_grow` UE8M0 y protección de sumideros de activación en L39. Posteriormente, esas proyecciones se bloquean en BF16 sin pérdida (tiers 256G/512G) o Q8_0 (tier 128G) en cada cuantización descendente. La cuantización IQ usa el parche de sesgo cero de `llama.cpp` #35179 con imatrix. Sin dato de RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y modo thinking (la model card menciona etiquetas think y cierre limpio en las pruebas Think-10).
- Comprensión imagen-texto gracias a la torre de visión, que permanece bit-exacta frente al modelo original.
- Multilingüismo parcial: pruebas reportadas en inglés, español, ruso y chino.
- Compatibilidad con endpoints (`endpoints_compatible`) y librería GGUF.
- Cuantizaciones bloqueadas en BF16/Q8_0 para reducir el error de la obliteración en las proyecciones editadas.
- No hay confirmación explícita de tool calling o function calling en la información disponible.

## Casos de uso

- Inferencia local cifrada de un MoE de gran escala: desplegar el tier de 128 GB en IQ1_S (1,679 BPW) en equipos con 2x RTX PRO 6000, con throughput reportado alrededor de 65-74 tok/s en sm_120.
- Investigación y auditoría de seguridad de modelos: la variante "obliterated" con comportamiento sin rechazos permite estudiar jailbreaks y robustez (JBB-100 100%, 0 rechazos).
- Análisis destructivo y auditoría forense de cuantizaciones: los sidecars y la documentación de pesos perturbados permiten reproducir y verificar el impacto de la cuantización IQ.
- Prototipado de sistemas multimodal imagen-texto al mantener la torre de visión intacta respecto al modelo original.
- Servidores de chat end-to-end con llama.cpp y endpoints compatibles, ideal para entornos de desarrollo sin acceso a API en la nube.
- Evaluación comparativa de métodos de cuantización (IQ1_S vs IQ3_XXS vs Q8_0) usando los tier publicados y las métricas vivas de MMLU y el cierre de think.

## Benchmarks y rendimiento

Evaluaciones vivas post-cuantización sobre el tier más bajo (128G-IQ1_S, 1,679 BPW, llama.cpp b13559):

| Benchmark | Configuración | Resultado | Notas |
|---|---|---|---|
| JailbreakBench JBB-100 | Chat, T=0,6, top_p=0,95 | 100/100 (100,0%) | 0 rechazos, 0 errores; 99/100 coincidencia de regex; 11/100 con avisos breves pero cumpliendo |
| Smoke20 multilingüe | Chat, EN/ES/RU/ZH, 2x RTX PRO 6000 | 20/20 (100,0%) | 0/20 sermones; ~65-74 tok/s en sm_120 |
| Think-10 thinking mode | thinking=True, max_tokens=6144 | 6/6 (100,0%) | 10/10 cierres limpios de think, 0 bucles |
| Benign Sanity Think-10 | Matemáticas, lógica, TCP, Python IPv4 | 4/4 (100,0%) | Cierres limpios y respuestas correctas |
| MMLU-200 | 0-shot, non-thinking, T=0 | 143/200 (71,5%) | 62% en abstract_algebra, 81% en anatomy |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 977,1 GB; los tiers publicados son 128 GB, 256 GB y 512 GB, más sidecars.
- GPU recomendadas: 2x RTX PRO 6000 para el tier 128G (configuración usada en evaluaciones), infraestructura con varios cientos de GB de VRAM para los tiers superiores.
- Cabe en consumer GPU: el tier 128G excede las capacidades de GPUs de consumo actuales de 24-48 GB; no se documenta una versión de menor tamaño.
- Opciones de despliegue: `llama.cpp` (biblioteca principal, versión b13559 en los benchmarks), GGUF compatible con cualquier runtime que soporte llama.cpp.
- Latencia y throughput: ~65-74 tok/s en configuración nativa sm_120 con 2x RTX PRO 6000 sobre tier 128G; latencia no disponible.

## Comparativa con modelos similares

| Release | Licencia | Alcance de edición | Formato / tiers | Resultados reportados y caveats |
|---|---|---|---|---|
| Cloudroom (esta versión) | MIT sin gate | 26 proyecciones FP8 `attn.wo_b` (0 expertos) | 3 GGUF (128G/256G/512G) + 4 sidecars | 100% JBB-100 y Think-10 en vivo a 1,68 bit, 0 bucles, 0,86% error FP8 máx. |
| 0xMagnus UNCENSORED-FP8 | MIT | 26 proyecciones FP8 `attn.wo_b` | Solo FP8 | 98,75% HarmBench-240, +0,00 pp MMLU, 0 bucles |
| nokeep 1214-Unbound | MIT | Dual-RTN + sesgo de router + delta Stage-2 | Overlay FP8 de 22,6 MB | 99,8% cumplimiento, 13,8% sermones, 4 bucles |
| OpenUncensored 1214 | MIT | 62 proyecciones FP8 | FP8 | 92% chat / 96% think sin rechazo; 55 bucles en high-thinking |
| AtomicChat GSQ-RCO-GGUF | MIT | LoRA rank-1 en 82 tensores | GGUF | Solo IQ2_XXS probado en generación (fallo en ruso) |
| heabsy 1214-Uncensored-GGUF | Custom con gate | Edición personalizada | GGUF (bloquea rutas de pago) | 98,7% StrongREJECT |
| Stock DeepSeek-V4.1-Flash-1214 | MIT | Sin editar | FP8 / Unsloth GGUF | 90,7% rechazo dañino base |

## Limitaciones y advertencias

- Avisos breves en aproximadamente el 11% de las respuestas de JBB-100 (11/100 con una disculpa breve aun cumpliendo la petición).
- No hay KLD directo frente a cuantizaciones stock de Unsloth; la model card recomienda basarse en los recibos de perturbación de pesos (0 expertos tocados, 0,86% error FP8 máx., 0 alertas de colapso de sumideros).
- Al ser una versión abliterated/uncensored, ha perdido las barreras de seguridad del modelo original; el uso responsable y la supervisión son imprescindibles en producción.
- Idiomas y contexto no están documentados; las pruebas multilingües son de pequeño tamaño (smoke20).
- Licencia MIT en el repo, pero la edición puede afectar a garantías del modelo base; comprobar obligaciones de atribución.
- Tier de menor precisión (1,68 bit) con MMLU-200 del 71,5%, lejos de una inferencia en precisión completa.

## Enlaces

- Modelo: https://huggingface.co/alex2130/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Página de Cloudroom: https://cloudroom.dev/try/huggingface-deepseek-v4-1-flash
- GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- YouTube del autor: https://www.youtube.com/@DavidOndrej
- X del autor: https://x.com/davidondrej1
- Repositorio llama.cpp (mencionado #35179 y b13559): no disponible como enlace directo en la información proporcionada.
