# clownz/DeepSeek-V4.1-Flash-1214-ROCmFPX

## Resumen

DeepSeek-V4.1-Flash-1214-ROCmFPX es una cuantización nativa pre-swizzled de tipo FPX-1.8 (formato `rocmfpx_v1`) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario clownz y orientada exclusivamente al motor de inferencia ROCmFPX-Engine sobre GPUs AMD RDNA4 (gfx1201). El modelo base es un transformer MoE disperso de 552.000 millones de parámetros totales con 16.000 millones activos, 40 capas con Sparse-SWA y Lightning Indexer, 384 expertos con 6 activos, un módulo Engram de 125,9 GiB en NVMe y un drafter DSpark de 3 capas para decodificación especulativa.

La cuantización reduce el tamaño activo a 118,9 GiB (127,6 GB en tres shards nativos de menos de 45 GB) con una precisión efectiva de 1,85 bits por peso, lo que permite residencia completa en 2× AMD Radeon AI PRO R9700 (64 GiB de VRAM total) más 125 GiB de DDR5 de sistema, sin misses de MoE contra SSD. Es relevante porque demuestra que un MoE de más de medio billón de parámetros puede ejecutarse en hardware AMD de consumo profesional con calidad de código prácticamente idéntica a cuantizaciones de mayor tamaño (HumanEval+ 89,6 % frente a UD-Q2_K_XL de 185,9 GiB) y velocidades de decodificación muy superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (40 capas, Sparse-SWA + Lightning Indexer, 384 expertos / 6 activos) con Engram externo y drafter DSpark de 3 capas |
| Parametros totales | 552B (modelo base) |
| Parametros activos | 16B (modelo base); cuantización FPX-1.8 con 1,85 bpw efectivos |
| Longitud de contexto | 131.072 tokens (configuración de lanzamiento documentada) |
| Tipos de cuantizacion | FPX-1.8 (`rocmfpx_v1`, `AMD_TILE16_SWIZ`): `Q1_5_ROCMFPX` en gate/up, `Q2_T_ROCMFPX` en down, `Q6_0_ROCMFPX` en atención y tronco compartido; Engram acompañante en `Q5_K`; drafter DSpark en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos base y motor ROCmFPX-Engine) |
| Formato de pesos | safetensors pre-swizzled (`rocmfpx_v1`), 3 shards nativos; Engram y drafter en GGUF |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura de mezcla de expertos dispersa con 552B parámetros totales y 16B activos por token, distribuidos en 40 capas que combinan atención de ventana deslizante dispersa (Sparse-SWA) con un Lightning Indexer para selección de tokens relevantes. El bloque MoE contiene 384 expertos con 6 activos por token. Se acompaña de un módulo Engram de 125,9 GiB que actúa como memoria externa en NVMe con caché LRU de 512 MiB y dequantización en GPU, y de un drafter DSpark de 3 capas para decodificación especulativa con verificación exacta de bloques.

La cuantización de clownz aplica un esquema de cuantización ponderada por Hessian con Viterbi para asignar precisión por capa: 1,5 bits en las proyecciones gate/up del MoE, 2 bits en la proyección down y 6 bits en atención y tronco compartido, resultando en 1,85 bpw efectivos sobre pesos activos (1,771 bpw en el MoE). Los pesos se pre-swizzlean con el patrón `AMD_TILE16_SWIZ` para eliminar conflictos de banco en el motor ROCmFPX-Engine. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no especificados en la model card).
- Razonamiento multi-paso con modo thinking y guardas de bucle (`--think-loop-guard`).
- Generación de código: HumanEval Base 96,3 % (158/164) y HumanEval+ 89,6 % (147/164) con EvalPlus 0.3.1.
- Tool calling y function calling: 20/20 en PulseBench Hermes-20 y 22/24 (91,7 %) en BFCL v4 `multiple`.
- Soporte de agentes y flujos multi-herramienta con contexto de hasta 131.072 tokens.
- Decodificación especulativa mediante drafter DSpark (3 capas) con verificación exacta de bloques.
- Memoria externa Engram con streaming desde NVMe y caché LRU de 512 MiB.
- Servidor compatible con OpenAI API y Studio v2 WebUI integrada en el motor.

## Casos de uso

- Generación de código en producción: el modelo alcanza 96,3 % en HumanEval Base y 89,6 % en HumanEval+ con decodificación de 60 tok/s en tareas de código, lo que permite integrarlo en pipelines de revisión y generación asistida sobre GPUs AMD RDNA4.
- Agentes con tool calling multi-paso: con 20/20 en Hermes-20 y 91,7 % en BFCL v4 `multiple`, es adecuado para orquestadores que encadenan varias herramientas por turno sobre contexto largo de hasta 131K tokens.
- Edición de ficheros y refactorización asistida: la categoría `file_edit` alcanza 67,1 tok/s en decodificación de un solo flujo, la más rápida del conjunto, adecuada para asistentes de IDE con latencia interactiva.
- Atención al cliente con contexto largo: el prefill de 23,5K tokens a 2.439 tok/s y TTFT de 9,68 s permite gestionar conversaciones multi-turno con documentación extensa adjunta.
- Análisis de repositorios y resúmenes técnicos: la categoría `summ` rinde a 51,0 tok/s y el modelo soporta ventanas de 131K tokens para digerir ficheros y documentación completos.
- Razonamiento matemático y JSON estructurado: `math` a 61,9 tok/s y `json` a 60,2 tok/s lo hacen viable para extracción estructurada y resolución de problemas numéricos en servidores locales.
- Despliegue en estaciones de trabajo AMD: con 2× R9700 y 125 GiB de DDR5 se obtiene residencia completa sin misses de MoE contra SSD, útil en entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

