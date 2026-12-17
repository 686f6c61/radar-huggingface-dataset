# jackiekiller/RetouchAI-models

## Resumen

RetouchAI-models es un repositorio agregado publicado por el usuario jackiekiller que reúne en un único paquete los pesos de todos los modelos de IA que utiliza la aplicación RetouchAI, una herramienta de retoque fotográfico. No se trata de un modelo único, sino de una colección heterogénea de redes de segmentación, inpainting, restauración facial, superresolución, mejora de color y reiluminación, empaquetadas para que el instalador de la aplicación descargue los archivos de forma estable aunque los repositorios originales desaparezcan.

El repositorio agrupa modelos de terceros como BiRefNet (matting de fondo), LaMa (inpainting), MediaPipe Face Landmarker, GFPGAN v1.4, CodeFormer, MAXIM, SeedVR2 3B, las superresoluciones DAT2 de Philip Hofmann, AdaInt AiLUT, Image-Adaptive 3D LUT e IC-Light combinado con Realistic Vision 5.1. Cada archivo conserva la licencia de su autor original, y el conjunto se distribuye bajo la etiqueta agregada `mixed-permissive`, con la salvedad de que CodeFormer está restringido a uso no comercial.

Su relevancia práctica es acotada pero clara: sirve como referencia de cómo se empaqueta un pipeline completo de retoque en ONNX y safetensors, con verificación SHA-256 mediante `manifest.json` y trazabilidad de licencias por archivo. El tamaño total del repositorio es de 13,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: redes transformer de segmentación (BiRefNet), U-Net de difusión (SD1.5/IC-Light), redes de restauración (GFPGAN, CodeFormer, MAXIM), redes de superresolución (DAT2, SeedVR2) y LUTs adaptativas |
| Parametros totales | No disponible como cifra única; SeedVR2 3B ronda los 3.000 millones de parámetros, el resto varía por componente |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 (LaMa ONNX), fp16 (SeedVR2, VAE, LUTs, IC-Light), ONNX y safetensors nativos |
| Idiomas soportados | No disponibles |
| Licencia | `mixed-permissive` (agregada); por componente: MIT, Apache 2.0, CC-BY-4.0, CreativeML OpenRAIL-M y S-Lab License 1.0 (no comercial) |
| Formato de pesos | ONNX, safetensors, `.pth`, `.task` (MediaPipe) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: es un espejo curado de pesos de terceros. Cada componente mantiene su arquitectura original. BiRefNet emplea una red de segmentación con supervisión bilateral para matting de alta resolución; LaMa es una red generativa de inpainting con campos receptivos amplios; GFPGAN y CodeFormer son redes de restauración facial basadas en generadores con prior de cara; MAXIM es una arquitectura multi-eje para tareas de restauración de imagen; las DAT2 de Hofmann son redes transformer de superresolución 4x; SeedVR2 3B es un modelo de restauración de vídeo/imagen de ByteDance Seed; IC-Light aporta condicionamiento de iluminación sobre un U-Net de Stable Diffusion 1.5 (Realistic Vision 5.1); y las LUT adaptativas (AdaInt, IA-3DLUT) aplican transformaciones de color condicionadas por la imagen.

