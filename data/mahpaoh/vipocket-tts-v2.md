# mahpaoh/ViPocket-TTS-v2

## Resumen

ViPocket-TTS v2.1 es un modelo de sintetizacion de voz (text-to-speech) ligero, bilingue vietnamita-ingles y multi-hablante, desarrollado por el usuario mahpaoh y atribuido a HoaPham98. Su objetivo es la lectura de audiolibros y la generacion de voz en dispositivos, exportado a ONNX para inferencia rapida en CPU sin GPU. La version v2.1 corrige colisiones de IPA entre homografos vietnamitas e inglesas mediante un marcador explicito de tono nivelado (`ngang`) y anade un parche de siglas deletreadas en ingles (PDF, LLM, HTML, CSS, entre otras).

La arquitectura combina un modelo acustico Matcha-TTS condicionado por hablante (U-Net 1D con OT-CFM en 4 pasos, inyeccion de hablante en capas intermedias y prior FiLM) con un vocoder Vocos-512 afinado con GAN a 24 kHz. El checkpoint fuente es `ckpt_step_0006000.pt`, entrenado con DDP en el rango 0-50k y con un ajuste fino de 6k pasos sobre un corpus con parche de siglas. El repositorio ocupa 0,4 GB e incluye variantes ONNX en FP16 (44,70 MB) y FP32 (88,97 MB), con un RTF de 0,0292 sobre CPU de escritorio de 4 hilos en FP16.

Su relevancia actual reside en que ofrece TTS bilingue de calidad razonable en un paquete de menos de 50 MB, apto para movil y CPU, aunque con licencia no comercial (CC BY-NC 4.0) que restringe su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (U-Net 1D con OT-CFM) + vocoder Vocos-512 GAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada por fonemas, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP32 y FP16 (pesos); exportacion ONNX Opset 17 |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | ONNX (`vipocket_tts_v2_fp16.onnx`, `vipocket_tts_v2_fp32.onnx`) |

## Arquitectura y entrenamiento

El modelo acustico es un Matcha-TTS condicionado por hablante: un U-Net 1D que genera espectrogramas mel mediante flow matching con OT-CFM en 4 pasos, con inyeccion de la identidad del hablante en capas intermedias y un prior FiLM. La salida se convierte en audio mediante Vocos-512 afinado con GAN (`ckpt_step_0024000.pt`), a 24 kHz, con capa `Conv1dISTFT` y sin operaciones ONNX prohibidas ni complejas. El frontend obligatorio es `vipocket-frontend-v3.1.0` (vipocket-phonemizer v0.6.0) con un vocabulario congelado de 84 tokens y `add_blank = true`.

El entrenamiento parte de `ckpt_step_0006000.pt`, resultado de un arranque en frio con DDP de 0 a 50k pasos (`cs_swa_345`) seguido de 6k pasos de ajuste fino sobre el corpus `m3_sid01_4h_v31_acr` con parche de siglas. Los corpus sinteticos emplearon VieNeu-TTS-v3-Turbo (vi/bi), Kokoro-82M (en), qwen-tts-ngoc-huyen-voice (femenino bi) y Seed-VC offline (GPL-3.0, no redistribuido). La innovacion principal de v2.1 es el marcador IPA explicito de tono `ngang` (ID 17) que elimina colisiones entre homografos vietnamitas e inglesas (`em`, `long`, `men`, `xong`, `in`, `kim`, `ba`, `ma`) y un parche de +160 clips para siglas deletreadas (`PDF`, `LLM`, `HTML`, `CSS`, `XML`, `DOM`, `DNA`, `CPU`, `GPU`, `SQL`, `URL`, `HTTP/S`, `ASCII`, `file`).

## Capacidades

- Sintesis de voz multi-hablante con dos voces: `sid=0` (Ngọc Huyền, femenino, `length_scale` 1,00) y `sid=1` (Thiền Tâm Đức, masculino, `length_scale` 0,85).
- Generacion de voz bilingue vietnamita-ingles con soporte de cambio de idioma dentro de la misma frase.
- Control de velocidad mediante `length_scale` sin degradar el timbre del hablante.
- Manejo de siglas y acronimos en ingles deletreados (PDF, LLM, HTML, SQL, HTTP/S, etc.).
- Resolucion de letras ASCII sueltas en modo `force_en` (por ejemplo, `chữ M`, `hình chữ L`, `bậc n`).
- Inferencia en CPU via ONNX Runtime con operaciones estandar Opset 17.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS texto-a-voz.

## Casos de uso

