# evan1liu/omnicodec-weights

## Resumen

OmniCodec v1.0.0 es un conjunto de pesos entrenados para compresión neuronal multimodal (imagen, audio y vídeo) bajo la extensión `.omni`, publicados por el autor evan1liu. No es un modelo generativo de lenguaje, sino una familia de códecs neuronales: `OmniImage-V5.4` (17,74 M parámetros), `OmniAudio-V7` (23,18 M + 8,00 M) y `OmniVideo-V5.3` (120,54 M), pensados para sustituir o complementar códecs tradicionales con modelos entrenados extremo a extremo y entropía basada en rANS.

El problema que aborda es la compresión de medios con calidad perceptual verificada no circularmente: el autor reporta reducciones de BD-Rate del -5,14 % en imagen (TOPIQ-FR-PIPAL) y del -21,39 % / -22,85 % en vídeo 1080p frente a las referencias stock de Microsoft, además de artefactos ONNX, WebGPU y CoreML con manifiesto de paridad SHA-256.

Es relevante ahora por su enfoque en evaluación humana ciega, auditorías forenses masivas (2.190 escenarios) y despliegue cross-device, aunque el repo tiene 0 descargas y 1 like, lo que indica que la validación externa independiente todavía no existe. El repositorio ocupa 93,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Códecs neuronales multimodales: `PULSE-L` + `MetaPrior` de 64 bancos (imagen), `DAC-44k` + RVQ Transformer bidireccional jerárquico + flow rectificado condicional (audio), `DCVC-UF HT-L` + refinador temporal (vídeo) |
| Parámetros totales | Imagen: 17,74 M; audio: 23,18 M (prior) + 8,00 M (flow); vídeo: 120,54 M |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica; no disponible |
| Tipos de cuantización | FP32, FP16, INT8 dynamic e INT8 static (48/48 artefactos ONNX verificados) |
| Idiomas soportados | No disponible (sin capacidades de lenguaje natural) |
| Licencia | MIT (tags de la model card; el README menciona también Apache-2.0 para una parte, dato contradictorio) |
| Formato de pesos | ONNX (FP32/FP16/INT8), WebGPU y CoreML; checkpoints `.pt` de PyTorch (`omni_image_v5_pulse/`, `omni_audio_v7_prior.pt`, `omni_audio_v7_flow.pt`, `omni_video_dcvc_uf.pt`, `omni_video_v5_refiner.pt`) |

## Arquitectura y entrenamiento

**Imagen (`OmniImage-V5.4`)**: encoder, modelo de entropía y decoder de 17,74 M parámetros entrenados de extremo a extremo con el optimizador SOAP (MIT, `weight_decay=0.0`) sobre 9.966 imágenes nativas de >=768 px de dominio abierto. La guía offline combina `ColorVideoVDP` (ppd=24), seguimiento ocular `DeepGazeIII`, sorpresa de peor parche con `DINOv2-S/14` a 518 px, recortes perceptivos locales de 128×128, `DinoDiscriminator` sin escalado y bloqueo cruzado de color/contraste RGB. El autor indica explícitamente cero detectores de caras u OCR y cero VLM en tiempo de ejecución.

**Audio (`OmniAudio-V7`)**: `DAC-44k` con RVQ variable-rate adaptativo Mid/Side, enmascaramiento psicoacústico Bark de 4–16 kHz, un transformer RVQ bidireccional jerárquico de 8 pasadas (`BiHierAudioPriorV7`, 23,18 M parámetros) y rANS vectorizado en Rust con deriva cero. Se acompaña de un flow condicional estéreo conjunto a 48 kHz en 2 pasos rectificados (`OmniStereoFlowV7`, 8,00 M parámetros, cruce coseno 0–6 kHz y puerta de energía Mid/Side por canal).

**Vídeo (`OmniVideo-V5.3`)**: 120,54 M parámetros de `DCVC-UF HT-L` (CVPR 2026, Microsoft) afinados de extremo a extremo con unrolling de dos chunks (`Chunk 0 → feature_adaptor_m → Chunk 1`) para mitigar la hinchazón multi-chunk, más el refinador `TemporalStaticLockRefinerV5.2`, keyframes de `OmniImage-V5.4` y pistas estéreo 48 kHz de `OmniAudio-V7`.

## Capacidades

- Compresión de imagen extremo a extremo con modelo de entropía neuronal y rANS.
- Compresión de audio estéreo a 48 kHz con tasa variable (media de 9,64 kbps en música estéreo; 7,01 kbps en la auditoría de 708 pistas).
- Compresión de vídeo 1080p con refinador temporal y unrolling de chunks.
- Exportación multirruntine: ONNX, WebGPU y CoreML con paridad SHA-256 verificada.
- Entropía vectorizada en Rust (rANS) para decodificación rápida.
- Manejo de caracteres CJK y recibos en imagen según el informe de auditoría (120 casos zero-shot).
- No dispone de generación de texto, tool calling, razonamiento o comprensión de lenguaje natural: es exclusivamente un códec neuronal de medios.

## Casos de uso

