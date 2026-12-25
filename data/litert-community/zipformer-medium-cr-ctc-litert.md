# litert-community/Zipformer-medium-CR-CTC-LiteRT

## Resumen

Zipformer-medium-CR-CTC-LiteRT es la conversión a LiteRT (GPU) del checkpoint medio CR-CTC de la receta oficial de LibriSpeech en k2/icefall, desarrollado originalmente por Zengwei y empaquetado por la comunidad litert-community para su ejecución íntegra en el acelerador GPU de LiteRT (`CompiledModel`, ML Drift). Resuelve un problema muy concreto: llevar un reconocedor de voz en inglés de 64 M de parámetros al dispositivo (Android, Raspberry Pi o navegador) sin ninguna capa de respaldo en CPU y sin operaciones FFT dentro del grafo.

El modelo procesa ventanas fijas de 16 s de audio PCM mono a 16 kHz, precalcula las características de entrada como kaldi-fbank de 80 bins en el host y aplica el encoder Zipformer2 de 6 stacks junto con una cabeza CTC lineal en un único grafo compatible con GPU. Incluye también las variantes small (23 M) y large (148 M) con firmas de entrada/salida idénticas, de modo que son intercambiables sin modificar la aplicación.

Su relevancia actual radica en la latencia declarada en dispositivo: 14–41 ms p50 en WebGPU sobre Chromium en un M4 Max (según variante) y 606–1055 ms p50 en Raspberry Pi 5 con CPU/XNNPACK a 4 hilos, con licencia Apache 2.0 y tamaño de repositorio de 0,5 GB. Es una referencia práctica para ASR embebido en producción y para evaluar la compatibilidad GPU de LiteRT en el framework `litert`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (k2/icefall), encoder convolucional con 6 stacks y atención lineal, seguido de cabeza CTC lineal |
| Parametros totales | 64 M (variante medium); variantes incluidas: small 23 M y large 148 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Ventana fija de 16 s de audio (entrada fbank `[1, 1600, 80]`); salida CTC de 398 frames a 25 Hz |
| Tipos de cuantizacion | Pesos en fp16 (`zipformer_ctc_fp16.tflite`, `zipformer_ctc_small_fp16.tflite`, `zipformer_ctc_large_fp16.tflite`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`*.tflite`), más `tokens.txt` y `bpe.model` |

## Arquitectura y entrenamiento

El encoder sigue la arquitectura Zipformer (arXiv:2310.11230) del ecosistema k2/icefall: reemplaza la atención cuadrática clásica por atención lineal con decodificación temporal por escalas, sobre 6 stacks y con downsampling que reduce la resolución temporal a lo largo de la red. La conversión a LiteRT elimina del grafo toda operación no compatible con GPU (no hay FFT interno ni fallback a CPU) y mantiene un único grafo con las entradas de máscara plegadas como sesgos aditivos de atención (`0` para frame real, `-1000` para padding) en cuatro resoluciones de frame interno: `[1, 796]`, `[1, 398]`, `[1, 199]` y `[1, 100]`. La salida son logits CTC crudos a 25 Hz con blank id 0 y vocabulario BPE de 500 tokens; el `log_softmax` se desplaza al host, lo que no afecta al argmax codicioso.

El entrenamiento corresponde al checkpoint CR-CTC medio de la receta oficial de LibriSpeech en icefall (checkpoint base con fecha 2024-10-18), con el objetivo CTC consistente/resiliente propio del recipe. Los detalles concretos del dataset, número de tokens de audio, composición y si hubo algún tipo de ajuste posterior no están disponibles en la información proporcionada. El modelo base se distribuye en la ruta `Zengwei/icefall-asr-librispeech-zipformer-medium-cr-ctc-20241018` con relación declarada `quantized` respecto de la conversión LiteRT.

## Capacidades

- Reconocimiento automático del habla en inglés (ASR) con salida de texto a partir de audio PCM mono a 16 kHz.
- Extracción de características en el host mediante `torchaudio.compliance.kaldi.fbank` (80 bins mel, `dither=0`, `snip_edges=False`, `high_freq=-400`).
- Decodificación codiciosa CTC con detokenización BPE (vocabulario de 500 tokens; blank id 0).
- Procesamiento por ventanas fijas de 16 s con padding explícito mediante máscaras aditivas.
- Ejecución completa en GPU de LiteRT sin fallback a CPU, tanto en Android (`CompiledModel` con `Accelerator.GPU`) como en navegador vía LiteRT.js con WebGPU.
- Interoperabilidad entre las variantes small, medium y large: firmas de entrada/salida idénticas.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio generation ni modo thinking; es un modelo discriminativo de ASR.

