# artiva-ai/modelos

## Resumen

Artiva no es un modelo generativo de lenguaje, sino un repositorio de conversiones a ONNX de modelos abiertos de visión por computador orientados a restauración de imagen y eliminación de fondo. Lo publica Artiva (artiva.online) para su aplicación Creative Tools (creativetools.online), que ejecuta la inferencia en el navegador mediante onnxruntime-web con los backends WebGPU y WASM. El repositorio agrupa once conversiones propias más dos copias de respaldo de terceros, con un tamaño total de 2,6 GB.

Cada archivo corresponde a un modelo original distinto: SCUNet y FBCNN para denoising, GFPGAN para restauración facial, LaMa para inpainting, ISNet y BiRefNet para segmentación y matting, BEN2 para eliminación de fondo y el modelo de Microsoft "Bringing Old Photos Back to Life" para detección de arañazos en fotografías antiguas. La autoría de los pesos es de los equipos originales; Artiva solo realiza la exportación a ONNX y las modificaciones necesarias para que los grafos sean compatibles con onnxruntime-web.

Su relevancia práctica es que permite desplegar estas tareas de visión sin servidor y sin GPU dedicada, con entradas de resolución fija (512 × 512 o 1024 × 1024) pensadas para procesar imágenes grandes por teselas. No hay parámetros de lenguaje, contexto ni cuantizaciones GGUF: las especificaciones relevantes son la resolución de entrada, la precisión numérica y el grafo ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales y transformers de visión (una por archivo: SCUNet, FBCNN, GFPGAN, LaMa, ISNet/DIS, BiRefNet, BEN2, Bringing Old Photos Back to Life, MediaPipe Selfie, Depth Anything V2) |
| Parametros totales | no disponible (no se publica el recuento por archivo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen) |
| Tipos de cuantizacion | FP32 y FP16 (p. ej. `birefnet_dynamic_1024_fp16.onnx`, `depth_anything_v2_small_fp16.onnx`, y `fbcnn_color_512_mixto.onnx` con convoluciones en float16 y rama de factor de calidad en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | per-file: Apache-2.0 (SCUNet, FBCNN, GFPGAN, LaMa, ISNet, MediaPipe Selfie, Depth Anything V2), MIT (Bringing Old Photos Back to Life, BEN2, BiRefNet) |
| Formato de pesos | ONNX (ejecutable con onnxruntime-web) |
| Resolucion de entrada | 512 × 512 (SCUNet, FBCNN, LaMa 512), 1024 × 1024 (LaMa 1024, ISNet, BiRefNet), 256 × 256 (MediaPipe Selfie Multiclass) |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: son exportaciones de pesos PyTorch a ONNX verificadas contra la implementación original con las mismas entradas. Las arquitecturas subyacentes son diversas. SCUNet y FBCNN son redes convolucionales para restauración y denoising ciego; GFPGAN es una GAN de restauración facial; LaMa es una red de inpainting basada en unidades de Fourier; ISNet (DIS) y BiRefNet son segmentadores de primer plano con decodificadores de alta resolución; BEN2 es un modelo de eliminación de fondo; y el modelo de Microsoft combina detección de arañazos con restauración para fotografías antiguas.

Las modificaciones técnicas documentadas son las propias de un port a ONNX para ejecución web. Se fijan las entradas a resoluciones concretas (512 o 1024) porque la aplicación procesa imágenes grandes por teselas. En GFPGAN se fijan las entradas de ruido aleatorio para que la salida sea determinista. En BEN2 se sustituye una operación `Pow` con exponente float64 por una multiplicación y se convierten casts y constantes a float32 para habilitar WebGPU. En LaMa la FFT de las unidades de Fourier se reescribe con MatMul/Cos/Sin siguiendo la implementación de Carve-Photos, de modo que funcione en WebGPU. En BiRefNet la convolución deformable se implementa con GridSample en lugar de GatherND/ScatterND para que quepa en onnxruntime-web. No hay información sobre datasets de entrenamiento, número de tokens ni etapas de RLHF, ya que corresponde a los trabajos originales.

## Capacidades

- Restauración de imagen y denoising ciego en color (SCUNet, FBCNN), con estimación de factor de calidad en FBCNN.
- Restauración de rostros de baja calidad (GFPGAN v1.4).
- Inpainting y eliminación de objetos a 512 × 512 y 1024 × 1024 (LaMa).
- Eliminación de fondo y matting de alta resolución (BiRefNet dynamic y lite, ISNet general-use, BEN2 Base).
- Segmentación multiclase de personas (MediaPipe Selfie Multiclass, 256 × 256).
- Estimación de profundidad monocular (Depth Anything V2 Small en FP16, copia de respaldo).
- Detección de arañazos y restauración de fotografías antiguas (Bringing Old Photos Back to Life).
- Ejecución en dispositivo en el navegador mediante onnxruntime-web con WebGPU o WASM, sin backend servidor.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Edición fotográfica en el navegador: la aplicación carga los grafos ONNX con onnxruntime-web y ejecuta denoising o restauración sin enviar la imagen a un servidor, lo que reduce latencia y preserva la privacidad del usuario.
- Restauración de retratos escaneados: GFPGAN v1.4 con entradas de ruido fijas produce salidas deterministas, útil para previsualizaciones consistentes en un editor.
- Eliminación de objetos en fotos: LaMa a 512 o 1024 permite rellenar regiones enmascaradas; la variante 1024 conviene a imágenes de mayor resolución y la 512 a previsualizaciones rápidas.
- Recuperación de fotografías antiguas: el modelo de Microsoft detecta arañazos y se combina con SCUNet o FBCNN para reducir ruido y grano antes de la restauración facial.
- Generación de recortes y fondos transparentes: BiRefNet dynamic en FP16 e ISNet a 1024 × 1024 permiten matting de alta calidad para catálogos de producto o avatares.
- Segmentación de personas para efectos y filtros: MediaPipe Selfie Multiclass a 256 × 256 es ligero y adecuado para procesamiento en tiempo real en el navegador.
- Procesado por lotes en cliente: al ser ONNX y ejecutarse con WASM, puede integrarse en aplicaciones web sin infraestructura GPU, procesando imágenes por teselas con SCUNet y FBCNN.
- Efectos de profundidad y desenfoque de fondo: Depth Anything V2 Small en FP16 genera mapas de profundidad para composición fotográfica dentro de la misma app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las conversiones se comprobaron contra PyTorch con las mismas entradas, sin métricas de PSNR, SSIM, IoU ni latencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible por archivo; el repositorio completo ocupa 2,6 GB, pero cada grafo se carga de forma independiente.
- GPU recomendadas: cualquier GPU compatible con WebGPU para el backend acelerado; el backend WASM permite ejecución solo con CPU.
- Cabe en GPU de consumo: sí, al ejecutarse en el navegador del cliente; el requisito real es la memoria del dispositivo, no una GPU de servidor. No se publican requisitos mínimos por modelo.
- Opciones de despliegue: onnxruntime-web (WebGPU/WASM) es el destino declarado; los archivos ONNX también pueden ejecutarse con onnxruntime en Python, C++ u otros entornos compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Resolucion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Artiva (este repo) | Restauración, matting, inpainting, profundidad | 512 / 1024 / 256 | per-file (Apache-2.0 / MIT) | ONNX | Hugging Face, 0 descargas |
| SCUNet original | Denoising y restauración | variable | Apache-2.0 | PyTorch | GitHub cszn/SCUNet |
| BiRefNet original | Segmentación de primer plano | variable (dynamic) | MIT | PyTorch | Hugging Face ZhengPeng7/BiRefNet |
| LaMa original | Inpainting | variable | Apache-2.0 | PyTorch | GitHub advimman/lama |

La ventaja de este repositorio frente a los originales es el formato ONNX listo para navegador y las correcciones de compatibilidad con WebGPU; la desventaja es que fija resoluciones de entrada y no ofrece los pesos en PyTorch ni variantes cuantizadas a 8 bits.

## Limitaciones y advertencias

- No es un modelo único ni un modelo de lenguaje: es una colección de conversiones; no debe citarse como "modelo Artiva" sin especificar el archivo.
- Las entradas están fijadas a 512 × 512 o 1024 × 1024; imágenes de otra resolución requieren redimensionado o procesamiento por teselas, lo que puede introducir costuras.
- La licencia es per-file y depende del modelo original; el uso comercial exige revisar cada licencia (Apache-2.0 o MIT) y los avisos del archivo LICENSE.
- Algunas modificaciones (ruido fijado en GFPGAN, reescritura de FFT en LaMa, GridSample en BiRefNet) pueden alterar ligeramente la salida respecto a los pesos originales.
- Riesgo de artefactos y alucinación visual en rostros o regiones enmascaradas, inherente a los modelos generativos de restauración e inpainting.
- No hay información sobre sesgos demográficos ni sobre el rendimiento en distintos tipos de piel o iluminación.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria ni informes de fallos.
- La fecha de creación indicada (2026-09-28) es futura respecto a la información habitual disponible; conviene verificar la ficha antes de integrarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/artiva-ai/modelos
- Creative Tools: https://creativetools.online
- Artiva: https://artiva.online
- SCUNet: https://github.com/cszn/SCUNet
- FBCNN: https://github.com/jiaxi-jiang/FBCNN
- Bringing Old Photos Back to Life: https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life
- GFPGAN: https://github.com/TencentARC/GFPGAN
- BEN2: https://huggingface.co/PramaLLC/BEN2
- LaMa: https://github.com/advimman/lama
- LaMa (implementación con FFT para ONNX): https://github.com/Carve-Photos/lama
- ISNet / DIS: https://github.com/xuebinqin/DIS
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BiRefNet dynamic: https://huggingface.co/ZhengPeng7/BiRefNet_dynamic
- BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- MediaPipe Selfie Multiclass: https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter
- ONNX de MediaPipe Selfie: https://huggingface.co/senty-au/selfie_multiclass_256x256-ONNX
- Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- ONNX de Depth Anything V2 Small: https://huggingface.co/onnx-community/depth-anything-v2-small
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
