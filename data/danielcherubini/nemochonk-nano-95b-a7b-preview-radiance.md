# danielcherubini/NemoChonk-Nano-95B-A7B-Preview-Radiance

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Radiance es un paquete de contenedores cuantizados listos para ejecutar, publicados por danielcherubini, que empaquetan el modelo NemoChonk-Nano-95B-A7B-Preview de Mistral. Se trata de un modelo de mezcla de expertos (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token, con una ventana de contexto nativa de 1 millon de tokens y torre de vision Pixtral completa en precision BF16.

La principal aportacion de este repositorio no es un modelo nuevo, sino una matriz de 12 contenedores cuantizados (6 niveles de calidad x 2 metodos de decodificacion especulativa) orientados a hardware AMD con ROCm/RDNA 4, desde una version casi sin perdida IQ8R (KLD 0,00479) hasta una version IQ2R-XL de 34,34 GiB que cabe en una unica tarjeta de 32 GiB con 141,9 tokens/s en TP1. La relevancia es doble: permite ejecutar un MoE de 95B con vision y contexto de 1M en GPUs AMD Radeon de consumo/profesionales (R9700, 32 GiB) y demuestra la viabilidad de la decodificacion especulativa nativa (MTP) en ROCm con ganancias de throughput de hasta 2,6x en pico.

El repositorio pesa 631,6 GB e incluye todos los niveles de cuantizacion en formato propietario `.rad`, pensado exclusivamente para el contenedor `stilldeadcode/radiance` (version 2.12.0 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 28 capas MoE enrutadas y tronco denso, vision tower Pixtral BF16 |
| Parametros totales | 95B |
| Parametros activos | 7B por token |
| Longitud de contexto | 1.000.000 tokens nativa (ampliable a 1,15M-2,1M segun tier y VRAM/KV) |
| Tipos de cuantizacion | IQ8R, IQ5R-V4 (RTN), IQ3R-L, IQ3R-S, IQ3R-XS, IQ2R-XL; MXFP4 nativo en expertos; BF16 en room y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Mistral-5-Ecosystem-Open-Weight-License (declarada como "other") |
| Formato de pesos | `.rad` (formato propietario de Radiance, no safetensors/GGUF) |

## Arquitectura y entrenamiento
El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un MoE de 95B con 7B activos y 28 capas de expertos enrutados, junto a un tronco denso. En este repositorio, las cuantizaciones preservan dos componentes en BF16 en RAM de host (con 0 B de VRAM ocupada): los embeddings de tokens (1,50 GiB) y la torre de vision Pixtral (3,11 GiB). El tronco denso se cuantiza con IQ8R (interpolatable i8 con grupo g=128) en los tiers IQ8R e IQ3R-L, o con IQ5R-V4 (RTN) en el tier homonimo; los expertos MoE mantienen en varios tiers el MXFP4 nativo del modelo original (no requantizado) o se cuantizan a u3/u4 con calibracion EXPCALIB.

Cada nivel se ofrece en dos variantes de decodificacion especulativa: **Native MTP** (multi-token prediction) con verificacion de traversal acoplada y SuffixDecoding, y **DFlash2** (TensorFold) con block-diffusion drafting. Las configuraciones se empaquetan como contenedores con VM/KV asegurados en VRAM o RAM de host: por ejemplo, el tier flagship IQ3R-L mantiene 1,15M tokens de KV all-VRAM en 2x32 GiB, mientras que IQ2R-XL llega a 2,1M tokens de KV en 2x32 GiB.

## Capacidades
- Generacion de texto autoregresiva con razonamiento encadenado y contexto multietapa.
- Vision multimodal: carga de imagenes y soporte image-text-to-text (torre Pixtral).
- Tool calling y function calling.
- Agentes orientados a trafico real de herramientas (verificado en benchmarks con "live temp=1.0 tool traffic").
- Razonamiento multi-paso y planificacion sobre ventanas largas (1M nativo, hasta 2,1M con KV ampliado).
- Decodificacion especulativa integrada (MTP y DFlash2) para latencia baja en generacion larga.
- Multilingue: no disponible en la informacion proporcionada.
- Thinking mode / etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso
- **Atencion al cliente automatizada**: el modelo gestiona conversaciones de soporte multi-turno con contexto largo gracias a su ventana nativa de 1M tokens (ampliable a 1,15M-2,1M), lo que permite conservar historicos completos e historial de tickets en una sola sesion.
- **Generacion de codigo en produccion**: soporta tool calling y function calling, por lo que puede integrarse en pipelines de CI/CD como agente de revision o generacion de parches invocando herramientas del entorno (git, tests, linters).
- **Analisis de documentos con imagenes**: la torre Pixtral en BF16 mantiene calidad de vision intacta; se puede usar para extraer datos estructurados de facturas, informes o capturas de pantalla sin depender de OCR externo.
- **Agentes autonomos sobre trafico real de herramientas**: el tier IQ3R-L rinde 129,7 tokens/s de media y 345,7 tokens/s de pico en trafico real de herramientas a temperatura 1,0, adecuado para flujos de agentes con varias llamadas encadenadas.
- **Despliegue on-premise en AMD RDNA 4**: los contenedores corren en stock `stilldeadcode/radiance:2.12.0+` con ROCm, lo que permite servir el modelo en 2x AMD Radeon AI PRO R9700 (32 GiB) sin plugins de terceros, escenario relevante para entornos con requisitos de privacidad.
- **Asistentes de codigo en una sola tarjeta de 32 GiB**: el tier IQ2R-XL (34,34 GiB, FP32/FP16 mixto con KV de 148K+) cabe en una unica tarjeta de 32 GiB con 141,9 tokens/s en TP1, habilitando uso local de un MoE de 95B con vision.
- **Investigacion sobre decodificacion especulativa en ROCm**: ofrece 12 variantes con pares MTP/DFlash2 para comparar KLD, throughput y consumo de KV en el mismo hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos son de calidad de cuantizacion y throughput:

| Tier | Tamano (mtp / df2) | KLD vs BF16 | KV all-VRAM (2x32 GiB) | Throughput observado |
|---|---:|---:|---:|---|
| IQ8R (mxfp4-iq8r-trunk) | 55,15 / 53,96 GiB | 0,00479 | 720K+ | no disponible |
| IQ3R-L (flagship) | 50,48 / 49,31 GiB | 0,01113 | 1,15M | 129,7 t/s medio / 345,7 t/s pico en trafico real de herramientas, temp 1,0 |
| IQ5R-V4 (RTN) | 53,19 / 52,84 GiB | 0,01133 | 715K | no disponible |
| IQ3R-S | 46,35 / 45,18 GiB | 0,01480 | 1,48M | no disponible |
| IQ3R-XS | 41,10 / 39,93 GiB | 0,03128 | 1,88M | no disponible |
| IQ2R-XL | 34,71 / 34,34 GiB | 0,04940 | 2,1M+ | 141,9 t/s en TP1 |

Nota sobre el tier IQ8R: mantiene los expertos MoE en MXFP4 nativo (sin requantizacion) con un incremento de perplejidad de +0,04% respecto a BF16.

## Requisitos de hardware
- **VRAM estimada para inferencia**: entre 34,34 GiB (IQ2R-XL, unica tarjeta) y 55,15 GiB (IQ8R, 2x32 GiB) en pesos; los embeddings BF16 (1,50 GiB) y la torre Pixtral (3,11 GiB) residen en RAM de host (0 B de VRAM). El KV ocupa entre 6,29 KiB por token (MTP) y valores superiores en DFlash2.
- **GPU recomendadas**: 2x AMD Radeon AI PRO R9700 32 GiB (escenario probado); 2x24 GiB funciona con `expert_tiered` en tiers altos o all-VRAM en tiers bajos; 2x16 GiB valida IQ2R-XL; unificadas 64-128 GiB (APU o similar) para todos los tiers en modo all_vram.
- **Consumer GPU**: el tier IQ2R-XL cabe en una unica tarjeta de 32 GiB; el flagship IQ3R-L cabe en 2x24 GiB (22,2 GiB/card) o 2x32 GiB; los tiers IQ8R e IQ5R-V4 no caben all-VRAM en 1x32 GiB.
- **Opciones de despliegue**: exclusivamente `stilldeadcode/radiance:2.12.0+` en Linux con ROCm (probado en AMD RDNA 4). No hay soporte en el repositorio para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 141,9 tokens/s en TP1 con IQ2R-XL (DFlash2, una tarjeta 32 GiB); 129,7 tokens/s medio y 345,7 tokens/s pico con IQ3R-L MTP en 2x32 GiB; carga en frio de aproximadamente 20 segundos desde NVMe.
- **RAM de host**: las configuraciones de ejemplo reservan 40 GiB para `prefix-cache-mib` (ajustar al sistema).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Radiance (este) | 95B totales / 7B activos | 1M nativo (hasta 2,1M con KV) | Si (Pixtral BF16) | Mistral-5-Ecosystem-Open-Weight-License | HF, formato `.rad`, solo Radiance/ROCm |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | 1M nativo | Si (Pixtral) | Mistral-5-Ecosystem-Open-Weight-License | HF, pesos sin cuantizar (no disponible el formato exacto) |
| Otros MoE cuantizados para radar AMD | no disponible | no disponible | no disponible | no disponible | no disponible |

El repositorio no incluye comparativas contra modelos de terceros ni datos de los modelos base en otros formatos (GGUF, safetensors). La comparativa mas cercana posible es con el propio modelo base sin cuantizar, del que este repositorio es una derivacion cuantizada con KLD declarado entre 0,00479 y 0,04940.

## Limitaciones y advertencias
- **Dependencia total del ecosistema Radiance**: los pesos en formato `.rad` no son cargables por vLLM, llama.cpp, Ollama, TGI ni transformers; el uso requiere Docker y ROCm sobre AMD RDNA 4. El despliegue en NVIDIA o en CPU no esta soportado.
- **Licencia restrictiva**: la Mistral-5-Ecosystem-Open-Weight-License impone condiciones especificas para uso comercial y redistribucion; hay que leer el fichero LICENSE.md antes de integrar en produccion.
- **Calidad variable segun tier**: el tier IQ2R-XL pierde calidad de forma significativa (KLD 0,04940 frente a 0,00479 del IQ8R), por lo que conviene reservarlo para casos donde el espacio de VRAM es critico y no para tareas sensibles a exactitud.
- **Riesgo de alucinacion**: no disponible en la informacion proporcionada; como MoE de 95B con contexto de 1M, los riesgos tipicos de contexto largo (perdida de informacion intermedia) estan presentes y deben mitigarse con evaluacion propia.
- **Idiomas**: no se documenta la cobertura multilingue; conviene validar el rendimiento en castellano antes de desplegar en produccion.
- **Vision en host RAM**: aunque La torre Pixtral no ocupa VRAM, si exige RAM de host y ancho de banda de PCIe; en configuraciones con RAM limitada, la latencia de vision puede degradarse.
- **Cuantizacion asimetrica entre expertos**: en el tier IQ3R-L los 28 expertos tienen distinto nivel de cuantizacion (u4 o u3 segun capa), por lo que el comportamiento puede variar entre tareas; verificar con evaluacion propia.
- **Repositorio en estado Preview**: el modelo base se denomina Preview y el contenedor puede sufrir cambios; fijar versiones concretas del contenedor Radiance para reproducibilidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/danielcherubini/NemoChonk-Nano-95B-A7B-Preview-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyecto Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Contenedor Docker: `stilldeadcode/radiance:2.12.0`
- Ficheros de checksums y configuraciones de ejemplo: `SHA256SUMS` y carpeta `examples/` del propio repositorio