- Archivado de imágenes web de alta resolución: reducir el peso de librerías de fotos >=768 px usando `OmniImage-V5.4` con cuantización FP16/INT8 en ONNX, manteniendo métricas perceptuales verificadas con TOPIQ y VDP.
- CDN y optimización de imágenes en producción: integrar el export ONNX INT8 en un microservicio de transcodificación para servir `.omni` y decodificar en cliente vía WebGPU.
- Codificación de música y podcast a bitrate bajo: usar `OmniAudio-V7` a 9,64 kbps medios para streaming con ancho de banda restringido, aprovechando la tasa variable.
- Restauración de estéreo en audio mono o degradado: emplear `OmniStereoFlowV7` para reconstruir imagen estéreo 48 kHz con cruce espectral controlado.
- Distribución de vídeo 1080p con presupuesto de bits limitado: codificar con `omni_video_dcvc_uf.pt` + `omni_video_v5_refiner.pt` para reducir ~21 % de BD-Rate frente a referencia stock en TOPIQ.
- Captura y compresión en dispositivos Apple: despliegue con los artefactos CoreML exportados para codificación local sin nube.
- Conservación documental: uso en escaneos de recibos y documentos CJK, apoyado en el informe de 120 casos zero-shot con 9,25/10 de JOD.
- Evaluación de calidad perceptual en pipeline de control: usar los artefactos VDP/TOPIQ junto con los checkpoints para validar compresión internamente antes de desplegar.

## Benchmarks y rendimiento

| Métrica | Resultado reportado por el autor | Referencia |
|---|---|---|
| BD-Rate imagen (TOPIQ-FR-PIPAL, no visto) | -5,14 % | Stock MIT |
| BD-Rate vídeo 1080p (TOPIQ-FR-PIPAL, no visto) | -21,39 % | Stock Microsoft |
| BD-Rate vídeo 1080p 30 fps (ColorVideoVDP) | -22,85 % | Stock Microsoft |
| BD-Rate `MinPausedPSNR` vídeo | -8,09 % | Stock Microsoft |
| Calidad audio (Meta Audiobox Aesthetics PQ) | 7,236 | 7,220 con DAC crudo |
| Bitrate audio estéreo medio | 9,64 kbps | 15,75 kbps DAC crudo |
| Correlación estéreo (auditoría 708 pistas) | 0,985 | no disponible |
| MUSHRA (auditoría 708 pistas) | 90,63 / 100 | no disponible |
| PSNR vídeo auditoría (149 clips HD) | 33,54 dB | no disponible |
| Tasa Turing imagen (22/40) | 55,0 %, p=0,318 | no significativo |
| Tasa Turing audio (12/20) | 60 %, p=0,252 | no significativo |
| Tasa Turing vídeo (4/8) | 50,0 %, p=0,637 | no significativo |

Advertencia: todos los datos proceden del propio autor y no se han verificado externamente; el repositorio no tiene descargas ni validación de terceros.

## Requisitos de hardware

- VRAM de audio: el autor reporta 1,87 GiB de pico con recorte solapado (overlap-chunking) para `OmniAudio-V7`.
- VRAM de vídeo: no disponible explícitamente; 120,54 M parámetros en FP32 ≈ 480 MB de pesos, más estado de chunks, por lo que cabe en GPU de consumo modernas (RTX 4090, RTX 3090) con margen.
- VRAM de imagen: 17,74 M parámetros ≈ 71 MB en FP32, trivial en cualquier GPU de consumo.
- GPU recomendadas para lotes de producción: A100/H100 para codificación en paralelo, RTX 4090/L40S para flujos individuales.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/CoreML), WebGPU en navegador, CoreML en Apple Silicon, y Rust rANS para la capa de entropía.
- Latencia y throughput: no disponibles; solo se indica el pico de VRAM en audio (1,87 GiB).

## Comparativa con modelos similares

| Modelo | Dominio | Parámetros | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| OmniCodec v1.0.0 | Imagen, audio, vídeo | 17,74 M / 31,18 M / 120,54 M | MIT | No aplica | HF (93,1 GB, 0 descargas) |
| DCVC-FM / DCVC-UF (Microsoft) | Vídeo | No disponible (referencia stock) | No disponible | No aplica | Código y pesos públicos del artículo |
| DAC-44k (Descript) | Audio | No disponible | MIT | No aplica | Weights públicos en HF/GitHub |
| AVIF / HEVC (no neuronales) | Imagen/vídeo | No aplica | ESTÁNDAR OSS | No aplica | Universal |

OmniCodec se posiciona como refinamiento extremo a extremo de DCVC (vídeo), DAC (audio) y un códec imagen propio basado en PULSE, con licencias permisivas, frente a estándares propietarios y codecs neuronales de investigación que no publican pesos. La comparación cuantitativa directa se limita a las referencias "stock" mencionadas por el autor; no hay tablas contra JXL, AVIF o VVC en la información disponible.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor; no hay revisión independiente ni descargas verificables (0 descargas, 1 like).
- Los tests Turing ciegos no son estadísticamente significativos (p = 0,318 / 0,252 / 0,637), por lo que la "indistinguibilidad perceptual" está reportada pero no demostrada a esos tamaños de muestra.
- Licencia ambigua en el README: MIT en un punto y "MIT / Apache-2.0" en otro; confirmar antes de uso comercial.
- Repositorio de 93,1 GB: coste de almacenamiento y ancho de banda considerable para descentralizar.
- Dependencias técnicas densas (SOAP, DINOv2-S/14, ColorVideoVDP, DeepGazeIII): el proceso de reentrenamiento o reproducción de benchmarks exige un stack específico.
- El formato propietario `.omni` requiere su runtime; no es decodificable por navegadores o reproductores estándar sin integración.
- Riesgo de sobreajuste a los datasets y métricas del autor; la generalización a otros idiomas y dominios visuales solo está reportada para 120 casos CJK y recibos.
- Sin soporte de capacidades generativas: no puede usarse como modelo de lenguaje ni en tareas de razonamiento, tool calling o agentes.
- Sin capacidades de texto natural ni idiomas definidos en la ficha; no se declara idioma soportado.

## Enlaces

- Hugging Face: https://huggingface.co/evan1liu/omnicodec-weights
- Web oficial: https://omnicodec.org
- Studio: https://omnicodec.org/studio
- Evaluación: https://omnicodec.org/eval
- Repositorio de código: https://github.com/evan1liu/omnicodec
