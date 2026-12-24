# axonis22/muse-glimmer-1.5-legacy-gpu-patches

## Resumen

Muse Glimmer 1.5 (versión 30B) es un modelo de lenguaje multimodal de la familia Muse Glimmer, publicado originalmente dentro del ecosistema `llama.cpp`. Este repositorio de parches, mantenido por Axonis Pty Limited, no contiene los pesos del modelo: contiene parches de código para `llama.cpp` que permiten ejecutar Muse Glimmer 1.5 30B con decodificación especulativa DFlash2 y `--split-mode tensor` sobre GPUs NVIDIA de arquitecturas Pascal y Volta (Tesla P100, P4 y V100).

El problema que resuelve es concreto: el `llama.cpp` upstream (build `b13499`) aborta con `GGML_ASSERT(src_ss[0].axis != GGML_BACKEND_SPLIT_AXIS_0)` en `ggml_top_k` al combinar el draft model DFlash2 con tensor split, porque el selector de candidatos no puede operar sobre tensores divididos en el eje 0. Los parches desactivan ese selector cuando el modo de split es tensor y hacen que el driver muestree directamente los logits del draft, manteniendo intacto el paso de denoising convolucional y de atención de 5 capas del draft DFlash2.

La relevancia es práctica: los servidores con hardware legacy (P100, P4, V100), muy habituales en clústeres de bajo coste, obtienen mejoras de velocidad de 2x a 3x con DFlash2 o recuperan la capacidad de cargar el modelo en forks específicos como `qr0n/p100-llama-cpp` (`b10660`), que antes no reconocía el pre-tokenizador `inkling2` ni la plantilla de chat de Muse Glimmer 1.5.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: es un conjunto de parches de código para `llama.cpp`. El modelo objetivo, Muse Glimmer 1.5, es un modelo multimodal con 30B parámetros y un draft model DFlash2 de 5 capas (conv + atención) para decodificación especulativa |
| Parametros totales | 30B (modelo objetivo Muse Glimmer 1.5); draft DFlash2: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (script V100), 131K (script P4), 32K (script P100 con contexto limitado) |
| Tipos de cuantizacion | INT4 Q4_K GGUF (usado en los benchmarks); KV cache f16 y q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (repositorio de parches); el modelo objetivo se usa en GGUF con `llama.cpp` |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos. Los parches modifican tres ficheros de `llama.cpp` `b13499`: `src/models/dflash2.cpp` (solo se construye `build_dflash2_selector()` si el split mode no es tensor), `src/llama-model.cpp` (`llama_model_dflash_selector_top_k()` devuelve 0 bajo tensor split) y `common/speculative.cpp` (si `selector_top_k <= 0`, el driver cae al camino DFlash plano y muestrea los logits del draft). Con cualquier otro modo de split, como `layer`, el selector funciona igual que en upstream.

El backport para `qr0n/p100-llama-cpp` (`b10660`) añade el pre-tokenizador `inkling2` (estilo GPT-4o, sin BOS, ignora merges), sincroniza 13 ficheros de `common/jinja/` con upstream `b13499` para renderizar la plantilla de chat de Muse Glimmer 1.5, aplica el mismo fallback de tensor split en `src/llama-model.cpp` y `src/models/dflash.cpp`, y añade cambios de código para aceptar el projector `muse-glimmer-1.5` y su temporal patch embedding en `tools/mtmd/clip-impl.h` y `tools/mtmd/models/muse-glimmer.cpp`. Esos cambios de visión son solo a nivel de código y no se verificaron en el backport.

Datos de entrenamiento del modelo base: no disponibles en la información proporcionada.

## Capacidades

- Inferencia de texto con Muse Glimmer 1.5 30B en GPUs Pascal (`sm_60`, `sm_61`) y Volta (`sm_70`).
- Decodificación especulativa DFlash2 con `n-max 2` sobre tensor split, con tasas de aceptación del draft del 53 % al 88 %.
- Ejecución multi-GPU con `--split-mode tensor` en configuraciones de 2x P100, 3x P4 y 2x V100.
- Soporte de visión (projector `mmproj`) en upstream `b13499` parcheado: los scripts `run_p100_b13499_vision.sh` (visión en CPU con `--no-mmproj-offload`) y `run_v100_b13499.sh` (visión completa) están incluidos.
- Plantilla de chat Jinja funcional tras la sincronización de `common/jinja/`.
- Pre-tokenizador `inkling2` reconocido en el backport P100.
- No incluye tool calling, agentes ni thinking mode documentados en la información disponible.

## Casos de uso

- Servidores con Tesla P100 de bajo coste: aplicar el backport `qr0n` y los scripts proporcionados permite cargar Muse Glimmer 1.5 30B (que antes ni siquiera arrancaba por el pre-tokenizador `inkling2` desconocido) y pasar de 21-22 tok/s a 44-56 tok/s con DFlash2.
- Despliegue multi-GPU con tensor split: el parche de 3 ficheros elimina el crash `GGML_ASSERT` de `ggml_top_k`, haciendo viable `--split-mode tensor` con el draft model activo en clústeres Volta y Pascal.
- Generación de código en hardware legacy: el benchmark muestra 54,9 tok/s en prosa y código con 2x P100 parcheadas, suficiente para asistencia interactiva de código sin migrar a GPUs Ampere.
- Razonamiento matemático y geoespacial: el repositorio reporta 52,1-56,3 tok/s en tareas de matemáticas, geometría y haiku con 2x P100 y DFlash2 `n-max 2`, adecuado para pipelines de resolución simbólica en lotes pequeños.
- Atención con contexto largo en V100: el script de 2x V100 32 GB usa 128K de contexto con visión completa, apto para ingesta documental multimodal.
- Evaluación de visión en P100: el script `run_p100_b13499_vision.sh` habilita el projector en CPU (`--no-mmproj-offload`) para pruebas de imagen en servidores sin VRAM suficiente para offload del projector.
- Integración de la plantilla de chat Jinja: la sincronización de `common/jinja/` permite usar Muse Glimmer 1.5 en despliegues que dependen de templates Jinja renderizados por `llama.cpp`.

