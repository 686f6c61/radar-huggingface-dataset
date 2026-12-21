# ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS

## Resumen

Qwen4-35B-A3B-Ciru-MASTERCLASS (v6.1) es una cuantización GGUF de Qwen4-35B-A3B realizada por el usuario ciruai, orientada específicamente a aceleradores AMD Strix Halo (gfx1151) y al motor de inferencia Loom. El modelo base Qwen4-35B-A3B es un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos, y esta ficha conserva pesos cuantizados (núcleo G4, Q8_0 PLE, proyector de visión BF16) junto con kernels y presets de decodificación especulativa DFlash2.

La relevancia actual reside en que el pack incluye optimizaciones de servido (caché de prefijos para agentes de 16 slots, presets de prefill de 8K y 16K, modo opcional para 64 GB de memoria unificada) y un guard adaptativo para bucles de tool calling con pensamiento vacío. El repo ocupa 62,8 GB y acumula más de 34.000 descargas, lo que indica adopción en el nicho de hardware AMD unificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parámetros totales | 35B (395.158.784 en metadatos de pesos del repo GGUF) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1M tokens en presets estándar; 256K por petición en modo 64 GB |
| Tipos de cuantización | GGUF: núcleo G4 (Col-GPTQ + Hessian CD), Q8_0 PLE, Q4_K drafter, BF16 vision projector |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (servido con Loom 0.3.0 o superior) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parámetros totales y 3B activos por token. Sobre él, ciruai aplica una cuantización GGUF denominada G4 que combina Col-GPTQ exacto con descomposición Hessiana (Hessian CD), calibración por experto en el cono enrutado del MoE, un `lm_head` optimizado para código y un shard PLE en Q8_0 exacto. El proyector de visión se mantiene en BF16.

El pack añade decodificación especulativa DFlash2 con un drafter híbrido Q4_K de 285,5 MiB con compuerta de ráfagas (`B=8 -> B=16`), selección de ancho de verificación mediante Dinkelbach logístico calibrado en 16 slots y una shortlist de 98K para el LM-head de borrador. El autor reporta paridad bit-exacta 0-ULP en verificación para `M=1..16` frente a autoregresivo plano y al borrador MTP-3 anterior. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento adaptativo (etiquetas think).
- Generación de código, matemáticas y JSON estructurado.
- Visión: pipeline image-text-to-text con proyector BF16.
- Tool calling y function calling, con guard específico para bucles de herramientas con pensamiento vacío.
- Soporte de agentes multi-turno con caché de prefijos de 16 slots.
- Decodificación especulativa DFlash2 y MTP-3 para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servido local en AMD Strix Halo: el pack está calibrado para gfx1151 y Loom, con presets de 8K/16K de prefill y modo 64 GB, ideal para estaciones de trabajo con memoria unificada.
- Agentes autónomos con tool calling: la caché de 16 prefijos y el guard de bucles permiten reanudar conversaciones largas con hasta un 79,8% de tokens servidos desde caché en replays de 12 turnos.
- Generación de código en pipelines: el `lm_head` optimizado para código y la paridad 0-ULP permiten usar el modelo en tareas de programación reproducibles (Dijkstra con `heapq` a 172 tok/s).
- Razonamiento matemático: derivaciones simbólicas a 215 tok/s en el preset DFlash2, adecuado para asistentes técnicos.
- Análisis de imágenes con texto: clasificación o descripción de imágenes en flujos documentales gracias al proyector BF16.
- Servido de alta concurrencia: los presets `he-fast-c32` y `he-fast-c64` con MTP-3 permiten atender múltiples peticiones simultáneas.
- Despliegue en máquinas de 64 GB: el preset `vision-dflash-64gb` mantiene calidad completa con contexto de 256K por petición.

## Benchmarks y rendimiento

Resultados publicados por el autor en AMD Strix Halo 128 GB con Loom 0.3.0 (suite sellada de 6 prompts, `max_tokens=256`, `temperature=0`, `enable_thinking=False`, 1.530 tokens tras el primero):