## Casos de uso

- Subtitulado en directo en Android: el modelo transcribe ventanas de 16 s completamente en la GPU de un Pixel 8a, sin dependencias de red ni de CPU, lo que permite subtitular contenido grabado o videollamadas con el móvil en modo avión.
- Dictado offline en aplicaciones móviles: al pesar 132 MB la variante medium (46 MB la small), se puede empaquetar en el APK y ofrecer dictado por voz sin enviar audio a servidores externos, reduciendo exposición de datos personales.
- Asistente de voz en Raspberry Pi 5: en un dispositivo como Pi 5 con CPU/XNNPACK y 4 hilos la variante medium transcribe una ventana de 16 s en 763 ms p50, suficiente para un asistente por turnos o para transcripción de notas de voz con latencia subsegundo.
- Transcripción en navegador: mediante LiteRT.js 2.5.3 y WebGPU en Chromium sobre Apple Silicon, la variante small alcanza 14,1 ms p50 por ventana, lo que permite transcripción casi instantánea de grabaciones cortas sin subir archivos a un backend.
- Transcripción de reuniones y archivos históricos: el modelo produce fines de palabra greedy-CTC aptos para alineación temporal, como el ejemplo de la model card con el discurso inaugural de Kennedy de 1961 a partir de la grabación de dominio público de los US National Archives.
- Pipeline de búsqueda y moderación de audio: combinado con un VAD en el host, el modelo puede alimentar un índice de transcripciones y un sistema de búsqueda sobre grabaciones ya almacenadas, ejecutándose en el mismo dispositivo de borde donde se ingieren los audios.
- Evaluación de compatibilidad de LiteRT: al estar convertido para `CompiledModel` GPU sin fallback, sirve como test unitario del runtime en dispositivos y versiones de LiteRT concretas (por ejemplo, LiteRT 2.2.0.dev20260804).

## Benchmarks y rendimiento

| Modelo | Parametros | Tamano | WER test-clean | WER test-other | Latencia p50 en dispositivo |
|---|---|---|---|---|---|
| Zipformer small CR-CTC fp16 | 23 M | 46 MB | 2,57 | 5,95 | RasPi 5 CPU 606 ms; WebGPU 14,1 ms |
| Zipformer medium CR-CTC fp16 | 64 M | 132 MB | 2,12 | 4,62 | RasPi 5 CPU 763 ms; WebGPU 25,2 ms |
| Zipformer large CR-CTC fp16 | 148 M | 298 MB | 2,03 | 4,37 | RasPi 5 CPU 1055 ms; WebGPU 41,2 ms |

