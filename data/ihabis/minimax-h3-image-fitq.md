# IHaBiS/MiniMax-H3-Image-FITQ

## Resumen

MiniMax-H3-Image-FITQ es una conversión cuantizada de los pesos del modelo de generación de imágenes MiniMax-H3-Image, publicada por el usuario IHaBiS. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que aplica técnicas de cuantización post-entrenamiento (FITQ e INT8-ConvRot) sobre el repackaging BF16 de Comfy-Org del modelo original de MiniMaxAI. El objetivo es reducir el tamaño de los pesos y acelerar la inferencia en GPUs Ampere o superiores mediante núcleos tensoriales INT8, manteniendo una alta fidelidad respecto al modelo de referencia.

El modelo base es un transformer de difusión para text-to-image con 50 bloques transformer, text encoder Qwen3-VL de 32B y un VAE propio (`minimax_h3_image_vae_fp16`). La conversión preserva islas en FP32 (proyecciones de parches de vídeo y audio, capa final, tabla AdaLN y frecuencias RoPE) y mantiene los bloques primero y último en BF16 exacto. La cuantización se realizó sobre una NVIDIA GeForce RTX 5090 con parámetros concretos (`alpha=0.5`, `damp=0.01`, `gptaq_damp=0.05`, `max_rel_shift=0.35`, `beam=64`).

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusión de gran tamaño en ComfyUI con menor huella de VRAM y mayor velocidad, aunque el repositorio está en estado incipiente: 0 descargas, 0 likes, tamaño de repo reportado de 0.0 GB y la tabla de checkpoints disponibles aún marcada como "Upload in progress". La licencia heredada es la MiniMax-H3-Image Community License Agreement, no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (50 bloques) para text-to-image, con text encoder Qwen3-VL 32B y VAE dedicado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ (Trellis/Viterbi, decodificación a INT8), INT8-ConvRot, BF16 (referencia); text encoder también en `nvfp4_awq` o `bf16` |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (heredada del modelo base) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusión con 50 bloques, orientado a la generación de imágenes a partir de texto. La conversión FITQ aplica un esquema de cuantización secuencial por bloques denominado Asymmetric Block LDLQ (GPTAQ): propaga trayectorias de activación emparejadas BF16 (`X`) y cuantizadas (`X_hat`) a lo largo de los 50 bloques, desplazando los pesos objetivo mediante `W* = W + alpha * W * C * (H_hat + lambda * I)^-1` antes de la codificación LDLQ en base rotada y del Viterbi de Trellis, con el fin de cancelar el error de cuantización acumulado aguas arriba. Los parámetros usados fueron `alpha=0.5`, `damp=0.01`, `gptaq_damp=0.05`, `max_rel_shift=0.35` y `beam=64`, con protección de bloques extremos (`blocks.0` y `blocks.49` en BF16 exacto).

El checkpoint se construye sobre la variante `pruned` de Comfy-Org, que incluye la tabla `adaln_t_table` y metadatos de cabecera PDD (`config` / `pdd_steps`). Se preservan islas en FP32: `video_patch_proj`, `audio_patch_proj`, `final_layer.*`, `adaln_t_table` y `rope.inv_freq`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esta ficha describe una conversión de pesos y no el entrenamiento del modelo original. La innovación técnica destacable es la decodificación de teselas Trellis de 16×16 a bloques INT8 y su ejecución mediante GEMM INT8 de CUTLASS afinado en `comfy-kitchen`, lo que habilita inferencia rápida en GPUs Ampere o superiores.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante difusión, con resolución de trabajo documentada de hasta 2048×2048 en los benchmarks.
- Integración nativa en ComfyUI: los checkpoints INT8-ConvRot funcionan sin nodos personalizados en ComfyUI 0.31.0+ con `comfy-kitchen`; los FITQ requieren el nodo `ComfyUI-FITQ` y se cargan con el nodo estándar `Load Diffusion Model`.
- Cuantización de alta fidelidad: el esquema GPTAQ propaga el error entre bloques para reducir la deriva acumulada respecto a BF16.
- Protección de bordes: los bloques primero y último permanecen en BF16 para preservar calidad en los extremos de la red.
- Soporte de text encoder externo Qwen3-VL 32B en variantes INT8-ConvRot, `nvfp4_awq` o BF16.
- Compatibilidad con el ecosistema ComfyUI y con el runtime CUDA `comfy-kitchen` para GEMM INT8.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento; es un modelo de generación de imágenes.

## Casos de uso

