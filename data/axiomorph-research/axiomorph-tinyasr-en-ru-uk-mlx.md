# axiomorph-research/Axiomorph-TinyASR-en-ru-uk-MLX

## Resumen

Axiomorph-TinyASR-en-ru-uk-MLX es un port nativo para Apple Silicon (MLX, con `mlx.core` y `mlx.nn`) del modelo de reconocimiento automatico del habla TelegramMessenger/TinyASR en su variante en-russo-ucraniano. Lo publica Axiomorph Research bajo licencia Apache-2.0 y se distribuye como un paquete de pesos cuantizados en formato MLX que no requiere PyTorch ni ninguna otra dependencia de runtime mas alla de `mlx`, `numpy` y la biblioteca estandar de Python.

El modelo resuelve transcripcion de voz a texto (ASR) multilingue para ingles, ruso y ucraniano con una huella muy pequena: 63,01 millones de parametros de inferencia y un paquete de pesos de 43,16 MiB sin comprimir (40,10 MiB con `gzip -9`). La relevancia actual reside en que permite ejecutar transcripcion local en equipos Apple con arquitectura Metal sin infraestructura de servidor, manteniendo una paridad de precision verificada frente al checkpoint FP32 original en 600 enunciados reales de cuatro suites oficiales.

El port conserva la arquitectura Zipformer con decodificacion TDT (Token-and-Duration Transducer) del modelo base y utiliza cuantizacion afin mixta de 8 y 4 bits en formato `uint32` empaquetado para Metal. Incluye tambien una variante FP16 de paridad exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con decodificacion TDT (token-and-duration transducer) |
| Parametros totales | 63,01 millones (parametros de inferencia) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion afin mixta 8/4 bits (grupo g64), con capas de frontera a 8 bits y pesos Conv/LSTM sin cuantizar; variante FP16 de paridad exacta |
| Idiomas soportados | Ingles (en), ruso (ru), ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (empaquetado `uint32`-affine para Metal en la variante cuantizada; safetensors FP16 en la variante de paridad) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint FP32 de TelegramMessenger/TinyASR, que emplea una arquitectura Zipformer con decodificacion TDT. Esta combinacion de codificador convolucional tipo Zipformer y transductor con prediccion conjunta de token y duracion reduce el coste de decodificacion frente a los modelos autorregresivos clasicos. El port MLX reimplementa el modelo completo sin `torch`, `icefall`, `k2`, `torchaudio`, `sentencepiece` ni `jiwer` en runtime.

La construccion del paquete parte del checkpoint FP32 original y aplica cuantizacion afin mixta 8/4 bits con escalas y sesgos por grupo en `float16`, manteniendo cinco capas de frontera en 8 bits y los pesos de Conv y LSTM sin cuantizar para que la ejecucion sea directa con `mx.quantized_matmul`. Los detalles sobre volumen de tokens de entrenamiento, composicion del dataset y uso de RLHF o DPO en el modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto multilingue en ingles, ruso y ucraniano, con seleccion explicita de idioma mediante el parametro `--lang` (acepta etiquetas regionales como `en_us`, `ru_ru` o `uk_ua` y rechaza idiomas no soportados).
- Decodificacion TDT beam search configurable; se recomienda `--beam 4` frente a `beam 1` en ucraniano.
- Ejecucion nativa en Apple Silicon mediante MLX, sin dependencias de PyTorch.
- Detokenizador que preserva tokens de espacio independientes de SentencePiece para secuencias de palabra mas numero.
- Compatibilidad con audio de 16 kHz mono a traves de la CLI incluida.
- No se documentan capacidades de vision, audio clasificacion, tool calling ni agentes.

## Casos de uso

- Transcripcion local en portatiles y equipos Apple: el paquete de 43,16 MiB (o la variante FP16 de 121,38 MiB) cabe en memoria unificada de cualquier equipo M1/M2/M3/M4 y permite procesar audio en el propio dispositivo sin red.
- Subtitulado y actas de reuniones en entornos multilingues: con soporte para ingles, ruso y ucraniano en un mismo modelo, se puede transcribir reuniones mixtas cambiando `--lang` por segmento.
- Dictado para desarrolladores: la CLI `tinyasr_mlx_cli.py` permite integrar la transcripcion en flujos de trabajo locales con `pip install mlx numpy` como unica dependencia.
- Procesamiento de archivos de audio historicamente en ingles (LibriSpeech): el modelo mantiene un WER de 4,151 % en `test-clean` con beam 4, adecuado para indexacion y busqueda de corpus hablados.
- Transcripcion de llamadas de soporte en ruso y ucraniano (FLEURS): los WER de 9,322 % y 9,394 % respectivamente lo hacen viable para triaje o resumen de llamadas donde no se requiere transcripcion literal exacta.
- Aplicaciones de accesibilidad offline: la ausencia de dependencias de servidor y la huella reducida permiten incrustarlo en herramientas de dictado o lectura en tiempo real en macOS.

