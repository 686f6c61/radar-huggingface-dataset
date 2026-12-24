# cglearned/Minimax_H3_Face_Cut

## Resumen

`cglearned/Minimax_H3_Face_Cut` es un repositorio de pesos agregados (no un modelo entrenado desde cero) publicado por el usuario cglearned para dar soporte al nodo `Minimax_H3_Face_Cut` del proyecto ComfyUI_MinimaxH3_AutoContext. Reúne en un único paquete de 9,7 GB tres familias de componentes: pesos de detección de caras basados en YOLO (`elementEasy/`), el modelo de segmentación SeC-4B en fp16 (`sams/SeC-4B-fp16.safetensors`) y una colección de modelos de reescalado de terceros (`upscale_models/`).

Su relevancia es logística más que algorítmica: evita que los usuarios de ComfyUI tengan que localizar y descargar por separado los detectores, el segmentador y los upscalers necesarios para un pipeline de recorte y mejora de caras en vídeo/imagen. El componente técnicamente más interesante es SeC-4B (arXiv:2507.15852), un modelo de segmentación de 4B parámetros derivado de InternVL2.5-4B y SAM 2.1 Hiera Large, distribuido en precisión fp16.

Al tratarse de un repositorio mixto con pesos de muy diversas procedencias, la licencia efectiva depende de cada archivo y no existe una única licencia global: conviven AGPL-3.0, Apache-2.0, CC-BY-NC-SA-4.0, CC-BY-4.0, CC-BY-SA-4.0, WTFPL y BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: detector YOLO (deteccion facial), segmentador SeC-4B (backbone VLM InternVL2.5-4B + SAM 2.1 Hiera Large) y redes de reescalado (ESRGAN, BSRGAN, Real-ESRGAN, RCAN, DAT y variantes Nomos/BHI) |
| Parametros totales | no disponible de forma agregada; SeC-4B: 4B; YOLO: no disponible; upscalers: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | fp16 (SeC-4B); `.pt` y `.safetensors` (YOLO, formato `ets_yolo_safetensors_v1`); pesos fp32/fp16 segun cada upscaler, no detallado |
| Idiomas soportados | no disponibles |
| Licencia | Mixta (`other` / `mixed-third-party`): AGPL-3.0, Apache-2.0, CC-BY-NC-SA-4.0, CC-BY-4.0, CC-BY-SA-4.0, WTFPL, BSD-3-Clause segun componente |
| Formato de pesos | safetensors y PyTorch `.pth`/`.pt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo; empaqueta pesos de terceros. La parte más relevante arquitectónicamente es SeC-4B, un modelo de segmentación de 4B parámetros que combina un backbone de visión-lenguaje tipo InternVL2.5-4B con el decoder de segmentación de SAM 2.1 Hiera Large, ambos bajo Apache-2.0. Se distribuye en fp16 y se emplea en el nodo para obtener máscaras de segmentación sobre las regiones faciales detectadas.

Los detectores de caras en `elementEasy/` derivan de Ultralytics YOLO (AGPL-3.0) y se ofrecen en dos formatos: `.pt` y `.safetensors` con el esquema `ets_yolo_safetensors_v1`. La carpeta `upscale_models/` contiene 19 modelos de reescalado comunitarios de distintas familias (RCAN, ESRGAN, BSRGAN, Real-ESRGAN, DAT y modelos Nomos/BHI) sin modificar. No se documentan volúmenes de entrenamiento, composición de datasets, ni procesos de RLHF/DPO, porque el autor del repositorio no ha entrenado ninguno de los componentes.

## Capacidades

- Detección de caras en imágenes y fotogramas de vídeo mediante pesos YOLO.
- Segmentación de regiones faciales con SeC-4B (máscaras de alta calidad apoyadas en SAM 2.1).
- Recorte automático de caras dentro del pipeline de ComfyUI (nodo `Minimax_H3_Face_Cut`).
- Reescalado y restauración de caras con 19 modelos especializados (orientados a anime, foto real, ruido, desenfoque, etc.).
- Integración nativa con ComfyUI a través del proyecto `ComfyUI_MinimaxH3_AutoContext`.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni visión-lenguaje conversacional expuestas al usuario final.

## Casos de uso

- Restauración de caras en vídeo antiguo o de baja resolución: detectar la cara con YOLO, segmentarla con SeC-4B, recortar y aplicar un upscaler como `4x-UltraSharp` o `4xFaceUpSharpLDAT` antes de recomponer el fotograma.
- Postprocesado de salidas de modelos de generación de imagen en ComfyUI: aplicar el nodo `Minimax_H3_Face_Cut` para aislar y mejorar las caras generadas sin reescalar toda la imagen.
- Pipelines de edición facial para producción audiovisual: usar las máscaras de SeC-4B para inpainting o retoque selectivo manteniendo el resto del fotograma intacto.
- Preparación de datasets de caras para entrenamiento: detección y recorte automatizado con los pesos YOLO para construir lotes de rostros alineados.
- Flujos de mejora de miniaturas y retratos en aplicaciones web: aplicar los modelos Nomos/BHI para incrementar resolución de caras en fotos de perfil.
- Prototipado de investigación en segmentación facial: usar SeC-4B combinado con SAM 2.1 como baseline reproducible en experimentos de segmentación guiada por texto o prompts.
- Integración en ComfyUI para estudios de anime: emplear `2x-AnimeSharpV4_Fast_RCAN_PU` o `2x_Loyaldk-SuperPony_500000_V2.0` para reescalar caras estilizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un paquete de pesos y no incluye métricas de evaluación propias (mIoU, precisión de detección, FID/PSNR en reescalado, etc.). Las métricas de referencia de SeC-4B y de los upscalers deben consultarse en sus respectivos repositorios upstream.

## Requisitos de hardware

- VRAM estimada para SeC-4B en fp16: aproximadamente 8 GB solo para pesos; contando activaciones y overhead de ComfyUI, se recomienda un mínimo de 10-12 GB.
- Los detectores YOLO y los upscalers son ligeros (típicamente <1 GB de VRAM para los modelos 2x/4x individuales).
- GPU recomendadas para el flujo completo: RTX 3090/4090 (24 GB), RTX A6000, A100 o H100 para lotes grandes. Una RTX 3060 de 12 GB puede ejecutar SeC-4B en fp16 con margen ajustado; tarjetas de 8 GB requerirán cuantización o ejecución en CPU de los componentes auxiliares.
- El nodo funciona dentro de ComfyUI, por lo que la opción de despliegue principal es la propia interfaz de ComfyUI (backend PyTorch/CUDA). No hay soporte documentado de vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; depende de la GPU, de la resolución de entrada y del upscaler elegido.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cglearned/Minimax_H3_Face_Cut` | Paquete agregado para ComfyUI (detector + segmentador + upscalers) | 4B + YOLO + upscalers | Mixta (AGPL-3.0, Apache-2.0, CC-*) | Hugging Face + repo ComfyUI |
| `OpenIXCLab/SeC-4B` | Segmentador de propósito general | 4B | Apache-2.0 | Hugging Face |
| Ultralytics YOLO face | Detector de caras | No disponible | AGPL-3.0 (o comercial Ultralytics) | Ultralytics |
| `facebook/sam2.1-hiera-large` | Segmentación universal | ~0.9B (variante grande) | Apache-2.0 | Hugging Face |
| Colección de upscalers individuales (`4x-UltraSharp`, `BSRGAN`, etc.) | Reescalado de imágenes | No disponible | CC-BY-NC-SA-4.0 / Apache-2.0 / BSD-3-Clause / CC-BY-4.0 | OpenModelDB, Hugging Face, GitHub |

