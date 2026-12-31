# malaiwah/chatterbox-FLARE

## Resumen

chatterbox-FLARE es un paquete de núcleos de ejecución ("cores") firmados para el runtime Hyperflare que sirven el modelo de síntesis de voz `ResembleAI/chatterbox` (MIT) con clonación de voz zero-shot a 24 kHz. Lo publica el usuario `malaiwah` en Hugging Face y está empaquetado para GPUs NVIDIA Blackwell de arquitectura SM120, con dos ramas: `gb202`, en BF16, y `gb202-compact`, en MXFP8 con bloques escalados (`b12x`). El repo ocupa 2,7 GB y se distribuye con la librería `flare` sobre el binario oficial `NVIDIA/hyperflare-inference`.

El problema que resuelve es el de servir Chatterbox con baja latencia y memoria predecible: cada core ejecuta siete grafos CUDA sin sincronización con el host (`init`, `restore`, `snapshot`, `resume`, `audio_encode`, `prefill_256` y `decode_1`), evitando el cuello de botella Python y eliminando cuFFT del camino crítico. Expone una API compatible con OpenAI (`POST /v1/audio/speech` y `POST /v1/audio/voices`) con controles por petición de `exaggeration` (intensidad emocional, 0.0–2.0) y `cfg_weight` (0.0–2.0).

