# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX es una exportación cuantizada a ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-VoiceDesign de Qwen (Alibaba), preparada por el usuario iNdioNicarao. Se trata de un modelo de text-to-speech de 1.7B parámetros que permite diseñar voces nuevas a partir de una descripción en lenguaje natural (voice design), sin necesidad de audio de referencia. La versión ONNX emplea cuantización híbrida Q8 (MatMulNBits, block_size=128, accuracy_level=4) para inferencia en CPU, eliminando la dependencia de PyTorch.

El pack está orientado a despliegue local en CPU, incluyendo ARM64 (Snapdragon) y x64, con un tamaño de descarga de 2.87 GB y un pico de RAM de 2.57 GiB, frente a 11.14 GiB en PyTorch FP32. Según el autor, mantiene un 0.00% de WER respecto a la versión FP32 y acelera la inferencia 2.84× (RTF medio de 2.39× frente a 6.79×). Soporta diez idiomas: inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.

Su relevancia radica en que permite ejecutar un modelo TTS de calidad con diseño de voz en hardware consumer sin GPU, algo poco habitual en modelos de esta categoría, y con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de voz discreto a 12 Hz (Talker de 28 capas + Code Predictor de 5 capas) |
| Parámetros totales | 1.7B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 weight-only (MatMulNBits, block_size=128, accuracy_level=4) con fronteras acústicas en FP32 |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con sesiones separadas para cabezas del Code Predictor) |

## Arquitectura y entrenamiento

El modelo base es un modelo de lenguaje de voz discreto que opera a 12 Hz, compuesto por un Talker de 28 capas y un Code Predictor de 5 capas. La exportación ONNX mantiene la arquitectura original pero reorganiza los pesos: las capas del Talker y del Code Predictor usan cuantización simétrica weight-only Q8 con MatMulNBits (block_size=128, accuracy_level=4), lo que activa kernels dinámicos INT8×INT8 de MLAS (AVX2/VNNI en x64, sdot NEON en ARM64). Las RMSNorms y las fronteras acústicas permanecen en FP32 para preservar la calidad.

Una innovación destacable de esta exportación es la separación de las 15 cabezas del Code Predictor (`code_predictor.lm_head[0..14]`) en sesiones ONNX planas independientes, lo que reduce el overhead de las subcabezas de 100.9 ms/frame a 3.35 ms/frame. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en diez idiomas.
- Diseño de voz (voice design): genera una voz nueva a partir de una descripción en lenguaje natural (persona, edad, género, cadencia, timbre).
- Soporte multilingüe: en, zh, ja, ko, de, fr, ru, pt, es, it.
- Salida de audio a 24 kHz según los ejemplos de la model card.
- Inferencia en CPU sin dependencia de PyTorch (solo numpy, onnxruntime, tokenizers, scipy).
- Compatible con x64 y ARM64 (Snapdragon).
- No se indica soporte de tool calling, agentes ni visión (es un modelo TTS).

## Casos de uso

- Audiolibros y narración: generar voces de narrador consistentes a partir de descripciones textuales, con la posibilidad de fijar el timbre mediante un WAV de audición y reutilizarlo en el modelo Base.
- Doblaje automático de vídeo: sintetizar diálogos en varios idiomas con voces diseñadas por personaje, ejecutándose en local sin GPU.
- Asistentes de voz embebidos: integrar TTS en dispositivos ARM64 (Snapdragon) con 2.57 GiB de RAM pico, apto para hardware con recursos limitados.
- Prototipado de personajes para videojuegos: crear audiciones de voz (5–10 s) a partir de descripciones para casting rápido antes de producir el audio final.
- Accesibilidad: convertir texto en audio para lectores de pantalla o contenido educativo en entornos sin GPU.
- Generación de contenido en múltiples idiomas: producir locuciones en español, inglés, chino, etc., con una única instalación offline.
- Automatización de scripts multi-hablante: combinar varias voces diseñadas para escenas con diálogo, usando la app QWEN TTS Studio o el script `run_onnx.py`.

## Benchmarks y rendimiento

Datos publicados por el autor (CPU x64, onnxruntime 1.24.4, WER con whisper-large-v3-turbo):

| Métrica | PyTorch FP32 CPU | ONNX Q8 (MatMulNBits) | Mejora |
|---|---|---|---|
| Tamaño de descarga | 4.52 GB | 2.87 GB (2.67 GiB) | 36% menor |
| RTF medio (5 personas, EN/ES/RU/ZH) | 6.79× | 2.39× | 2.84× más rápido |
| Pico de RAM (working set) | 11,404 MiB (11.14 GiB) | 2,632 MiB (2.57 GiB) | 4.33× menos RAM |
| WER (whisper-large-v3-turbo) | 0.00% (0/67) | 0.00% (0/67) | +0.00 pp |
| Degeneración / EOS run-ons | 0/5 | 0/5 | Limpio |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. Pico de RAM de 2.57 GiB (working set) según el autor.
- GPU recomendadas: no requerida; el pack está optimizado para CPU.
- Cabe en hardware consumer: sí, en CPU x64 y ARM64 (Snapdragon) con al menos ~3 GB de RAM libre.
- Opciones de despliegue: ONNX Runtime (CPU), script `run_onnx.py` con numpy + onnxruntime + tokenizers + scipy; app QWEN TTS Studio para Windows 11 (x64 y ARM64).
- Latencia y throughput: RTF medio de 2.39× en CPU x64 (es decir, ~2.4 segundos de cómputo por segundo de audio) según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX (este) | 1.7B | no disponible | Apache-2.0 | ONNX Q8 | Voice design, CPU, 10 idiomas |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1.7B | no disponible | Apache-2.0 | PyTorch | Requiere GPU/PyTorch, 11.14 GiB RAM |
| Qwen3-TTS-12Hz-1.7B-Base-ONNX | 1.7B | no disponible | Apache-2.0 | ONNX | Clonación de voz con audio de referencia |

No se dispone de datos de benchmarks comparativos con otros modelos TTS (por ejemplo, XTTS, Bark, Piper) en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación de terceros (iNdioNicarao), no oficial de Qwen; la calidad y el mantenimiento dependen del autor.
- La cuantización Q8 puede introducir degradaciones en prosodia o similitud de hablante en casos no cubiertos por los benchmarks del autor (solo se reportan 5 personas y 67 palabras).
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en voces no occidentales.
- Riesgo de alucinación o degeneración en entradas largas o atípicas; el autor reporta 0/5 run-ons en su prueba, pero no hay garantía en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS.
- El contexto máximo no está documentado; textos muy largos podrían requerir fragmentación.
- La app QWEN TTS Studio tiene un tier gratuito y funciones de pago; el script `run_onnx.py` es independiente.

## Enlaces

- Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Modelo Base ONNX (clonación): https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX
- QWEN TTS Studio (Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Script de inferencia: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX/resolve/main/run_onnx.py
