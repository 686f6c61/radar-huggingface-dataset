# malaiwah/MiniCPM-o-5_5-FLARE

## Resumen

MiniCPM-o-5_5-FLARE es un paquete de "runtime cores" preparado por el usuario malaiwah a partir del checkpoint BF16 original de openbmb/MiniCPM-o-5_5, un modelo omnicanal (*any-to-any*) de la familia MiniCPM-o de OpenBMB que combina un backbone de texto híbrido Gated-DeltaNet + MoE de 35B parámetros totales con 3B activos, una torre de visión MiniCPM-V 4.7 con visión por recortes (*sliced-canvas*) y un codificador de audio Whisper-medium. El objetivo de esta variante no es entrenar un modelo nuevo, sino empaquetar el checkpoint en núcleos ejecutables directamente sobre el binario `flare` de NVIDIA Hyperflare sin necesidad de compilar un fork.

La relevancia de esta ficha radica en que documenta las capacidades operativas del ensamblaje: ramas de precisión BF16 y MXFP8+NVFP4, presets de visión balanceada (16x), OCR denso (4x) y vídeo de alta tasa (5,0 fps), un núcleo de voz con clonación zero-shot a 24 kHz y un runtime WebSocket `/v1/realtime` full-duplex con latencia objetivo de 1 s. Todo ello bajo licencia Apache 2.0 y con pesos en `safetensors` optimizados para GPU SM120 (RTX 5090, RTX PRO 6000).

