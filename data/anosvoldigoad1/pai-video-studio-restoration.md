# AnosVoldigoad1/PAI-Video-Studio-Restoration

## Resumen

PAI Video Studio Restoration es un paquete de modelos de visión por computador orientado a la restauración de vídeo, distribuido por el usuario AnosVoldigoad1 en Hugging Face bajo el identificador `AnosVoldigoad1/PAI-Video-Studio-Restoration`. No es un único modelo entrenado de forma monolítica, sino una colección curada de pesos de terceros (arquitecturas de denoising, deblurring, matting, interpolación de fotogramas, corrección de exposición, colorización y separación de audio) empaquetados conjuntamente con un script de despliegue y una nomenclatura común.

El repositorio, de 2,6 GB, reúne pesos en PyTorch (`.pth`, `.pt`, `.pkl`), Safetensors y dependencias auxiliares como FlowFormer y RAFT para estimación de flujo óptico. Cada componente resuelve una tarea concreta de post-procesado de vídeo —desde eliminar desenfoque de movimiento con NAFNet hasta separar voz y música con Demucs v4 o colorizar metraje en blanco y negro con DeOldify— y funciona como una caja de herramientas integrada, no como un modelo generativo de texto.

Su relevancia actual radica en que agrupa en un único lugar pesos dispersos de referencia (SCUNet, DRUNet, NAFNet, RetinexFormer, BiRefNet, GIMM-VFI, RIFE, FILM, IFRNet, Demucs, DeepFilterNet) con enlaces directos y una estructura de carpetas clara, lo que simplifica pipelines de restauración de vídeo que normalmente requieren descargar decenas de checkpoints por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: CNN (NAFNet, DRUNet, SRVGGNetCompact), Transformer híbrido (SCUNet, HTDemucs), redes de flujo óptico (RAFT, FlowFormer, RIFE v4.22, FILM, IFRNet, GIMM-VFI), RetinexFormer para iluminación, BiRefNet para matting |
| Parámetros totales | No disponible (el paquete contiene más de 20 checkpoints independientes con tamaños individuales de 2 MB a 834 MB) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión y audio, sin ventana de contexto textual) |
| Tipos de cuantización | No disponible; los formatos incluidos son FP32 y FP16 (p. ej. `film_net_fp16.pt`), sin variantes INT8 cuantizadas documentadas |
| Idiomas soportados | No disponibles (los componentes de audio como Demucs y DeepFilterNet operan sobre señal, no sobre texto) |
| Licencia | `other`, con `license_name: upstream-model-licenses` (cada componente conserva la licencia de su proyecto original) |
| Formato de pesos | PyTorch (`.pth`, `.pt`, `.pkl`), Safetensors (`.safetensors`), binario Windows `.exe` (DeepFilterNet CLI), y ONNX declarado en los tags del repositorio |

## Arquitectura y entrenamiento

El paquete no se corresponde con un entrenamiento propio: agrupa modelos ya publicados por sus autores originales. NAFNet deblur (65,49 MB) emplea una red sin funciones de activación basada en bloques de normalización simple y atención invertida, entrenada sobre el dataset GoPro. DRUNet y SCUNet (denoising) combinan residual U-Net y Swin-Conv; SCUNet añade bloques Swin Transformer a bloques convolucionales para eliminar ruido de cámara realista. La interpolación de fotogramas se cubre con FAT (RAFT y FlowFormer como estimadores de flujo) dentro de GIMM-VFI con pesos Safetensors para tiempos arbitrarios, más RIFE v4.22, FILM e IFRNet, todos ellos mallas ópticas para generar fotogramas intermedios. RetinexFormer resuelve la mejora de baja iluminación mediante una arquitectura inspirada en Retinex con Transformer, y el paquete trae cuatro variantes entrenadas sobre FiveK, LOL-v1, LOL-v2 real y SDSD (indoor y outdoor).

En el plano de audio, Demucs v4 (HTDemucs) es un seperador híbrido con encoder/decoder temporal y un backbone Transformer central, mientras que DeepFilterNet 0.5.6 se distribuye como ejecutable Windows de reducción de ruido. No hay documentación en el repositorio sobre datasets de entrenamiento más allá de los nombres de corpus en los propios checkpoints (GoPro, FiveK, LOL, SDSD, Vimeo90K, Sintel, Things), ni detalles de uso de RLHF/DPO, invalidados en esta categoría de modelos.

## Capacidades

