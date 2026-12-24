# keptn/qwen4-35b-a3b-exl3

## Resumen

`keptn/qwen4-35b-a3b-exl3` es un conjunto de contenedores cuantizados en precisión mixta del modelo `Qwen/Qwen4-35B-A3B`, una arquitectura MoE multimodal (texto, visión y vídeo) de aproximadamente 35 000 millones de parámetros totales. Los pesos han sido generados por el usuario `keptn` mediante KTQ-v1 (Knapsack Trellis Quant, formato EXL3-V3 `mad`), una técnica de asignación de bits por capa basada en programación dinámica tipo mochila (Knapsack DP) que reparte el presupuesto de cuantización entre proyecciones `down_proj` y `gate_up` de forma asimétrica por capa.

El objetivo práctico es ejecutar un modelo MoE multimodal de 35B en GPU de consumo y estaciones de trabajo AMD ROCm (RDNA4, como la R9700 de 32 GB) usando el motor [Radiance](https://codeberg.org/StillDeadcode/radiance) 2.9.0+ junto con el plugin fuera de árbol `radiance-ktq`. El repositorio publica 15 contenedores (8 con cabeza MTP nativa `1207` y 7 con drafter DFlash2 `DBlaze-FT`), con tamaños entre 29,92 GiB y 69,32 GiB, todos con las torres multimodales en BF16 y decodificación especulativa incluida.

La relevancia actual de esta ficha radica en que demuestra una vía de despliegue específica para hardware AMD: decodificación especulativa nativa, torres de visión desplazables a RAM del host y ventanas de contexto de hasta 1M tokens según el contenedor elegido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capa recurrente GDN (según las referencias a `state-cache-dtype` y `GDN recurrent state` de la model card); capas PLE (per-layer embeddings) en las capas de embedding |
| Parámetros totales | 35B (denominación del modelo base `Qwen/Qwen4-35B-A3B`) |
| Parámetros activos | ~3B (denominación `A3B` del modelo base) |
| Longitud de contexto | Hasta 1M tokens (config TP2); 256k en 1x 32 GB con `vision-tower-placement: ram` |
| Tipos de cuantización | KTQ-v1 (EXL3-V3 `mad`), precisión mixta por capa; variantes con trunk `BF16`, `bf16lite` o 4-bit (`m365-w4nlple`, `m464`), PLE en `i8`, 4-bit o `BF16`; KV cache en `i8`; estado recurrente en `f32` o `f16` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (contenedores propietarios de Radiance; no son safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los contenedores cuantizan el modelo base `Qwen/Qwen4-35B-A3B`, que según la información del repo combina un backbone transformer MoE con torres multimodales BF16 intactas (visión y vídeo, 852 MiB la torre de visión) y un estado recurrente GDN con caché configurable. La cuantización KTQ-v1 usa asignación `c1-blend50` de cohorte única con Knapsack DP: cada capa recibe un presupuesto de bits distinto, con asimetría `down_proj > gate_up`, y las PLE se cuantizan a `i8` por fila salvo en las variantes `w4nlple` (4-bit) y `bf16ple` (BF16). El repositorio no documenta entrenamiento adicional: es un repo de cuantización derivado (`base_model_relation: quantized`), sin RLHF ni DPO propios.

Se incluye decodificación especulativa en todos los contenedores mediante dos drafter alternativos: la cabeza MTP nativa `1207` de Alibaba con `k=6` (`-mtp.rad`) y el drafter `nxtlvltech/DBlaze-FT-Qwen4-35B-A3B` con `n=7` (`-dflash2.rad`). La model card reporta mejoras de throughput con el drafter DFlash2 en modo single-stream (hasta 376,3 t/s en TP2 con `m464`, 300 W) y con MTP en concurrencia `c=2..8` (hasta 991,8 t/s a `c=8`). También documenta flags de aceleración opcionales: `prefill-span: 2`, `embedding-placement: vram`, `vision-tower-placement: ram`, `RADIANCE_HC_QUANT_E4M3=1`, `state-cache-dtype: f16` y `tp-wire: wht6`.

## Capacidades

- Generación de texto con razonamiento (modo thinking on/off validado en gates).
- Visión por imagen y vídeo multi-fotograma con torre BF16.
- Tool calling y function calling (validado en gates de release).
- Recuperación de aguja en contexto largo: 34,5k needle retrieval al 10/50/90% según gates.
- Decodificación especulativa nativa (MTP `k=6`) o con drafter externo DFlash2 (`n=7`).
- Ejecución en paralelo tensorial TP1 (una GPU) y TP2 (dos GPU) con compresión de all-reduce (`tp-wire: wht6`).
- Contexto de 256k en una sola R9700 de 32 GB si se desplaza la torre de visión a RAM del host; hasta 1M en TP2.
- Estado recurrente GDN con caché en `f16` o `f32` para reducir VRAM y tiempo de actualización.

## Casos de uso

- Inferencia local en R9700 de 32 GB: usar el contenedor `m575-bf16lite-mtp` (46,54 GiB en disco) con `vision-tower-placement: ram` permite 256k de contexto en una sola tarjeta; adecuado para prototipos de razonamiento multimodal sin depender de la nube.
- Despliegue en GPU de 24 GB + 16 GB de RAM: el contenedor `m365-w4nlple-mtp` (29,92 GiB) mantiene un 93,32% de Top-1 frente a BF16 con 224,8 t/s en decodificación, útil para asistentes de código con presupuesto hardware reducido.
- Servicio de chat multimodal multi-turno en TP2: el contenedor `m650-bf16lite-i8ple-mtp` (49,36 GiB, Top-1 95,48%) ofrece 1M de contexto, tool calling y visión con 266,1 t/s en decodificación.
- Razonamiento de contexto largo sobre documentos: el modelo soporta 34,5k needle retrieval verificado y ventanas de 256k–1M, apto para análisis de contratos, actas o bases de código extensas.
- Generación y edición de código en pipelines internos: con tool calling y drafter MTP en modo concurrencia puede servir de backend para agentes de edición de archivos y resumen de repositorios.
- Edición y resumen de vídeo: las torres de visión y vídeo BF16 intactas permiten tareas de descripción de fotogramas sin perder precisión en el codificador visual.
- Ajuste de línea base para experimentación en ROCm: los contenedores son reproducibles con `ktq-2.9.0-r0.6.12+` y sirven de base para comparar configuraciones de cuantización (KLD entre 0,01412 y 0,03306 en `eval160_v2`).

## Benchmarks y rendimiento

| Contenedor | Tamaño en disco | Top-1 vs BF16 (`eval160_v2`) | KLD medio (`eval160_v2`) | Decodificación (`b=1`, 300 W) |
|---|---:|---:|---:|---:|
| `m365-w4nlple-mtp` | 29,92 GiB | 93,32% (-2,33 pp) | 0,03306 | 224,8 t/s (TP1, 230 W) |
| `m575-bf16lite-mtp` | 46,54 GiB | 95,38% (-0,27 pp) | 0,01540 | 198,0 t/s (TP1, vis=ram, 230 W) |
| `m650-bf16lite-i8ple-mtp` | 49,36 GiB | 95,48% (-0,17 pp) | 0,01461 | 266,1 t/s (TP2, 230 W) |
| `m650-bf16trunk-bf16ple-mtp` | 69,32 GiB | 95,55% (-0,10 pp) | 0,01412 | TP2 (64 GB+ RAM host) |

Datos adicionales de la model card: con `RADIANCE_HC_QUANT_E4M3=1` se obtienen 404,5 t/s (300 W) o 378,5 t/s (210 W) en TP2 con `m464-mtp`; con drafter DFlash2 se alcanzan 376,3 t/s en single-stream; con MTP y `c=8` se llega a 991,8 t/s (m464 TP2, 300 W). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del contenedor, entre 29,92 GiB y 69,32 GiB en disco más el estado; los tamaños de VRAM exactos no están desglosados en la información disponible.
- GPU recomendadas: AMD RDNA4 ROCm (R9700 de 32 GB, en TP1 o TP2). No se documentan GPUs NVIDIA en la model card.
- Configuraciones validadas por la model card: 1x 24 GB + 16 GB RAM (`m365-w4nlple-mtp`), 1x 32 GB (`m575-bf16lite-mtp` con torre de visión en RAM), 2x 32 GB TP2 (`m650-bf16lite-i8ple-mtp`).
- RAM del host: ~20,3 GiB (PLE `i8`), ~39,1 GiB (BF16 PLE), y 64 GB+ para la variante BF16 trunk + BF16 PLE.
- Opciones de despliegue: Radiance 2.9.0+ con `radiance-ktq` `ktq-2.9.0-r0.6.12+`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 224,8–266,1 t/s por instancia en `b=1`, hasta 404,5 t/s con flags turbo en TP2 y hasta 991,8 t/s en concurrencia `c=8` (según la model card).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `keptn/qwen4-35b-a3b-exl3` | MoE multimodal cuantizado KTQ-v1 (EXL3-V3) | 256k–1M según contenedor | Apache-2.0 | 15 contenedores `.rad` en Hugging Face (561 descargas, 6 likes) |
| `Qwen/Qwen4-35B-A3B` (modelo base) | MoE multimodal BF16 | No disponible en la información | Apache-2.0 | Pesos completos en Hugging Face |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | Apache-2.0 | No disponible |
| Alternativas de otra familia | No disponible | No disponible | No disponible | No disponible |

La única referencia comparable documentada es el modelo base, del que este repo es derivado cuantizado; la información no incluye fichas de modelos competidores.

## Limitaciones y advertencias

- Requiere una pila software específica: Radiance 2.9.0+ y el plugin fuera de árbol `radiance-ktq` `ktq-2.9.0-r0.6.11+`, lo que limita la portabilidad frente a formatos estándar como GGUF o safetensors.
- Los contenedores son propietarios (`.rad`) y no se indican herramientas de conversión a otros motores.
- La cuantización introduce pérdida de precisión: hasta -2,33 pp de Top-1 en la variante de 29,92 GiB y KLD de hasta 0,03306; las variantes `-bf16lite` y `-bf16trunk` reducen esa pérdida a -0,10 pp.
- La model card declara hardware ROCm/RDNA4; no hay resultados publicados para NVIDIA ni CPU.
- No se declaran idiomas soportados en la ficha del repo.
- Los contenedores de mayor tamaño (69,32 GiB) exigen más de 64 GB de RAM del host.
- Algunas mejoras de rendimiento (`state-cache-dtype: f16`, `RADIANCE_HC_QUANT_E4M3=1`) son con pérdida y modifican la precisión numérica.
- La model card advierte de que la torre de visión va en VRAM por defecto, lo que reduce el contexto disponible en GPUs de 32 GB si no se aplica `vision-tower-placement: ram`.
- Licencia Apache-2.0, sin restricciones comerciales documentadas en el repo; verificar obligaciones de atribución del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Config TP2 por defecto: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2.yaml
- Config TP2 max-speed: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2-fast.yaml
- Config TP1 32 GiB: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp1.yaml
- Drafter DFlash2 (referenciado): `nxtlvltech/DBlaze-FT-Qwen4-35B-A3B` (enlace no disponible en la información proporcionada)
