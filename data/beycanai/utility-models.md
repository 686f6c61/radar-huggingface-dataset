# beycanai/utility-models

## Resumen

`beycanai/utility-models` es un repositorio agregador publicado por el usuario beycanai que empaqueta en un único lugar los modelos auxiliares que consumen sus nodos personalizados de ComfyUI, ComfyUI-BCNodes y ComfyUI-BCVideoNodes. No es un modelo entrenado por el autor: es una colección de pesos de terceros reorganizada con la misma estructura de carpetas que la carpeta `models/` de ComfyUI, de modo que una sola descarga deja el entorno listo para segmentación, upscaling de vídeo, detección de personas, estimación de pose, reconstrucción corporal 3D e interpolación de fotogramas.

El paquete agrupa cuatro familias funcionales: SAM (segmentación), SeedVR2 (restauración y upscaling de vídeo), detección de personas y pose (YOLOv10, ViTPose, SAM 3D Body y MediaPipe Face), e interpolación de fotogramas (RIFE v4.25 y FILM-Net). El repositorio ocupa 18,5 GB e incluye formatos heterogéneos: safetensors, ONNX, checkpoints PyTorch (`.pth`) y pesos convertidos a state dict nativo de PyTorch con la arquitectura anotada en los metadatos.

Su relevancia es operativa más que de investigación: evita descargas dispersas de una decena de fuentes y fija versiones concretas de pesos para pipelines de vídeo e imagen en ComfyUI. Las familias con múltiples variantes se han separado en repositorios propios (BiRefNet, Depth-Anything y sapiens2-convrot), por lo que este repositorio recoge el resto de utilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: SAM (segmentación promptable), SeedVR2 (difusión vídeo), YOLOv10 (CNN de detección), ViTPose (transformer de pose), SAM 3D Body con DINOv3, MediaPipe Face, RIFE y FILM-Net (redes de interpolación de flujo) |
| Parametros totales | No disponible de forma agregada; por componente, el mayor es SeedVR2 7B (`seedvr2_7b_sharp_int8_convrot.safetensors`); el resto no publica conteo en la model card |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de texto) |
| Tipos de cuantizacion | fp16, int8 y fp32 según archivo; pesos ONNX, safetensors y `.pth` |
| Idiomas soportados | no disponibles (no hay modelo de lenguaje) |
| Licencia | `other` en el repositorio; por archivo: Apache-2.0, SAM License y AGPL-3.0 (YOLOv10) |
| Formato de pesos | safetensors, ONNX, PyTorch `.pth`; dos archivos convertidos a state dict nativo fp16/fp32 |

Inventario por familia:

| Familia | Archivos | Origen | Licencia |
|---|---|---|---|
| SAM | `checkpoints/sam3.1_multiplex_fp16.safetensors`, `sams/sam_vit_b_01ec64.pth` | Comfy-Org/sam3.1, Meta segment-anything | SAM License, Apache-2.0 |
| SeedVR2 | `diffusion_models/seedvr2_7b_sharp_int8_convrot.safetensors`, `vae/seedvr2_ema_vae_fp16.safetensors` | Comfy-Org/SeedVR2 | Apache-2.0 (ByteDance-Seed/SeedVR2-7B) |
| Detección y pose | `detection/yolov10m.onnx`, `detection/yolov10x.onnx`, `detection/yolov10x_fp32.safetensors`, `detection/vitpose_h_wholebody_fp16.safetensors`, `detection/sam_3d_body_dinov3_int8_convrot.safetensors`, `detection/mediapipe_face_fp32.safetensors` | onnx-community/yolov10x, Kijai/vitpose_comfy, Comfy-Org/sam-3d-body, Comfy-Org/mediapipe | AGPL-3.0, Apache-2.0, SAM License |
| Interpolación | `frame_interpolation/rife_v4.25.safetensors`, `frame_interpolation/film_net_fp16.safetensors` | Comfy-Org/Frame-Interpolation | No especificada para RIFE; Apache-2.0 para FILM-Net |

## Arquitectura y entrenamiento

La model card no describe entrenamiento propio: declara explícitamente que cada archivo se copia sin cambios desde su fuente y conserva la licencia de origen, salvo dos excepciones marcadas como *modified*. Las arquiteturas son, por tanto, las de los modelos originales: SAM 3.1 para segmentación promptable, SeedVR2-7B, un modelo de difusión para restauración y upscaling de vídeo, YOLOv10 en variantes m y x para detección de personas, ViTPose-H wholebody en fp16 para pose de cuerpo completo, SAM 3D Body con backbone DINOv3 en int8 para reconstrucción corporal, MediaPipe Face en fp32 para detección facial, RIFE v4.25 y FILM-Net para interpolación de fotogramas.