- Eliminación de desenfoque de movimiento en vídeo con NAFNet GoPro.
- Eliminación de ruido de imagen/sensores reales con SCUNet y DRUNet.
- Corrección de exposición y retoque de luz baja con RetinexFormer (cuatro variantes) y un pequeño modelo SRVGGNetCompact de exposición (2,28 MB, perfil compacto).
- Interpolación de fotogramas a factores 2×, 4× y 8× mediante RIFE v4.22, FILM, IFRNet y GIMM-VFI (con tiempos arbitrarios).
- Estimación de flujo óptico auxiliar con RAFT y FlowFormer.
- Colorización de vídeo en blanco y negro con DeOldify (ColorizeVideo_gen).
- Separación de fuentes de audio (voz/diálogo frente a música y efectos) con HTDemucs v4.
- Reducción de ruido de voz mediante DeepFilterNet 0.5.6 (ejecutable Windows).
- Matting de primer plano con BiRefNet (referenciado en el texto de la model card; no aparece en la tabla).

## Casos de uso

- Restauración de archivo cinematográfico: aplicar DeOldify para colorizar metraje en blanco y negro, seguido de SCUNet para eliminar ruido de sensor y RIFE v4.22 para interpolar a 60 fps. Es adecuado porque cada etapa es independiente y puede encadenarse sobre los mismos fotogramas sin reentrenar.
- Post-producción de fotografía handheld o de acción: NAFNet GoPro elimina el desenfoque de movimiento característico de cámaras en mano y drones sin requerir prompts ni pasos previos, lo que lo hace apto para pipelines automáticos de batch.
- Limpieza de audio para pódcast o entrevistas grabadas en exterior: Demucs v4 separa voz de música/SFX y DeepFilterNet suprime el ruido ambiental como preprocesado de transcripción o publicación.
- Generación de slow-motion a partir de vídeo de 24-30 fps: GIMM-VFI con FlowFormer (tiempos arbitrarios) permite obtener fotogramas basados en interpolación continua en lugar de frame duplicado, necesario para cámara lenta creíble en deportes o documental.
- Mejora de vídeo nocturno o con poca luz: RetinexFormer SDSD Indoor está específicamente entrenado para escenas interiores de baja luz, mientras que LOL-v2 real cubre iluminación real con ruido de sombra controlado, adecuado para material captado con sensores de móvil.
- Corrección de material sobreexpuesto o subexpuesto en producción: el modelo de exposición SRVGGNetCompact (2,28 MB) es lo suficientemente ligero para aplicarse cuadro a cuadro en tiempo real en CPU o GPU de gama baja.
- Matting de primer plano para reemplazo de fondo: BiRefNet (referenciado en la model card) permite obtener máscaras de alta calidad para composición de vídeo, útil en edición corporativa y flujos de videoconferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio es un empaquetado de checkpoints sin métricas propias; los benchmarks deberían consultarse en los papers originales de NAFNet, SCUNet, RetinexFormer, GIMM-VFI, RIFE, FILM, HTDemucs y BiRefNet.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Individualmente, los modelos más pesados son DeOldify (pesos 833,57 MB, estimación 2-4 GB de VRAM en FP16 para vídeo a 720p), GIMM-VFI con FlowFormer (116,95 MB de pesos, estimación 1-2 GB), y HTDemucs (80,24 MB, estimación <1 GB). Los modelos ligeros (RetinexFormer 6,18 MB, IFRNet 18,94 MB, SRVGGNetCompact 2,28 MB) caben en cualquier GPU con más de 2 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB o 4090 para procesado en batch de vídeo 1080p; A100 o H100 para procesado 4K en pipelines mecanizados. Todos los modelos caben en GPUs de consumo para resolución 1080p.
- Cabe en GPU consumer: sí, cualquier modelo del paquete cabe en GPUs con ≥ 2 GB VRAM; el límite real lo marca la resolución y los frames en buffer, no los pesos.
- Opciones de despliegue: no hay scripts oficiales de inferencia en la información disponible, pero los formatos PyTorch y Safetensors son compatibles con PyTorch/TorchScript, ONNX Runtime (ONNX aparece en los tags), y frameworks de visión por computador. DeepFilterNet se distribuye como ejecutable `.exe` standalone para Windows.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Los modelos compactos (SRVGGNetCompact, IFRNet) apuntan a uso en tiempo real en CPU en el caso del primero; el resto asume GPU para procesar vídeo.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAI Video Studio Restoration | Conjunto de >20 checkpoints (2,6 GB) | Deblur, denoise, interpolación, low-light, colorización, matting, audio | `upstream-model-licenses` (agregada) | Hugging Face (AnosVoldigoad1) |
| Real-ESRGAN | ~16-64 M según variante | Superresolución / restauración de imagen | BSD-3 | Hugging Face (xinntao) |
| Video-Restoration (Tencent ARC) | Conjunto de modelos en torno a BasicVSR++, EDVR y Real-ESRGAN | Superresolución y restauración de vídeo | Apache-2.0 (según componente) | Hugging Face (tencentarc) |
| CodeFormer | ~30 M (modelo base) | Restauración de caras | S-Lab License 1.0 | Hugging Face (sczhou) |

