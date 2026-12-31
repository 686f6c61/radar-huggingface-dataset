# AnosVoldigoad1/Video-Upscalers

## Resumen
Video-Upscalers es un repositorio de pesos de modelos de superresolucion de imagen y video, no un modelo unico: agrupa 17 artefactos entre redes de reescalado 2x y 4x orientadas a anime, cine, video y restauracion temporal. Lo publica el usuario AnosVoldigoad1 en Hugging Face como parte del paquete denominado PAI Video Studio v1.4, con un total de 1,1 GB en el repositorio.

La coleccion cubre tres categorias tecnicas: modelos ligeros tipo SPAN, Real-ESRGAN y ParagonSR para inferencia rapida; modelos especializados en linea de dibujo anime (APISR, ArtCNN, Anime4K); y transformadores de mayor capacidad (DRCT-L, RGT, HAT, SwinIR) para maxima fidelidad. Ademas incluye BasicVSR++, un modelo de superresolucion de video multifotograma que explota coherencia temporal.

Su relevancia practica radica en que ofrece, en un unico repositorio y con pesos listos para usar, alternativas que van desde 0,05 MB hasta 231 MB, lo que permite elegir entre velocidad en tiempo real y calidad de restauracion maxima segun el hardware disponible. La licencia declarada es "other" con nombre "upstream-model-licenses", lo que obliga a revisar la licencia original de cada modelo antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: SPAN, RRDB/GAN (Real-ESRGAN, APISR), CNN (ArtCNN), shaders GLSL (Anime4K), transformers (DRCT-L, RGT, HAT, SwinIR), Dual Aggregation Transformer (DAT2), RealPLKSR y BasicVSR++ recurrente multifotograma |
| Parametros totales | No disponible (no se declaran recuentos de parametros; el rango de tamanos de fichero va de 0,05 MB a 231,31 MB) |
| Parametros activos | No aplica (no hay arquitecturas MoE) |
| Longitud de contexto | No disponible (modelos de vision; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No se declaran cuantizaciones; se distribuyen pesos en precision original (PyTorch .pth, safetensors y ONNX) |
| Idiomas soportados | No disponible (modelos de imagen/video, independientes del idioma) |
| Licencia | other / upstream-model-licenses |
| Formato de pesos | safetensors, PyTorch (.pth), ONNX, GLSL (ZIP) |

Inventario de artefactos incluidos:

| Fichero | Escala | Formato | Tamano | Funcion |
|---|---|---|---|---|
| anime/4x_APISR_RRDB_GAN_generator.pth | 4x | PyTorch | 17,11 MB | Anime 4x entrenado con clips comprimidos |
| anime/Anime4K_v4.0.zip | 2x/4x | ZIP (GLSL) | 0,74 MB | Shaders GLSL para mpv/FFmpeg |
| anime/ArtCNN_C4F16.onnx | 2x | ONNX | 0,05 MB | Anime ligero para GPU/CPU en reproduccion |
| anime/ArtCNN_R8F64.onnx | 2x | ONNX | 3,54 MB | Anime de alta calidad, cel shading nitido |
| cinema/4x-UltraSharpV2.safetensors | 4x | Safetensors | 133,32 MB | Detalle arquitectonico y filmico |
| cinema/4xNomos2_hq_dat2.pth | 4x | PyTorch | 133,70 MB | DAT2 para maxima fidelidad cinematografica |
| cinema/4xNomos8k_atd_jpg.safetensors | 4x | Safetensors | 77,91 MB | ATD para recuperacion de detalle fino |
| cinema/4xNomosWebPhoto_RealPLKSR.safetensors | 4x | Safetensors | 28,22 MB | Fotografia y accion real |
| fast/2xNomosUni_span_multijpg.safetensors | 2x | Safetensors | 4,25 MB | SPAN rapido, limpieza de JPEG/web |
| fast/2xParagonSR_Nano_gan_fused.safetensors | 2x | Safetensors | 0,19 MB | 2x en tiempo real para baja VRAM |
| fast/4xNomosUni_span_multijpg.safetensors | 4x | Safetensors | 4,28 MB | SPAN 4x equilibrado |
| fast/realesr-general-x4v3.pth | 4x | PyTorch | 4,66 MB | Real-ESRGAN general 4x |
| transformer/003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth | 4x | PyTorch | 64,02 MB | SwinIR-M para degradaciones reales severas |
| transformer/4xNomos2_hq_drct-l.safetensors | 4x | Safetensors | 231,31 MB | DRCT-L, tope de calidad en cine limpio |
| transformer/4xNomosUni_rgt_multijpg.safetensors | 4x | Safetensors | 171,54 MB | RGT, preserva profundidad de campo natural |
| transformer/Real_HAT_GAN_SRx4.pth | 4x | PyTorch | 162,39 MB | HAT hibrido, realismo de textura |
| video/BasicVSR_PlusPlus_REDS4.pth | 4x | PyTorch | 27,99 MB | Superresolucion temporal multifotograma |

## Arquitectura y entrenamiento
No se trata de un unico modelo con un entrenamiento comun, sino de una compilacion de pesos de terceros. Cada artefacto responde a una familia distinta: SPAN y RealPLKSR son redes convolucionales ligeras de reescalado eficiente; APISR y Real-ESRGAN emplean generadores RRDB con entrenamiento adversarial (GAN) frente a degradaciones sinteticas y comprimidas; ArtCNN son CNN pequenas en ONNX optimizadas para inferencia en tiempo real; Anime4K no es un modelo neuronal entrenado sino un conjunto de shaders GLSL de restauracion y escalado para mpv y FFmpeg.

En el extremo de mayor capacidad estan los transformadores: SwinIR-M con ventanas de atencion desplazadas, HAT (Hybrid Attention Transformer), DRCT-L (Dense-Residual-Connected Transformer) y RGT (Recursive Generalization Transformer). Los sufijos "Nomos", "Nomos2" y "NomosUni" indican entrenamientos sobre datasets de gran volumen orientados a restauracion realista. BasicVSR++ es el unico componente especificamente de video: una red recurrente que alinea y agrega multiples fotogramas para mantener consistencia temporal.

No se publican en la model card datos de volumen de entrenamiento, composicion de datasets, numero de tokens ni detalles de fases de RLHF/DPO, que ademas no aplican a modelos de vision. Tampoco se documenta el proceso de seleccion, evaluacion o conversion de los pesos.

## Capacidades
- Superresolucion de imagen 2x y 4x sobre fotografias, capturas web y fotogramas de video.
- Superresolucion de video con coherencia temporal mediante BasicVSR++, disenado con el conjunto REDS4.
- Restauracion de anime: recuperacion de lineas de dibujo, cel shading y limpieza de compresion en clips comprimidos.
- Limpieza de artefactos de compresion JPEG, especialmente con los modelos con sufijo "multijpg".
- Escalado en tiempo real de bajo coste con ArtCNN (ONNX) y AnosVoldigoad1/ParagonSR Nano, apto para previsualizacion y reproduccion.
- Procesado acelerado por hardware mediante shaders GLSL de Anime4K integrables en mpv y FFmpeg.
- Capacidad de denoising y deblurring implicita: mayoria de modelos se entrenaron sobre degradaciones sinteticas (BSRGAN, Real-ESRGAN).
- Inferencia multiplataforma: ejecucion en CPU y GPU con ONNX Runtime, PyTorch o llama.cpp no aplica.

## Casos de uso
- Restauracion de archivo de anime en 480p/720p a 1080p o 2160p: los modelos APISR 4x y ArtCNN R8F64 estan entrenados sobre clips comprimidos, por lo que recuperan el trazado de linea sin dejar halos en celdas de color planas.
- Reproductores multimedia: integrar los shaders Anime4K en mpv o FFmpeg permite escalado en tiempo real durante la reproduccion sin reencoding completo.
- Edicion de video profesional: BasicVSR++ procesando fotogramas consecutivos mantiene el detalle estable entre frames, evitando el parpadeo que produce el reescalado fotograma a fotograma.
- Restauracion fotografica y de archivo documental: modelos RealPLKSR y DAT2 de la carpeta cinema ofrecen recuperacion de textura natural en escaneos de baja resolucion.
- Previsualizacion interactiva en estudios de animacion: los modelos Nano y ArtCNN C4F16 permiten ver el resultado en claves de animacion en tiempo real con menos de 1 MB de pesos.
- Limpieza de material web antes de maquetacion: SPAN 2x/4x con sufijo multijpg elimina el ruido de compresion de capturas descargadas de internet.
- Restauracion de video de vigilancia o grabaciones comprimidas: Real-ESRGAN general y SwinIR-M estan disenados para degradaciones reales severas y pueden emplearse en procesado por lotes fuera de linea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta datos de PSNR, SSIM, LPIPS ni comparativas numericas con modelos equivalentes.

## Requisitos de hardware
- VRAM estimada muy variable segun el modelo: los ONNX ligeros (ArtCNN C4F16, 0,05 MB) y ParagonSR Nano (0,19 MB) caben en cualquier GPU, integrada o discreta, con 1-2 GB de VRAM.
- Los modelos SPAN (4,25-4,28 MB) y Real-ESRGAN general (4,66 MB) requieren aproximadamente 2-4 GB de VRAM en 4K.
- Los transformadores de la carpeta transformer (SwinIR-M 64 MB, HAT 162 MB, RGT 171 MB, DRCT-L 231 MB) recomiendan 8-12 GB de VRAM si se procesan imagenes grandes completas; con teselas pequenas (256x256) bajan a 4-6 GB.
- BasicVSR++ requiere al menos 6-8 GB de VRAM para procesar varios fotogramas por ventana.
- GPU recomendadas: RTX 3060 12 GB como minimo comodo para transformadores en teselas; RTX 4070/4090 para procesar en 4K con lotes altos; A100/H100 solo relevantes en procesado masivo por lotes, dado el reducido tamano de los modelos.
- Cabe en GPU de consumo: si, todos; los modelos ligeros incluso en iGPU.
- Opciones de despliegue: ONNX Runtime y PyTorch, directamente o integrados en PAI Video Studio, ComfyUI y pipelines de restauracion; Anime4K via mpv/FFmpeg. No hay soporte declarado para vLLM, TGI ni Ollama, tratandose de modelos de vision.
- Latencia y throughput: no disponibles; no se declaran mediciones.

## Comparativa con modelos similares

| Aspecto | Video-Upscalers (este repo) | Real-ESRGAN (repo oficial) | SwinIR (oficial) | BasicVSR++ (oficial) |
|---|---|---|---|---|
| Tipo | Compilacion mixta | Modelo unico | Modelo unico | Modelo unico |
| Escalas | 2x y 4x | 2x y 4x | 2x, 3x, 4x | 4x en video |
| Formatos | PyTorch, safetensors, ONNX, GLSL | PyTorch | PyTorch | PyTorch |
| Licencia | De terceros, no uniforme | BSD-3-Clause | Apache-2.0 | Apache-2.0 |
| Mantenimiento | Sin documentar | Activo | Archivado | Activo |
| Especializacion | Anime, cine, foto, video | General real-world | Restauracion general | Video temporal |

Nota: esta compilacion redistribuye pesos derivados o identicos a los proyectos mencionados, por lo que la comparativa refleja arquitecturas de origen, no rendimiento diferencial propio.

## Limitaciones y advertencias
- Licencia heterogenea: el autor declara "upstream-model-licenses", lo que significa que cada peso hereda la licencia de su proyecto original (algunas con clausulas no comerciales). Verificar antes de usar en produccion comercial.
- Carencia total de documentacion tecnica: no hay ficha de datos de entrenamiento, ficha de sesgos ni evaluacion cuantitativa.
- Riesgo de alucinacion visual: los modelos con GAN (Real-ESRGAN, APISR, HAT) pueden inventar texturas plausibles no presentes en la fuente, especialmente sobre caras pequeñas y textos.
- Comportamiento variable entre modelos: no hay guia sobre que modelo usar en que caso; el usuario debe evaluar empiricamente.
- No soportan control por prompt ni condicionamiento textual.
- La cuantizacion no es un concepto aplicable; el consumo de memoria depende del tamano del fotograma y del modo de teselado.
- Repositorio con 0 descargas y 1 "like" en el momento de redactar: no existe validacion de la comunidad.
- BasicVSR++ limitado a REDS4: no hay variantes de otros datasets o escalas.

## Enlaces
- Repositorio principal: https://huggingface.co/AnosVoldigoad1/Video-Upscalers
- Video-Restoration (repo relacionado): https://huggingface.co/AnosVoldigoad1/Video-Restoration
- Face-Restore (repo relacionado): https://huggingface.co/AnosVoldigoad1/Face-Restore
- Descarga directa APISR anime 4x: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/anime/4x_APISR_RRDB_GAN_generator.pth
- Descarga Anime4K v4.0: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/anime/Anime4K_v4.0.zip
- Descarga ArtCNN C4F16: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/anime/ArtCNN_C4F16.onnx
- Descarga ArtCNN R8F64: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/anime/ArtCNN_R8F64.onnx
- Descarga 4x-UltraSharpV2: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/cinema/4x-UltraSharpV2.safetensors
- Descarga 4xNomos2 HQ DAT2: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/cinema/4xNomos2_hq_dat2.pth
- Descarga 4xNomos8K ATD: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/cinema/4xNomos8k_atd_jpg.safetensors
- Descarga 4xNomosWebPhoto RealPLKSR: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/cinema/4xNomosWebPhoto_RealPLKSR.safetensors
- Descarga 2x SPAN: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/fast/2xNomosUni_span_multijpg.safetensors
- Descarga 2x ParagonSR Nano: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/fast/2xParagonSR_Nano_gan_fused.safetensors
- Descarga 4x SPAN: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/fast/4xNomosUni_span_multijpg.safetensors
- Descarga Real-ESRGAN General v3: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/fast/realesr-general-x4v3.pth
- Descarga SwinIR-M 4x RealSR: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/transformer/003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth
- Descarga 4xNomos2 DRCT-L: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/transformer/4xNomos2_hq_drct-l.safetensors
- Descarga 4xNomosUni RGT: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/transformer/4xNomosUni_rgt_multijpg.safetensors
- Descarga Real-HAT GAN 4x: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/transformer/Real_HAT_GAN_SRx4.pth
- Descarga BasicVSR++ REDS4: https://huggingface.co/AnosVoldigoad1/Video-Upscalers/resolve/main/video/BasicVSR_PlusPlus_REDS4.pth
