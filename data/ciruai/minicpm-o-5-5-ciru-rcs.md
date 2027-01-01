# ciruai/MiniCPM-o-5.5-Ciru-RCS

## Resumen

MiniCPM-o 5.5 Ciru RCS es un empaquetado nativo para Apple Silicon del modelo omni-modal MiniCPM-o 5.5 de OpenBMB. El modelo es un MoE de tipo "any-to-any" con visión nativa, percepción de audio, síntesis de voz y tool calling, con 35.944.829.138 parámetros totales y una arquitectura de 40 capas en el LLM principal. Su propósito es resolver la ejecución de un agente omni-modal completo en Mac sin dependencias externas de PyTorch ni ONNX Runtime.

La edición Ciru RCS mantiene los 16 shards BF16 originales idénticos bit a bit al checkpoint de `openbmb/MiniCPM-o-5_5` (commit `22e33b1e4e59ae15bf1ea925605e6c79917dfd32`) y añade un vocoder nativo en SafeTensors (`token2wav_native.safetensors`, 1.249.171.812 bytes, 1.653 tensores) preconvertido desde los artefactos `flow.pt`, `hift.pt`, `campplus.onnx` y `speech_tokenizer_v2_25hz.onnx` del upstream. Esto permite síntesis de voz causal a 24 kHz y clonación de voz sobre Metal sin runtime adicional.

Es relevante ahora porque demuestra que un modelo MoE de 35B con contexto de 262.144 tokens y capacidades full-duplex de audio y vídeo puede ejecutarse en memoria unificada de Apple Silicon con latencias por debajo de 450 ms y un throughput sostenido de 136 tokens/s en decodificación de un solo stream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (LLM de 40 capas, encoder de visión SigLIP-2 de 27 capas + Resampler, encoder de audio Whisper-Medium de 24 capas + Projector, TTS LM de 20 capas Llama-768, vocoder causal Token2wav con Flow DiT + HiFT) |
| Parametros totales | 35.944.829.138 (metadatos del Hub) |
| Parametros activos | 3B (según model card) |
| Longitud de contexto | 262.144 tokens (preset Balanced/Pure quality 256K) |
| Tipos de cuantizacion | Carga en 8 bits en tiempo de carga (preset Balanced); BF16 sin cuantizar (preset Pure quality) |
| Idiomas soportados | inglés (en), chino (zh); prompts de voz de referencia en ambos idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16 shards BF16 + `token2wav_native.safetensors` + `token2wav_manifest.json`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, estructurada en torno a un LLM de 40 capas. Incorpora percepción visual mediante SigLIP-2 de 27 capas con Resampler, percepción de audio mediante Whisper-Medium de 24 capas con un Projector, un TTS LM de 20 capas Llama-768 y un vocoder causal Token2wav (Flow DiT + HiFT) junto con un encoder de hablante y un speech tokenizer. Soporta operación full-duplex, es decir, interacción continua simultánea de audio y vídeo con interrupción a mitad de habla (barge-in) y ejecución asíncrona de tool calls durante la sesión.

El checkpoint upstream se publica con PyTorch (`.pt`) y ONNX (`.onnx`) para el vocoder; esta edición Ciru RCS preserva los 16 shards BF16 originales sin modificar y preempaqueta el vocoder en SafeTensors con 1 tensor pre-folded para habilitar Metal nativo. No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Percepción visual: procesamiento de imágenes y vídeo mediante encoder SigLIP-2 de 27 capas + Resampler.
- Percepción de audio: entrada de audio mediante Whisper-Medium de 24 capas + Projector, con paridad KL 0.000000 frente a la referencia.
- Síntesis de voz causal a 24 kHz con clonación de voz (encoder de hablante + speech tokenizer), RTF 0.038 en estado estacionario.
- Full-duplex: sesiones simultáneas de audio y vídeo con interrupción barge-in y tool calls asíncronas emitidas por el modelo.
- Tool calling / function calling y ejecución en modo agente (omni-agent).
- Capacidades "any-to-any": entrada imagen, vídeo y audio; salida texto y audio.
- Multilingüe en inglés y chino; prompts de voz de referencia (`ref_audio_en.wav`, `ref_audio_zh.wav`) incluidos.
- Atención a contexto largo: recuperación needle verificada a 249.986 tokens (2/2 exactas en profundidad 37% y 73%).
- Decodificación especulativa exact-match para reescritura repetitiva de ficheros (3,39× de aceleración).

