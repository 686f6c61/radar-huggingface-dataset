# malaiwah/Kokoro-82M-FLARE

## Resumen

Kokoro-82M-FLARE es un paquete de "cores" de ejecución firmados, publicados por el usuario malaiwah, que empaquetan el modelo de síntesis de voz hexgrad/Kokoro-82M (82 millones de parámetros, Apache-2.0) para su despliegue sobre el runtime NVIDIA/hyperflare-inference (`flare`). No es un modelo entrenado desde cero: es un reempaquetado optimizado del checkpoint base de Kokoro que expone una API compatible con OpenAI para síntesis de voz Neuronal a 24 kHz mediante `POST /v1/audio/speech` y `POST /v1/audio/voices`, con 54 voces predefinidas en 9 idiomas y control de velocidad en tiempo de ejecución de 0.5x a 2.0x.

La relevancia del artefacto está en su ingeniería de despliegue: cada core compila siete CUDA graphs sin sincronización con el host (init, restore, snapshot, resume, audio_encode, prefill_512 y decode_1) que encapsulan el codificador de texto Custom ALBERT (PLBERT), el predictor de prosodia (BiLSTM de duración/F0/energía más AdaINResBlk1d), el TextEncoder y el vocoder ISTFTNet en FP32 con excitación armónica. Se publican dos ramas: `gb202` (BF16 en capas lineales y de atención) para RTX PRO 6000 Blackwell y `gb202-compact` (bloques `b12x` con MXFP8 escalado en bloque) para RTX 5090.