- Generación de ilustraciones y arte conceptual en estudio: el modelo permite producir imágenes a 2048×2048 en 6 pasos con CFG 1.0, lo que encaja en flujos de trabajo iterativos donde se necesita velocidad y calidad cercana a BF16.
- Prototipado rápido en ComfyUI: al cargarse con el nodo estándar `Load Diffusion Model` y requerir solo la instalación de `ComfyUI-FITQ` para la variante FITQ, se puede integrar en pipelines existentes sin reescribir grafos.
- Despliegue en GPUs de consumo con VRAM limitada: la reducción de tamaño frente a los 37.47 GiB del BF16 permite alojar el modelo en tarjetas con menos memoria, aunque el pico de VRAM del BF16 de referencia fue de 29.71 GiB.
- Servicios de generación de imágenes por lotes: el uso de GEMM INT8 con CUTLASS en `comfy-kitchen` reduce el tiempo por iteración (3.42 s/it en BF16 de referencia) y mejora el throughput en producción.
- Investigación en cuantización post-entrenamiento: el checkpoint sirve como caso de estudio reproducible del esquema Asymmetric Block LDLQ (GPTAQ) con parámetros documentados y protección de bordes.
- Evaluación comparativa de fidelidad: permite medir PSNR y WinSSIM frente al BF16 de referencia en condiciones fijas (2048×2048, 6 pasos, CFG 1.0, seed 20261212) para validar la pérdida de calidad introducida por la cuantización.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al checkpoint BF16 de referencia (`minimax_h3_image_pruned_bf16.safetensors`), no a los checkpoints cuantizados, cuya tabla de resultados aún no está cumplimentada ("Upload in progress").

| Checkpoint | Formato / preset | Tamano | Tiempo KSampler | VRAM pico | PSNR vs BF16 | WinSSIM vs BF16 |
|---|---|---:|---:|---:|---:|---:|
| `minimax_h3_image_pruned_bf16.safetensors` | BF16 (`pruned` ref) | 37.47 GiB | 20.51 s (3.42 s/it) | 29.71 GiB | referencia | referencia |

Condiciones del benchmark: 2048×2048, 6 pasos, CFG 1.0, seed 20261212. No se han publicado resultados de PSNR, WinSSIM ni tiempos para los checkpoints FITQ o INT8-ConvRot en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el BF16 de referencia alcanza un pico de 29.71 GiB a 2048×2048; los checkpoints cuantizados deberían reducir esa cifra, pero no se ha publicado el dato exacto.
- GPU recomendadas: NVIDIA Ampere o superior para aprovechar los núcleos tensoriales INT8; la cuantización se generó en una RTX 5090.
- Cabe en GPU de consumo: sí, en principio, en tarjetas con suficiente VRAM (la referencia BF16 ya roza los 30 GiB en el benchmark, por lo que las variantes cuantizadas son las candidatas para GPUs de 24 GiB o menos, aunque no se confirma el pico exacto).
- Opciones de despliegue: ComfyUI 0.31.0+ con `comfy-kitchen` para INT8-ConvRot; ComfyUI con el nodo `ComfyUI-FITQ` para FITQ; el text encoder y el VAE se cargan por separado desde `Comfy-Org/MiniMax-H3-Image`.
- Latencia y throughput: solo se conoce el dato BF16 de referencia (20.51 s totales, 3.42 s/it a 2048×2048 y 6 pasos); no hay cifras publicadas para las variantes cuantizadas.
- Almacenamiento: los archivos `.safetensors` deben colocarse en `ComfyUI/models/diffusion_models/`; el tamaño del repo reportado es de 0.0 GB, lo que sugiere que los pesos aún no están subidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-FITQ (este) | no disponible | no disponible | safetensors cuantizado (FITQ / INT8-ConvRot) | minimax-h3-image-community-license-agreement | repo con 0 descargas, pesos en subida |
| MiniMax-H3-Image (BF16, Comfy-Org) | no disponible | no disponible | safetensors BF16 (`pruned`) | minimax-h3-image-community-license-agreement | disponible en Comfy-Org |
| MiniMax-H3-Image (original, MiniMaxAI) | no disponible | no disponible | safetensors | minimax-h3-image-community-license-agreement | disponible en MiniMaxAI |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio está en estado inicial: 0 descargas, 0 likes, tamaño de repo de 0.0 GB y tabla de checkpoints marcada como "Upload in progress", por lo que los pesos pueden no estar disponibles todavía.
- La licencia es la MiniMax-H3-Image Community License Agreement, no una licencia permisiva; es imprescindible revisar sus términos antes de cualquier uso comercial.
- No se han publicado métricas de fidelidad (PSNR, WinSSIM) para los checkpoints cuantizados, solo para el BF16 de referencia, por lo que la pérdida de calidad real de la cuantización es desconocida.
- La cuantización introduce error acumulado; aunque GPTAQ lo mitiga, no se garantiza paridad exacta con BF16 en todos los prompts y resoluciones.
- Los bloques primero y último se mantienen en BF16, lo que limita la reducción de tamaño y VRAM respecto a una cuantización completa.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe del modelo base.
- Riesgo de alucinación visual y de artefactos en la generación de imágenes, inherente a los modelos de difusión, no cuantificado en esta ficha.
- La variante FITQ requiere instalar `ComfyUI-FITQ`; la INT8-ConvRot exige ComfyUI 0.31.0+ y `comfy-kitchen`, lo que puede limitar la compatibilidad con versiones antiguas.
- No se documentan requisitos de VRAM exactos para las variantes cuantizadas, solo para el BF16 de referencia.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/IHaBiS/MiniMax-H3-Image-FITQ
- Modelo base original: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repackaging BF16 de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Cuantizador y runtime CUDA (ComfyUI-FITQ): https://github.com/IHaBiS02/ComfyUI-FITQ