## Benchmarks y rendimiento

Evaluacion sobre 600 enunciados reales en cuatro suites oficiales con decodificacion TDT `beam=4`:

| Suite (enunciados) | FP32 (240,35 MiB) WER / CER | .tzf.gz (31,85 MiB) WER / CER | MLX Q4/8 g64 (43,16 MiB) WER / CER | McNemar p vs FP32 / vs .tzf.gz |
|---|---:|---:|---:|---:|
| LibriSpeech test-clean (300 en) | 4,123 % / 1,179 % | 3,897 % / 1,085 % | 4,151 % / 1,164 % | 0,597 / 0,070 |
| FLEURS en_us (100 en) | 10,534 % / 3,498 % | 10,159 % / 3,619 % | 10,487 % / 3,562 % | 0,774 / 0,308 |
| FLEURS ru_ru (100 ru) | 9,114 % / 1,687 % | 9,270 % / 1,956 % | 9,322 % / 1,732 % | 0,388 / 0,678 |
| FLEURS uk_ua (100 uk) | 9,600 % / 2,438 % | 9,240 % / 2,348 % | 9,394 % / 2,469 % | 0,727 / 0,455 |

La variante FP16 (121,38 MiB sin comprimir) obtiene paridad exacta de transcripcion frente a FP32 en los 600 enunciados (`p = 1,0000`, 0,000 pp de deriva). En todos los casos se registraron cero salidas en blanco y cero emisiones de tokens reservados o duplicados.

## Requisitos de hardware

- VRAM o memoria unificada: la variante cuantizada ocupa 43,16 MiB de pesos (40,10 MiB comprimida) y la FP16 121,38 MiB; el requisito efectivo viene determinado por el runtime MLX y los buffers intermedios.
- GPUs recomendadas: Apple Silicon (M1, M2, M3, M4) con Metal para ejecucion nativa. Las comprobaciones de precision y decodificacion se realizaron en Linux CUDA/CPU (NVIDIA A100 / x86_64).
- Cabe en hardware de consumo: si, en la gama Apple Silicon completa, al ser un modelo de 63 millones de parametros.
- Opciones de despliegue: MLX (`mlx.core` + `mlx.nn`) en macOS; CLI `tinyasr_mlx_cli.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el RTFx en Metal de Apple Silicon no ha sido medido por el autor; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tamaño de pesos | WER LibriSpeech test-clean | Licencia |
|---|---:|---|---:|---:|---|
| Axiomorph-TinyASR-en-ru-uk-MLX (Q4/8 g64) | 63,01 M | en, ru, uk | 43,16 MiB | 4,151 % | Apache-2.0 |
| TelegramMessenger/TinyASR FP32 | 63,01 M | en, ru, uk | 240,35 MiB | 4,123 % | Apache-2.0 |
| TelegramMessenger/TinyASR `.tzf.gz` | 63,01 M | en, ru, uk | 31,85 MiB | 3,897 % | Apache-2.0 |

No se dispone en la informacion proporcionada de comparativas con otros modelos ASR de referencia como Whisper o Parakeet; no disponible.

## Limitaciones y advertencias

- El RTFx real en Metal de Apple Silicon no ha sido verificado por el autor; las validaciones de precision se ejecutaron en Linux CUDA/CPU.
- Con `beam=1` en ucraniano, la variante cuantizada queda por detras de `.tzf.gz beam=1`; se recomienda usar `beam=4` en produccion.
- En conjuntos de 100 enunciados (unos 2.000 palabras), los limites de bootstrap de Bonferroni reflejan el tamaño muestral finito (+0,537 pp en `en_us` y +0,716 pp en `ru_ru` frente a FP32), aunque no hay regresiones McNemar estadisticamente significativas.
- Solo cubre tres idiomas; con otros codigos de idioma la CLI falla de forma controlada.
- No se documenta la longitud de contexto ni el comportamiento con audio muy largo.
- Riesgo de alucinacion y sesgos linguisticos inherentes al modelo base no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar la atribucion a TelegramMessenger/TinyASR y a Axiomorph Research segun los terminos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-MLX
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Organizacion y contacto: https://www.axiomorph-research.org (contact@axiomorph-research.org)