Es relevante porque muestra una vía de despliegue de TTS con clonación de voz en producción sobre RTX 5090 y RTX PRO 6000: la rama compacta ocupa 2,16 GiB de VRAM en pico, dejando más de 28 GiB libres en una tarjeta de 32 GB, y la rama BF16 se queda en 2,75 GiB. No es un modelo entrenado desde cero, sino un formato de pesos y runtime derivado de Chatterbox.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS zero-shot basado en Chatterbox: generador de tokens de habla `T3` (Llama-3 de 30 capas, 0,5B, con Perceiver de 32 queries), decodificador flow-matching `S3Gen` (`CausalMaskedDiffWithXvec`, 10 pasos coseno) y vocoder `HiFTGenerator`; encoders `VoiceEncoder` (LSTM FP32 de 3 capas), `CAMPPlus` (x-vector) y `S3TokenizerV2` a 25 Hz |
| Parametros totales | no disponible (el core `T3` se documenta como 0,5B; el total del pipeline no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio en streaming por chunks de 8 tokens de habla = 320 ms = 7.680 muestras PCM) |
| Tipos de cuantizacion | BF16 + FP32 (rama `gb202`); MXFP8 blockscaled + FP32 en encoders y vocoder (rama `gb202-compact`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | cores firmados para el runtime `flare` (Hyperflare); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El pipeline replica el de `ResembleAI/chatterbox` (commit `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18`) reorganizado en grafos CUDA capturados. La fase `AUDIO_ENCODE` incluye un remuestreador polifásico en GPU de 24 kHz a 16 kHz, el `VoiceEncoder` LSTM en FP32, el tokenizador `S3TokenizerV2` a 25 Hz, el encoder de hablante `CAMPPlus` en FP32, la preproyección Perceiver de 32 queries del `T3` y un selector de voz integrado con `conds.pt`. Después, un generador `T3` de 30 capas y 0,5B en modo emparejado `[cond, uncond]` produce tokens de habla en chunks de 8 (320 ms de audio, 7.680 muestras PCM en régimen estacionario por replay de `DECODE`). Finalmente, `S3Gen` decodifica con flow-matching de 10 pasos coseno y el vocoder `HiFTGenerator` en FP32 reconstruye la forma de onda con una caché de streaming de solapamiento y suma (overlap-add) de Hamming de 8 tramas mel.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Las innovaciones técnicas del paquete son de despliegue, no de entrenamiento: grafos CUDA sin sincronización con el host, ausencia de cuFFT, cuantización MXFP8 por bloques en `T3`, `S3TokenizerV2` y el flujo de `S3Gen`, y firma criptográfica del publicador (`malaiwah`, clave `a27fb5f0ad61e2016e0ff4d78c4952ceaae655a77a950c1f6cf7de50e257a2f1`). Las dos ramas se ejecutan sobre el binario `flare` `457614a1` de `NVIDIA/hyperflare-inference`.

## Capacidades

- Síntesis de voz zero-shot a 24.000 Hz con clonación de hablante a partir de una muestra WAV de 3–10 s registrada vía `POST /v1/audio/voices`.
- Control expresivo por petición mediante `core_parameters`: `exaggeration` (0,0–2,0) para intensidad emocional y `cfg_weight` (0,0–2,0) para el peso de classifier-free guidance.
- Streaming y modo bufferizado: generación incremental por chunks de 320 ms con caché de overlap-add.
- Selector de voz integrada con `conds.pt` para la voz por defecto, además de voces clonadas.
- API compatible con OpenAI (`/v1/audio/speech`, `/v1/audio/voices`), con `response_format` configurable (por ejemplo `wav`).
- Ejecución sin Python en el camino de inferencia: siete grafos CUDA capturados por core.
- No se documentan capacidades multilingües, tool calling, razonamiento ni visión; el pipeline es exclusivamente text-to-speech.

## Casos de uso

- Atención al cliente automatizada: el modelo sintetiza respuestas en streaming por chunks de 320 ms con una voz clonada registrada una sola vez, lo que permite reproducir audio antes de completar la frase y mantener una latencia percibida baja en conversaciones multi-turno.
- Audiolibros y locución con control emocional: ajustando `exaggeration` entre 0,5 y 1,1 por segmento se puede modular la intensidad de la lectura sin cambiar de voz ni reentrenar, y el modo bufferizado produce WAV completos listos para publicación.
- Doblaje y personalización de voz: con una muestra de 3–10 s del hablante original se genera la pista en 24 kHz; la rama `gb202-compact` ocupa 2,16 GiB, por lo que puede convivir con otros servicios en una RTX 5090.
- Integración como sustituto de la API de TTS de OpenAI: el endpoint `/v1/audio/speech` acepta el mismo esquema JSON, así que se puede cambiar la URL base en clientes existentes y añadir `core_parameters` para el control expresivo.
- Sistemas de accesibilidad y lectura de texto: generación de avisos y notificaciones habladas en aplicaciones con presupuesto de GPU reducido, dado que el core cabe holgadamente en una tarjeta consumer de 32 GB.
- Evaluación y benchmarking reproducible de TTS: el repo incluye comparativas medidas contra `ChatterboxTTS.from_local(..., device="cuda")` sobre la misma GPU y los mismos prompts, lo que permite validar inteligibilidad con ASR (`openai/whisper-large-v3-turbo`) y similitud de hablante con WeSpeaker antes de adoptarlo.
- Servicio multi-cliente con voz por usuario: el registro de voces vía `/v1/audio/voices` y el `voice` por petición permiten asignar una identidad de voz distinta a cada usuario manteniendo un único proceso `flare run`.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando frente a la implementación oficial `ChatterboxTTS` en la misma GPU (RTX PRO 6000, SM120) con el mismo WAV de referencia, textos y parámetros `(exaggeration, cfg_weight)`:

| Escenario | Duración de audio (BF16) | `ChatterboxTTS` oficial | Flare `gb202` (BF16) | Flare `gb202-compact` (MXFP8) | Similitud WeSpeaker BF16 / MXFP8 |
|---|---:|---:|---:|---:|---:|
| Voz por defecto `conds.pt` (`exag=0.5`, `cfg=0.5`) | 5,32 s | 1,87 s | 2,21 s (RTF 2,41x) | 2,06 s (RTF 2,35x) | 0,8731 / 0,8647 |
| Voz por defecto `conds.pt` (`exag=1.1`, `cfg=0.4`) | 3,56 s | 0,88 s | 1,57 s (RTF 2,27x) | 1,68 s (RTF 2,46x) | 0,8423 / 0,8422 |
| Clonación zero-shot (`exag=0.5`, `cfg=0.5`) | 5,32 s | 2,29 s | 2,21 s (RTF 2,41x) | 2,05 s (RTF 2,38x) | 0,9165 / 0,8990 |
| Clonación zero-shot (`exag=1.0`, `cfg=0.35`) | 6,24 s | 1,51 s | 2,60 s (RTF 2,40x) | 2,18 s (RTF 2,50x) | 0,8590 / 0,8470 |

Verificación de inteligibilidad de ida y vuelta con `openai/whisper-large-v3-turbo`:

| Escenario | Texto de entrada | `ChatterboxTTS` -> ASR | Flare `gb202` -> ASR | Flare `gb202-compact` -> ASR |
|---|---|---|---|---|
| `default_neutral` | Hyperflare runs Resemble Chatterbox zero shot voice cloning inside captured CUDA graphs. | HyperFlare runs, Resimble Chatterbox, Zero Shot Voice Cloning inside Captured CudaGraphs. | HyperFlare runs, resemble Chatterbox Zero-Shot voice cloning inside captured CUDA graphs. | HyperFlare runs, resemble Chatterbox Zero-Shot voice cloning inside captured CUDA graphs. |
| `default_expressive` | Wait a second, did that entire twenty four kilohertz audio stream render without Python? | Transcripción parcial en la model card | Transcripción parcial en la model card | Transcripción parcial en la model card |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto: no aplican a un modelo de TTS. La model card no incluye métricas objetivas de calidad de audio (MOS, WER completo de la tabla anterior) en la información disponible.

## Requisitos de hardware

- VRAM pico documentada: 2,16 GiB (`2216 MiB`) para `gb202-compact` en MXFP8 y 2,75 GiB (`2820 MiB`) para `gb202` en BF16, ambas incluyendo el modelo cargado en reposo.
- Tamaño en disco de los cores: 0,95 GiB (`gb202-compact`) y 1,57 GiB (`gb202`), dentro de un repo de 2,7 GB.
- GPUs objetivo: NVIDIA RTX 5090 (32 GB, SM120) para `gb202-compact` y NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) para `gb202`. Ambas ramas requieren arquitectura SM120; no se documenta compatibilidad con GPU anteriores.
- En la RTX 5090 con la rama compacta quedan más de 28 GiB libres de VRAM.
- Despliegue: binario oficial `flare` de `NVIDIA/hyperflare-inference` (`flare trust add`, descarga con `hf download --revision` y `flare run ./chatterbox-mxfp8 --gpus 0 --port 8000`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los tiempos de la tabla anterior implican entre 1,57 s y 2,60 s por segmento de 3,56 a 6,24 s de audio, con RTF efectivo declarado entre 2,27x y 2,50x en los grafos capturados. No se publican cifras de concurrencia ni de throughput agregado.

## Comparativa con modelos similares

| Aspecto | chatterbox-FLARE (`gb202-compact`) | `ChatterboxTTS` oficial (ResembleAI/chatterbox) | Notas |
|---|---|---|---|
| Tipo | Cores firmados para runtime `flare` (Hyperflare) | Implementación de referencia en PyTorch | Mismo modelo base y mismos pesos conceptuales |
| Precision de pesos | MXFP8 por bloques + FP32 en encoders y vocoder | BF16 en GPU CUDA (según la comparativa de la model card) | La rama `gb202` usa BF16 + FP32 |
| VRAM pico | 2,16 GiB | no disponible | Medido en RTX PRO 6000 / RTX 5090 según rama |
| Audio de salida | 24.000 Hz | 24.000 Hz | — |
| Control expresivo | `exaggeration` y `cfg_weight` por petición vía `core_parameters` | Parámetros `exaggeration` y `cfg_weight` en la API de Python | — |
| Similitud de hablante (WeSpeaker) | 0,8990 (clonación, `exag=0.5`) | Referencia frente a la cual se mide | 0,8647–0,9165 en las cuatro filas |
| Licencia | MIT | MIT | — |
| Plataforma | NVIDIA Blackwell SM120, binario `flare` | GPU CUDA con Python | No se documentan alternativas CPU ni AMD |

No se dispone de comparativa con otros modelos de TTS zero-shot (por ejemplo, variantes de código cerrado o modelos multilingües) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está restringido a GPU NVIDIA Blackwell SM120 y al runtime `flare` con el binario `457614a1`; no se documenta ejecución en CPU, en arquitecturas anteriores o en otros runtimes.
- Los grafos capturados y la cuantización MXFP8 introducen diferencias numéricas frente a la implementación oficial: la similitud WeSpeaker cae hasta 0,8647 en la rama compacta frente a 0,8731 en BF16 en el escenario neutro, y la transcripción ASR del texto de prueba no es completamente literal en ninguno de los dos casos.
- La model card solo publica la tabla ASR de ida y vuelta de forma parcial; no hay MOS, WER agregado ni evaluación multilingüe.
- No se especifican idiomas soportados en los metadatos de Hugging Face ni en la model card; la evaluación se limita a inglés.
- Riesgo de alucinación y artefactos típicos de TTS: la clonación con muestras cortas (3–10 s) puede derivar en pronunciación inestable o prosodia incorrecta, especialmente con `exaggeration` alto.
- La clonación de voz plantea implicaciones legales y éticas: la licencia MIT del modelo no cubre la obtención de consentimiento del hablante ni las obligaciones de etiquetado de contenido sintético en cada jurisdicción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un historial de publicación muy reciente (creado y actualizado el 2026-12-31), por lo que no hay evidencia comunitaria de producción.
- La verificación de confianza depende de la clave del publicador `malaiwah`; es obligatorio ejecutar `flare trust add` con el `publisher.json` antes de servir, y cualquier uso en producción debería auditar la firma y el origen del binario.
- Es un artefacto de despliegue, no un modelo nuevo: cualquier mejora o limitación de calidad de Chatterbox se hereda sin cambios.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/malaiwah/chatterbox-FLARE
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Runtime Hyperflare (NVIDIA): https://huggingface.co/NVIDIA/hyperflare-inference (referenciado en la model card)
- Clave del publicador: https://huggingface.co/malaiwah/chatterbox-FLARE/raw/gb202/publisher.json
- Modelo de ASR usado en la verificación: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