Ninguno de los modelos alternativos es directamente equivalente a este paquete: SeC-4B y SAM 2.1 cubren solo la segmentación, Ultralytics YOLO solo la detección y los upscalers solo el reescalado. La propuesta de `Minimax_H3_Face_Cut` es la integración de los tres pasos en un único nodo de ComfyUI.

## Limitaciones y advertencias

- Repositorio sin activity (0 descargas, 0 likes) y última actualización el 19 de diciembre de 2026; no hay garantías de mantenimiento ni soporte.
- Licencia mixta: cualquier uso comercial debe audit ár archivo por archivo. En concreto, los modelos `2x-AnimeSharpV4_Fast_RCAN_PU`, `2x_Loyaldk-SuperPony_500000_V2.0`, `4x-UltraSharp` y `4x-UltraSharpV2` son CC-BY-NC-SA-4.0 (solo uso no comercial). Los detectores YOLO son AGPL-3.0, lo que impone obligaciones copyleft que pueden afectar a productos propietarios.
- Los modelos CC-BY-4.0 y CC-BY-SA-4.0 (Nomos, 4xFaceUpSharp*, 4xBHI_*) exigen atribución; los segundos también share-alike.
- No se documenta ningún tipo de control de sesgos ni evaluación de robustez facial; los detectores YOLO pueden degradarse con caras ocluidas, ángulos extremos o iluminación adversa.
- El modelo de segmentación SeC-4B puede producir máscaras erróneas en caras muy pequeñas o de baja resolución, caso habitual en vídeo comprimido.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades conversacionales.
- La redistribución de SeC-4B obliga a respetar también los términos anchos de InternVL2.5-4B y SAM 2.1; el autor remite a las licencias upstream.
- Al ser un agregado, los riesgos de seguridad se heredan de cada componente; conviene revisar los repositorios upstream de Ultralytics, OpenIXCLab y los autores de los upscalers antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cglearned/Minimax_H3_Face_Cut
- Licencia del paquete: https://huggingface.co/cglearned/Minimax_H3_Face_Cut/blob/main/LICENSE
- Proyecto ComfyUI: https://github.com/supElement/ComfyUI_MinimaxH3_AutoContext/tree/test
- SeC-4B upstream: https://huggingface.co/OpenIXCLab/SeC-4B
- Repositorio SeC: https://github.com/OpenIXCLab/SeC
- Paper SeC (arXiv:2507.15852): https://arxiv.org/abs/2507.15852
- SAM 2.1 Hiera Large: https://huggingface.co/facebook/sam2.1-hiera-large
- OpenModelDB: https://openmodeldb.info/
- Kim2091 UltraSharpV2: https://huggingface.co/Kim2091/UltraSharpV2
- Phips (upscalers): https://huggingface.co/Phips
- BSRGAN: https://github.com/cszn/BSRGAN
- ESRGAN: https://github.com/xinntao/ESRGAN
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