Resultados verificados en 2× AMD Radeon AI PRO R9700 (Wave 11L, DSpark conf=0,25):

| Cuantización | Tamano activo (sin Engram) | Residencia (VRAM+RAM) | HumanEval Base pass@1 | HumanEval+ (80×) pass@1 | Hermes-20 (tool) | BFCL v4 multiple | Decode EvalPlus (agg / med) |
|---|---:|---|---:|---:|---:|---:|---:|
| FPX-1.8 (este repo) | 118,9 GiB | 100,0 % (0 NVMe MoE) | 96,3 % (158/164) | 89,6 % (147/164) | 20/20 (100 %) | 22/24 (91,7 %) | 67,75 / 79,32 tok/s |
| UD-IQ1_S (Unsloth GGUF) | 114,0 GiB | 100,0 % | 96,3 % (158/164) | 89,6 % (147/164) | 14/20 (70 %) | 22/24 (91,7 %) | 80,27 / 85,18 tok/s |
| UD-Q2_K_XL (Unsloth, 2,76 bpw) | 185,9 GiB | 57,3 % (42,7 % NVMe) | 97,0 % (159/164) | 89,6 % (147/164) | no disponible | no disponible | 15,06 / 16,48 tok/s |

Velocidad en BetterBench v26.12.2.2 (`--batch 8192`, nonce en frío):

| Fase | FPX-1.8 (1,85 bpw) | Detalle |
|---|---|---|
| Prefill de prompt en frío (23,5K tokens) | 2.439,2 tok/s (TTFT 9,68 s) | 6K: 2.346,9 · 11,8K: 2.382,4 · 17,4K: 2.394,0 · 23,5K: 2.439,2 tok/s |
| Decode de un solo flujo (`std_nothink`, temp=0,6) | 54,4 tok/s ponderado, p99 de actualización 91,2 ms | file_edit 67,1 · math 61,9 · json 60,2 · code 60,0 · summ 51,0 · reasoning 48,4 · chat 39,4–42,5 · prose 38,9 tok/s |

## Requisitos de hardware

- VRAM estimada: 118,9 GiB de pesos activos (127,6 GB en tres shards) más 125,9 GiB de Engram en NVMe con caché LRU de 512 MiB y 7,5 GiB del drafter DSpark en `Q8_0`.
- Configuración verificada: 2× AMD Radeon AI PRO R9700 (gfx1201, 64 GiB de VRAM total) + 125 GiB de DDR5 de host + NVMe.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GiB) ni en una única R9700 de 32 GiB; requiere el par de R9700 o hardware AMD RDNA4 equivalente con al menos 64 GiB de VRAM agregada.
- Opciones de despliegue: ROCmFPX-Engine (MIT, compilación con `CMAKE_HIP_ARCHITECTURES=gfx1201`), servidor OpenAI-compatible en el puerto 8095 y Studio v2 WebUI. No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que los pesos están pre-swizzled en formato `rocmfpx_v1`.
- Latencia y throughput: prefill de 2.439,2 tok/s a 23,5K tokens (TTFT 9,68 s) y decode de 54,4 tok/s ponderado con p99 de 91,2 ms en un solo flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Rendimiento destacado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-ROCmFPX (FPX-1.8) | 552B totales / 16B activos | 131.072 | MIT | safetensors `rocmfpx_v1` / ROCmFPX-Engine | HumanEval+ 89,6 %, Hermes-20 20/20, decode 67,75 tok/s |
| DeepSeek-V4.1-Flash-1214 UD-IQ1_S (Unsloth) | 552B totales / 16B activos | no disponible | MIT (base) | GGUF / llama.cpp | HumanEval+ 89,6 %, Hermes-20 14/20, decode 80,27 tok/s |
| DeepSeek-V4.1-Flash-1214 UD-Q2_K_XL (Unsloth) | 552B totales / 16B activos | no disponible | MIT (base) | GGUF / llama.cpp | HumanEval+ 89,6 %, 185,9 GiB activos, decode 15,06 tok/s |

## Limitaciones y advertencias

- Software en estado alfa: la model card declara explícitamente "ALPHA SOFTWARE NOTICE"; el motor ROCmFPX-Engine es un proyecto independiente y no oficial de DeepSeek.
- Compatibilidad restringida: solo funciona con ROCmFPX-Engine sobre GPUs AMD RDNA4 (gfx1201); no es portable a CUDA, llama.cpp ni vLLM.
- Dependencia de ficheros externos: requiere descargar el Engram `Q5_K` (125,9 GiB) y el drafter DSpark `Q8_0` (7,5 GiB) desde el repositorio de Unsloth, lo que añade más de 130 GiB de almacenamiento.
- Riesgo de alucinación: no se han publicado evaluaciones de factibilidad ni de sesgos; el modelo base es un MoE de razonamiento y puede generar contenido incorrecto en dominios no verificados.
- Idiomas soportados no documentados: la model card no especifica la cobertura lingüística, por lo que el rendimiento en castellano no está garantizado.
- Contexto efectivo: aunque se configura a 131.072 tokens, el prefill medido solo llega a 23,5K tokens; el comportamiento más allá de esa longitud no está verificado en la información disponible.
- Sin datos de entrenamiento ni de alineación: no se documenta el dataset, el número de tokens ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos y seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clownz/DeepSeek-V4.1-Flash-1214-ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor ROCmFPX-Engine: https://github.com/charlie12345/ROCmFPX-Engine
- Cuantizaciones GGUF de referencia (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