La propuesta práctica es un servicio de TTS con baja latencia (TTFA de unos 169 ms) y huella de VRAM reducida (en torno a 2,6 GiB en carga y en pico), lo que permite co-residir el motor de voz junto a un LLM o un ASR en una GPU consumer de 32 GB. El modelo se creó y actualizó el 31 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basado en Kokoro-82M (Codificador de texto tipo ALBERT/PLBERT, predictor de prosodia BiLSTM + AdaINResBlk1d e ISTFTNet como vocoder); empaquetado como CUDA graphs en el runtime `flare` |
| Parámetros totales | 82 millones (modelo base Kokoro-82M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (segmentos de streaming de 2.400 muestras a 24 kHz, es decir 100 ms) |
| Tipos de cuantización | BF16 en capas lineales y de atención (rama `gb202`); MXFP8 con bloques `b12x` (rama `gb202-compact`); vocoder ISTFTNet siempre en FP32 |
| Idiomas soportados | 9 idiomas según las 54 voces incluidas (Kokoro v1.0); el listado completo no está detallado en la información |
| Licencia | apache-2.0 |
| Formato de pesos | cores propios del runtime `flare` (archivos de pesos firmados); el tamaño del repositorio es de 0,6 GB y las ramas almacenadas miden 289,3 MiB (`gb202`) y 272,4 MiB (`gb202-compact`); no se indica distribución en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M de hexgrad, un TTS neuronal de 82 millones de parámetros. El core empaquetado por malaiwah ejecuta el pipeline completo dentro de siete CUDA graphs sin sincronización con el host: `init`, `restore`, `snapshot`, `resume`, `audio_encode`, `prefill_512` y `decode_1`. El componente de texto es un Custom ALBERT (PLBERT); el predictor de prosodia combina BiLSTM para duración, F0 y energía con bloques AdaINResBlk1d; y la síntesis se realiza con un ISTFTNet en FP32 con excitación armónica, generando chunks de 100 ms (2.400 muestras) a 24 kHz. La rama `gb202-compact` sustituye las capas lineales BF16 por bloques escalados `b12x` con cuantización MXFP8, manteniendo el vocoder en FP32.

No hay información sobre datos de entrenamiento, número de tokens, composición del corpus o técnicas de alineamiento como RLHF o DPO, puesto que el artefacto publicado no entrena un modelo nuevo sino que reempaqueta y compila el checkpoint original. Las mejoras destacables son únicamente de runtime: captura de CUDA graphs, ejecución sin Python en el bucle de inferencia, firma criptográfica de los cores por parte del publicador `malaiwah` y selección en dispositivo de las 54 voces predefinidas mediante una firma WAV de 16 muestras con entero con signo de 16 bits.

## Capacidades

- Síntesis de voz neuronal a 24 kHz con salida en WAV o PCM.
- Streaming y modo bufferizado mediante la API compatible con OpenAI `POST /v1/audio/speech`, con chunks de 100 ms.
- Registro dinámico de voces mediante `POST /v1/audio/voices`; las 54 voces predefinidas de Kokoro v1.0 vienen embebidas.
- Control de velocidad en tiempo de ejecución de 0.5x a 2.0x (campo `speed` de nivel superior en la petición).
- Fonemización previa en IPA mediante `phonemize_text` de la librería `hyperflare_audio_recipes`.
- Soporte de 9 idiomas a través de las voces incluidas (no se detalla el listado completo).
- Ejecución con CUDA graphs que eliminan la sincronización con el host y reducen la latencia de arranque y de decodificación.
- Co-residencia con otros motores (LLM, ASR) dentro de la misma GPU gracias al bajo consumo de VRAM.
- No se mencionan capacidades de tool calling, agentes ni razonamiento; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Atención al cliente con voz sintética en tiempo real: integrar el servicio `flash`/HTTP en el backend de un chatbot para convertir respuestas de texto a audio a 24 kHz con TTFA de unos 169 ms, lo que permite conversaciones fluidas con control de velocidad por usuario.
- Lectura de notificaciones y avisos en aplicaciones móviles o de escritorio: generar WAV bajo demanda con una voz fija (`af_heart`, `am_fenrir`, etc.) consumiendo menos de 3 GiB de VRAM si el dispositivo tiene una GPU Blackwell compatible.
- Generación de audiolibros o podcasts con múltiples voces: combinar varias de las 54 voces para narrar párrafos con distintos personajes, ajustando `speed` (0.75x a 1.35x) según el contenido.
- Agentes conversacionales sobre LLM: co-residir el core de voz junto a un LLM en una RTX 5090 (32 GB) aprovechando los más de 29 GiB libres para el modelo de lenguaje, y conectar la salida textual con el endpoint `/v1/audio/speech`.
- Doblaje o localización automatizada de contenido en 9 idiomas: usar las voces en las distintas lenguas soportadas para producir pistas de audio a partir de guiones cortos, con velocidad fija.
- Sistemas de accesibilidad: lectura de pantalla o descripción de interfaces en aplicaciones para personas con discapacidad visual, aprovechando la baja latencia de streaming y la posibilidad de emitir PCM por chunks.
- Prototipado de interfaces de voz para investigación: exponer el endpoint compatible con OpenAI y alternar entre las ramas BF16 y MXFP8 para medir diferencias de fidelidad (log-STFT cosine) frente a la implementación PyTorch de referencia.

## Benchmarks y rendimiento

Se publican mediciones comparativas en vivo sobre HTTP `POST /v1/audio/speech` con una RTX PRO 6000 Blackwell (`SM120`) y el binario `flare` `457614a1`, frente a la pasada `forward` en PyTorch eager de Kokoro-82M con los mismos fonemas IPA, vectores de estilo y semilla de excitación armónica. Los valores de TTFA y tiempo total se refieren a la capacidad del runtime, no a una comparación con modelos TTS de otros autores.

| Voz y velocidad | Duración (24 kHz) | TTFA BF16 streaming | Total BF16 (RTF) | Total MXFP8 (RTF) | Log-STFT cosine PyTorch vs BF16 (Δ muestras) | Log-STFT cosine BF16 vs MXFP8 |
|---|---:|---:|---:|---:|---|---:|
| `af_heart` (US femenina, 1.0x) | 6,92 s (166.200 muestras) | 169,5 ms | 169,6 ms (40,8x) | 169,6 ms (41,1x) | 0,8886 (Δ = -600) | 0,7288 |
| `am_fenrir` (US masculina, 1.0x) | 6,20 s (148.800 muestras) | 168,5 ms | 168,7 ms (36,8x) | 168,7 ms (37,0x) | 0,9901 (Δ = 0) | 0,8046 |
| `bf_emma` (UK femenina, 1.0x) | 6,58 s (157.800 muestras) | 169,4 ms | 169,6 ms (38,8x) | 169,5 ms (38,2x) | 0,8357 (Δ = 600) | 0,6358 |
| `af_heart` (speed = 0.75x) | 9,62 s (231.000 muestras) | 172,5 ms | 172,7 ms (55,7x) | 172,3 ms (55,9x) | 0,9936 (Δ = 0) | 0,8010 |
| `af_heart` (speed = 1.35x) | 4,78 s (114.600 muestras) | 167,0 ms | 167,1 ms (28,6x) | 168,8 ms (28,4x) | 0,9929 (Δ = 0) | 0,7950 |

También se publica una verificación de inteligibilidad round-trip usando `openai/whisper-large-v3-turbo` como ASR sobre las salidas de PyTorch, BF16 y MXFP8. En la muestra visible (frase "Hyperflare serves Kokoro neural speech synthesis with captured CUDA graphs and zero runtime Python"), las tres variantes producen transcripciones prácticamente idénticas con algún error de reconocimiento en "serves" → "service" y "zero" → "Xero", sin diferencias atribuibles al modelo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de texto a voz.

## Requisitos de hardware

- VRAM de inferencia: 2,61 GiB en carga y en pico con la rama `gb202-compact` (MXFP8) y 2,62 GiB con `gb202` (BF16). El consumo total reportado es de aproximadamente 2,1 GiB de memoria GPU en operación.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, `SM120`) para la rama `gb202`; NVIDIA RTX 5090 (32 GB, `SM120`) para la rama `gb202-compact`.
- Compatibilidad con GPU consumer: sí, únicamente GPUs Blackwell de la familia `SM120` (RTX 5090 y RTX PRO 6000). No se indica soporte para arquitecturas anteriores ni para GPUs AMD/Apple.
- Opciones de despliegue: runtime oficial NVIDIA/hyperflare-inference con el binario `flare` (`flare run ./Kokoro-82M-gb202 --gpus 0 --port 8000`); descarga con `hf download` indicando la revisión (`gb202` o `gb202-compact`). No se menciona vLLM, llama.cpp, Ollama ni TGI, no compatibles con este formato de cores.
- Latencia y throughput: TTFA de entre 167 y 172,5 ms en streaming; RTF de entre 28,4x y 55,9x según duración y velocidad.