- Lectura de audiolibros en vietnamita: el modelo esta pensado como narrador de audiolibros (voz femenina principal Ngọc Huyền), con control de velocidad que permite ajustar el ritmo de lectura sin variar el tono.
- Aplicaciones moviles de lectura en voz alta: su tamano de 44,70 MB en FP16 y su inferencia en CPU lo hacen viable en movil sin GPU dedicada; el RTF de 0,0292 en CPU de escritorio de 4 hilos indica margen de sobra para reproduccion en tiempo real.
- Asistentes o interfaces de voz en vietnamita con terminos tecnicos en ingles: el parche de siglas y la resolucion de homografos permiten leer frases mixtas como "configura el servidor HTTP" o "abre el PDF" sin errores de pronunciacion.
- Contenido educativo bilingue: generacion de material didactico que alterna vietnamita e ingles dentro de una misma frase, con dos voces disponibles para dialogos.
- Prototipado de productos de voz sin GPU: al usar ONNX Runtime y CPU, permite iterar rapidamente en entornos sin infraestructura de aceleracion.
- Generacion de anuncios o avisos cortos en vietnamita: el bajo coste en inferencia y la calidad de audio a 24 kHz lo hacen adecuado para producir avisos pregenerados y almacenarlos.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones internas del propio autor comparando v2.1 con v2 sobre tareas especificas:

| Benchmark | Metrica | `v2_live_fp32` | `v2.1` (FP16 ONNX) | Delta |
|---|---|---|---|---|
| `eval_oov_en_60` (62 palabras en) | Tasa de acierto (Whisper large-v3-turbo) | 35/62 (56,5 %) | 46/62 (74,2 %) | +17,7 pp |
| `eval_codeswitch` (60 frases bi) | CER media (PhoWhisper) | 5,48 % | 4,81 % | -0,67 pp |
| `eval_vi_fn_words` (18 frases vi) | CER media (PhoWhisper) | 1,68 % | 1,03 % | -0,65 pp |
| Gate A (`sid=0`, Vocos-GAN 24k) | CPP / H/L / dBin | 0,1671 / -20,02 / 0,5433 | 0,1708 / -19,69 / 0,5501 | PASS |
| Gate B (`em`/`long`/`men`/`open`) | Aciertos (`sid=0+1`, 3 semillas) | 36/36, 9/12, 2/12, 16/24 | 36/36, 9/12, 9/12, 17/24 | 0 errores `[w/o]` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (inferencia en CPU sin GPU; el modelo usa ONNX Runtime con `CPUExecutionProvider`).
- GPU recomendadas: no aplica; puede ejecutarse en CPU. No se documenta soporte de proveedores de ejecucion GPU.
- Cabe en hardware muy modesto: 44,70 MB en FP16 y 88,97 MB en FP32 permiten ejecucion en cualquier CPU x86/ARM; el autor lo orienta a movil.
- Opciones de despliegue: ONNX Runtime (y por tanto integrable en apps moviles, escritorio y servidores sin GPU). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX).
- Latencia y throughput: RTF de 0,0292 en FP16 y 0,0335 en FP32 sobre CPU de escritorio de 4 hilos; es decir, aproximadamente 34 veces mas rapido que tiempo real en FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViPocket-TTS v2.1 | no disponible (repo 0,4 GB; ONNX FP16 44,70 MB) | vi, en | fonemas (vocab 84), sin ventana de contexto | CC BY-NC 4.0 | Hugging Face, ONNX Runtime |
| VieNeu-TTS-v3-Turbo | no disponible | vi/bi | no disponible | no disponible | usado como corpus sintetico por el autor |
| Kokoro-82M | 82M | en (principalmente) | no disponible | no disponible | referencia citada como corpus |
| qwen-tts-ngoc-huyen-voice | no disponible | bi | no disponible | no disponible | produccion de voz para el corpus |

Los modelos comparables son las fuentes sinteticas usadas por el autor (VieNeu-TTS-v3-Turbo, Kokoro-82M y qwen-tts-ngoc-huyen-voice), de los que no se detallan especificaciones en la informacion disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin permiso previo por escrito del titular (HoaPham98); esto limita su uso en productos comerciales.
- La similitud de voz con voces publicas o comunitarias conlleva consideraciones separadas de derechos de voz que deben revisarse antes de cualquier redistribucion.
- Modelo TTS, no genera texto ni razona: no aplican capacidades de agente, tool calling o razonamiento.
- Requiere el frontend exacto `vipocket-frontend-v3.1.0` (vipocket-phonemizer v0.6.0, vocab congelado de 84 tokens con `add_blank = true`); usar una version distinta del fonemizador produce resultados incorrectos. Los modelos v1 y v2 deben fijar vipocket-phonemizer v0.5.0.
- Solo dos hablantes (uno femenino, uno masculino); no hay capacidad de clonacion de voz arbitraria.
- Solo vietnamita e ingles; otros idiomas no estan soportados.
- Riesgo de errores en palabras fuera de vocabulario (OOV) en ingles: even en v2.1 la tasa de acierto en el benchmark OOV en es del 74,2 %, es decir, una cuarta parte falla.
- El corpus de entrenamiento es sintetico, lo que puede introducir sesgos y artefactos heredados de los modelos generadores; no se documentan analisis de sesgo.
- Voces minimas y solo dos generos: no debe asumirse cobertura de diversidad de acentos o edades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahpaoh/ViPocket-TTS-v2
- Fonemizador (vipocket-phonemizer v0.6.0): https://github.com/HoaPham98/vipocket-phonemizer
- Matcha-TTS: https://github.com/shivammehta25/Matcha-TTS
- Vocos (modelo base `charactr/vocos-mel-24khz`): https://huggingface.co/charactr/vocos-mel-24khz