## Benchmarks y rendimiento

Velocidad de generación en un solo stream (tok/s), medida el 19 de diciembre de 2026 con Muse Glimmer 1.5 30B INT4 Q4_K GGUF y su draft GGUF correspondiente.

| Configuración | Hardware | Velocidad tok/s | Mejora |
|---|---|---|---|
| Fork `qr0n` estándar | 2x P100 16 GB (`sm_60`) | No carga (pre-tokenizador `inkling2` desconocido) | n/a |
| Upstream `b13499` sin DFlash, KV q8_0 | 2x P100 16 GB | 21,5-22,1 | Base |
| Fork `qr0n` parcheado, sin DFlash | 2x P100 16 GB | 40,0-40,5 | ~1,9x |
| Fork `qr0n` + DFlash2 `n-max 2` (prosa) | 2x P100 16 GB | 44,3 | ~2x |
| Fork `qr0n` + DFlash2 `n-max 2` (código) | 2x P100 16 GB | 54,9 | ~2,5x |
| Fork `qr0n` + DFlash2 `n-max 2` (matemáticas/geometría/haiku) | 2x P100 16 GB | 52,1-56,3 | ~2,5x |
| Upstream `b13499`, sin DFlash | 3x P4 8 GB (`sm_61`) | 7,6-15,3 | Base |
| Upstream `b13499` parcheado + DFlash2 | 3x P4 8 GB | 20,6-23,7 | 2x-3x |
| Upstream `b13499`, sin DFlash | 2x V100 32 GB (`sm_70`) | 48,9 (media) | Base |
| Upstream `b13499` parcheado + DFlash2 | 2x V100 32 GB | 52,8 (media) | +8 % |

Tasa de aceptación del draft: 53 %-88 %. Nota: no se han proporcionado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 9,6-10,2 GB por GPU en 2x P100 con DFlash2 activo y 32K de contexto; 7,9 GB por GPU sin DFlash; el script de 3x P4 usa 8 GB por GPU con 131K de contexto y visión en CPU; 2x V100 32 GB con 128K de contexto y visión completa.
- GPUs objetivo: Tesla P100 16 GB (`sm_60`), Tesla P4 8 GB (`sm_61`), Tesla V100 32 GB (`sm_70`).
- Cabe en GPU de consumo: no consta en la información del repositorio, que está orientado exclusivamente a hardware Pascal y Volta de datacenter.
- Despliegue: requiere compilar `llama.cpp` `b13499` con los parches aplicados, o el fork `qr0n/p100-llama-cpp` (`b10660`) con los parches de backport. Los scripts de lanzamiento incluidos automatizan los perfiles P100, P4 y V100.
- Latencia y throughput: 44-56 tok/s en 2x P100, 20-24 tok/s en 3x P4 y ~53 tok/s en 2x V100 (stream único).
- Opciones de visión en P100: `--no-mmproj-offload` obliga a mantener el projector en CPU, con penalización de latencia no medida.

## Comparativa con modelos similares

| Alternativa | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 sin parches (upstream `b13499`, sin DFlash) | 30B | según script | 21,5-22,1 tok/s en P100; 48,9 en V100 | MIT | `llama.cpp` upstream |
| Muse Glimmer 1.5 con los parches de este repositorio | 30B | 32K-131K | 44,3-56,3 tok/s en P100; 52,8 en V100 | MIT | Repositorio `axonis22` (parches) |
| Fork `qr0n/p100-llama-cpp` sin backport | no disponible | no disponible | No carga Muse Glimmer 1.5 | no disponible | GitHub, `b10660` |
| Otros modelos de 30B en Pascal | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa limitada a las variantes de `llama.cpp` documentadas en el repositorio; no se han publicado resultados frente a modelos de 30B de otros autores en la información disponible.

## Limitaciones y advertencias

- El repositorio contiene parches, no pesos: los GGUF de Muse Glimmer 1.5 30B y de su draft DFlash2 no se incluyen.
- El backport para P100 (`qr0n`) es solo texto; la visión no está verificada porque los refactors de `mtmd` entre `b10660` y `b13499` no se trasladaron.
- Bajo tensor split, el paso `ggml_top_k` del selector de candidatos DFlash2 se sustituye por muestreo directo de logits; la calidad de la decodificación especulativa en ese modo no ha sido comparada formalmente con el modo `layer`.
- La plantilla Jinja del backport P100 requiere aplicar el parche adicional `qr0n-p100-b10660-jinja-sync.patch`; sin él, el chat template no se renderiza.
- El rendimiento medido es en stream único; no hay cifras de procesado de prompt (prefill) ni de concurrencia.
- La cuantización Q4_K usada en los benchmarks puede degradar calidad frente a f16, aunque no se ofrecen evaluaciones de calidad en la información disponible.
- Los parches están atados a builds concretos (`b13499`, `b10660`) y commits concretos (`79513e8fb`); actualizar `llama.cpp` puede invalidarlos.
- No hay evidencia de sesgos específicos ni evaluación multilingüe en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/axonis22/muse-glimmer-1.5-legacy-gpu-patches
- `llama.cpp` (upstream): https://github.com/ggml-org/llama.cpp
- Fork `qr0n/p100-llama-cpp`: https://github.com/qr0n/p100-llama-cpp
- Paper o blog del modelo base Muse Glimmer 1.5: no disponible en la información proporcionada