## Casos de uso

- Asistente de voz conversacional en Mac: el modelo gestiona conversaciones multi-turno full-duplex con latencia P50 de 207,0 ms y P95 de 258,9 ms en una sesión de 60 unidades de audio + vídeo, lo que permite interacción natural con barge-in.
- Atención al cliente automatizada con multimodalidad: al aceptar imagen, audio y texto y mantener 262.144 tokens de contexto, puede resolver consultas que incluyan capturas de pantalla, notas de voz y texto en una sola sesión con concurrency de 8 slots.
- Agente autónomo con tool calling: emite tool calls asíncronas durante la sesión full-duplex e inyecta resultados, adecuado para agentes que consultan APIs mientras mantienen una conversación de voz.
- Generación de voz con clonación: el vocoder nativo en SafeTensors y los prompts `ref_audio_en.wav`/`ref_audio_zh.wav` permiten crear síntesis de voz personalizada en inglés y chino con similitud de speaker embedding 1.000000 frente a la referencia.
- Análisis de vídeo y audio en local: el encoder SigLIP-2 de 27 capas más Whisper-Medium de 24 capas permiten transcribir y describir contenido audiovisual sin enviar datos a servicios externos, con KL de visión entre 0.000025 y 0.00112 frente al upstream.
- Agente de automatización de ficheros: la decodificación especulativa exact-match logra 509,4 tokens/s (3,39×) con coincidencia exacta 192/192 en reescritura repetitiva, útil para tareas de edición de ficheros de larga duración.
- Procesamiento de contextos extensos: la verificación a 249.986 tokens con 2/2 aciertos exactos permite tareas de recuperación de información sobre documentos muy largos en inglés y chino.
- Pipelines de búsqueda de contexto: con throughput concurrente de 414,2 tokens/s a C=8 y 8 slots de concurrencia, puede servir múltiples consultas simultáneas en un único equipo Mac.

## Benchmarks y rendimiento

Rendimiento medido en Apple M5 Ultra (512 GiB, Metal 4.1), 31 de diciembre de 2026 - 1 de enero de 2027:

| Metrica | Balanced (8-bit) | Pure quality (BF16) |
|---|---|---|
| Decode single-stream roofline (M=1, 1K ctx) | 145.1 tokens/s | 93.7 tokens/s |
| Decode single-stream sostenido (62 s / 8.435 tokens) | 136.0 tokens/s | no disponible |
| Decode servidor live 4K / 32K prompt | 130.2 / 120.3 tokens/s | no disponible |
| Reescritura repetitiva (speculative exact-match) | 509.4 tokens/s (3.39×, 192/192 exactas) | no disponible |
| Prompt processing PP4K | 14.603 tokens/s | 7.574 tokens/s |
| Prompt processing PP2K / PP8K / PP16K | 14.863 / 11.616 / 7.922 tokens/s | no disponible |
| Throughput concurrente C=2 / C=4 / C=8 | 201.4 / 326.1 / 414.2 tokens/s | no disponible |
| Latencia full-duplex audio+vídeo 60 unidades (P50 / P95) | 207.0 ms / 258.9 ms | no disponible |
| Síntesis de voz causal Token2wav (P50 / P95) | 36.8 ms / 37.9 ms (RTF 0.038) | no disponible |
| Memoria residente tras carga | 48.5 GiB | 71.1 GiB |

Fidelidad y contexto largo:

| Verificacion | Resultado |
|---|---|
| CiruCore-KL v1.0.0 (core_128k, 130.944 tokens, 8-bit vs BF16) | KL medio 0.00940 (mediana 0.00055), Top-1 97.18%, Top-5 99.97%, delta perplexity +0.02% (3.140 -> 3.141) |
| Needle retrieval 250K (249.986 tokens) | 2/2 exactas a 37% y 73% de profundidad (75.7-77.4 tokens/s) |
| Paridad de visión (SigLIP-2 + Resampler + LLM) | KL 0.000025-0.00112, 10/10 top-10 match |
| Paridad de audio (Whisper-Medium + Projector + LLM) | KL 0.000000, Top-1 100% |
| TTS LM (20L Llama-768, BF16 vs FP32) | KL 0.000111, 50/50 greedy exactas |
| Vocoder Token2wav | mel MAE 0.000002-0.000003, STFT LSD 0.045-0.071 dB, 100.0% speech tokenizer exacto, cosine 1.000000 |
| Estabilidad full-duplex | 60 unidades, barge-in, tool call asíncrono, 24 kHz finito 100% (756.480 muestras), cero slots filtrados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unificada: 48.5 GiB residente en preset Balanced (8-bit); 71.1 GiB en Pure quality (BF16). El requisito mínimo de la app es un Mac Apple Silicon con 96 GB o más de memoria unificada.
- GPU recomendadas: Apple M5 Ultra con 512 GiB (todas las mediciones); mínimo objetivo 96 GB unificados en Apple Silicon. No hay datos publicados para A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; las métricas son sobre Metal 4.1 en Apple Silicon, no hay datos para GPUs de consumo x86.
- Despliegue: app Ciru RCS for Mac 0.2.0-beta.46 o superior con presets Balanced (256K) y Pure quality (256K). No hay información publicada sobre soporte en vLLM, llama.cpp ni TGI.
- Latencia y throughput: 145,1 tokens/s en roofline de decodificación single-stream (8-bit), 14.603 tokens/s de prompt processing PP4K, 207,0 ms P50 / 258,9 ms P95 en latencia full-duplex audio+vídeo, y 36,8 ms P50 / 37,9 ms P95 en chunk de Token2wav.
- Almacenamiento: aproximadamente 73,2 GB de espacio libre en disco más espacio para la app y cachés de prefijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (Ciru RCS) | 35B totales / 3B activos | 262.144 | texto, imagen, vídeo, audio, TTS, tool calling | Apache-2.0 | HF ciruai/MiniCPM-o-5.5-Ciru-RCS |
| MiniCPM-o 5.5 (upstream OpenBMB) | 35B totales / 3B activos | no disponible | texto, imagen, vídeo, audio, TTS | Apache-2.0 (según model card) | HF openbmb/MiniCPM-o-5_5 |
| MiniCPM-V | no disponible | no disponible | texto, imagen | no disponible | no disponible |
| Otros modelos any-to-any de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint upstream incluye artefactos PyTorch y ONNX que esta edición Ciru RCS elimina y reconvierte; cualquier diferencia de comportamiento del vocoder nativo frente al upstream debería validarse con `shasum -a 256 -c SHA256SUMS`.
- Idiomas oficiales limitados a inglés y chino; el rendimiento en castellano no está verificado.
- Los benchmarks publicados son mediciones específicas en Apple M5 Ultra; no hay datos de MMLU, HumanEval ni GSM8K que permitan una evaluación académica estándar.
- Requisito mínimo de 96 GB de memoria unificada en Apple Silicon; no es desplegable en Macs de menor memoria ni en GPUs de consumo x86 con los datos disponibles.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos ni riesgos de alucinación en la información disponible.
- La model card no detalla datos de entrenamiento (tokens, composición, RLHF/DPO), por lo que no se puede evaluar la cobertura ni el sesgo del dataset.
- La versión de la app Ciru RCS requerida (0.2.0-beta.46 o superior) y macOS 27.2 o superior son dependencias de plataforma estrictas.
- El preset Balanced (8-bit) introduce una diferencia de fidelidad medida (KL medio 0.00940, delta perplexity +0.02%), lo que puede afectar a tareas sensibles a la precisión numérica.
- No hay información sobre latencia ni throughput en configuraciones distintas de Apple M5 Ultra.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/MiniCPM-o-5.5-Ciru-RCS
- Modelo base upstream: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/22e33b1e4e59ae15bf1ea925605e6c79917dfd32
- Notas de la edición Ciru RCS: [./CIRU_RCS_EDITION.md](https://huggingface.co/ciruai/MiniCPM-o-5.5-Ciru-RCS/blob/main/CIRU_RCS_EDITION.md)
- Ficheros y checksums: https://huggingface.co/ciruai/MiniCPM-o-5.5-Ciru-RCS/tree/main
- Repositorio de OpenBMB MiniCPM-o: no disponible en la búsqueda proporcionada
