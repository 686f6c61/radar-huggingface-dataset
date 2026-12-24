# ArifiLabs/Whisper-Tiny-GGUF

## Resumen

Whisper-Tiny-GGUF es una conversión a formato GGUF del checkpoint `openai/whisper-tiny`, el modelo de reconocimiento automático del habla (ASR) más pequeño de la familia Whisper de OpenAI. Lo publica ArifiLabs en su repositorio de Hugging Face y está pensado para ejecutarse con `llama-voice.cpp`, un runtime nativo en C++20 sin dependencias de Python. El modelo original tiene 37.776.720 parámetros (aproximadamente 38-39 millones) y es multilingüe, con soporte declarado para 12 idiomas en la ficha del Hub.

La relevancia de esta conversión radica en su tamaño: las cuantizaciones Q5_0 (36,9 MiB) y Q8_0 (42,8 MiB) permiten desplegar transcripción de voz en placas SBC de 2 a 4 GB de RAM, máquinas virtuales pequeñas y entornos de CI, sin instalar Python ni ffmpeg. ArifiLabs reporta una verificación en `llama-voice.cpp v0.7.3` con 33,2x tiempo real en CPU (130,6 ms para 4,34 s de audio) y 0,0 % de WER en esa prueba concreta.

El repositorio tiene 1.706 descargas y un tamaño total de 0,2 GB, con tres ficheros de pesos (F16, Q5_0 y Q8_0) y sumas SHA-256 publicadas. La licencia de los pesos es MIT; el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo base `openai/whisper-tiny`) |
| Parametros totales | 37.776.720 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s en Whisper; no confirmado en la ficha) |
| Tipos de cuantizacion | F16 (75,4 MiB), Q8_0 (42,8 MiB), Q5_0 (36,9 MiB) |
| Idiomas soportados | en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru (12 declarados en el Hub; la model card menciona 99 idiomas para el Q5_0) |
| Licencia | MIT (pesos); runtime y scripts de conversión: MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-tiny`, un transformer encoder-decoder con aproximadamente 38-39 millones de parámetros. Whisper se entrena con pares audio-transcripción a gran escala y procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel. Esta ficha no documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos figuran como no disponibles.

La innovación de esta publicación no está en el entrenamiento, sino en la conversión a GGUF y su integración con `llama-voice.cpp`, un runtime C++20 que ejecuta la inferencia sin Python y sin ffmpeg. ArifiLabs publica checksums SHA-256 para los tres ficheros y una comparativa en vivo frente a otros 25 modelos de voz en su web. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal propios de esta conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 12 idiomas declarados en el Hub: inglés, español, francés, alemán, italiano, portugués, chino, japonés, coreano, árabe, hindi y ruso.
- Transcripción de audio en ventanas de 30 segundos, con la arquitectura encoder-decoder de Whisper.
- Ejecución en CPU sin Python ni ffmpeg mediante `llama-voice-cli`.
- Integración en flujos de descarga automatizada: el Q5_0 forma parte del `--download starter-pack` de `llama-voice.cpp`.
- Verificación de integridad mediante fichero `SHA256SUMS.txt`.
- No se documentan capacidades de traducción, detección de idioma, marcas temporales, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Transcripción en placas SBC de 2 a 4 GB: el Q5_0 de 36,9 MiB cabe en Raspberry Pi y placas similares; se usa `llama-voice-cli --whisper models/whisper-tiny-q5_0.gguf --in audio.wav` y se obtiene texto sin instalar Python.
- Pruebas de humo en CI/CD: el modelo sirve para validar pipelines de audio en integración continua por su tamaño reducido y por su descarga automatizada con `--download whisper-tiny-q5_0`.
- Prototipado rápido de aplicaciones de voz: permite probar la cadena audio-texto en un portátil o VM pequeña antes de migrar a un modelo mayor como `Whisper-Large-v3-Turbo-GGUF`.
- Transcripción de notas de voz en aplicaciones locales: al ejecutarse sin red y sin dependencias, encaja en herramientas de escritorio que transcriben grabaciones cortas en inglés, español u otros idiomas soportados.
- Evaluación comparativa de runtimes: ArifiLabs mantiene un comparador en vivo frente a 25 modelos de voz, útil para medir latencia y WER relativos antes de elegir un modelo de producción.
- Demos educativas de ASR: el modelo cabe en el espacio de demostración `ArifiLabs/llama-voice-showcase` y permite ilustrar el funcionamiento de un encoder-decoder de Whisper con pesos abiertos.
- Procesamiento por lotes de audios cortos en entornos con CPU limitada: el rendimiento reportado de 33,2x tiempo real en CPU indica que un audio de 4,34 s se transcribe en 130,6 ms.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de la verificación de ArifiLabs en `llama-voice.cpp v0.7.3`:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad en CPU | 33,2x tiempo real | 130,6 ms para 4,34 s de audio |
| WER | 0,0 % | Prueba concreta reportada por el autor |
| Tamano Q5_0 | 36,9 MiB | Cuantizacion recomendada por defecto |
| Tamano Q8_0 | 42,8 MiB | Cuantizacion equilibrada |
| Tamano F16 | 75,4 MiB | Referencia en FP16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni WER sobre LibriSpeech o Common Voice) en la información disponible. El WER de 0,0 % corresponde a una prueba puntual del autor y no debe extrapolarse a otros conjuntos de datos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 37 MiB (Q5_0) y 75 MiB (F16) de pesos, más el overhead del runtime; cabe holgadamente en máquinas de 2 a 4 GB de RAM.
- GPU recomendadas: no se documenta el uso de GPU en la ficha; el caso de uso publicado es CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 100 MB de memoria libre podría alojar los pesos, aunque no se reportan pruebas en GPU.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20, `llama-voice-cli`), con descarga integrada del starter-pack. No se documentan integraciones con vLLM, Ollama, llama.cpp ni TGI.
- Latencia y throughput: 130,6 ms para 4,34 s de audio en CPU (33,2x tiempo real) según el autor.
- Sistemas objetivo declarados: placas SBC de 2 a 4 GB, máquinas virtuales y entornos de CI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Tiny-GGUF (este) | 37,8 M | No disponible | 33,2x RT CPU, WER 0,0 % en prueba del autor | MIT (pesos) | Hugging Face, GGUF |
| Whisper-Large-v3-Turbo-GGUF | No disponible | No disponible | No disponible | No disponible | 582 MiB, GGUF (citado por el autor) |
| Cohere-Transcribe-2.0-Nano-GGUF | No disponible | No disponible | No disponible | No disponible | 273 MiB, GGUF (citado por el autor) |
| openai/whisper-tiny (original) | 37,8 M | Ventana de audio de 30 s | No disponible en la ficha | MIT | Hugging Face, PyTorch |

El propio autor recomienda migrar a `Cohere-Transcribe-2.0-Nano-GGUF` (273 MiB) o `Whisper-Large-v3-Turbo-GGUF` (582 MiB) para producción con mayor precisión. Los datos de esos modelos no están en la información proporcionada y figuran como no disponibles.

## Limitaciones y advertencias

- Precisión limitada por tamaño: con 38 millones de parámetros, Whisper tiny es el checkpoint más pequeño de la familia; el propio autor recomienda modelos mayores para producción.
- El WER de 0,0 % corresponde a una prueba puntual del autor; no hay evaluación independiente sobre conjuntos estándar.
- La ficha del Hub declara 12 idiomas, mientras que la model card menciona 99 idiomas en el Q5_0; la discrepancia no se aclara en la información disponible y conviene verificar el comportamiento real en idiomas fuera de la lista declarada.
- Ventana de audio de 30 segundos por inferencia: los audios más largos requieren segmentación externa; no se documenta el manejo de audio largo en el runtime.
- Licencia de pesos MIT, pero el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0, cuyo texto no se detalla en la información disponible; revisar antes de uso comercial del runtime.
- No se documentan sesgos conocidos, riesgo de alucinación ni precisión medida en condiciones de ruido.
- El modelo es de solo ASR: no transcribe con traducción, diarización, marcas temporales ni detección de idioma documentadas en esta ficha.
- Como en todo ASR, la calidad del audio (ruido, acentos, solapamiento de voces) afecta al resultado; no hay métricas publicadas por condición.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
- Modelo base original: https://huggingface.co/openai/whisper-tiny
- Runtime `llama-voice.cpp` v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Espacio de demostración interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección completa de modelos de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Página del producto: https://arifilabs.com/llama-voice-cpp/
- Repositorio principal de `llama-voice.cpp`: https://github.com/ArifiLabs/llama-voice.cpp
