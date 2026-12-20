# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX es un paquete de inferencia en formato ONNX del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice de Qwen, exportado y cuantizado por iNdioNicarao. El paquete emplea una cuantización híbrida Q8 (`MatMulNBits` con `block_size=128` y `accuracy_level=4`) combinada con capas en FP32 exacto en las fronteras acústicas, y está diseñado para ejecutarse en CPU sin PyTorch, con soporte específico para ARM64 (Snapdragon) y x64.

El modelo base es un LM de voz discreto a 12 Hz de 1.7B parámetros que genera habla expresiva controlable mediante instrucciones en lenguaje natural y dispone de voces predefinidas en 10 idiomas (en, zh, ja, ko, de, fr, ru, pt, es, it). La relevancia de esta variante ONNX radica en que reduce el peso de descarga un 36% (de 4.52 GB a 2.87 GB), el uso de RAM un 4.32× (de 11.14 GiB a 2.58 GiB) y acelera la inferencia 2.97× en CPU, manteniendo un WER idéntico (0.00%) frente al original en FP32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LM de voz discreto a 12 Hz (Talker de 28 capas + Code Predictor de 5 capas) |
| Parámetros totales | 1.7B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 (`MatMulNBits`, `block_size=128`, `accuracy_level=4`) en Talker y Code Predictor; FP32 exacto en RMSNorms, `codec_head`, decoder y encoders |
| Idiomas soportados | en, zh, es, fr, de, it, ja, ko, pt, ru |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (Q8 `MatMulNBits` + FP32), `.npy` BF16 para embeddings de texto |
| Tamaño del repositorio | 2.9 GB |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces integradas | vivian, serena, ryan, aiden, eric, dylan, uncle_fu, ono_anna, sohee |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice es un LM de voz discreto que opera a 12 Hz, compuesto por un Talker de 28 capas y un Code Predictor de 5 capas que generan tokens de audio RVQ (residual vector quantization). Esta variante ONNX es una exportación cuantizada del modelo base, no un entrenamiento nuevo. La cuantización es híbrida: las capas lineales del Talker y del Code Predictor usan Q8 simétrico weight-only con `MatMulNBits` (`block_size=128`, `accuracy_level=4`) para activar los kernels dinámicos INT8×INT8 MLAS (`MlasDynamicQGemm` con AVX2/VNNI en x64 y `sdot` NEON en ARM64), mientras que las fronteras acústicas (RMSNorms, `codec_head`, `decoder_12hz_fp32.onnx`, `speaker_encoder.onnx` y `speech_encoder_12hz.onnx`) permanecen en FP32 exacto.

