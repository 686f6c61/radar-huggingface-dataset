# AnosVoldigoad1/PAI-Video-Studio-Upscalers

## Resumen

PAI-Video-Studio-Upscalers es un repositorio de pesos que agrupa 17 modelos de superresolución y escalado de vídeo e imagen, organizados en cinco categorías (anime, cinema, fast, transformer y video) y distribuidos en formatos PyTorch, ONNX y Safetensors. No se trata de un modelo único entrenado por el autor, sino de una colección curada de arquitecturas de terceros (Real-ESRGAN, SwinIR, HAT, DRCT, RGT, APISR, ArtCNN, Anime4K, SPAN, BasicVSR++, entre otras) empaquetadas para integrarse en el ecosistema P.AI AI Video Studio.

El problema que resuelve es la dispersión de pesos de upscaling: en lugar de rastrear decenas de repositorios con licencias y formatos heterogéneos, el autor ofrece un punto de descarga único con modelos de 2x y 4x que cubren desde previews en tiempo real en GPUs de baja VRAM (ParagonSR Nano, 0,19 MB) hasta restauración fílmica de alta fidelidad (DRCT-L, 231 MB; HAT GAN, 162 MB). El repositorio ocupa 1,1 GB e incluye también shaders GLSL de Anime4K para reproducción en mpv/FFmpeg.