Los datos de entrenamiento no se detallan en la model card, salvo referencias indirectas a los datasets originales de cada componente (PPR10K para AdaInt, FiveK para IA-3DLUT, GoPro/SIDD/LOL/SOTS/Rain13k para MAXIM). Algunos archivos han sido convertidos de formato (por ejemplo, MAXIM de `.npz` a safetensors, LUTs a fp16, SeedVR2 a fp16) o fusionados (IC-Light integrado en el U-Net de Realistic Vision 5.1), según indica el propio autor. No se mencionan procesos de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Segmentación de fondo y matting de alta resolución mediante BiRefNet y BiRefNet HR.
- Inpainting de regiones eliminadas con LaMa en formato ONNX.
- Detección de puntos faciales con MediaPipe Face Landmarker.
- Restauración facial con GFPGAN v1.4 y CodeFormer (este último solo para uso no comercial).
- Restauración general de imagen: deblurring, denoising, mejora de baja luz, eliminación de niebla y lluvia, y mejora de exposición con la familia MAXIM.
- Superresolución 4x con las redes DAT2 de Philip Hofmann.
- Restauración y mejora de vídeo/imagen con SeedVR2 3B y su VAE.
- Corrección y mejora de color mediante LUTs adaptativas (AdaInt AiLUT e Image-Adaptive 3D LUT).
- Reiluminación de escenas con IC-Light sobre Realistic Vision 5.1, incluyendo VAE, text encoder CLIP y tokenizer.
- Verificación de integridad de cada archivo mediante SHA-256 en `manifest.json`.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Aplicación de escritorio de retoque fotográfico: el repositorio actúa como fuente de descarga estable para el instalador de RetouchAI, de modo que la app sigue funcionando aunque los repositorios originales se retiren.
- Eliminación de fondos en fotografía de producto: BiRefNet y BiRefNet HR generan máscaras de matting de alta calidad que se pueden componer sobre fondos nuevos en un pipeline de e-commerce.
- Borrado de objetos no deseados: LaMa en ONNX permite inpainting rápido en CPU o GPU sin depender de frameworks de difusión, adecuado para herramientas de edición interactiva.
- Restauración de fotografías antiguas o dañadas: la combinación de GFPGAN, CodeFormer (en contextos no comerciales) y MAXIM cubre restauración facial, deblurring y denoising en un mismo flujo.
- Reescalado de imágenes para impresión o archivo: las redes DAT2 4x permiten ampliar fotografías manteniendo detalle, con pesos en safetensors listos para inferencia.
- Corrección de color automatizada: las LUTs adaptativas AdaInt e IA-3DLUT aplican ajustes de tono y color condicionados por la imagen, útiles en flujos de revelado por lotes.
- Reiluminación de retratos o escenas: IC-Light integrado en Realistic Vision 5.1 permite cambiar la dirección o el tipo de luz de una imagen existente.
- Mejora de vídeo de baja calidad: SeedVR2 3B en fp16 ofrece restauración temporal para clips cortos, siempre que se disponga de GPU con VRAM suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Como referencia por componente: SeedVR2 3B en fp16 requiere del orden de 6-8 GB de VRAM; el pipeline de reiluminación con U-Net SD1.5 en fp16 ronda los 4-6 GB; BiRefNet, LaMa, GFPGAN, CodeFormer y MAXIM funcionan típicamente con 2-4 GB.
- GPU recomendadas: para SeedVR2 3B y el pipeline de reiluminación, GPU con 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090, A10, A100). Para el resto de componentes, GPU consumer de gama media (GTX 1660, RTX 2060) es suficiente; LaMa ONNX y MediaPipe pueden ejecutarse en CPU.
- Cabe en GPU consumer: sí, la mayoría de componentes caben en GPUs de 4-8 GB; SeedVR2 3B es el componente más exigente.
- Opciones de despliegue: ONNX Runtime para los archivos `.onnx` (BiRefNet, LaMa), `diffusers` para el pipeline de reiluminación, PyTorch para los `.pth` y `.safetensors` de restauración y superresolución, y MediaPipe Tasks para `face_landmarker.task`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetouchAI-models (este repo) | Colección de modelos de visión | Variable (hasta 3B en SeedVR2) | No aplica | Mixta (`mixed-permissive`) | Hugging Face, 13,2 GB |
| Real-ESRGAN | Superresolución | No disponible | No aplica | BSD-3-Clause | GitHub, Hugging Face |
| SAM (Segment Anything) | Segmentación | 93M a 636M | No aplica | Apache 2.0 | Meta, Hugging Face |
| Stable Diffusion Inpainting | Inpainting generativo | ~860M (UNet) | No aplica | CreativeML OpenRAIL-M | Hugging Face |

La comparativa es aproximada porque RetouchAI-models no es un modelo único sino un paquete; cada componente tiene alternativas específicas en su categoría (Real-ESRGAN frente a DAT2, SAM frente a BiRefNet, SD Inpainting frente a LaMa).

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un espejo de pesos de terceros, por lo que la calidad y los sesgos dependen de cada componente original.
- La licencia agregada `mixed-permissive` es engañosa si se interpreta como permiso comercial global: CodeFormer está bajo S-Lab License 1.0, que restringe el uso a fines no comerciales.
- Los componentes derivados de Stable Diffusion 1.5 (carpeta `relight/`) están sujetos a CreativeML OpenRAIL-M, con restricciones de uso adicionales que el usuario debe respetar.
- La LUT AdaInt fue entrenada sobre PPR10K, un dataset de uso no comercial según la model card.
- No hay información sobre idiomas, sesgos ni evaluación de calidad; no se han publicado benchmarks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamaño de 13,2 GB y la mezcla de formatos (ONNX, safetensors, `.pth`, `.task`) complican el despliegue unificado; cada componente requiere su propio runtime.
- Riesgo de alucinación no aplica directamente (no es un modelo de lenguaje), pero los modelos generativos de restauración facial (GFPGAN, CodeFormer) pueden reconstruir rasgos de forma plausible pero inexacta.
- La model card está redactada en vietnamita; la documentación en inglés o castellano es inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jackiekiller/RetouchAI-models
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- LaMa: https://github.com/advimman/lama
- MediaPipe: https://github.com/google-ai-edge/mediapipe
- 4xBHI_dat2_real: https://huggingface.co/Phips/4xBHI_dat2_real
- 4xNomos2_hq_dat2: https://huggingface.co/Phips/4xNomos2_hq_dat2
- Modelos de Philip Hofmann: https://github.com/Phhofm/models
- GFPGAN: https://github.com/TencentARC/GFPGAN
- SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Conversión SeedVR2 para ComfyUI: numz/SeedVR2_comfyUI
- CodeFormer: https://github.com/sczhou/CodeFormer
- MAXIM: https://github.com/google-research/maxim
- AdaInt: https://github.com/ImCharlesY/AdaInt
- Image-Adaptive 3D LUT: https://github.com/HuiZeng/Image-Adaptive-3DLUT
- IC-Light: lllyasviel/ic-light
- Realistic Vision 5.1: stablediffusionapi/realistic-vision-v51
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
