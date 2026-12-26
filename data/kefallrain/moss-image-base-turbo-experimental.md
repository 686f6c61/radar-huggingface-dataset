# kefallrain/moss-image-base-turbo-experimental

## Resumen

MOSS-Image-Base Turbo (Experimental) es un conjunto de checkpoints de destilación publicados por kefallrain como adaptadores LoRA y ficheros INT8 para el modelo de difusión texto-a-imagen OpenMOSS-Team/MOSS-Image-Base. Su objetivo es reducir el coste de inferencia del modelo base, pasando de un muestreo de 50 pasos con CFG 3.0 a entre 6 y 10 pasos con CFG 1.0, manteniendo la fidelidad estructural del resultado.

La destilación se basa en flow matching con supervisión multi-paso y un schedule "tail-dense" (potencia 1.4) con flow shift 5.0. El repositorio está marcado como experimental y pre-release: los archivos, schedules y variantes recomendadas pueden cambiar entre revisiones, y el propio autor redirige a repositorios más recientes (`kefallrain/moss-turbo-z3` para base y `kefallrain/moss-sft-turbo-v1` para la variante SFT).

Los pesos se distribuyen como ficheros individuales `safetensors` de entre 1,11 GiB y 5,06 GiB, con variantes para ComfyUI (`comfy_fused_qkv`), para Diffusers o cargadores de LoRA cuantizados (`split_qkv`) y una versión INT8 autocontenida. La licencia es Apache-2.0 y el repositorio completo ocupa 22,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión texto-a-imagen con flow matching (base OpenMOSS-Team/MOSS-Image-Base, DiT); checkpoints de destilación tipo LoRA/adaptador EMA |
| Parametros totales | No disponible (los adaptadores LoRA pesan entre 1,11 GiB y 1,48 GiB en `safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imagen; el texto lo procesa el encoder Qwen3.5 9B) |
| Tipos de cuantizacion | INT8 (`int8_convrot`, fichero único de 5,06 GiB); adaptadores BF16/FP16 en `safetensors`; compatibilidad con cargadores de LoRA cuantizados |
| Idiomas soportados | No disponible (el encoder de texto es `qwen3.5_9b`, pero la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (single-file diffusion) |

## Arquitectura y entrenamiento

El modelo base es MOSS-Image-Base, un modelo de difusión texto-a-imagen con backbone tipo DiT y formulación de flow matching. Los checkpoints de este repositorio no son un modelo completo: son adaptadores destilados obtenidos por fine-tuning del base. La inferencia recomendada acopla el base (`UNETLoader`) con el adaptador LoRA (`LoraLoaderModelOnly`, fuerza 1.0), un nodo `ModelSamplingAuraFlow` con shift 5.0, un `BasicGuider` con CFG 1.0 y un `SamplerCustomAdvanced` con sampler Euler y sigmas manuales. El VAE es `flux2-vae_small.safetensors` y el encoder de texto `qwen3.5_9b`, en BF16 o cuantizado.

La destilación emplea DMD (Distribution Matching Distillation) con supervisión conjunta de rollouts a 6, 8 y 10 pasos y un schedule tail-dense de potencia 1.4. La variante `v2-fast/step_001250` se entrenó a partir del checkpoint v1 (pasos 950 a 1250). La variante `v1.1-s1150` se obtiene del adaptador EMA del paso 1150 y está pensada para 10 pasos. El autor publica sigmas manuales explícitas para ambos casos y compara contra un profesor de 50 pasos (CFG 3.0 + SLG bloque 22) a 1024×1024.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 6, 8 o 10 pasos de inferencia (frente a 50 del profesor).
- Tipografía y rótulos: el autor reporta "typography limpia" y "signage ortográficamente correcto" en las variantes v1.1 y v2-fast.
- Compatibilidad con LoRAs de estilo: el autor señala fuerte compatibilidad de style-LoRAs en `v2-fast`.
- Sampler Euler con CFG 1.0 (sin prompt negativo, sin Skip-Layer Guidance), lo que reduce el número de evaluaciones de red por paso.
- Carga opcional en ComfyUI mediante grafos de nodos con LoRA adjuntable o fichero INT8 en `UNETLoader`.
- Soporte para Diffusers o cargadores de LoRA cuantizados mediante las variantes `split_qkv`.
- Control de detalle estructural y sombras mediante schedules "tail-dense" manuales.

## Casos de uso

- Generación rápida de borradores visuales: con 6 pasos (`v2-fast/step_001250`) se obtiene una composición y un estilo aproximados en ~0,68× del tiempo del DiT frente al schedule de 10 pasos, útil para iteración de ideas antes de un render de mayor fidelidad.
- Producción diaria con 8 pasos: la variante `v2-fast` a 8 pasos ofrece detalle de alta frecuencia y compatibilidad con LoRAs de estilo, con ~16% menos tiempo de DiT que el schedule de 10 pasos; adecuada para lotes de imágenes publicables.
- Escenas con texto en la imagen: el schedule de 10 pasos (`v1.1-s1150`) mantiene tipografía y alineación de sombras más limpias, lo que permite generar carteles, rótulos y mockups con texto legible.
- Flujos en ComfyUI: el fichero `comfy_fused_qkv.safetensors` se enchufa como LoRA sobre MOSS-Image-Base con `ModelSamplingAuraFlow` y sigmas manuales, integrándose en pipelines visuales existentes sin cambiar el grafo base.
- Despliegue con un único fichero INT8: `moss_base_turbo_v11_s1150_int8_convrot.safetensors` (5,06 GiB) permite inferencia sin adaptador separado en ComfyUI, simplificando el empaquetado cuando no se dispone de cargador de LoRA cuantizado.
- Exploración de estilos con LoRAs: al ser adaptadores LoRA, se pueden combinar con style-LoRAs sobre el base y validar resultados a 6-8 pasos antes de integrarlos en un pipeline definitivo.
- Investigación en destilación de difusión: los pesos por paso (step 1150, step 1250) y los schedules publicados permiten reproducir la curva calidad-pasos frente al profesor de 50 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la información disponible. El autor reporta métricas internas comparando contra el profesor de 50 pasos (CFG 3.0 + SLG bloque 22) a 1024×1024 sobre prompts no vistos:

| Variante | Pasos | Tiempo relativo DiT | SSIM | Correlación HF alineada en fase | Deriva mediana de luminosidad (q50 ΔL) |
|---|---|---|---|---|---|
| `v1.1-s1150` | 10 | 1,00× | 0,541–0,568 | 0,155–0,180 | +0,34 |
| `v2-fast/step_001250` | 8 | ~0,84× | 0,516–0,546 | 0,147–0,177 | +0,52 |
| `v2-fast/step_001250` | 6 | ~0,68× | No disponible | No disponible | No disponible |

En `v2-fast` a 8 pasos el autor reporta además energía de alta frecuencia `r_high` de 0,786.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. El fichero INT8 único ocupa 5,06 GiB en disco; los adaptadores LoRA ocupan 1,11–1,48 GiB. A ello hay que sumar el modelo base MOSS-Image-Base, el VAE `flux2-vae_small.safetensors` y el encoder de texto `qwen3.5_9b` (BF16 o cuantizado), lo que condiciona el consumo total.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; depende del tamaño del modelo base y del encoder de texto, no declarados en la model card.
- Opciones de despliegue: ComfyUI (grafo indicado por el autor con `UNETLoader`, `LoraLoaderModelOnly`, `ModelSamplingAuraFlow`, `BasicGuider`, `SamplerCustomAdvanced` y `VAEDecode`), Diffusers o cargadores de LoRA cuantizados mediante las variantes `split_qkv`, y carga directa del fichero INT8 en `UNETLoader`.
- Latencia y throughput: el autor indica tiempo relativo del DiT de 0,68× (6 pasos), ~0,84× (8 pasos) y 1,00× (10 pasos) frente al schedule de 10 pasos; no se publican latencias absolutas ni throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `kefallrain/moss-image-base-turbo-experimental` (este) | Adaptadores LoRA / INT8 para MOSS-Image-Base | 6 / 8 / 10 | Apache-2.0 | Hugging Face (experimental, pre-release) | Repositorio sucesor recomendado: `kefallrain/moss-turbo-z3` |
| `kefallrain/moss-turbo-z3` | Adaptadores LoRA para MOSS-Image-Base | v1.1 y v1.1-Fast | No disponible en la información proporcionada | Hugging Face | Repositorio recomendado por el autor para base |
| `kefallrain/moss-sft-turbo-v1` | Adaptadores para MOSS-Image-SFT | No disponible | No disponible | Hugging Face | Recomendado por el autor para la variante SFT |
| `OpenMOSS-Team/MOSS-Image-Base` | Modelo base completo | 50 con CFG 3.0 + SLG | No disponible en la información proporcionada | Hugging Face | Profesor de referencia; no debe mezclarse con los adaptadores de este repo |

## Limitaciones y advertencias

- Repositorio experimental: los archivos, schedules y variantes recomendadas pueden cambiar entre revisiones; el autor recomienda usar `moss-turbo-z3` y `moss-sft-turbo-v1`.
- A 6 pasos, los subtítulos pequeños y las texturas ultrafinas pueden perder nitidez frente a 8-10 pasos; para escenas con mucho texto o detalle conviene usar 8 o 10 pasos.
- En `v2-fast/step_001250`, las sombras profundas (cuantil `q05`) pueden levantarse ligeramente frente a `v1.1-s1150`; en escenas oscuras el autor recomienda el schedule `ManualSigmas` tail-dense en lugar del `simple` por defecto.
- Los pesos no deben mezclarse con MOSS-Image-SFT ni con LoRAs entrenadas sobre SFT.
- El fichero INT8 único es, según el autor, "ligeramente más granulado" que el LoRA sobre el base; el punto de partida recomendado es el LoRA.
- No se declara la lista de idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación visual y de artefactos en texto no cuantificado en la model card; no hay evaluación independiente publicada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base subyacente y el encoder de texto tienen sus propias condiciones que deben verificarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kefallrain/moss-image-base-turbo-experimental
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio recomendado (base): https://huggingface.co/kefallrain/moss-turbo-z3
- Repositorio recomendado (SFT): https://huggingface.co/kefallrain/moss-sft-turbo-v1
