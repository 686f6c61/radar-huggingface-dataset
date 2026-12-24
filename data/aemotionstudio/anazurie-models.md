# AEmotionStudio/anazurie-models

## Resumen

`AEmotionStudio/anazurie-models` no es un modelo individual, sino un espejo (mirror) mantenido por AEmotionStudio que agrupa copias de 18 modelos distintos utilizados por el proyecto Anazurie, una aplicación de código abierto centrada en generación 3D. El repositorio se publicó el 19 de diciembre de 2026, pesa 137,3 GB y su objetivo declarado es conservar los pesos aunque los repositorios originales se muevan o desaparezcan, manteniendo así la operatividad de Anazurie.

Los modelos incluidos pertenecen a familias muy diversas: segmentación de imagen (BiRefNet, BEN3), extracción de características visuales (DINOv3), reconstrucción y generación 3D (TRELLIS.2, Pixal3D, Direct3D-V3, VecShape, Hi3D), texturizado y generación de imagen (UltraTex sobre FLUX.2, Qwen-Image 2.1, FLUX.2 klein 4B, MOSS-Image), aptitudes de LATO.2 y SkinTokens, y modelos de movimiento y codificación de texto (HY-Motion, Kimodo, UniMate, FLAN-T5 base, Qwen3-8B, CLIP).

Su relevancia para desarrolladores es doble: por un lado, permite replicar el stack completo de Anazurie sin depender de los repositorios originales; por otro, advierte que cada subcarpeta tiene su propia licencia, con tres de ellas restringidas a uso no comercial (UltraTex, Qwen-Image y UniMate). No se trata de un modelo para descargar y ejecutar con prompt de texto, sino de una colección de pesos de apoyo.

## Especificaciones tecnicas

Los valores globales del repositorio son los siguientes; los parámetros y el contexto varían por subcarpeta y no están desglosados en la información disponible.

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: transformers visuales (DINOv2/v3), modelos de difusión (FLUX.2, Qwen-Image, MOSS-Image), modelos de reconstrucción 3D (TRELLIS.2, Pixal3D, Hi3D, Direct3D-V3), encoders de texto (Qwen3-8B, FLAN-T5 base, CLIP, Qwen3-Embedding-0.6B) |
| Parametros totales | No disponible de forma agregada; por subcarpeta destacan FLUX.2 klein base 9B, Qwen3-8B, Qwen-Image 2.1, FLUX.2 klein 4B, TRELLIS.2-4B, Qwen3-Embedding-0.6B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mayoritariamente safetensors en precisión original; la carpeta `hi3d` está reducida a INT8 |
| Idiomas soportados | No disponibles (los encoders de texto incluidos cubren multilingüismo, pero no se especifica listado) |
| Licencia | `other` / `several-see-each-folder`; licencia individual por subcarpeta (ver tabla del README y `LICENSES.md`) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 137,3 GB |
| Pipeline declarado | No disponible |
| Descargas / likes | 0 / 0 (a fecha de la información) |

Desglose de licencias por carpeta:

| Carpeta | Modelo | Licencia |
|---|---|---|
| `birefnet` | BiRefNet | MIT |
| `ben3` | BEN3 (incluye DINOv3) | MIT + DINOv3 License |
| `dinov3` | DINOv3 | DINOv3 License |
| `trellis2` | TRELLIS.2-4B | MIT + DINOv3 License en `clip_vision/` |
| `pixal3d` | Pixal3D | MIT + DINOv3 License en `clip_vision/` |
| `direct3d-v3` | Direct3D-V3-1.1 | MIT |
| `vecshape` | VecShape | MIT |
| `hi3d` | Hi3D (INT8) | Hi3D Open License Agreement 1.0; DINOv2 Apache-2.0; CLIP MIT |
| `ultratex` | UltraTex sobre FLUX.2 klein base 9B | FLUX Non-Commercial License v2.1; trabajo propio de UltraTex MIT |
| `qwen-image` | Qwen-Image 2.1 | Qwen Research License |
| `flux-klein-4b` | FLUX.2 klein 4B | Apache-2.0 |
| `moss-image` | MOSS-Image | Apache-2.0 |
| `lato2` | LATO.2 | MIT; DINOv2 Apache-2.0 |
| `skintokens` | SkinTokens | MIT |
| `hy-motion-text-encoders` | Qwen3-8B y CLIP | Apache-2.0; MIT |
| `kimodo` | Kimodo-SOMA-RP v1.2 | NVIDIA Open Model License |
| `kimodo-text-encoder` | Qwen3-Embedding-0.6B + adaptador | Apache-2.0 |
| `unimate` | UniMate | CC BY-NC 4.0 |
| `flan-t5-base` | FLAN-T5 base | Apache-2.0 |

## Arquitectura y entrenamiento

No se ha entrenado ningún modelo en este repositorio: las copias son idénticas a los originales salvo donde el `NOTICE` de cada carpeta indique lo contrario. La única transformación documentada es la reducción de Hi3D a INT8. No hay información sobre datasets, número de tokens, procesos de RLHF/DPO ni innovaciones de entrenamiento propias.