Las cifras de VRAM en vivo oscilan entre 24,12 GiB en la variante compacta y 73,49 GiB en la variante BF16 con KV de 256K, lo que condiciona su despliegue a GPUs de 32 GB o 96 GB respectivamente. El repositorio ocupa 96,5 GB y, en el momento de la consulta, no registra descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated-DeltaNet + MoE (backbone de texto 35B-A3B); torre de visión ViT 27 capas con `vit_merger` y `resampler`; codificador de audio Whisper-medium; decodificador TTS 24 kHz |
| Parametros totales | 35B (backbone de texto, segun la model card) |
| Parametros activos | 3B (backbone MoE, segun la model card) |
| Longitud de contexto | No disponible de forma explícita; las configuraciones de KV mostradas cubren 1K, 4K, 16K y 256K tokens |
| Tipos de cuantizacion | BF16; MXFP8 + NVFP4 (ramas `gb202-compact*`); torres de audio y visión permanecen en BF16 lossless en todas las ramas ómnicas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (núcleos de runtime `flare`, con `publisher.json` y despliegues `gb202-tp1/rank-0/*`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o-5_5 emplea un backbone de texto híbrido Gated-DeltaNet + MoE de 35B parámetros totales y 3B activos por token, al que se acoplan dos torres perceptuales: una torre de visión MiniCPM-V 4.7 con diseño *sliced-canvas* (27 capas ViT, `vit_merger` y `resampler`, con `spatial_merge_size` configurable a 4 o 2) y un codificador de audio Whisper-medium en GPU que expone transcripción (`/v1/audio/transcriptions`), traducción (`/v1/audio/translations`) y condicionamiento directo mediante soft-tokens `input_audio` a 10 Hz y 2.048 dimensiones desde la capa 0.

Esta variante FLARE no introduce entrenamiento adicional: se genera con la herramienta Ignition a partir del checkpoint BF16 original (`b2edea784972888c43d42ce5c76d97ea5814d4b9`) y se empaqueta en núcleos de runtime listos para el binario oficial de Hyperflare (`>= 457614a1`). Los presets de visión modifican el *downsample* y el número máximo de recortes: 16x con 64 tokens por vista 448×448 (hasta 640) para uso general, 4x con 256 tokens por vista (hasta 2.560) para OCR denso, y 16x con `max_slice_nums=1` para vídeo a 5,0 fps con 64 tokens por fotograma. El núcleo de voz aísla un modelo de clonación zero-shot a 24 kHz (`gb202-speech`, 5,95 GiB). No se detallan cifras de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento sobre el backbone MoE 35B-A3B.
- Comprensión de imagen con dos presets de resolución: equilibrado (64 tokens/vista) y OCR denso (256 tokens/vista, hasta 2.560 tokens por imagen).
- Comprensión y procesado de vídeo nativo mediante `video_url` sobre MP4, a 2,0 fps (hasta 64 fotogramas) o 5,0 fps (hasta 64 fotogramas).
- Entrada de audio: transcripción y traducción con Whisper-medium, y condicionamiento por soft-tokens `input_audio` con expansión de WAV en `/v1/chat/completions` y `/v1/responses`.
- Salida de voz: TTS con clonación zero-shot a 24 kHz (`/v1/audio/voices`, `/v1/audio/speech`, `/v1/audio/mimick`).
- Modo full-duplex en tiempo real mediante WebSocket `/v1/realtime` (`map.realtime`) con TDM de 1 s.
- Soporte de tool calling en streaming con parser `XML_FUNCTION_ELEMENTS` y gramática `strict: true`.
- Capacidad multimodal cualquier-a-cualquier (*any-to-any*), incluyendo combinaciones de texto, imagen, vídeo, audio y voz.

## Casos de uso

- Atención al cliente multimodal en tiempo real: el runtime `/v1/realtime` full-duplex con TDM de 1 s permite mantener conversaciones de voz con el usuario mientras el modelo recibe simultáneamente la imagen que este comparte, combinando el núcleo de voz `gb202-speech` con la rama ómnica en una RTX 5090 de 32 GB (`31,54 GiB` combinados).
- Digitalización de documentos y OCR denso: la rama `gb202-compact-vision4x` procesa cada imagen hasta 2.560 tokens con 256 tokens por vista de 448×448, lo que resulta adecuado para extraer texto de facturas, formularios e interfaces de usuario con tipografía pequeña en una GPU de 32 GB.
- Análisis de vídeo de vigilancia o de reuniones: la rama `gb202-fast-video` a 5,0 fps con `max_slice_nums=1` permite procesar hasta 64 fotogramas con solo 64 tokens por fotograma, manteniendo el coste de contexto acotado para detección de eventos en streaming.
- Agentes con function calling en producción: el soporte de `XML_FUNCTION_ELEMENTS` con gramática `strict: true` posibilita integrar el modelo en pipelines donde debe emitir llamadas a herramientas con esquema fijo, por ejemplo para orquestar APIs de reserva o de consulta de estado.
- Asistentes de accesibilidad con entrada y salida de voz: la combinación de transcripción Whisper-medium, TTS con clonación zero-shot a 24 kHz y salida de voz permite construir asistentes en los que el usuario mantiene su propia voz sintetizada.
- Generación de contenido con audio y vídeo: el pipeline `any-to-any` admite alimentar un MP4 con `video_url` y un WAV con `input_audio` y producir una respuesta en texto o voz, útil para resúmenes automáticos de grabaciones.
- Evaluación de calidad de OCR sobre documentos en un 96 GB RTX PRO 6000: la rama `gb202-vision4x` en BF16 mantiene toda la torre de visión en precisión completa y soporta KV de 16K, lo que permite lotes grandes de documentos sin cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las únicas métricas de rendimiento publicadas en la model card son medidas de VRAM en vivo y de tamaño almacenado por rama, resumidas en la siguiente tabla:

| Rama | Precision | Preset de vision | Tamano almacenado | VRAM en vivo (`gb202-tp1`) |
|---|---|---|---|---|
| `gb202` | BF16 | 16x | 67,61 GiB | 73,49 GiB (KV 256K) |
| `gb202-compact` | MXFP8 + NVFP4 | 16x | 23,42 GiB | 26,31 GiB (KV 4K) |
| `gb202-vision4x` | BF16 | 4x | 67,61 GiB | 68,43 GiB (KV 16K) |
| `gb202-compact-vision4x` | MXFP8 + NVFP4 | 4x | 23,43 GiB | 24,12 GiB (KV 4K) |
| `gb202-fast-video` | BF16 | 16x, `max_slice_nums=1` | 67,61 GiB | 68,58 GiB (KV 16K) |
| `gb202-compact-fast-video` | MXFP8 + NVFP4 | 16x, `max_slice_nums=1` | 23,42 GiB | 24,27 GiB (KV 4K) |
| `gb202-speech` | BF16 | no aplica | 5,95 GiB | 5,95 GiB (KV 1K) |

## Requisitos de hardware

- VRAM estimada: entre 24,12 GiB y 73,49 GiB según rama y configuración de KV (tabla anterior). La rama de voz aislada requiere 5,95 GiB.
- GPUs objetivo SM120 (Blackwell): RTX PRO 6000 de 96 GB para las ramas BF16 y RTX 5090 de 32 GB para las ramas `gb202-compact*`.
- La rama `gb202-speech` cabe en GPUs de 16 GB, 32 GB o 96 GB SM120.
- Despliegue: binario oficial `flare` de `NVIDIA/hyperflare-inference` (`>= 457614a1`), sin build de fork. Existe un recetario publicado en `local-inference-lab/hyperflare-blackwell-recipes` (PR #922) que incluye un informe de benchmark de seis motores en SM120.
- Requiere GPU SM120: no se documenta soporte para GPUs consumer de generaciones anteriores (por ejemplo, RTX 4090) ni para CPU.
- Latencia y throughput: no se publican cifras de tokens por segundo; el único dato de latencia objetivo es el TDM de 1 s del modo full-duplex `/v1/realtime`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-FLARE (esta variante) | 35B totales, 3B activos (backbone) | KV configurable hasta 256K | Texto, imagen, vídeo, audio, voz | Apache 2.0 | Hugging Face, runtime `flare` SM120 |
| openbmb/MiniCPM-o-5_5 (base) | 35B totales, 3B activos | No disponible | Texto, imagen, vídeo, audio, voz | No disponible en la informacion | Hugging Face |
| malaiwah/MiniCPM5-15B-A2.5B-FLARE | 15B totales, 2,5B activos | No disponible | Texto (MoE) | No disponible en la informacion | Hugging Face (núcleo companion) |
| malaiwah/Qwen3-ASR-1.7B-FLARE | 1,7B | No disponible | Audio (ASR) | No disponible en la informacion | Hugging Face (núcleo companion) |

Los modelos comparables identificados en esta misma familia son los núcleos companion del mismo autor y el checkpoint base de OpenBMB. No hay datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras); el autor solo documenta medidas de VRAM y tamaño de pesos.
- Los núcleos están preparados específicamente para GPUs SM120 y para el binario `flare`; no hay evidencia de compatibilidad con otras arquitecturas de GPU ni con runtimes alternativos.
- Las ramas `gb202-compact*` cuantizan el backbone a MXFP8 + NVFP4, lo que introduce pérdida de precisión frente a BF16 en el resto de la arquitectura; las torres de audio y visión permanecen en BF16 en todas las ramas.
- El modo de vídeo a 5,0 fps utiliza `max_slice_nums=1`, es decir, una sola vista por fotograma: no proporciona detalle espacial fino de escenas complejas.
- La model card no detalla sesgos, idiomas soportados ni comportamiento ante alucinación; están marcados como no disponibles en este documento.
- La licencia declarada es Apache 2.0, pero la propia model card no incluye las condiciones textuales ni restricciones adicionales; conviene verificar la licencia del modelo base `openbmb/MiniCPM-o-5_5` antes de uso comercial.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, y fue creado el 29 de diciembre de 2026: el ecosistema de pruebas es reducido.
- La etiqueta `region: us` y las dependencias de pull requests abiertos (recetas de Blackwell, recetas de audio) indican que parte del soporte de despliegue aún no está consolidado.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/malaiwah/MiniCPM-o-5_5-FLARE)
- [Modelo base openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- [NVIDIA/hyperflare-inference (repositorio)](https://github.com/NVIDIA/hyperflare-inference)
- [PR #1648 de hyperflare-inference (fusionado)](https://github.com/NVIDIA/hyperflare-inference/pull/1648)
- [PR #1652 de hyperflare-inference (fusionado)](https://github.com/NVIDIA/hyperflare-inference/pull/1652)
- [PR #922 de hyperflare-blackwell-recipes](https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/922)
- [PR #2 de hyperflare-audio-recipes](https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/2)
- [PR #3 de hyperflare-audio-recipes](https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/3)
- [PR #4 de hyperflare-audio-recipes](https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/4)
- [Núcleo companion malaiwah/MiniCPM5-15B-A2.5B-FLARE](https://huggingface.co/malaiwah/MiniCPM5-15B-A2.5B-FLARE)
- [Núcleo companion malaiwah/moshiko-pytorch-bf16-FLARE](https://huggingface.co/malaiwah/moshiko-pytorch-bf16-FLARE)
- [Núcleo companion malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE](https://huggingface.co/malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE)
- [Núcleo companion malaiwah/Qwen3-ASR-1.7B-FLARE](https://huggingface.co/malaiwah/Qwen3-ASR-1.7B-FLARE)
