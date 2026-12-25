# litert-community/wav2vec2-base-960h-LiteRT

## Resumen

wav2vec2-base-960h-LiteRT es una conversión al formato LiteRT (TFLite) del modelo de reconocimiento automático del habla facebook/wav2vec2-base-960h, publicada por la comunidad litert-community. Su objetivo es ejecutar ASR en inglés íntegramente en dispositivos móviles y de borde, incluyendo aceleración por GPU mediante el backend CompiledModel (ML Drift) de LiteRT, sin necesidad de GPU de servidor ni de pasos de preprocesado en el host.

El modelo mantiene el pipeline original de wav2vec2: toma una onda de 16 kHz en PCM mono, la pasa por un extractor de características de convoluciones 1D (sin FFT ni mel/fbank) y después por un transformer de 12 capas con cabeza CTC de 32 salidas (29 caracteres más especiales). Está empaquetado en dos grafos (`frontend` de 9 MB y `head` de 180 MB) porque el grafo fusionado excede el límite de compilación de shaders de Mali; la decodificación CTC es greedy en el host, sin modelo de lenguaje.

Su relevancia radica en que ofrece una alternativa de ASR offline y privada para Android, navegador (WebGPU) y placas como Raspberry Pi 5, con latencias medidas en decenas de milisegundos en móviles de gama alta y unos 2-3 segundos por ventana en Raspberry Pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (conv 1D feature extractor + transformer de 12 capas + cabeza CTC lineal) |
| Parametros totales | no disponible (peso empaquetado: 189 MB en dos grafos FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 16 s de audio (256 000 muestras a 16 kHz), 799 frames válidos a 50 Hz |
| Tipos de cuantizacion | FP16 (grafos `frontend` y `head` en fp16); no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), dos ficheros: `w2v2_asr_frontend_fp16.tflite` y `w2v2_asr_head_fp16.tflite`; tokens en `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura es la de wav2vec2-base-960h: un extractor convolucional 1D sobre la onda cruda a 16 kHz con kernel/stride `(10,5)(3,2)(3,2)(3,2)(3,2)(2,2)(2,2)`, que produce frames a 50 Hz (799 para 16 s), seguido de 12 capas de transformer con atención bidireccional y una cabeza lineal CTC. La conversión a LiteRT se hizo con litert-torch de forma numéricamente exacta (correlación 1.000000 frente a PyTorch): GELU se sustituyó por tanh-GELU, el GroupNorm del frontend se remapeó a un group-norm 4D para evitar GATHER_ND, la weight-norm de la pos_conv se plegó en un peso estático y la máscara de atención bidireccional se eliminó al usar ventana fija (SDPA plano). La cabeza CTC es un Linear puro y emite logits sin normalizar.

No se detalla en la información disponible el número de tokens, composición del dataset ni si hubo RLHF o DPO; el modelo base facebook/wav2vec2-base-960h se entrenó con el corpus LibriSpeech (960 h), pero ese dato no figura en la ficha proporcionada. Como innovación de despliegue destaca la división en dos grafos para superar el límite de compilación de shaders en Mali, el funcionamiento sin FFT ni banco de filtros en host, y la verificación en dispositivo (Pixel 8a, GPU CompiledModel): correlación 0.9928 con la referencia float y 97,0 % de coincidencia de argmax por frame.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de PCM mono de 16 kHz en rango [-1, 1].
- Salida a nivel de carácter con CTC (29 caracteres más especiales), decodificación greedy en host y delimitador de palabra `|`.
- Ejecución totalmente delegada en la GPU de LiteRT (backend CompiledModel / ML Drift), sin pasos de preprocesado (mel/fbank) en el host.
- Soporte en Python (intérprete `ai_edge_litert`), Android/Kotlin (CompiledModel con Accelerator.GPU) y navegador (LiteRT.js + WebGPU).
- Compatibilidad con aceleración NPU Hexagon en el grafo `head` (el `frontend` compila pero falla al ejecutarse en NPU).
- No soporta tool calling, razón multietapa, visión ni audio multilingüe; solo transcripción en inglés.
- No incluye modelo de lenguaje integrado; opcionalmente se puede añadir beam search + LM en el host.

## Casos de uso

- Dictado y escritura por voz offline en Android: integración de los dos `.tflite` con `CompiledModel` en modo GPU permite transcribir fragmentos de hasta 16 s sin conexión y sin enviar audio a servidores, con latencias de ~90 ms por frontend y ~104 ms por head en un Galaxy S26.
- Subtitulado local en navegador: con LiteRT.js y WebGPU se puede transcribir audio capturado en el cliente (37,1 ms p50 para frontend y 51,3 ms p50 para head en un M4 Max), útil para aplicaciones de accesibilidad o grabación web privada.
- Asistentes de voz en dispositivos de borde (Raspberry Pi 5 u otros SBC): el modelo corre en CPU con XNNPACK a 4 hilos con ~2 s p50 por frontend y ~2,8 s p50 por head, adecuado para comandos de voz o transcripción por lotes de notas de audio cortas.
- Transcripción de reuniones o podcasts dividiendo el audio en ventanas de 16 s: la ventana fija simplifica el troceado, y la decodificación CTC greedy es suficiente si se toleran pequeños errores ortográficos en palabras difíciles.
- Pipelines de evaluación o investigación sobre ASR en dispositivos: útil para comparar backends (GPU Adreno, NPU Hexagon, CPU XNNPACK, WebGPU) con un modelo de referencia reproducido en Python.
- Aplicaciones de privacidad y cumplimiento (salud, banca, campo): al ejecutarse en el dispositivo con Apache 2.0, se evita la exfiltración de audio a la nube y se simplifica el cumplimiento de RGPD.
- Benchmarking de aceleradores en móviles: los propios datos del autor (frontend 90,41 ms en GPU; head 76,18 ms en NPU frente a 104,1 ms en GPU, con carga 5,84x más rápida en NPU) sirven como referencia para validar integraciones LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible. Solo constan mediciones de latencia y carga en dispositivo:

| Dispositivo / entorno | Grafo | Backend | Inferencia (p50) | Carga |
|---|---|---|---:|---:|
| Galaxy S26 (SM8850, Hexagon v81) | frontend | GPU (Adreno) | 90,41 ms (min 88,96 ms) | 668 ms |
| Galaxy S26 | head | NPU (Hexagon v81) | 76,18 ms (min 74,02 ms) | 226 ms |
| Galaxy S26 | head | GPU (Adreno) | 104,1 ms (min 103,8 ms) | 1322 ms |
| Raspberry Pi 5 (CPU/XNNPACK, 4 hilos) | frontend | CPU | 2011 ms | no disponible |
| Raspberry Pi 5 (CPU/XNNPACK, 4 hilos) | head | CPU | 2820 ms | no disponible |
| Chromium 151 en M4 Max (LiteRT.js 2.5.3, WebGPU) | frontend | WebGPU | 37,1 ms | no disponible |
| Chromium 151 en M4 Max (WebGPU) | head | WebGPU | 51,3 ms | no disponible |

También se reporta fidelidad numérica: correlación 0.9928 en dispositivo (Pixel 8a, GPU) frente a referencia float, con 97,0 % de coincidencia de argmax por frame. No se proporciona WER.

## Requisitos de hardware

- Huella de memoria: el repositorio ocupa 0,2 GB; los grafos pesan 9 MB (frontend) y 180 MB (head) en FP16.
- GPU de móvil: funciona en Adreno (Galaxy S26) con CompiledModel GPU; el grafo fusionado completo no compila en Mali por límite de shaders, de ahí la división en dos.
- NPU: Hexagon v81 soporta `head` con mejora de 1,37x en latencia y 5,84x en carga frente a la GPU; `frontend` compila pero falla al invocar en NPU.
- CPU/SBC: Raspberry Pi 5 con XNNPACK a 4 hilos ejecuta ambos grafos en ~2-3 s p50, sin GPU.
- Navegador: WebGPU en Chromium 151 (M4 Max) da decenas de milisegundos por grafo.
- No necesita GPU de datacenter (A100, H100, RTX 4090); el modelo está pensado para borde.
- Despliegue: LiteRT `CompiledModel` (Python `ai_edge_litert.interpreter` o Android/Kotlin), LiteRT.js 2.5.3 en web; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo ASR CTC).
- Throughput y latencia: ver tabla de benchmarks; en Raspberry Pi 5 el coste por ventana de 16 s es de varios segundos, apto para lotes pequeños, no para tiempo real continuo en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| litert-community/wav2vec2-base-960h-LiteRT | Base wav2vec2 (~95 M en el original; no confirmado en la ficha) | Ventana fija de 16 s | Ingles | Apache 2.0 | TFLite/LiteRT en dos grafos FP16 |
| facebook/wav2vec2-base-960h | ~95 M | Audio de longitud variable | Ingles | Apache 2.0 | PyTorch / safetensors |
| Modelos ASR multilingues tipo Whisper small/medium | 244 M / 769 M | Tipicamente 30 s | Multilingue | MIT (OpenAI) | PyTorch, CTranslate2, GGUF |
| Recetas de ASR en Kaldi/Nemo | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja de esta versión LiteRT es la ejecución en borde con delegación GPU y NPU y un tamaño de 189 MB, frente al original en PyTorch pensado para servidor; la desventaja es la ventana fija de 16 s, la decodificación sin LM y el soporte solo en inglés.

## Limitaciones y advertencias

- Solo reconoce inglés; no hay soporte multilingüe.
- Ventana fija de 16 s con relleno de ceros: audios más largos requieren troceado manual y audios muy cortos desperdician cómputo.
- Decodificación greedy CTC sin modelo de lenguaje: el propio autor advierte de errores ortográficos en palabras difíciles (p. ej. GRAVED/GRAVE); para bajar WER hace falta beam search + LM en el host.
- El grafo `frontend` falla al ejecutarse en la NPU Hexagon aunque compile; hay que usar GPU o CPU para ese tramo.
- Requiere un paso de host para la decodificación CTC, longitud de frames válidos y mapeo de tokens; no es un modelo de un solo archivo.
- El repo ocupa 0,2 GB y la carga del `head` en GPU puede llegar a 1322 ms, lo que afecta a la latencia inicial.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia y condiciones del modelo base facebook/wav2vec2-base-960h; no se documentan restricciones adicionales en la ficha.
- Riesgo de alucinación no aplica igual que en modelos generativos, pero sí puede transcribir mal o inventar segmentos en audio ruidoso; no se reportan métricas WER que permitan calibrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/wav2vec2-base-960h-LiteRT
- Modelo base: https://huggingface.co/facebook/wav2vec2-base-960h
- Paper wav2vec 2.0 (arXiv 2006.11477): https://arxiv.org/abs/2006.11477
- Carta de resultados en dispositivo, frontend: https://github.com/john-rocky/edge-compat/blob/main/cards/wav2vec2-base-960h__w2v2_asr_frontend_fp16/CARD.md
- Carta de resultados en dispositivo, head: https://github.com/john-rocky/edge-compat/blob/main/cards/wav2vec2-base-960h__w2v2_asr_head_fp16/CARD.md