La arquitectura es, por tanto, la suma de las arquitecturas de cada modelo original. Para desarrolladores que integren el stack completo, las piezas clave son: DINOv2/DINOv3 como backbone visual para segmentación y reconstrucción, difusión latente en FLUX.2 klein (9B y 4B), Qwen-Image 2.1 y MOSS-Image para generación de imagen, modelos específicos de 3D (TRELLIS.2-4B, Pixal3D, Hi3D, Direct3D-V3, VecShape) para mallas y geometría, y encoders de texto (Qwen3-8B, FLAN-T5 base, CLIP, Qwen3-Embedding-0.6B) para condicionamiento textual. HY-Motion, el modelo de movimiento, se encuentra en un repositorio separado (`AEmotionStudio/anazurie-hy-motion`) por restricciones geográficas de su licencia.

## Capacidades

- Segmentación de imagen y matting: BiRefNet y BEN3.
- Extracción de características visuales: DINOv3 y DINOv2 (este último embebido en Hi3D y LATO.2).
- Reconstrucción y generación 3D: TRELLIS.2-4B, Pixal3D, Direct3D-V3, VecShape e Hi3D en INT8.
- Texturizado de mallas 3D: UltraTex sobre FLUX.2 klein base 9B (no comercial).
- Generación de imagen: Qwen-Image 2.1 (no comercial), FLUX.2 klein 4B y MOSS-Image.
- Apoyo a aptitudes geométricas: LATO.2 y SkinTokens.
- Codificación de texto multilingüe y de embeddings: Qwen3-8B, FLAN-T5 base y Qwen3-Embedding-0.6B con adaptador.
- Codificación de texto/imagen para pipeline multimodal: CLIP.
- Modelos de movimiento: HY-Motion (repositorio aparte) y Kimodo-SOMA-RP v1.2.
- No se documentan capacidades de tool calling, agentes, modos de pensamiento ni etiquetas think en la información disponible.
- No se documentan listas de idiomas soportados.

## Casos de uso

- Replicación del stack Anazurie: descargar el repositorio y ejecutar Anazurie sin depender de los repositorios originales, usando los mismos pesos y rutas de carpeta; útil para pipelines de 3D que deben funcionar en entornos aislados.
- Segmentación y matting en producción: integrar BiRefNet o BEN3 para preparar fondos de imagen antes de alimentar un pipeline de reconstrucción 3D o de generación de imagen.
- Reconstrucción 3D a partir de una imagen: combinar Pixal3D, TRELLIS.2-4B o Hi3D (INT8) para generar mallas a partir de fotografías; Hi3D INT8 reduce la huella de memoria y permite ejecutarlo en GPU de menor VRAM.
- Texturizado de mallas: aplicar UltraTex sobre FLUX.2 klein base 9B para generar texturas a partir de una malla; apto para prototipado siempre que el uso no sea comercial, ya que la licencia FLUX.2 es no comercial.
- Generación de imágenes de referencia y conceptos: usar FLUX.2 klein 4B o MOSS-Image (Apache-2.0) para generar bocetos de producto o concept art sin restricciones de uso comercial.
- Codificación de prompts y embeddings: emplear Qwen3-8B, CLIP o Qwen3-Embedding-0.6B con su adaptador para convertir texto e imágenes en vectores que condicionen los modelos de generación o de 3D.
- Generación de movimiento: Kimodo-SOMA-RP v1.2 (licencia NVIDIA) para producir animaciones esqueléticas a partir de instrucciones o poses; requiere separar su pipeline del resto por la licencia.
- Extracción de características visuales en pipelines de búsqueda: DINOv3 como encoder para tareas de similitud o indexado de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM global: el repositorio completo ocupa 137,3 GB en disco; no es necesario cargarlo entero en memoria, solo las subcarpetas utilizadas por el pipeline.
- Estimaciones orientativas por subcarpeta (en función del tamaño y de la precisión, no publicadas por el autor):
  - FLUX.2 klein base 9B y Qwen-Image 2.1: del orden de 18–20 GB en bf16; aproximadamente 10–12 GB con cuantización a 8 bits.
  - FLUX.2 klein 4B, TRELLIS.2-4B y Qwen3-8B: del orden de 8–10 GB en bf16.
  - Hi3D INT8: la versión reducida está pensada para bajar de los 16 GB de VRAM; la cifra exacta no está publicada.
  - Encoders pequeños (FLAN-T5 base, Qwen3-Embedding-0.6B, CLIP): menos de 2 GB cada uno.
