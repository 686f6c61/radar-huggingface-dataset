# jackiekiller/RetouchAI-models

## Resumen

RetouchAI-models no es un modelo de lenguaje único, sino un repositorio agregado de 10,2 GB que empaqueta en formato ONNX y safetensors los pesos de distintos modelos de visión por computador empleados por la aplicación RetouchAI. Lo mantiene el usuario jackiekiller con el objetivo declarado de garantizar la estabilidad de las descargas del instalador de la aplicación, de modo que esta siga funcionando aunque los repositorios originales de cada modelo sean retirados de Hugging Face.

El contenido cubre cuatro tareas de edición de imagen: segmentación y matting de fondo (BiRefNet y BiRefNet HR), inpainting (LaMa en FP32), detección de landmarks faciales (MediaPipe Face Landmarker), superresolución y restauración (4xBHI_dat2_real, 4xNomos2_hq_dat2, GFPGAN v1.4) y restauración de vídeo (SeedVR2 3B en fp16 junto con su VAE).

No se trata de un modelo entrenado por el autor: los pesos son copias sin modificar de los originales, verificadas mediante SHA-256 en un fichero `manifest.json`. La relevancia es por tanto práctica (un único punto de descarga reproducible para un pipeline de retoque fotográfico), no científica. No se publican parámetros totales agregados, contexto ni idiomas, porque no aplica: son modelos de visión, no generativos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: BiRefNet (segmentación), LaMa (inpainting con red generativa), MediaPipe Face Landmarker (grafo de modelos ligeros), DAT2 (transformer para superresolución), GFPGAN (GAN para restauración facial), SeedVR2 3B (difusión para restauración de vídeo) con VAE |
| Parametros totales | No disponible (agregado de varios modelos; SeedVR2 3B ≈ 3 000 M solo en ese componente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, sin ventana de texto) |
| Tipos de cuantizacion | ONNX FP32 (LaMa, BiRefNet), safetensors FP16 (SeedVR2 y su VAE), safetensors (DAT2), .pth (GFPGAN v1.4), .task (MediaPipe) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Mixta: MIT (BiRefNet, BiRefNet HR), Apache 2.0 (LaMa, MediaPipe, GFPGAN, SeedVR2), CC-BY-4.0 (4xBHI_dat2_real, 4xNomos2_hq_dat2) |
| Formato de pesos | ONNX, safetensors, PyTorch .pth, MediaPipe .task |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye artefactos ya entrenados por terceros. Cada componente resuelve una etapa distinta del pipeline de retoque. BiRefNet (Peng Zheng et al.) es una red de segmentación de imagen completa que produce máscaras de matting de alta calidad; se incluyen dos variantes (epoch 100 y la versión HR con epoch 135). LaMa (Suvorov et al., Samsung AI) es un modelo de inpainting basado en redes con campos receptivos amplios y atención rápida, exportado a ONNX en FP32. MediaPipe Face Landmarker de Google aporta la malla facial en tiempo real.

Para la parte de restauración y escalado, DAT2 (Philip Hofmann) es un transformer de superresolución de imágenes con dos variantes 4x (4xBHI_dat2_real, orientada a fotografía real, y 4xNomos2_hq_dat2, orientada a alta calidad). GFPGAN v1.4 (Tencent ARC) es una GAN de restauración de rostros. SeedVR2 3B de ByteDance Seed es un modelo de difusión para restauración de vídeo, aquí en fp16 y en la conversión de numz para ComfyUI, acompañado de su VAE. No hay información sobre volúmenes de entrenamiento, composición de datasets ni fases de RLHF/DPO, porque el autor no las documenta y no forma parte de su aportación.

## Capacidades

- Segmentación y matting de primer plano/fondo de imágenes (BiRefNet y BiRefNet HR).
- Inpainting y eliminación de objetos o regiones en imágenes (LaMa).
- Detección de landmarks faciales y malla de 468 puntos (MediaPipe Face Landmarker).
- Superresolución 4x de imágenes fotorrealistas (4xBHI_dat2_real) y de alta calidad (4xNomos2_hq_dat2).
- Restauración de rostros degradados (GFPGAN v1.4).
- Restauración y mejora de vídeo (SeedVR2 3B con VAE).
- Verificación de integridad de pesos mediante SHA-256 en `manifest.json`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un LLM.

