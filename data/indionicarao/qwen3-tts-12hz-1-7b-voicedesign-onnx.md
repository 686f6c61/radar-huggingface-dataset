# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX es una exportación ONNX cuantizada en Q8 del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-VoiceDesign de Qwen (Alibaba), preparada por el usuario iNdioNicarao para inferencia en CPU sin dependencias de PyTorch. El modelo original genera voces nuevas a partir de una descripción en lenguaje natural (voice design), y esta versión la empaqueta con cuantización weight-only INT8 mediante `MatMulNBits` (`block_size=128`, `accuracy_level=4`) junto con capas críticas en FP32 exacto.

La relevancia de esta ficha radica en que permite ejecutar un modelo TTS de 1.7B parámetros en CPU convencional (x64 y ARM64) con un pico de memoria de 2.57 GiB frente a los 11.14 GiB de la versión PyTorch FP32, manteniendo un 0.00% de pérdida de WER según los benchmarks declarados por el autor. El modelo soporta diez idiomas (en, zh, es, fr, de, it, ja, ko, pt, ru) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de voz discreto (speech LM) con Talker de 28 capas + Code Predictor de 5 capas + decoder de audio 12 Hz |
| Parametros totales | 1.7B (modelo base); el pack ONNX ocupa ~2.87 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 weight-only (`MatMulNBits`, `block_size=128`, `accuracy_level=4`) en Talker y Code Predictor; FP32 exacto en RMSNorms, `codec_head`, decoder y encoders; BF16 en embeddings (mmap'd) |
| Idiomas soportados | en, zh, es, fr, de, it, ja, ko, pt, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), más ficheros `.npy` (BF16 uint16 memory-mapped) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign es un speech language model discreto a 12 Hz compuesto por un Talker de 28 capas y 1.7B parámetros, un Code Predictor de 5 capas con proyección `small_to_mtp_projection` (2048→1024) y 15 cabezas LM planas, y un decoder de audio FP32 de longitud dinámica que genera PCM a 24 kHz. El diseño de voice design permite sintetizar voces nuevas a partir de una instrucción textual en lenguaje natural, sin necesidad de audio de referencia.

La exportación ONNX realizada por iNdioNicarao aplica una estrategia de precisión híbrida: cuantización INT8 simétrica weight-only con kernels dinámicos MLAS (`MlasDynamicQGemm`, AVX2/VNNI en x64 y sdot NEON en ARM64), separación de las 15 cabezas del Code Predictor en sesiones ONNX planas para reducir la sobrecarga de subgrafos `If`, y preservación en FP32 exacto de las fronteras acústicas (RMSNorms, `codec_head`, decoder y encoders) para mantener el 100% de acuerdo con el codebook RVQ del modelo original. Los embeddings se almacenan en BF16 memory-mapped, eliminando la dependencia de PyTorch en tiempo de ejecución. No se dispone de información sobre el dataset de entrenamiento, número de tokens o si se aplicó RLHF/DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz con decoder de 12 Hz.
- Voice design: creación de voces nuevas a partir de descripciones en lenguaje natural (personaje, edad, timbre, cadencia, etc.).
- Soporte multilingüe en diez idiomas: inglés, chino, español, francés, alemán, italiano, japonés, coreano, portugués y ruso.
- Generación de audio de longitud dinámica (no limitada a duraciones fijas).
- Inferencia en CPU sin PyTorch (solo `numpy`, `onnxruntime`, `tokenizers`, `scipy`).
- Compatible con ARM64 (Snapdragon X Elite) y x64.
- No se menciona soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento en la información disponible.
- El modelo base permite clonación de voz zero-shot y multi-expresión (según la model card, mediante el pack Base y `--ref-audio`).

## Casos de uso