Notas sobre las mediciones publicadas en la model card: los WER corresponden a decodificación CTC codiciosa; las latencias de Raspberry Pi 5 se midieron con LiteRT 2.2.0.dev20260804 en CPU/XNNPACK a 4 hilos (2026-08-31) y las de navegador con Chromium 151 en un M4 Max, LiteRT.js 2.5.3 y WebGPU (2026-08-20). En las mediciones de WebGPU el resultado difiere del de CPU, con una diferencia relativa máxima declarada de 8,1e+04 (medium), 2,7e+04 (large) y 1,1e+04 (small). No se han publicado resultados adicionales de benchmarks (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible, dado que el modelo es un ASR y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de modelo es de 46 MB (small), 132 MB (medium) y 298 MB (large) en fp16, más el overhead del runtime LiteRT/WebGPU.
- GPU compatibles: cualquier GPU con soporte de LiteRT `CompiledModel` con acelerador GPU (ML Drift), incluida la GPU móvil de un Pixel 8a donde las tres variantes se ejecutan según la model card.
- GPU de escritorio/portátil: no consta una lista concreta; las mediciones de navegador se hicieron sobre un M4 Max con WebGPU. No se reportan pruebas en RTX 4090, A100 ni H100.
- Consumer GPU / borde: cabe sin problemas en Raspberry Pi 5 (CPU/XNNPACK con 4 hilos) y en móviles Android de gama media/alta; la small de 46 MB es la opción más austera.
- Opciones de despliegue: LiteRT Interpreter (`ai_edge_litert.interpreter`) en Python, LiteRT `CompiledModel` en Android con Kotlin y LiteRT.js con WebGPU en navegador. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia estimada: medium 763 ms p50 en Pi 5 (CPU) y 25,2 ms p50 en navegador (WebGPU); small 606 ms y 14,1 ms; large 1055 ms y 41,2 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean / test-other | Latencia publicada | Licencia |
|---|---|---|---|---|---|
| Zipformer medium CR-CTC LiteRT (este) | 64 M | 16 s fijos | 2,12 / 4,62 | 763 ms (Pi 5 CPU), 25,2 ms (WebGPU) | Apache 2.0 |
| Zipformer small CR-CTC LiteRT | 23 M | 16 s fijos | 2,57 / 5,95 | 606 ms (Pi 5 CPU), 14,1 ms (WebGPU) | Apache 2.0 |
| Zipformer large CR-CTC LiteRT | 148 M | 16 s fijos | 2,03 / 4,37 | 1055 ms (Pi 5 CPU), 41,2 ms (WebGPU) | Apache 2.0 |
| Checkpoint base icefall Zipformer medium CR-CTC | 64 M | 16 s fijos | 2,12 / 4,62 | No disponible | Apache 2.0 |

La comparativa disponible se limita a las propias variantes incluidas y al checkpoint origen; no se han proporcionado datos de otros sistemas ASR externos (Whisper, Conformer, etc.) en la información disponible. La ventaja diferencial frente al checkpoint base es que este empaquetado garantiza un grafo único compatible con GPU de LiteRT, sin dependencia del stack PyTorch/k2 en el dispositivo.

## Limitaciones y advertencias

- Idioma único: solo inglés; no se reporta soporte multilingüe ni code-switching.
- Ventana fija de 16 s: los audios más largos requieren segmentación manual en el host (y padding con `log(1e-10)` para los más cortos); no hay gestión dinámica de contexto.
- Preprocesado obligatorio en el host: es necesario replicar exactamente el pipeline kaldi-fbank (`num_mel_bins=80`, `sample_frequency=16000`, `dither=0`, `snip_edges=False`, `high_freq=-400`) y construir las máscaras aditivas `[796, 398, 199, 100]` con la fórmula `valid = (fbank_frames - 7) // 2` y sus subsampling. Cualquier desviación degrada el WER.
- Entrada en rango [-1, 1] float: no debe escalarse a rango int16.
- Salida en logits CTC crudos (sin `log_softmax` en el grafo); el consumidor debe aplicar argmax, eliminar blanks y repetir colapso, y detokenizar BPE.
- Diferencia numérica entre WebGPU y CPU: la model card reporta diferencias relativas máximas grandes (hasta 8,1e+04 en medium), por lo que no cabe esperar paridad exacta entre backends en producción.
- Riesgo de alucinación: no aplica el concepto clásico de alucinación generativa, pero un ASR CTC puede producir transcripciones espurias en segmentos sin voz o con ruido; conviene validar con un VAD.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento parece limitado a LibriSpeech en inglés, con la distribución y sesgos que ello implica (dominio de lectura, acento estadounidense).
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se indican restricciones adicionales.
- Estado del objeto: es una exportación de comunidad del checkpoint de icefall, con 98 descargas y 1 like en el momento de la consulta; conviene verificar la paridad con el checkpoint original antes de certificarla para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Zipformer-medium-CR-CTC-LiteRT
- Checkpoint base: https://huggingface.co/Zengwei/icefall-asr-librispeech-zipformer-medium-cr-ctc-20241018
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- Registro edge-compat de la variante medium fp16: https://github.com/john-rocky/edge-compat/blob/main/cards/zipformer-medium-cr-ctc__zipformer_ctc_fp16/CARD.md
- Registro edge-compat de la variante large fp16: https://github.com/john-rocky/edge-compat/blob/main/cards/zipformer-medium-cr-ctc__zipformer_ctc_large_fp16/CARD.md
- Registro edge-compat de la variante small fp16: https://github.com/john-rocky/edge-compat/blob/main/cards/zipformer-medium-cr-ctc__zipformer_ctc_small_fp16/CARD.md