| Carga | AR plano (`vision-ar`) | MTP-3 v5.7 (`vision-mtp-1m-c8`) | DFlash2 v6.0 (`vision-dflash-1m-c8`) | vs. v5.7 | vs. AR | Paridad greedy |
|---|---:|---:|---:|---:|---:|:---:|
| Código (Dijkstra con `heapq`) | 78,45 tok/s | 141,55 tok/s | 172,19 tok/s | +21,6% | 2,19x | 0-ULP exacta |
| Matemáticas (derivación Ridge) | 80,54 tok/s | 157,23 tok/s | 215,51 tok/s | +37,1% | 2,68x | 0-ULP exacta |
| JSON (especificación de clúster de 4 nodos) | 80,55 tok/s | no disponible | no disponible | no disponible | no disponible | no disponible |

Prefill (tokens sin caché) en `vision-dflash-1m-c8` frente a `prefill8k`:

| Tokens de prompt | 16K (por defecto) | 8K |
|---|---:|---:|
| ~16–20K | 3.941 tok/s | 3.893 tok/s |
| ~33–45K | 3.920 tok/s | 3.830 tok/s |
| ~66–79K | 3.868 tok/s | 3.756 tok/s |

En modo 64 GB: un prompt de 76K tokens se prefijó a 3.773 tok/s y cuatro peticiones concurrentes de 95K–123K tokens finalizaron con un pico de 34,7 GiB de pool más 15,9 GiB de PLE en caché (50,6 GiB totales).

## Requisitos de hardware

- VRAM/memoria unificada: el repo completo ocupa 62,8 GB; el preset de 64 GB usa un pool de 38 GiB más 20,3 GiB de tabla PLE leída desde caché de ficheros (menos de 58,3 GiB totales).
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB o 64 GB de memoria unificada. Para 64 GB se recomienda `ttm.pages_limit=10485760` para mapear al menos 40 GiB.
- GPU de consumo: no está soportado en el pack; los kernels están calibrados para AMD gfx1151.
- Despliegue: `loom-serve` con presets (`vision-dflash-1m-c8`, `vision-dflash-1m-c8-prefill8k`, `vision-dflash-64gb`, `vision-mtp-1m-c8`, `he-fast-c32`, `he-fast-c64`). Compatible con `hrx-loom 0.3.0` y versiones `0.3.0+ciru.1..5`.
- Latencia y throughput: 172 tok/s en código, 215 tok/s en matemáticas y prefill de 3.756–3.941 tok/s según preset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ciru-MASTERCLASS | 35B MoE (3B activos) | Hasta 1M (256K en modo 64 GB) | 172–215 tok/s (DFlash2) | Apache 2.0 | GGUF en HF, servido con Loom |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | No disponible | No disponible | Apache 2.0 | Pesos originales en HF |
| Preset v5.7 `vision-mtp-1m-c8` | 35B MoE (3B activos) | 1M | 141–157 tok/s | Apache 2.0 | Incluido en el mismo repo |

No se dispone de datos sobre alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base Qwen4 no detalla sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modo de pensamiento adaptativo puede producir bucles de tool calling con pensamiento vacío (mitigado por el guard de token 0, pero reproducido en referencias BF16 y W8).
- Limitaciones de contexto: el preset de 64 GB reduce el contexto por petición a 256K y excluye el borrador MTP-3 y los presets de 32 y 64 filas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B.
- Caveats de producción: el pack está calibrado exclusivamente para AMD Strix Halo (gfx1151) y Loom; no es portable a CUDA sin revalidar kernels. El preset `vision-dflash-64gb` es opt-in y requiere configuración manual de `memory_bytes` y `ttm.pages_limit`. El guard de tool-loop solo actúa con `streak >= 3` y no cubre `reasoning_effort="none"`.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de investigación v5.2–v6.0: https://rcs.ciru.ai/research/ciru-masterclass
- Recibo de benchmarks v6.1 (Sozo): benchmarks/v61-cache-64gb-sozo.json (en el repo)