- Audiolibros y narración con múltiples personajes: el modelo genera voces distintas a partir de descripciones textuales, y el flujo recomendado por el autor permite audicionar una voz de 5-10 segundos con VoiceDesign y luego fijarla como referencia en el pack Base para mantener timbre consistente en miles de líneas de diálogo.
- Doblaje automático de vídeo: al soportar diez idiomas y voice design, se pueden generar pistas de voz con personajes definidos por descripción, ejecutándose en local sin subir contenido a la nube.
- Asistentes de voz embebidos en dispositivos ARM64 (Snapdragon): el pack Q8 con pico de 2.57 GiB de RAM y ajuste de hilos por clúster Oryon permite desplegar TTS offline en portátiles o dispositivos con CPU ARM64.
- Prototipado de personajes para videojuegos: generación rápida de audiciones de voz a partir de descripciones ("capitán de barco anciano con cadencia lenta") para casting de personajes antes de la grabación final.
- Accesibilidad y lectura de contenido: conversión de EPUB/PDF a audio M4B en local, con la ventaja de privacidad offline y sin suscripción a servicios en la nube.
- Generación de voz en entornos sin GPU: al no requerir PyTorch ni GPU, se puede integrar en servidores CPU, contenedores ligeros o pipelines de CI para pruebas de regresión de audio con WER verificable mediante `whisper-large-v3-turbo`.

## Benchmarks y rendimiento

| Metrica | PyTorch FP32 CPU | ONNX Q8 (`MatMulNBits`) | Mejora |
|---|---|---|---|
| Tamano de descarga | 4.52 GB | 2.87 GB (2.67 GiB) | 36% menor |
| RTF medio (5 personas, EN/ES/RU/ZH) | 6.79x | 2.39x | 2.84x mas rapido |
| Pico de RAM (working set) | 11,404 MiB (11.14 GiB) | 2,632 MiB (2.57 GiB) | 4.33x menos RAM |
| WER (`whisper-large-v3-turbo`) | 0.00% (0/67) | 0.00% (0/67) | +0.00 pp |
| Degeneraciones / EOS run-ons | 0/5 | 0/5 | Limpio |

Datos medidos en CPU x64 con `onnxruntime 1.24.4`. El autor reporta además que, en ARM64 Snapdragon X Elite, fijar los hilos intra-op del Talker y Code Predictor en 2-4 evita bloqueos entre clústeres y resulta casi 2x más rápido que con 12 hilos.

## Requisitos de hardware

- VRAM: no aplica (inferencia en CPU); pico de RAM de 2.57 GiB según benchmark del autor.
- GPU recomendadas: no aplica para este pack (diseñado para CPU x64 y ARM64).
- Cabe en CPU consumer: sí; en x64 con AVX2/VNNI y en ARM64 con sdot NEON.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), script `run_onnx.py` incluido en el repo, y la aplicación QWEN TTS Studio para Windows 11 (x64 y Snapdragon ARM64).
- Latencia y throughput: RTF medio de 2.39x en x64 (5 personas, EN/ES/RU/ZH); no se proporcionan cifras de throughput en tiempo real ni latencia por petición.
- Tamaño en disco: ~2.87 GB (2.67 GiB) de pesos; el repo ocupa 2.9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX (este) | 1.7B | No disponible | RTF 2.39x en CPU x64; WER 0.00% | Apache 2.0 | Hugging Face (ONNX) |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (PyTorch) | 1.7B | No disponible | RTF 6.79x en CPU x64; 11.14 GiB RAM | Apache 2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base-ONNX | 1.7B | No disponible | No disponible | Apache 2.0 | Hugging Face (ONNX) |
| Otros TTS open source (p. ej. XTTS, Bark) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los packs de la misma familia Qwen3-TTS referenciados en la información disponible; no se han proporcionado datos de benchmarks frente a modelos TTS de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de voz, puede reflejar sesgos de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: en TTS se manifiesta como prosodia incorrecta, pronunciación errónea o degeneraciones; el autor reporta 0/5 degeneraciones en su benchmark, pero no hay garantía en producción.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a los diez idiomas listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: el pack está optimizado para CPU y no para GPU; el rendimiento depende de las instrucciones SIMD disponibles (AVX2/VNNI en x64, sdot NEON en ARM64). El modelo base es de diciembre de 2026 según la fecha de creación del repo, por lo que su ecosistema puede ser reciente. La model card promociona una aplicación de terceros (QWEN TTS Studio) y no debe interpretarse como parte del modelo.
- La cuantización Q8 degrada menos que 4-bit según el autor, pero no se han publicado métricas de similitud de hablante ni de calidad subjetiva (MOS) en la información disponible.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Pack Base ONNX (clonación de voz): https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX
- Aplicación QWEN TTS Studio (Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Script de inferencia: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX/resolve/main/run_onnx.py
