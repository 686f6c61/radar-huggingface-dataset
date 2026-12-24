# Crispyginger/NemoChonk-Flash-422B-A24B-Preview-RAD

## Resumen

NemoChonk-Flash-422B-A24B-Preview-RAD es un contenedor multimodal en formato Radiance (`.rad`) publicado por Crispyginger, derivado del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. El contenedor reempaqueta los pesos sin re-cuantización: conserva los expertos enrutados en OCP MXFP4 nativo, el tronco en BF16 y la torre de visión Pixtral de 30 capas en BF16 bit a bit, además de incluir la cabeza de decodificación especulativa MTP de 3 tokens.

El modelo es un Mixture of Experts (MoE) de 422 000 millones de parámetros totales con 24 000 millones activos, orientado a inferencia multimodal (texto e imagen) con soporte de tool calling y modo de razonamiento mediante etiquetas think. Su relevancia radica en que permite ejecutar un modelo de este tamaño en hardware de consumo profesional o semiprofesional (cuatro AMD Radeon PRO V620 `gfx1030` con 128 GiB de VRAM en total) combinando tiering de expertos en RAM y decodificación especulativa.

El repositorio ocupa 513,2 GB, con un contenedor `.rad` de 240,54 GiB (258 276 315 136 bytes) y 39 454 tensores. La licencia es la Mistral 5 Ecosystem Open Weight License, que no es de código abierto estándar y debe revisarse antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con torre de visión Pixtral de 30 capas; nombre de arquitectura `NemoChonk` |
| Parámetros totales | 422B (según el nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | 24B (según el nombre del modelo; cifra exacta no disponible) |
| Longitud de contexto | 131 072 tokens (valor configurado como `max-model-len` en el ejemplo de despliegue); ventana nativa máxima no disponible |
| Tipos de cuantización | OCP MXFP4 nativo en expertos enrutados, BF16 en tronco y torre de visión; KV cache en FP8 en la configuración de referencia |
| Idiomas soportados | No disponible (vocabulario Tekken v15 de 262K tokens) |
| Licencia | Mistral 5 Ecosystem Open Weight License (`license: other`) |
| Formato de pesos | Radiance `.rad` (contenedor propietario del motor `opengfx1030/radiance`); safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts con 422B parámetros totales y 24B activos por token, según la nomenclatura del modelo. El tronco se mantiene en BF16, mientras que los expertos enrutados se almacenan en OCP MXFP4 nativo sin re-cuantización durante el reempaquetado. El modelo incorpora una torre de visión Pixtral de 30 capas en BF16 (3,16 GiB), un PatchMerger y un adaptador vision-language, lo que habilita entradas de imagen de hasta 1540×1540 píxeles mediante `image_url` en el endpoint OpenAI `/v1/chat/completions`.

Una innovación destacable es la cabeza de decodificación especulativa MTP (multi-token prediction) de 3 tokens incluida en el contenedor, configurada con 5 tokens especulativos y ventana adaptativa en el ejemplo de despliegue. El vocabulario es Tekken v15 de 262K tokens, con plantilla de chat oficial que soporta razonamiento mediante etiquetas think, tool calling con las etiquetas `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]`, `[ARGS]` y `[TOOL_RESULTS]`, y marcadores multimodales `media_marker`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo explícito mediante etiquetas think en la plantilla de chat.
- Generación de código, incluyendo C++20, según los tests verificados por el autor.
- Razonamiento matemático con resultados exactos verificados (prueba de cálculo con resultado `97408265472`).
- Comprensión multimodal de imágenes mediante la torre Pixtral: formas y conteo a 448×448 y OCR a 560×196 verificado.
- Tool calling y function calling con plantilla Tekken v15 verificada en turnos de herramienta.
- Razonamiento multi-paso y agentes: el ejemplo de despliegue configura `max-num-seqs: 8` y decodificación especulativa adaptativa.
- Decodificación especulativa nativa con cabeza MTP de 3 tokens.
- Capacidades multilingües: no disponibles; no se especifican idiomas soportados.
- Procesamiento de contexto largo: pruebas verificadas hasta 57K tokens (64K de ventana nominal) y configuración de 131 072 tokens.

## Casos de uso

- Inferencia multimodal en local con presupuesto de VRAM limitado: el tiering de expertos (`expert_tiered`) con torre de visión en RAM permite servir peticiones de texto e imagen desde cuatro GPUs con 128 GiB de VRAM agregada, manteniendo el 100 % de la VRAM para expertos enrutados.
- OCR y extracción de datos de documentos: la torre Pixtral ha sido verificada en OCR a 560×196 y admite imágenes de hasta 1540×1540, lo que la hace adecuada para digitalizar formularios, facturas o capturas de pantalla mediante `image_url`.
- Asistentes de programación con tool calling: el modelo genera código C++20 y ha sido verificado en turnos de herramienta con Tekken v15, integrándose en flujos de autocompletado o agentes de edición de código.
- Razonamiento matemático de precisión: las pruebas del autor verifican resultados exactos en operaciones aritméticas, útil para tutores o validadores de cálculo donde la exactitud importa más que la fluidez.
- Procesamiento de documentos largos: con contexto configurado de 131 072 tokens y prefill verificado a 64K (57K tokens reales) a 444 tok/s, es apto para resumir o responder preguntas sobre contratos, informes o bases de código extensas.
- Atención al cliente multimodal multi-turno: combina soporte de imágenes, tool calling y contexto largo, permitiendo conversaciones con historial extenso y consultas a sistemas externos.
- Despliegue en clústeres de GPUs AMD con ROCm: el modelo está optimizado para `gfx1030` con `tp: 4` y comunicación `wht6`, siendo una opción para infraestructuras AMD existentes donde no se dispone de NVIDIA.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del propio contenedor sobre 4× AMD Radeon PRO V620 `gfx1030`, 128 GiB VRAM + 256 GiB RAM, límite de 180 W y `p2p: "off"`.

| Carga de trabajo | Velocidad | Notas |
|---|---|---|
| Decodificación de un flujo (matemáticas, resultado exacto `97408265472`) | 24,1 – 25,3 tok/s | `expert_tiered` + motor LFU + MTP |
| Decodificación de un flujo (código C++20 / turno 2 de herramienta) | 18,7 – 20,8 tok/s | Tool calling Tekken v15 verificado |
| Prefill/decodificación en frío 4K (`RUBY-6402`) | 572 tok/s pref / 13,9 tok/s dec | 6,28 s de TTFT, PASS |
| Prefill/decodificación en frío 12K (`JADE-9047`) | 471 tok/s pref / 22,0 tok/s dec | PASS |
| Prefill/decodificación en frío 16K (`EMERALD-8812`) | 462 tok/s pref / 22,7 tok/s dec | PASS |
| Prefill/decodificación en frío 64K (`SAPPHIRE-3141`, 57K tok) | 444 tok/s pref / 16,7 tok/s dec | PASS |
| Decodificación concurrente de 4 flujos | 19,3 tok/s agregado | 5,2 – 5,4 tok/s por flujo, TTFT 2,92 s |
| Visión (448×448 formas/conteo, 560×196 OCR) | PASS verificado | `vision-tower-placement: ram` |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el contenedor pesa 240,54 GiB, por lo que no cabe íntegro en una GPU de consumo. La configuración de referencia usa 4 GPUs con 128 GiB de VRAM total y 256 GiB de RAM, con tiering de expertos y placing de embeddings y torre de visión en RAM.
- GPUs de referencia: 4× AMD Radeon PRO V620 (`gfx1030`) con 180 W por tarjeta, comunicación entre GPUs con `tp-wire: wht6` y `p2p: "off"`.
- GPUs NVIDIA: no disponible; no se han publicado configuraciones equivalentes.
- GPU de consumo: no cabe en una RTX 4090 (24 GiB) ni en GPUs de menos de 48 GiB sin un tiering agresivo en host; no se documenta un despliegue monogpu.
- Splits de expertos: el ejemplo usa `expert-split: "128,128,128,128"` para PCIe x16 y `"142,86,142,142"` para compensar un rank 1 a PCIe Gen3 x8.
- Opciones de despliegue: motor `opengfx1030/radiance` (requerido, con soporte de arquitectura NemoChonk y visión Pixtral). vLLM, llama.cpp, Ollama y TGI no están documentados para este formato `.rad`.
- Límites de memoria: `memory.gpu-headroom-mib: 96`, `queue-reserve: 4`, `host-mib: 215040`, `host-pool-mib: 159744`, KV cache FP8 con `prefix-cache-mib: 4096` y `max-num-seqs: 8`.
- Latencia y rendimiento estimados: ver tabla de benchmarks; TTFT de 6,28 s a 4K en frío y 2,92 s con 4 flujos concurrentes; decodificación entre 13,9 y 25,3 tok/s según carga.
- La variable `RADIANCE_PREFILL_RING_SCALE=1.5` es recomendada para evitar desbordamiento del ring de prefill en chunks de 4K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-RAD | 422B totales / 24B activos | 131 072 configurados | Mistral 5 Ecosystem Open Weight License | Repositorio `.rad` para motor Radiance | Contenedor multimodal MXFP4 + MTP, 240,54 GiB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | No disponible | Mistral 5 Ecosystem Open Weight License | Hugging Face (modelo base) | Modelo original sin reempaquetar; formato y cuantización no disponibles |
| Otros modelos MoE comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de terceros para comparar |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia conocido es el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`.

## Limitaciones y advertencias

- Licencia restrictiva: la Mistral 5 Ecosystem Open Weight License (`license: other`) no es una licencia de código abierto estándar y debe revisarse con detenimiento para uso comercial o redistribución.
- Requiere un motor específico: sin `opengfx1030/radiance` con soporte de NemoChonk y visión Pixtral, los pesos `.rad` no son utilizables en otros runtimes documentados.
- Formato propietario: no se proporcionan equivalentes en safetensors, GGUF ni otras cuantizaciones, lo que limita la portabilidad.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de tasas de alucinación; el modelo solo aporta pruebas puntuales y verificadas por el autor.
- Idiomas: no se especifican los idiomas soportados ni la calidad por idioma, aunque el vocabulario Tekken v15 de 262K tokens cubre múltiples lenguajes.
- Datos de entrenamiento ausentes: no se describe la composición del dataset, el número de tokens vistos ni el proceso de alineación (RLHF/DPO), lo que impide auditar el origen de los datos.
- Repositorio sin adopción demostrada: 0 descargas y 0 likes a la fecha de creación (18 de diciembre de 2026), sin resultados de benchmarks académicos propios.
- El tiering de expertos y la colocación en RAM añaden una dependencia fuerte del ancho de banda de la memoria del host y de la topología PCIe; el rendimiento puede degradarse en configuraciones con enlaces más lentos.
- El soporte de visión requiere colocar la torre en RAM (`vision-tower-placement: ram`) para no restar VRAM a los expertos, con el coste de cómputo y latencia asociado a la copia desde host.
- No se han publicado límites de contexto seguros más allá de los 57K tokens verificados; superar esa longitud con prefill en frío no está validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Crispyginger/NemoChonk-Flash-422B-A24B-Preview-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor Radiance: https://github.com/opengfx1030/radiance
- Licencia: `LICENSE.md` en el repositorio Hugging Face (no se ha encontrado URL pública directa)