La principal diferencia de PAI Video Studio respecto a los paquetes anteriores es el alcance: cubre simultáneamente audio, matting y interpolación de fotogramas, mientras que Tencent Video-Restoration se centra en superresolución de vídeo y Real-ESRGAN en imagen única.

## Limitaciones y advertencias

- Licencia agregada `other` con `license_name: upstream-model-licenses`: no existe una licencia única del paquete, así que el uso comercial depende de revisar individualmente la licencia de cada checkpoint (por ejemplo, DeOldify y CodeFormer-like pueden tener restricciones de uso no comercial). Verificar antes de desplegar.
- Repositorio con 0 descargas y sin señales de mantenimiento activo más allá de una actualización reciente (2026-12-31); conviene auditar los archivos descargados (los binarios `.exe` de DeepFilterNet no tienen firma verificable desde el repo).
- Documentación incompleta: la model card en el texto recibido está truncada; capacidades como BiRefNet (mencionada en el título pero ausente de la tabla) o variantes de audio pueden no tener pesos asociados.
- No hay datos de atribución por componente ni de hiperparámetros de inferencia (pasos de interpolación, escalas recomendadas), lo que puede provocar artefactos si se aplican fuera de las condiciones recomendadas (por ejemplo, RIFE a más de 8× o RetinexFormer en escenas diurnas).
- Modelos no entrenados para generación de texto ni diálogo; no existen capacidades conversacionales, tool calling ni agentes.
- Posible riego de alucinación visual en colorización (DeOldify) y superresolución: los colores inferidos no son fieles a la escena original.
- El repositorio contiene un ejecutable Windows sin código fuente visible; se recomienda su ejecución en sandbox o aislado.
- Los formatos `.pkl` (por ejemplo `RIFEv4.22_flownet.pkl`) implican carga de pickle y riesgo de ejecución arbitraria si el archivo no es de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Restoration
- Enlaces directos a checkpoints (extraídos de la model card):
  - DeepFilterNet 0.5.6 CLI: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/audio/deep-filter-0.5.6-win64.exe
  - Demucs v4 (HTDemucs): https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/audio/htdemucs_v4.th
  - DeOldify Video Colorizer: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/colorize/ColorizeVideo_gen.pth
  - NAFNet GoPro: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/deblur/NAFNet-GoPro-width32.pth
  - DRUNet Color Denoise: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/denoise/drunet_color.pth
  - SCUNet Color Real: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/denoise/scunet_color_real_psnr.pth
  - IFRNet Vimeo90K: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/interpolation/IFRNet_Vimeo90K.pth
  - RIFE v4.22: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/interpolation/RIFEv4.22_flownet.pkl
  - Google FILM FP16: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/interpolation/film_net_fp16.pt
  - FlowFormer Sintel: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/interpolation/flowformer_sintel_fp32.safetensors
  - GIMM-VFI FlowFormer: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/interpolation/gimmvfi_f_arb_lpips_fp32.safetensors
  - GIMM-VFI RAFT: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/interpolation/gimmvfi_r_arb_lpips_fp32.safetensors
  - RAFT Things: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/interpolation/raft-things_fp32.safetensors
  - Exposure Correction Compact: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/lighting/1xExposureCorrection_compact.safetensors
  - RetinexFormer FiveK: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/lighting/RetinexFormer_FiveK.pth
  - RetinexFormer LOL-v1: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/lighting/RetinexFormer_LOL_v1.pth
  - RetinexFormer LOL-v2 Real: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/lighting/RetinexFormer_LOL_v2_real.pth
  - RetinexFormer SDSD Indoor: https://huggingface.co/AnosVoldigoad1/Video-Restoration/resolve/main/lighting/RetinexFormer_SDSD_indoor.pth