Las dos modificaciones documentadas consisten en conversiones de formato: `detection/yolov10x_fp32.safetensors` convierte el ONNX de onnx-community/yolov10x a un state dict nativo de PyTorch con la arquitectura anotada en los metadatos, y `detection/vitpose_h_wholebody_fp16.safetensors` convierte el ONNX de Kijai/vitpose_comfy a state dict nativo en fp16. Ambas conversiones se generan con el script `scripts/convert_models.py` del repositorio ComfyUI-BCVideoNodes. Algunos pesos usan cuantización de tipo "convrot" (int8 con rotación de canales) en SeedVR2 y SAM 3D Body; la model card no detalla el procedimiento ni lo respaldan con métricas.

No hay información sobre número de tokens, composición del dataset, RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Segmentación de imagen y vídeo con SAM 3.1 en fp16 y SAM ViT-B.
- Restauración y upscaling de vídeo con SeedVR2-7B en int8, con su VAE en fp16.
- Detección de personas y objetos con YOLOv10 en variantes media (ONNX) y extra-large (ONNX y safetensors fp32).
- Estimación de pose de cuerpo completo con ViTPose-H en fp16.
- Reconstrucción de cuerpo 3D con SAM 3D Body sobre backbone DINOv3 en int8.
- Detección de rostro con MediaPipe Face en fp32.
- Interpolación de fotogramas con RIFE v4.25 y FILM-Net en fp16, tanto para vídeo como para secuencias de imágenes.
- Integración directa con ComfyUI: las carpetas replican `models/` (`checkpoints`, `sams`, `diffusion_models`, `vae`, `detection`, `frame_interpolation`).
- Descarga automática desde los nodos ComfyUI-BCNodes y ComfyUI-BCVideoNodes.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: son modelos de visión.

## Casos de uso

- Limpieza de vídeo de archivo: aplicar SeedVR2-7B en int8 y su VAE fp16 sobre metraje de baja resolución para restaurar y reescalar a 1080p o 4K antes de publicar, aprovechando que el paquete ya incluye el VAE emparejado.
- Segmentación interactiva en pipelines de rotoscopia: cargar `sam3.1_multiplex_fp16.safetensors` en `checkpoints/` de ComfyUI y usar prompts de puntos o cajas para aislar sujetos en cada plano.
- Extracción de pose para animación o análisis biomecánico: usar ViTPose-H wholebody en fp16 para obtener keypoints de cuerpo completo que alimentan rigs en ComfyUI o Blender.
- Reconstrucción corporal 3D: emplear SAM 3D Body con DINOv3 en int8 para generar mallas o depth maps de personas a partir de frames, como entrada de composición VFX.
- Detección de personas a escala en lotes de vídeo: YOLOv10x en ONNX para triaje rápido de frames con presencia humana y YOLOv10m para detección en tiempo real en GPU moderada.
- Animación con interpolación de fotogramas: RIFE v4.25 o FILM-Net para convertir secuencias a 60 fps o para generar in-betweens en animación 2D.
- Detección facial previa a filtrado o retoque: MediaPipe Face en fp32 como etapa de localización antes de aplicar tratamientos de piel o seguimiento facial.
- Reproducibilidad de entornos ComfyUI: fijar el estado exacto de los modelos con `hf download beycanai/utility-models --local-dir ComfyUI/models` en lugar de resolver descargas individuales por versión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 18,5 GB en disco; no es necesario cargarlo entero en VRAM.
- SeedVR2-7B en int8 con VAE fp16: estimación no publicada; por tamaño, se sitúa en el rango de 10-16 GB de VRAM para inferencia según resolución y frames por paso. No hay datos oficiales en la model card.
- YOLOv10m/x en ONNX: detecciones en tiempo real en GPUs consumer (RTX 3060 o superior según resolución de entrada); no se publican latencias.
- ViTPose-H fp16, MediaPipe Face fp32 y RIFE v4.25: modelos de pocos cientos de MB a ~1-2 GB; cabe en GPUs consumer de 6-8 GB o incluso en modo CPU.
- SAM 3.1 fp16 y SAM ViT-B: SAM ViT-B es ligero (Apache-2.0) y puede ejecutarse en GPUs de 4-8 GB; SAM 3.1 fp16 requiere más VRAM, aunque la model card no cuantifica el requisito.
- Recomendación de despliegue: ComfyUI con CUDA. Los ONNX de YOLOv10 pueden ejecutarse con `onnxruntime-gpu`. No se han publicado referencias de latencia ni throughput.
- Para builds de producción con vLLM, llama.cpp u Ollama no aplica: no hay componente de texto.