## Casos de uso

- Eliminación de fondo en fotografía de producto: cargar la imagen en BiRefNet y obtener una máscara de matting con bordes suaves para composición posterior en e-commerce.
- Borrado de objetos no deseados en fotos: usar LaMa ONNX para rellenar la región enmascarada con contenido coherente sin salir del pipeline local.
- Restauración de fotos antiguas: combinar GFPGAN v1.4 para recuperar rostros y DAT2 4x para recuperar detalle general de la escena.
- Escalado 4x para impresión: aplicar 4xNomos2_hq_dat2 cuando prima la fidelidad y 4xBHI_dat2_real cuando la imagen tiene ruido o artefactos de compresión.
- Retoque facial interactivo: MediaPipe Face Landmarker permite localizar ojos, boca y contorno para aplicar filtros o maquillaje por regiones en tiempo real.
- Restauración de vídeo doméstico: SeedVR2 3B en fp16 con su VAE para mejorar metraje de baja calidad antes de reescalar o archivar.
- Empaquetado de aplicación de escritorio: el repositorio sirve como fuente única de descarga para una app de retoque, con verificación de integridad y licencias por componente en `licenses/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: SeedVR2 3B en fp16 requiere del orden de 6-8 GB solo para pesos, más memoria de activaciones; el VAE fp16 añade aproximadamente 1-2 GB. El resto de componentes (BiRefNet, LaMa FP32, DAT2, GFPGAN, MediaPipe) son mucho más ligeros y caben en GPUs de 4-8 GB.
- GPU recomendadas: para SeedVR2, RTX 3090/4090 (24 GB) o A100/H100 para lotes grandes o vídeo en alta resolución. Para el resto, RTX 3060 12 GB o superior es suficiente.
- Cabe en GPU de consumo: sí, salvo SeedVR2 en resoluciones altas de vídeo, que puede exceder 12 GB según la longitud del clip.
- Opciones de despliegue: ONNX Runtime (BiRefNet, LaMa), PyTorch (GFPGAN, DAT2), ComfyUI (conversión numz de SeedVR2), MediaPipe Tasks (Face Landmarker).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Formato | Licencia |
|---|---|---|---|---|
| BiRefNet (aquí) | Matting | No disponible | ONNX | MIT |
| LaMa (aquí) | Inpainting | No disponible | ONNX FP32 | Apache 2.0 |
| GFPGAN v1.4 (aquí) | Restauración facial | No disponible | .pth | Apache 2.0 |
| SeedVR2 3B (aquí) | Restauración de vídeo | ≈3 000 M | safetensors fp16 | Apache 2.0 |

No se dispone de datos de rendimiento comparativo con alternativas como SAM, Stable Diffusion Inpainting o Real-ESRGAN en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo único: cualquier evaluación debe hacerse componente a componente.
- Licencia mixta: los pesos DAT2 son CC-BY-4.0 y exigen atribución a Philip Hofmann; GFPGAN incluye términos de terceros en su fichero de licencia. El uso comercial requiere revisar `LICENSE.md` y `licenses/`.
- El autor advierte que no modifica los pesos, pero la responsabilidad de verificar integridad recae en el consumidor mediante SHA-256.
- SeedVR2 en fp16 puede degradar resultados frente a la versión original en algunos clips; no hay métricas publicadas.
- Riesgo de artefactos en BiRefNet con fondos muy complejos o pelo fino, y en GFPGAN con rostros muy degradados o no frontales.
- No hay información sobre sesgos demográficos de los modelos subyacentes; los datasets originales pueden estar desbalanceados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jackiekiller/RetouchAI-models
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- LaMa: https://github.com/advimman/lama
- LaMa ONNX (Carve): https://github.com/Carve-Photos/lama
- MediaPipe: https://github.com/google-ai-edge/mediapipe
- DAT2 (Philip Hofmann): https://github.com/Phhofm/models
- 4xBHI_dat2_real: https://huggingface.co/Phips/4xBHI_dat2_real
- 4xNomos2_hq_dat2: https://huggingface.co/Phips/4xNomos2_hq_dat2
- GFPGAN: https://github.com/TencentARC/GFPGAN
- SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Conversión SeedVR2 para ComfyUI: https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