## Comparativa con modelos similares

| Aspecto | malaiwah/Kokoro-82M-FLARE | hexgrad/Kokoro-82M (modelo base) | Otros TTS abiertos (p. ej. Piper, Coqui XTTS) |
|---|---|---|---|
| Parámetros | 82 M | 82 M | no disponible en la información |
| Contexto / salida | Chunks de 100 ms a 24 kHz | 24 kHz (mismo modelo) | no disponible |
| Precisión | BF16 y MXFP8 compilados en CUDA graphs | PyTorch FP32/BF16 eager | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 | no disponible |
| Disponibilidad | Cores firmados para `flare`, solo `SM120` | Checkpoint ampliamente disponible | no disponible |
| Rendimiento | TTFA ~169 ms; RTF 28x–56x en RTX PRO 6000 Blackwell | Referencia PyTorch comparada en la model card (sin métricas publicadas) | no disponible |

La información disponible solo permite comparar directamente el artefacto con su modelo base Kokoro-82M; no se detallan alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia de hardware propietario: los dos cores publicados solo están compilados para NVIDIA Blackwell `SM120` (RTX 5090 y RTX PRO 6000), por lo que no se pueden ejecutar en H100, A100, RTX 4090 ni en GPUs consumer no Blackwell.
- Formato cerrado y firmado: los pesos se distribuyen como cores de `flare` firmados por `malaiwah`; el uso requiere añadir previamente la clave del publicador (`flare trust add`) y el binario `flare` (commit `457614a1`), lo que introduce dependencia del runtime y de su serie de commits.
- Fidelidad reducida frente a la referencia: el coseno log-STFT entre PyTorch y BF16 baja hasta 0,8357–0,8886 en algunas voces (`bf_emma`, `af_heart` a 1.0x) y el coseno BF16 frente a MXFP8 cae hasta 0,6358–0,8046, por lo que la salida no es bit-exacta ni espectro-equivalente a la referencia; en aplicaciones sensibles a calidad de voz conviene evaluar perceptual abandonment.
- Memoria y estado: aunque la VRAM es baja (2,6 GiB), el servicio requiere inicializar CUDA graphs y registrar cada voz con un WAV de firma antes de sintetizar; no es un flujo plug-and-play estándar.
- Idiomas: la model card indica 9 idiomas y 54 voces, pero el listado completo no se detalla en la información disponible.
- Sesgos de voz: las voces son las predefinidas de Kokoro (mayoría de acentos US/UK); no se documentan mecanismos de personalización ni de mitigación de sesgos, y no hay garantía de representatividad de acentos o géneros.
- Riesgo de alucinación de prosodia: como cualquier TTS, la fonemización manual/gestionada por `phonemize_text` determina la calidad; entradas fuera de la distribución fonética pueden producir pronunciaciones erróneas, tal y como se observa en la prueba Whisper ("service" por "serves").
- Advertencia de licencia: el modelo base es Apache-2.0, pero los cores específicos no declaran licencia adicional en la información disponible más allá del campo `license: apache-2.0`; su uso comercial exige verificar los términos del runtime `flare` y del binario oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malaiwah/Kokoro-82M-FLARE
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio del runtime: NVIDIA/hyperflare-inference (no se proporciona URL en la información)
- Clave de publicador: https://huggingface.co/malaiwah/Kokoro-82M-FLARE/raw/gb202/publisher.json
- Librería de recetas de audio: `hyperflare_audio_recipes` (paquete Python referenciado, sin URL en la información)
- ASR de verificación: openai/whisper-large-v3-turbo (sin URL directa en la información)