Entre las optimizaciones destacadas figuran la división de las cabezas del Code Predictor (`code_predictor.lm_head[0..14]`) en 15 sesiones ONNX planas de una sola operación (`cp_heads/head_{0..14}_q8.onnx`, `allow_spinning=0`), que reduce la sobrecarga de las subcabezas de 100.9 ms/frame a 3.35 ms/frame, y un runtime con memoria mapeada sin PyTorch que carga los embeddings de texto en BF16 (`text_embed_bf16.npy`, 622 MB). El resultado declarado es una concordancia del 100.00% en el libro de códigos RVQ y un 0.00% de pérdida de WER frente a PyTorch FP32. No se dispone de información sobre datasets de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz expresiva con instrucciones de actuación y emoción en lenguaje natural (`--instruct`), por ejemplo tono, ritmo y estilo.
- 10 idiomas: inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- 9 voces predefinidas integradas (vivian, serena, ryan, aiden, eric, dylan, uncle_fu, ono_anna, sohee).
- Control de emociones y estilo mediante prompts descriptivos, con muestras verificadas de narración radiofónica, suspense y audiolibro.
- Capacidades de clonación de voz y diseño de voz mencionadas en la aplicación QWEN TTS Studio; los packs Base incluyen `speaker_encoder.onnx` y `speech_encoder_12hz.onnx`.
- Inferencia en CPU sin PyTorch usando `onnxruntime`, `numpy`, `tokenizers` y `scipy`.
- Soporte de ejecución en x64 y ARM64 (Snapdragon).
- No se menciona soporte de tool calling ni de agentes (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros locales: el modelo puede narrar capítulos completos con emoción de narrador (`--instruct`) y voces por personaje, ejecutándose en CPU con 2.58 GiB de RAM, lo que permite generar M4B en portátiles de 8 GB sin GPU.
- Atención al cliente automatizada: síntesis de respuestas de voz en 10 idiomas con tono controlable (calmado, urgente, amable) para IVR y asistentes telefónicos, aprovechando la inferencia local sin dependencia de la nube.
- Doblaje y locución de vídeo: generación de pistas de voz con estilo específico (radio nocturna, susurro de suspense) para auto-doblaje de vídeos, gracias a las instrucciones de actuación en lenguaje natural.
- Accesibilidad y lectores de pantalla: conversión de texto a voz en dispositivos ARM64 (Snapdragon) y portátiles sin GPU, con 2.87 GB de descarga y ejecución offline.
- Prototipado rápido de TTS: evaluación de voces y estilos con `run_onnx.py` (~300 líneas, solo numpy + onnxruntime) sin instalar PyTorch ni CUDA, útil en CI o entornos restringidos.
- Contenido multilingüe: generación de locuciones en español, francés, alemán, japonés o coreano con la misma voz y control de estilo, para campañas o e-learning.
- Integración en aplicaciones de escritorio: uso del paquete ONNX como backend en apps nativas de Windows (x64 y ARM64) para privacidad 100% offline.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en CPU x64 con `onnxruntime 1.24.4` y WER calculado con `whisper-large-v3-turbo`:

| Métrica | PyTorch FP32 CPU | ONNX Q8 (`MatMulNBits`) | Mejora |
|---|---|---|---|
| Tamaño de descarga | 4.52 GB | 2.87 GB (2.67 GiB) | 36% menor |
| RTF medio (EN/RU/ES/FR/ZH + prompts de actuación) | 6.98× | 2.35× | 2.97× más rápido |
| RAM pico (working set) | 11,403 MiB (11.14 GiB) | 2,641 MiB (2.58 GiB) | 4.32× menos |
| WER (`whisper-large-v3-turbo`) | 0.00% (0/80) | 0.00% (0/80) | +0.00 pp |
| Degeneraciones / EOS run-ons | 0 / 7 | 0 / 7 | limpio |

No se han publicado resultados de benchmarks comparativos frente a otros modelos TTS en la información disponible.

## Requisitos de hardware

- RAM estimada para inferencia: 2.58 GiB de working set pico con el paquete Q8; cabe en portátiles de 8 GB.
- GPU: no se requiere GPU; el paquete está optimizado para CPU con `MlasDynamicQGemm` (AVX2/VNNI en x64, `sdot` NEON en ARM64).
- Compatibilidad consumer: ejecutable en CPU x64 convencional y en ARM64 (Snapdragon); no se documentan requisitos de VRAM porque la inferencia es en CPU.
- Opciones de despliegue: `onnxruntime` con el script `run_onnx.py` incluido; también la aplicación QWEN TTS Studio para Windows 11 (x64 y Snapdragon ARM64) desde Microsoft Store. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF medio de 2.35× en CPU x64 (frente a 6.98× en PyTorch FP32); la sobrecarga de las subcabezas del Code Predictor se reduce a 3.35 ms/frame.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / cuantización | RAM pico | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice (PyTorch FP32) | 1.7B | FP32 | 11.14 GiB | 6.98× | Apache-2.0 |
| Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX (esta ficha) | 1.7B | ONNX Q8 + FP32 | 2.58 GiB | 2.35× | Apache-2.0 |
| Exportaciones FP32 ONNX citadas en la model card | 1.7B | ONNX FP32 | no disponible | no disponible | Apache-2.0 |
| Exportaciones 4-bit RTN citadas en la model card | 1.7B | 4-bit RTN | no disponible | no disponible | Apache-2.0 |

La model card advierte de que las exportaciones 4-bit RTN degradan la prosodia, el WER de pronunciación y la similitud de hablante en LMs de voz discretos a 12 Hz. No se dispone de comparativas con otros modelos TTS de terceros en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q8 está calibrada para CPU; no se documenta su rendimiento en GPU ni en otros backends.
- La model card advierte de que cuantizaciones más agresivas (4-bit RTN) degradan prosodia, pronunciación y similitud de hablante en este tipo de modelos; no conviene sustituir el layout híbrido Q8+FP32 sin validar.
- Los benchmarks son autoinformados por el autor y se limitan a un conjunto de 80 muestras con `whisper-large-v3-turbo`; no hay evaluación independiente.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones de contexto del modelo base.
- El paquete incluye código de ejecución (`run_onnx.py`) y promociona una aplicación de terceros (QWEN TTS Studio); conviene auditar el script antes de usarlo en producción.
- La clonación de voz y el diseño de voz tienen implicaciones legales y éticas (suplantación, deepfakes); la licencia Apache-2.0 no exime de las obligaciones legales sobre consentimiento y uso de la voz.
- No se documenta el número máximo de tokens de entrada ni la longitud máxima de audio generable.

## Enlaces

- Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Aplicación QWEN TTS Studio (Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Muestras de audio: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX/resolve/main/samples/en_radio_host.wav, https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX/resolve/main/samples/en_suspense_whisper.wav, https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX/resolve/main/samples/es_storyteller.wav
- Script de inferencia: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX/resolve/main/run_onnx.py
