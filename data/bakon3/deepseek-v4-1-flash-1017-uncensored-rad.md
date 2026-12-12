# bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored-rad es un contenedor de pesos en formato `.rad` para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. No es un modelo entrenado desde cero: es una conversión cuantizada del modelo base DeepSeek-V4.1-Flash-1017 (763B parámetros, licencia MIT), publicada por el usuario bakon3, a la que se le ha aplicado una edición de abliteración sobre las proyecciones de salida de atención de 18 de las 36 capas para eliminar la dirección de rechazo.

El interés técnico del artefacto reside en su receta de cuantización: un mix por tensor derivado de UD-IQ1_S de Unsloth, con expertos enrutados en `iq1_s`/`iq2_xxs`, atención y expertos compartidos en `q6_K`/`q5_K`/`q8_0`, y una tabla Engram de 103 GiB en `iq4_nl`. El contenedor completo ocupa 251,13 GiB y está dividido en seis partes por el límite de 50 GB por fichero del Hub.

Es relevante ahora porque demuestra un pipeline completo de despliegue de un modelo de 763B parámetros en cuatro GPUs de consumo profesional de 32 GB (R9700 gfx1201), usando paralelismo tensorial TP4, decodificación especulativa con el drafter DSpark del release y una colocación por niveles del plano de expertos con streaming desde host y disco. La licencia MIT del modelo base facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y capas Engram; plugin `arch/deepseek41` en radiance |
| Parámetros totales | 763B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 409.600 tokens (`--max-model-len 409600` en la receta medida) |
| Tipos de cuantización | Mix por tensor: `iq1_s`, `iq2_xxs`, `q6_K`, `q5_K`, `q8_0`, `iq4_nl`, MXFP4 (`fp4_e2m1` + escalas `e8m0`), f32, bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor radiance), 32.701 tensores, 251,13 GiB en seis partes |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Hardware objetivo | 4× GPU AMD RDNA4 de 32 GB (R9700 gfx1201), ROCm |
| Decodificador especulativo | DSpark `mtp.*` head, expertos MXFP4, 6,72 GiB |
| Tabla Engram | 103,00 GiB, `iq4_nl`, 1 tensor, leída desde disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 763B parámetros con pesos en fp8 y expertos enrutados en fp4, según la model card. La arquitectura incluye dos capas Engram con una tabla de 103 GiB (`per_layer_token_embd`) que el release original no distribuye y que el autor reconstruyó desde el tokenizer mediante `data/engram_tables.py`. También incorpora un cabezal de decodificación especulativa DSpark (`mtp.*`) que se conserva en su cuantización MXFP4 original.

El proceso de creación es una conversión, no un entrenamiento: `rad-convert` aplica la receta `deepseek41-ud-iq1s.recipe` con la imatrix de Unsloth (UD-IQ1_S), fusionando `ffn_gate_exps` y `ffn_up_exps` con `data/imatrix_merge.py` porque radiance fusiona gate_up. Sobre el resultado se aplica abliteración en las capas 11 a 28: `attn_output_b` se reconstruye como `W + alpha * (W_huihui - W)` con alpha 0,75 y se recuantiza a `q6_K`. No se tocan las proyecciones q/k/v, el MLP ni las tablas Engram. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Generación de código: la receta medida reporta 53,4 tok/s en ensayo de código con decodificación especulativa n-gram 5.
- Contexto largo: ventana configurada de 409.600 tokens, con 4,7 s de tiempo hasta el primer token en una entrada de 16k tokens.
- Servidor compatible con la API de chat de OpenAI (`/v1/chat/completions`, `/v1/models`), con plantilla de chat embebida en el contenedor.
- Decodificación especulativa integrada mediante el drafter DSpark y n-gramas (`--num-speculative-tokens 5 --spec-ngram 5`).
- Comportamiento sin rechazo en las capas editadas: la abliteración elimina la dirección de rechazo en `attn_output_b` de 18 de las 36 capas.
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de inferencia en clúster de cuatro GPUs AMD RDNA4: la receta de `radiance` con TP4 y colocación `expert_tiered` permite servir un modelo de 763B en 4×32 GB, con el plano de expertos en streaming desde host y la tabla Engram en NVMe. Adecuado para laboratorios con hardware AMD y ROCm que quieran evitar GPUs NVIDIA.
- Investigación sobre abliteración: el contenedor permite comparar el comportamiento con y sin la edición de `attn_output_b` en las capas 11-28, ya que las otras 18 capas permanecen intactas, lo que facilita estudios controlados de la dirección de rechazo.
- Generación de código en pipelines internos: el rendimiento medido de 53,4 tok/s en código y la compatibilidad con la API de OpenAI permiten integrarlo como backend en herramientas de autocompletado o revisión, siempre que el hardware cumpla los requisitos.
- Procesamiento de documentos largos: con 409.600 tokens de contexto, se pueden analizar expedientes, contratos o bases de código extensas en una sola pasada, aunque el tiempo hasta el primer token en 16k tokens es de 4,7 s.
- Evaluación de recetas de cuantización extrema: el mix `iq1_s`/`iq2_xxs` para expertos enrutados sirve como referencia para estudiar la degradación de calidad frente a cuantizaciones mayores en modelos MoE de gran tamaño.
- Experimentación con decodificación especulativa: el drafter DSpark y la decodificación por n-gramas permiten medir ganancias de throughput en cargas de generación larga sobre hardware AMD.
- Servicio de chat autoalojado sin filtros de rechazo: para entornos de investigación que requieran respuestas sin negativas por política, con la advertencia de que la abliteración no garantiza la ausencia de contenido problemático ni elimina sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye medidas de throughput del motor radiance:

| Métrica | Valor | Configuración |
|---|---|---|
| Velocidad en ensayo de texto | 50,1 tok/s | 4×32 GB RDNA4, greedy, n-gram 5 |
| Velocidad en ensayo de código | 53,4 tok/s | 4×32 GB RDNA4, greedy, n-gram 5 |
| Tiempo hasta el primer token (16k tokens) | 4,7 s | `--max-model-len 409600`, TP4 |

## Requisitos de hardware

- VRAM: el contenedor completo ocupa 251,13 GiB, pero la receta está diseñada para 4 GPUs de 32 GB (128 GB totales) con colocación `expert_tiered` y streaming del plano de expertos desde el host.
- GPUs recomendadas: cuatro AMD Radeon R9700 (gfx1201, RDNA4) con ROCm. No hay información sobre soporte en NVIDIA A100, H100 o RTX 4090.
- Memoria host: aproximadamente 4 GiB de pinned host pool por rango (`--host-pool-mib 4096`).
- Almacenamiento: la tabla Engram de 103 GiB debe residir en NVMe (`--ngram-placement disk`); se recomienda además `expert-stats.json` con `--expert-pin-top 0.20` para mantener residente el quinto más caliente de expertos.
- Despliegue: exclusivamente mediante el motor radiance, con la rama `deepseek41-wip` de `bakon/radiance` (el `main` público aún no incluye el plugin `arch/deepseek41`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 50,1 tok/s en texto y 53,4 tok/s en código con decodificación especulativa n-gram 5; 4,7 s de TTFT en 16k tokens.
- Reensamblado previo: hay que concatenar las seis partes (`cat ...part-0[0-5] > ...rad`) y verificar el sha256 `7444650de88519317b8d626559f2675e47b93969aa78502c281669534916315d`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-uncensored-rad | 763B (base) | 409.600 tokens | `.rad` (radiance) | MIT | 4× RDNA4 32 GB |
| DeepSeek-V4.1-Flash-1017 (base) | 763B | no disponible | safetensors fp8/fp4 | MIT | no disponible |
| Otras conversiones UD-IQ1_S de Unsloth | no disponible | no disponible | GGUF | según modelo base | CPU/GPU mixto |

La información disponible no incluye datos de rendimiento del modelo base ni de alternativas comparables, por lo que no es posible establecer una comparación cuantitativa de calidad. La diferencia principal frente al base es el formato (`.rad` frente a safetensors), la cuantización extrema y la abliteración.

## Limitaciones y advertencias

- La abliteración solo modifica `attn_output_b` de las capas 11-28; no garantiza la ausencia de respuestas problemáticas ni elimina sesgos del modelo base.
- La cuantización extrema (`iq1_s` en 54 de los 80 tensores de expertos enrutados) puede degradar la calidad frente al fp8/fp4 original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El motor radiance no tiene el plugin `arch/deepseek41` en `main`; es necesario compilar la rama `deepseek41-wip`, lo que añade fricción y riesgo de inestabilidad.
- Dependencia fuerte de hardware AMD RDNA4 y ROCm; no hay soporte documentado para NVIDIA ni para GPUs de consumo convencionales.
- El repositorio tiene 0 descargas y 5 likes, con fecha de creación en 2026; es un artefacto de nicho sin validación comunitaria amplia.
- Los idiomas soportados no están documentados.
- El uso comercial está permitido por la licencia MIT, pero la responsabilidad sobre el contenido generado sin filtros de rechazo recae en el desplegador.
- La tabla Engram debe reconstruirse o descargarse; el release original no la incluye, y su tamaño de 103 GiB condiciona el almacenamiento y el ancho de banda de disco.
- El tiempo hasta el primer token de 4,7 s en 16k tokens puede ser inaceptable para aplicaciones interactivas de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Instrucciones de ejecución: RUNNING.md en el repositorio del modelo
- Rama de trabajo del plugin: `deepseek41-wip` en `bakon/radiance`
