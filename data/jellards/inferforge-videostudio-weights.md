# jellards/inferforge-videostudio-weights

## Resumen

InferForge VideoStudio Weights es un repositorio de pesos empaquetados en formato nativo `.if` / `.ifw` para el conjunto de herramientas InferForge VideoStudio, publicado por el usuario jellards. No es un unico modelo generativo, sino una coleccion de 19 capacidades independientes (reconocimiento de voz, lipsync, segmentacion, restauracion de audio, TTS, separacion de fuentes, inpainting de video, busqueda por video, etc.) que cubren un pipeline completo de edicion de video y audio asistida por IA.

Los pesos estan redistribuidos desde modelos de terceros (SenseVoice, Zipformer, MuseTalk, SAM 2.1, Qwen3 TTS, HTDemucs, Mel-Band RoFormer, Big-LaMa, CLIP, PPOCRv4, etc.) y reempacados para ejecucion en inferencia local, con backends para CPU ARMv8.2, CPU con FMA, Direct3D 11 y Metal. El repositorio prioriza el despliegue en el borde (edge-ai) y en aplicaciones de escritorio, con tamanos que van desde 326 KB hasta 1,53 GB por modulo.

Su relevancia radica en la uniformidad del layout versionado (`<capability>/<version>/<filename>`), la publicacion espejo en Hugging Face y ModelScope y la licencia Apache-2.0 del repositorio, que facilita el uso comercial siempre que se respeten las licencias de los modelos originales subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de modelos: ASR (SenseVoice, Zipformer2), difusion/lipsync (MuseTalk 1.5), segmentacion (SAM 2.1 small, Leanscene), separacion de fuentes (HTDemucs, Mel-Band RoFormer), TTS (Qwen3 TTS 0,6B), inpainting (Big-LaMa 512), vision-lenguaje (CLIP, Chinese-CLIP ViT-B/16), OCR (PPOCRv4), optical flow (NeuFlow v2), VFI (RIFE v4.26), VSR (SPAN 2x), SBD (TransNetV2) |
| Parametros totales | No disponible de forma agregada; por modulo: Qwen3 TTS talker 0,6B, MuseTalk UNet 1,53 GB en pesos, SAM 2.1 small encoder 67,15 MB, etc. |
| Parametros activos | No disponible (no se indica que ningun modulo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos cuantizados W8A16 en varios modulos (`sensevoice_small_w8a16`, `zipformer2_zh_w8a16`, `mel_band_roformer_6l_w8a16`, `chinese_clip_vit_b16_w8a16`); formatos nativos `.if` y `.ifw` |
| Idiomas soportados | No disponibles como lista oficial; por los modelos subyacentes se infiere chino (Zipformer2-zh, Chinese-CLIP, PPOCRv4, CT-Punc-Zhen) e ingles/multilingue (SenseVoice, Qwen3 TTS) |
| Licencia | Apache-2.0 para el repositorio; cada modulo hereda la licencia del modelo original (MIT, Apache-2.0, CC-BY-4.0, MIT/Apache-2.0) |
| Formato de pesos | `.if` y `.ifw` (formato nativo InferForge); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: actua como capa de empaquetado y distribucion de pesos ya entrenados por terceros, convertidos al formato `.if` / `.ifw` de InferForge. La arquitectura es, por tanto, la suma de las arquitecturas originales de cada capacidad: encoders Transformer para ASR (SenseVoice small, Zipformer2 en chino), UNet + VAE + encoder Whisper para MuseTalk 1.5 (lipsync), SAM 2.1 small (encoder + decoder) para segmentacion de video, Qwen3 TTS 0,6B con talker, vocoder a 12 Hz y speaker encoder para sintesis de voz, HTDemucs y Mel-Band RoFormer de 6 capas para separacion de fuentes, Big-LaMa 512 para inpainting, CLIP y Chinese-CLIP ViT-B/16 para busqueda semantica de video, PPOCRv4 (det + rec) para OCR, NeuFlow v2 para optical flow, RIFE v4.26 para interpolacion de frames, SPAN 2x para superresolucion de video, TransNetV2 y Leanscene para deteccion de planos.

No se documentan datos de entrenamiento, numero de tokens, composicion de datasets ni si se aplicaron tecnicas de RLHF o DPO, ya que el autor no entrena los modelos base. Las innovaciones tecnicas destacables del proyecto son de ingenieria de despliegue: layout versionado uniforme por capacidad, sincronizacion espejo entre Hugging Face y ModelScope, backends especificos por hardware (cpu_armv82, cpu_fma, gpu_d3d11, gpu_metal) y cuantizacion W8A16 aplicada a los modulos mas pesados para reducir huella y acelerar inferencia en CPU.

## Capacidades

- Reconocimiento automatico de voz (ASR) con SenseVoice small y Zipformer2 en chino.
- Deteccion de actividad de voz (audio_vad).
- Restauracion de puntuacion en transcripciones en chino (CT-Punc-Zhen).
- Diarizacion de hablantes (CAM++).
- Reduccion de ruido de voz a 48 kHz (MossFormer2).
- Separacion de fuentes musicales y de voz (HTDemucs, Mel-Band RoFormer de 6 capas).
- Segmentacion de voz y generacion de TTS (Qwen3 TTS 0,6B con talker, vocoder 12 Hz y speaker encoder).
- Lipsync de video con MuseTalk 1.5 (encoder Whisper, VAE encoder/decoder y UNet).
- Segmentacion de objetos en video con SAM 2.1 small (encoder + decoder).
- Deteccion de planos y scene boundary detection (TransNetV2, Leanscene).
- Inpainting de video (Big-LaMa 512 e inpaint_512).
- Busqueda semantica de video con CLIP y Chinese-CLIP ViT-B/16.
- OCR de deteccion y reconocimiento (PPOCRv4).
- Optical flow (NeuFlow v2), interpolacion de frames (RIFE v4.26) y superresolucion de video 2x (SPAN 2x).
- Seguimiento de ritmo musical (beat_this small0).
- Ejecucion multiplataforma en CPU ARMv8.2, CPU x86 con FMA, GPU Direct3D 11 y GPU Metal.
- No se documenta soporte de tool calling, agentes ni multi-step reasoning: son modelos de percepcion/generacion de medios, no modelos de lenguaje conversacionales.

## Casos de uso

- Edicion automatica de video para creadores: usar `sbd_transnetv2` y `sbd_leanscene` para detectar cambios de plano y automatizar cortes en material largo sin edicion manual.
- Subtitulado y transcripcion: combinar `asr_sensevoice` o `asr_zipformer` con `punc_restorer` para generar subtitulos con puntuacion correcta directamente sobre el audio del video.
- Doblaje y sincronizacion labial: usar `tts_qwen3` para generar la voz y `lipsync_musetalk` para ajustar la boca del hablante en video, tipico en localizacion de contenido formativo.
- Produccion musical y podcast: aplicar `uvr_htdemucs` o `uvr_roformer` para separar voces e instrumentos antes de mezclar o limpiar, y `speech_denoiser` para reducir ruido de fondo.
- Eliminacion de objetos o marcas de agua: `video_inpaint` (Big-LaMa 512) permite rellenar regiones en video, util en post-produccion y compliance de derechos.
- Busqueda dentro de archivos de video: `video_search` con CLIP y Chinese-CLIP permite indexar y recuperar clips por descripcion textual, util en videotecas y archivos periodisticos.
- Digitalizacion de documentos en video: `ocr_det` + `ocr_rec` extraen texto de planos o pantallazos en material grabado.
- Post-produccion de framerate y resolucion: encadenar `vfi_rife` y `vsr_span` para interpolar fotogramas y hacer upscaling 2x en material heredado.
- Analisis de reuniones y entrevistas: `speaker_diarization` + ASR + `punc_restorer` para generar actas con separacion de intervenciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM depende del modulo: los modulos compactos (`audio_vad` 326 KB, `vfi_rife` 12 MB, `ocr_det` 2,77 MB) caben en cualquier equipo; los modulos grandes (`lipsync_musetalk` suma ~1,7 GB, `tts_qwen3` ~1,06 GB, `uvr_roformer` 248 MB) requieren al menos 2-3 GB disponibles.
- Backends soportados declarados: `cpu_armv82`, `cpu_fma`, `gpu_d3d11` y `gpu_metal`. No se declara soporte CUDA.
- Cabe en GPU de consumo: si, a traves de Direct3D 11 (Windows) o Metal (Apple Silicon); no hay soporte documentado para RTX 4090, A100 ni H100 con CUDA.
- Opciones de despliegue: scripts propios `toolchain/converter/fetch_videostudio_models.py` con descarga desde Hugging Face o ModelScope; no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje en formato estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | InferForge VideoStudio Weights | Whisper (OpenAI) | SAM 2 (Meta) | MuseTalk 1.5 (TME) |
|---|---|---|---|---|
| Tipo | Paquete multivariante de pesos por capacidad | ASR multilingue | Segmentacion de imagen/video | Lipsync de video |
| Parametros | Por modulo (0,3 M a 0,6 B aprox.) | 39 M a 1,55 B | 2,4 M a 224 M | UNet 1,53 GB en pesos |
| Contexto | No aplica (modelos de medios) | 30 s por ventana | No aplica | No disponible |
| Licencia | Apache-2.0 del repo; MiT/Apache-2.0 por modulo | MIT | Apache-2.0 | MIT/Apache-2.0 |
| Disponibilidad | HF + ModelScope, formato `.if`/`.ifw` | HF, safetensors/GGUF | HF, safetensors | HF, safetensors |

El repositorio agrupa los modelos subyacentes ya existentes (SenseVoice, MuseTalk, SAM 2.1, Qwen3 TTS, HTDemucs) reempaquetados; frente a usar cada modelo por separado gana en uniformidad de formato y backends edge, pero pierde acceso a los formatos originales (safetensors) y a cuantizaciones comunitarias (GGUF, AWQ, etc.). No se han publicado comparativas de rendimiento con esos modelos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo unico: requiere integrar varios modulos y un runtime compatible con el formato `.if`/`.ifw`; los consumidores no pueden usar directamente herramientas estandar como transformers, vLLM o llama.cpp.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario minimos.
- Licencias heterogeneas por modulo: aunque el repo es Apache-2.0, varios modulos son MIT, Apache-2.0 o CC-BY-4.0; el uso comercial debe revisar cada capacidad, especialmente `vsr_span` (CC-BY-4.0).
- Idiomas reales dependen de cada modelo base; algunos modulos (Zipformer2, Chinese-CLIP, CT-Punc, PPOCRv4) estan orientados a chino y pueden tener rendimiento bajo en castellano.
- No hay datos de sesgo, alucinacion ni robustez publicados por el autor.
- La ausencia de benchmarks impide comparar rendimiento frente a los modelos originales; conviene validar cada modulo en el caso de uso concreto antes de llevarlo a produccion.
- No se documenta soporte CUDA, lo que limita el despliegue en servidores con GPU NVIDIA a traves de CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jellards/inferforge-videostudio-weights
- Espejo en ModelScope: https://modelscope.cn/models/jellards/inferforge-videostudio-weights
- Script de descarga (ruta referenciada en la model card, sin URL publica): `toolchain/converter/fetch_videostudio_models.py`
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion disponible.