Es relevante para pipelines de postproducción, restauración de archivo, streaming y edición automatizada, donde se necesita elegir entre velocidad (SPAN, Real-ESRGAN general) y calidad (transformers con atención). No contiene pesos de modelos de lenguaje ni parámetros en el sentido de LLM: cada fichero es una red convolucional o transformer de imagen/vídeo con su propio recuento de parámetros, no disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: CNN (RRDB, SPAN, PLKSR), transformers (SwinIR, HAT, DRCT, RGT, DAT), shaders GLSL (Anime4K) y VSR recurrente (BasicVSR++) |
| Parametros totales | no disponible por modelo (los tamanos de fichero van de 0,05 MB a 231 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en fp32/fp16 segun formato original |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | other, con licencia agregada "upstream-model-licenses" (cada modelo conserva la de su autor original) |
| Formato de pesos | PyTorch (.pth), ONNX (.onnx), Safetensors (.safetensors) y ZIP de shaders GLSL |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos ya entrenados por sus autores originales. Las arquitecturas incluidas abarcan desde CNN ligeras con bloques RRDB (APISR, Real-ESRGAN) y SPAN (NomosUni) hasta transformers con atención ventaneada o densa (SwinIR-M, HAT, DRCT-L, RGT, DAT de Nomos2). BasicVSR++ aporta superresolución de vídeo multi-frame con propagación temporal recurrente, mientras que Anime4K v4.0 son shaders GLSL que se ejecutan en la GPU del reproductor sin inferencia neuronal.

No hay información sobre datasets de entrenamiento, número de tokens (no aplica) ni procesos de RLHF/DPO. Los nombres de fichero indican la procedencia del dataset en algunos casos: Nomos8K, NomosUni (multijpg), REDS4 para BasicVSR++, BSRGAN/DFO para SwinIR-M y RealSR. Las variantes "GAN" (APISR, HAT, ParagonSR Nano, Real-ESRGAN) incorporan discriminador adversarial para realzar textura, mientras que las versiones sin GAN priorizan fidelidad y menor artefacto. No se documentan innovaciones técnicas propias del autor más allá del empaquetado y la organización por categorías.

## Capacidades

- Superresolución de imagen 2x y 4x con modelos especializados por dominio (anime, cinema, fotografía web).
- Superresolución de vídeo multi-frame con BasicVSR++ (REDS4) para detalle coherente en movimiento.
- Restauración de líneas y cel shading en anime (APISR, ArtCNN, Anime4K).
- Eliminación de artefactos de compresión JPEG y vídeo web (NomosUni SPAN, Real-ESRGAN general v3).
- Upscaling en tiempo real o casi real para previews (ParagonSR Nano, ArtCNN C4F16, Anime4K).
- Ejecución en CPU o GPU vía ONNX Runtime para los ficheros .onnx.
- Reproducción en mpv/FFmpeg mediante shaders GLSL (Anime4K).
- No soporta tool calling, agentes, razonamiento multi-step, texto, audio ni visión semántica: es exclusivamente procesamiento de píxeles.

## Casos de uso

- Restauración de anime antiguo: usar 4x APISR o ArtCNN R8F64 para recuperar líneas y coloreado plano en episodios comprimidos, con Anime4K como capa rápida en reproducción.
- Postproducción cinematográfica: aplicar 4x Nomos2 DRCT-L o Real-HAT GAN sobre planos rodados a baja resolución para recuperar textura de piel y detalle arquitectónico antes del grading.
- Limpieza de vídeo web para redes sociales: 2x NomosUni SPAN elimina artefactos JPEG y de compresión de vídeo en clips subidos varias veces, con coste computacional bajo.
- Previsualización en tiempo real en editor: ParagonSR Nano (0,19 MB) o ArtCNN C4F16 permiten upscaling 2x en GPUs de baja VRAM sin bloquear la línea de tiempo.
- Archivística y digitalización: SwinIR-M 4x RealSR y Real-ESRGAN general v3 manejan degradaciones reales (ruido, desenfoque, compresión) en material escaneado.
- Mejora de vídeo de vigilancia o drones: BasicVSR++ explota coherencia temporal entre frames para reconstruir detalle en secuencias con movimiento, donde un modelo de imagen única produciría parpadeo.
- Integración en pipelines FFmpeg/mpv: los shaders Anime4K y los modelos ONNX se pueden encadenar en filtros de vídeo para streaming o transcodificación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta tamanos de fichero y descripciones cualitativas; no incluye PSNR, SSIM, LPIPS ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: los modelos ligeros (ParagonSR Nano, ArtCNN C4F16, Real-ESRGAN general v3, SPAN 2x/4x) caben en menos de 1 GB y funcionan en CPU. Los transformers grandes (DRCT-L 231 MB, RGT 171 MB, HAT 162 MB, SwinIR-M 64 MB) requieren del orden de 2-6 GB de VRAM para inferencia a resoluciones 1080p/4K, aunque el dato exacto no está publicado.
- GPU recomendadas: RTX 3060/4060 en adelante para los transformers; A100/H100 solo justificables en procesamiento por lotes de vídeo largo. Los modelos ONNX y SPAN corren en GPUs integradas y CPU.
- Cabe en GPU consumer: sí, todos los ficheros individuales; el conjunto completo (1,1 GB) también.
- Despliegue: ONNX Runtime para .onnx; PyTorch para .pth; safetensors con las librerías del ecosistema (spandrel, ComfyUI, chaiNNer); shaders Anime4K en mpv/FFmpeg. No se documenta soporte nativo en vLLM, TGI ni Ollama (no aplica).
- Latencia y throughput: no disponibles. Por tamano relativo, ParagonSR Nano y ArtCNN C4F16 apuntan a tiempo real; DRCT-L y HAT a procesamiento offline o por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAI-Video-Studio-Upscalers (este repo) | Coleccion | 2x/4x | 0,05-231 MB por fichero | other (upstream) | Hugging Face |
| Real-ESRGAN (oficial) | CNN GAN | 4x | ~64 MB (x4plus) | BSD-3-Clause | GitHub/HF |
| SwinIR (oficial) | Transformer | 2x/4x | 11-64 MB | Apache-2.0 | GitHub/HF |
| HAT (oficial) | Transformer | 2x/4x | ~160 MB | Apache-2.0 | GitHub |
| Anime4K (oficial) | Shaders GLSL | 2x/4x | <1 MB | MIT | GitHub |

La ventaja diferencial del repositorio es la agregación y la variedad de dominios; la desventaja es que la licencia agregada "other" obliga a verificar la licencia de cada peso original antes de uso comercial, algo que no se detalla fichero a fichero en la model card.

## Limitaciones y advertencias

- No es un modelo único: cada fichero tiene su propia arquitectura, licencia y procedencia; el usuario debe consultar el repositorio original de cada peso.
- La licencia "other" con nombre "upstream-model-licenses" no aclara términos de uso comercial; es imprescindible revisar la licencia de Real-ESRGAN, SwinIR, HAT, DRCT, RGT, APISR, BasicVSR++, etc. antes de desplegar en producción.
- Riesgo de artefactos: los modelos GAN pueden inventar textura (especialmente HAT GAN y APISR en zonas planas) y producir sobreenfoque; las variantes sin GAN son más conservadoras pero menos nítidas.
- Sesgo de dominio: los modelos de anime fallan en material fotográfico y viceversa; los de cine pueden no generalizar a capturas de pantalla o material sintético.
- No hay información sobre idiomas ni texto porque no procesa lenguaje; no es apto para tareas de NLP.
- Sin benchmarks publicados: la elección entre modelos debe hacerse por prueba empírica, no por métricas documentadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni garantía de mantenimiento.
- BasicVSR++ requiere secuencias de vídeo alineadas y consume más memoria que los modelos de imagen única.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Upscalers
- Repositorio hermano de restauración: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Restoration
- Real-ESRGAN (autor original): https://github.com/xinntao/Real-ESRGAN
- SwinIR (autor original): https://github.com/JingyunLiang/SwinIR
- BasicVSR++ (autor original): https://github.com/ckkelvinchan/BasicVSR-IconVSR
- Anime4K (autor original): https://github.com/bloc97/Anime4K
- HAT (autor original): https://github.com/XPixelGroup/HAT
- DRCT (autor original): https://github.com/ming053l/DRCT
- APISR (autor original): https://github.com/Kiteretsu77/APISR