## Comparativa con modelos similares

| Aspecto | beycanai/utility-models | Comfy-Org/sam3.1 + repos separados | Paquete oficial de ComfyUI |
|---|---|---|---|
| Naturaleza | Agregador de pesos de visión de terceros | Repositorios por familia | Modelos por separado |
| Cobertura | SAM, SeedVR2, YOLOv10, ViTPose, SAM 3D Body, MediaPipe, RIFE, FILM | Solo SAM 3.1 | Set disperso de checkpoints |
| Estructura | Replica `models/` de ComfyUI | Almacenamiento de origen | Sin estructura común |
| Licencia | `other`; por archivo Apache-2.0, SAM License y AGPL-3.0 | SAM License | Variable |
| Tamaño | 18,5 GB | Menor por familia | Variable |
| Ejecución directa en ComfyUI | Sí (mismas carpetas) | Requiere colocación manual | Sí, pero descarga por pieza |
| Repositorios propios para variantes | BiRefNet, Depth-Anything y sapiens2-convrot | No aplica | No aplica |

Alternativas por componente: los paquetes de Comfy-Org para SeedVR2, SAM y Frame-Interpolation contienen los mismos pesos individualmente, por lo que la diferencia es de empaquetado y versionado, no de calidad. El README no incluye métricas que permitan comparar rendimiento con otras variantes.

## Limitaciones y advertencias

- No es un modelo único ni entrenado por el autor: los pesos se redistribuyen de fuentes terceras y las licencias se conservan por archivo.
- El campo `license: other` del repositorio debe interpretarse junto con la tabla de licencias: Apache-2.0 para buena parte de los archivos, SAM License para SAM 3.1 y SAM 3D Body, y AGPL-3.0 para los YOLOv10.
- YOLOv10 está bajo AGPL-3.0: el uso local no se ve afectado, pero ofrecer un servicio por red que ejecute esos modelos activa la cláusula de red, que obliga a poner el código fuente correspondiente a disposición de los usuarios del servicio.
- RIFE v4.25 no tiene licencia indicada en la model card; conviene verificar la fuente original antes de uso comercial.
- Los dos archivos convertidos (`yolov10x_fp32.safetensors` y `vitpose_h_wholebody_fp16.safetensors`) cambian de backend; la validez numérica depende del script de conversión y no se documenta con pruebas.
- No hay benchmarks publicados, por lo que no es posible verificar la degradación de calidad de las cuantizaciones int8 con rotación de canales.
- Al ser modelos de visión, la alucinación y los sesgos no son los del lenguaje de los model cards habituales, pero sí aplican los sesgos de los datasets de detección y pose de cada componente, como cobertura desigual de tonos de piel, vestimenta u orientaciones.
- Sin garantía de mantenimiento: los repositorios de terceros pueden mover o retirar archivos.
- No hay paridad funcional total con todos los modelos de vídeo: solo se incluye un checkpoint de SeedVR2 (int8) y su VAE, no otras variantes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/beycanai/utility-models
- Nodos ComfyUI: https://github.com/0xBeycan/ComfyUI-BCNodes
- Nodos de vídeo: https://github.com/0xBeycan/ComfyUI-BCVideoNodes
- Script de conversión: https://github.com/0xBeycan/ComfyUI-BCVideoNodes/blob/main/scripts/convert_models.py
- BiRefNet (familia propia): https://huggingface.co/beycanai/BiRefNet
- Depth-Anything (familia propia): https://huggingface.co/beycanai/Depth-Anything
- sapiens2-convrot (familia propia): https://huggingface.co/beycanai/sapiens2-convrot
- Fuentes de terceros citadas: Comfy-Org/sam3.1, Meta segment-anything, Comfy-Org/SeedVR2, ByteDance-Seed/SeedVR2-7B, onnx-community/yolov10x, Kijai/vitpose_comfy, Comfy-Org/sam-3d-body, facebook/sam-3d-body-dinov3, Comfy-Org/mediapipe, google-ai-edge/mediapipe, Comfy-Org/Frame-Interpolation, google-research/frame-interpolation, THU-MIG/yolov10 (https://github.com/THU-MIG/yolov10)
- Textos de licencia dentro del repositorio: `licenses/Apache-2.0.txt`, `licenses/sam3.1_LICENSE`, `licenses/sam-3d-body_LICENSE`