- GPU recomendadas: A100 40/80 GB o H100 para el stack completo o lotes grandes; RTX 4090 (24 GB) o L40S (48 GB) como referencia de trabajo para los modelos 9B y 4B; RTX 30/40 de 12–16 GB para modelos 4B y encoders.
- Cabe en GPU de consumidor: FLUX.2 klein 4B, TRELLIS.2-4B, MOSS-Image, los encoders y, presumiblemente, Hi3D en INT8. Los modelos de 9B en bf16 necesitan 24 GB o cuantización.
- Opciones de despliegue: los pesos están en safetensors, orientados a PyTorch; Diffusion/FLUX pueden servirse con Diffusers, ComfyUI o vLLM (con soporte de difusión) para los modelos compatibles; los transformers se sirven con vLLM o TGI; llama.cpp y Ollama no aplican porque no hay GGUF en el repositorio.
- Latencia y throughput: no disponibles.
- Para ejecutar el pipeline completo de Anazurie se recomienda combinación de una GPU de 24–48 GB y abundante espacio en disco (más de 150 GB) para los pesos y los cachés intermedios.

## Comparativa con modelos similares

No hay un equivalente directo porque el repositorio es un mirror y no un modelo único. La comparación más útil es por subcomponente frente al repositorio original del que se copia:

| Aspecto | `AEmotionStudio/anazurie-models` | Repositorios originales |
|---|---|---|
| Tipo | Espejo de 18 modelos del stack Anazurie | Fuentes autorizadas de cada modelo |
| Licencia | Por carpeta, replicando las originales; tres no comerciales | Licencias de cada autor |
| Mantenimiento | A cargo de AEmotionStudio, para asegurar la continuidad de Anazurie | A cargo de cada autor original |
| Modificaciones | Copias sin cambios salvo Hi3D a INT8 | Versiones originales |
| Endoso | No hay; el README indica que los autores no respaldan la copia | N/A |
| Tamaño | 137,3 GB agregados | Variable por modelo |
| Formato | safetensors | safetensors (en general) |
| Soporte de la comunidad | 0 descargas, 0 likes en el momento de la información | Variable, normalmente mayor |
| Alternativa directa | Descargar cada modelo de su repositorio original | N/A |

Para modelos equivalentes de cada categoría (por ejemplo, segmentación con SAM o BiRefNet en su repo oficial, generación de imagen con FLUX originales, reconstrucción 3D con modelos de la familia TRELLIS), las comparaciones de rendimiento no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo aislado: hay que seleccionar las subcarpetas necesarias y leer la licencia de cada una antes de usarlas. Hay tres subcarpetas restringidas a uso no comercial: `ultratex` (FLUX Non-Commercial License v2.1), `qwen-image` (Qwen Research License) y `unimate` (CC BY-NC 4.0).
- Los autores originales no respaldan la copia, según indica el README; para soporte, versiones actualizadas o correcciones, hay que acudir a los repositorios originales.
- DINOv3 aparece en `dinov3`, `trellis2` (en `clip_vision/`) y `ben3`; su licencia (DINOv3 License) impone condiciones que hay que revisar antes de uso comercial.
- Hi3D está reducido a INT8: puede haber pérdida de calidad respecto al original, aunque el autor no publica comparativas.
- No hay listado de idiomas soportados ni descripción de limitaciones por modelo en la información disponible.
- Riesgo de alucinación: no aplica de forma directa a los modelos 3D/visión, pero sí a los componentes de generación de imagen y de texto (Qwen3-8B, FLAN-T5 base, encoders), que deberían evaluarse antes de usos productivos.
- Si se vende o redistribuye el stack, es necesario comprobar la compatibilidad de las licencias no comerciales con el producto.
- El repositorio se actualizó por última vez el 19 de diciembre de 2026 y tiene 0 descargas; no hay evidencia de uso por parte de la comunidad que haya sido auditada.
- HY-Motion se ha separado por su licencia territorial (aplicable fuera de la UE, Reino Unido y Corea del Sur), lo que implica verificar si el uso previsto cae dentro de esos territorios.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/AEmotionStudio/anazurie-models
- Listado de licencias: https://huggingface.co/AEmotionStudio/anazurie-models/blob/main/LICENSES.md
- Proyecto Anazurie: https://github.com/AEmotionStudio/Anazurie
- Repositorio HY-Motion de Anazurie: https://huggingface.co/AEmotionStudio/anazurie-hy-motion
- Originales de los modelos incluidos (según el README):
  - https://huggingface.co/ZhengPeng7/BiRefNet
  - https://huggingface.co/PramaLLC/BEN3
  - https://huggingface.co/facebookresearch/dinov3
  - https://huggingface.co/microsoft/TRELLIS.2-4B
  - https://huggingface.co/TencentARC/Pixal3D
  - https://huggingface.co/wushuang98/Direct3D-V3-1.1
  - https://huggingface.co/wushuang98/VecShape
  - https://huggingface.co/hi3d-official/Hi3Dv1.0
  - https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
  - https://huggingface.co/yiboz2001/UltraTex
  - https://huggingface.co/Qwen/Qwen-Image-2.1
  - https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
  - https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
  - https://huggingface.co/LoHhhha/LATO.2
  - https://huggingface.co/VAST-AI/SkinTokens
  - https://huggingface.co/Qwen/Qwen3-8B
  - https://huggingface.co/openai/CLIP
  - https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
  - https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
  - https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
  - https://huggingface.co/Linzhan/UniMate
  - https://huggingface.co/google/flan-t5-base
