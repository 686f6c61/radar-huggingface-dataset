# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-8bit

## Resumen

Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-8bit es una cuantizacion en 8 bits afines (grupo 64) para Apple Silicon de un modelo multimodal de 27.000 millones de parametros derivado de la familia Qwen3.6. Lo publica el usuario AEON-7 y se distribuye como un fork "abliterated" sin rechazos, pensado para ejecutarse en local sobre memoria unificada de Macs con chip M-series. El repositorio ocupa 29,5 GB en disco (8,634 bits por peso) y se sirve mediante la libreria `mlx` y `mlx-vlm`.

La relevancia de esta variante radica en su receta de cuantizacion mixta: mantiene en BF16 las partes numericamente fragiles del modelo (la recurrencia Gated-DeltaNet, la torre de vision completa y la cabeza MTP) y aplica 8 bits afines al resto del decodificador hibrido. El autor indica que fue validada en un MacBook Pro M4 Pro con 48 GB de memoria unificada y que el pico de uso ronda los 29,85 GB. La model card advierte de que la linea Qwen3.6 ha sido reemplazada por una release posterior (Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED) y que este repositorio se conserva por motivos historicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer con atencion lineal Gated-DeltaNet, componentes SSM/Mamba y cabeza MTP; torre de vision multimodal |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta `long-context` aparece en los tags, sin cifra) |
| Tipos de cuantizacion | 8 bits afines grupo 64 en el decodificador; BF16 en Gated-DeltaNet, torre de vision y cabeza MTP (8,634 bpw) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas de atencion lineal Gated-DeltaNet con componentes de tipo SSM/Mamba, lo que reduce el coste de atencion en contextos largos frente a un transformer denso clasico. Incluye ademas una torre de vision para entrada de imagen y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa en pesos. El autor etiqueta la familia como `qwen3_5` y `qwen3.6`.

La cuantizacion aplicada es mixta: 8 bits afines con grupo de 64 en el grueso compresible del decodificador y BF16 en las dinamicas de estado Gated-DeltaNet/Mamba, en toda la torre de vision y en la cabeza MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de "abliteration" (eliminacion de rechazos) se menciona en los tags, pero no se detalla la metodologia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Razonamiento y generacion de codigo (capacidades heredadas de la familia Qwen3.6, sin datos especificos en la informacion disponible).
- Decodificacion especulativa mediante cabeza MTP y un drafter externo (`AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter`), con `--draft-block-size 3` como valor recomendado.
- Modo sin rechazos ("uncensored"/"abliterated") que elimina negativas del modelo base.
- Servidor compatible con API OpenAI (`/v1/chat/completions`) via `mlx_vlm.server`.
- Soporte de contexto largo segun los tags, sin cifra concreta publicada.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo multimodal de 27B en un MacBook Pro M4 Pro con 48 GB de memoria unificada, con pico de 29,85 GB, sin depender de la nube.
- Asistente de imagen a texto: enviar imagenes mediante `image_url` en la API OpenAI y obtener descripciones o respuestas sobre el contenido, gracias a la torre de vision en BF16.
- Generacion de codigo asistida en local: usar el modelo como backend OpenAI-compatible en editores o pipelines de desarrollo sobre Apple Silicon.
- Prototipado de agentes conversacionales: el servidor `mlx_vlm.server` expone un endpoint compatible con OpenAI que facilita integrar el modelo en frameworks de agentes.
- Investigacion sobre cuantizacion mixta: el repositorio sirve como referencia de una receta que preserva en BF16 las capas sensibles (SSM, vision, MTP) mientras cuantiza el resto a 8 bits.
- Evaluacion de decodificacion especulativa: combinar el modelo con el drafter MTP para medir aceleraciones sin perdida de calidad (el autor afirma que la salida es identica byte a byte).
- Despliegue en entornos con requisitos de contenido permisivo: el ajuste "uncensored" puede interesar en investigacion sobre seguridad o generacion creativa sin filtros, con las advertencias correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 36 GB o mas en Apple Silicon; pico medido de 29,85 GB; validado en MacBook Pro M4 Pro de 48 GB.
- Tamano en disco: 29,5 GB (8,634 bpw).
- GPU: exclusivamente Apple Silicon (M-series) con Metal; no hay soporte indicado para GPU NVIDIA o AMD.
- Existe una variante hermana MLX-FP4 de 16 GB y 1,85x mas rapida en decodificacion para Macs de 24 GB o mas.
- Despliegue: `mlx_vlm.server` (API OpenAI-compatible) o `mlx_vlm.generate`; requiere `mlx-vlm` desde git `main` porque la torre `qwen3_5_vision` no esta en la release 0.6.1 de PyPI.
- Decodificacion especulativa opcional con el drafter MTP de 821 MB y `--draft-block-size 3`.
- Muestreo recomendado: `temperature 1.0`, `top_p 0.95`, `top_k ~64`; el servidor usa greedy por defecto, lo que puede provocar repeticiones en prompts largos.
- Latencia y throughput concretos: no disponibles (solo la comparativa relativa de 1,85x frente a la variante FP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-8bit | 27B | no disponible | MLX safetensors 8-bit | apache-2.0 | Foco en fidelidad; 29,5 GB; Apple Silicon |
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-FP4 | 27B | no disponible | MLX FP4 | apache-2.0 | 16 GB, 1,85x mas rapido en decodificacion |
| Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 | 27B | no disponible | BF16 | apache-2.0 | Modelo base sin cuantizar |
| Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B | no disponible | NVFP4 + FP8 | no disponible | Release sucesora recomendada por el autor |

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; el rendimiento en castellano no esta documentado.
- Modelo "uncensored"/"abliterated": se han eliminado los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado; requiere filtros externos en produccion.
- Riesgo de alucinacion propio de un modelo de 27B cuantizado, agravado por la ausencia de benchmarks publicados.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La decodificacion greedy por defecto puede provocar bucles o repeticiones; es obligatorio fijar `temperature 1.0`.
- Requiere `mlx-vlm` desde git `main`; la version 0.6.1 de PyPI no incluye la torre de vision.
- Exclusivo para Apple Silicon; no funciona en GPU NVIDIA/AMD sin reconversion.
- La model card indica que el modelo ha sido reemplazado por la linea Qwen3.8 y que este repositorio se mantiene solo por motivos historicos.
- No se documentan sesgos conocidos, datos de entrenamiento ni metodologia de abliteration.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-8bit
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Variante FP4: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-FP4
- Drafter MTP: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter
- Release sucesora Qwen3.8 NVFP4: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Recetas para RTX (GitHub): https://github.com/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED
- `mlx-vlm` (GitHub): https://github.com/Blaizzy/mlx-vlm
- Contenedor vLLM del autor: `ghcr.io/aeon-7/aeon-vllm-ultimate:latest` y `ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest`
- `uv` (instalador): https://docs.astral.sh/uv/
