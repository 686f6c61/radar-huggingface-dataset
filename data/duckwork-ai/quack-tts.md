# duckwork-ai/quack-tts

## Resumen

Quack TTS es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por duckwork-ai, diseñado para ejecutarse en la CPU de un portátil sin necesidad de GPU. Con 35,5 millones de parámetros totales y un peso de descarga de unos 40 MB en cuantización int8, se posiciona como una alternativa ultraligera frente a modelos TTS de mayor tamaño como Kokoro, Pocket TTS o Qwen3-TTS. Incorpora dos voces predefinidas (Brook y Harbor) y un front-end de texto propio que normaliza números, fechas, códigos y símbolos.

La arquitectura sigue el estilo Matcha-TTS: un codificador de texto basado en transformer, un predictor de duración entrenado con búsqueda de alineamiento monótono y un decodificador de flow-matching que genera el espectrograma mel en 10 pasos. La síntesis de audio final la realiza Vocos (13,5M parámetros, licencia MIT) a 24 kHz. El modelo se entrenó desde cero sobre datos de audiolibros con licencia abierta (LibriTTS-R y HiFi-TTS).

Su relevancia actual reside en la combinación de tamaño mínimo, velocidad (13× tiempo real en un solo hilo de CPU de un Apple M4) y calidad competitiva: 1,85 % de WER en frases cotidianas y 85,4 % de acierto en frases difíciles (números de teléfono, fechas, URLs, matemáticas), superando en esta última métrica a modelos mucho más grandes como Kokoro 82M o Qwen3-TTS 0.6B. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (transformer encoder + duration predictor + flow-matching decoder) + vocoder Vocos |
| Parámetros totales | 35,5M (modelo acústico 16,4M + G2P 5,6M + Vocos 13,5M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (matrices de pesos en enteros de 8 bits, una escala por fila), float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0.0 GB según Hugging Face; el modelo se distribuye vía paquete Python y Swift) |

## Arquitectura y entrenamiento

El pipeline consta de cuatro etapas. Primero, un normalizador de texto basado en reglas que convierte texto escrito en palabras habladas ("$3.5M" → "three point five million dollars", "555-0143" → "five five five, zero one four three"). Segundo, la conversión a fonemas mediante el diccionario CMU Pronouncing Dictionary, con un modelo G2P de 5,6M parámetros para palabras desconocidas (nombres, términos nuevos) y deletreo de mayúsculas ("UPS" → "U P S"). Tercero, el modelo acústico de 16,4M parámetros al estilo Matcha-TTS: codificador de texto transformer, predictor de duración entrenado con monotonic alignment search y decodificador de flow-matching que genera el mel spectrogram completo de la frase en 10 pasos (no frame a frame). Cuarto, el vocoder Vocos de 13,5M parámetros (licencia MIT, pesos publicados sin modificar, almacenados en int8) que produce audio a 24 kHz.

El entrenamiento se realizó desde cero sobre voz de audiolibros con licencia abierta, usando los datasets LibriTTS-R y HiFi-TTS. Las dos voces (Brook y Harbor) son mezclas de dos lectores cada una (promedio de sus vectores de hablante), por lo que no corresponden a ninguna persona real; la tabla de hablantes por lector no forma parte de la release. No se menciona en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Síntesis de voz en inglés americano con dos voces: Brook (femenina) y Harbor (masculina).
- Normalización de texto integrada: números, fechas, horas, moneda, códigos, URLs, unidades y expresiones matemáticas.
- Conversión grafema-a-fonema para palabras fuera del diccionario CMU.
- Deletreo de siglas y mayúsculas.
- Generación de audio a 24 kHz en formato numpy float32 (Python) o array de Float (Swift).
- Ejecución en CPU sin GPU, con inferencia 13× más rápida que tiempo real en un hilo de CPU de Apple M4.
- Ejecución acelerada en GPU de Apple silicon mediante MLX (unos 0,1 s por frase típica en M4).
- No se mencionan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking.

## Casos de uso

- **Lectura de notificaciones y accesibilidad en aplicaciones de escritorio**: el modelo cabe en 40 MB y corre en CPU, por lo que puede integrarse en apps macOS o Linux para leer en voz alta correos, mensajes o alertas sin depender de servicios en la nube. La baja latencia (0,33 s hasta el primer audio) mantiene la interfaz fluida.
- **Asistentes de voz locales y offline**: al no requerir conexión ni GPU, es adecuado para dispositivos con privacidad estricta (asistentes de escritorio, terminales de kiosco) donde el texto no debe salir del equipo.
- **Lectura de datos estructurados y códigos**: su normalizador maneja números de teléfono, fechas, horas, importes y URLs con un 85 % de acierto en frases difíciles, lo que lo hace útil para sistemas de verificación de identidad por voz, lectura de tickets o confirmación de pedidos.
- **Prototipado rápido de interfaces de voz**: con `pip install quack-tts` y una API de dos líneas (`tts.speak(...)`), permite validar flujos conversacionales en horas sin infraestructura de inferencia.
- **Generación de audiolibros o pódcasts de bajo coste**: aunque limitado a dos voces, su velocidad (13× tiempo real en un solo hilo) permite procesar grandes volúmenes de texto en portátiles, útil para previsualizaciones o contenido interno.
- **Integración en apps Swift/iOS y macOS**: el paquete `quack-tts-swift` con MLX permite ejecutar el mismo modelo en la GPU del Mac, adecuado para apps nativas que necesiten TTS sin empaquetar dependencias pesadas.
- **Sistemas de alertas y telemetría**: lectura de logs, métricas o estados de sistema con pronunciación correcta de unidades y cifras, gracias al normalizador de unidades y matemáticas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con Whisper large-v3 como transcriptor y un juez LLM (Claude Opus 5.5) para las frases difíciles. WER sobre 500 frases cotidianas de LibriTTS-R test-clean; porcentaje de frases difíciles correctas sobre 500 frases del dataset Gradium TTS Hard Cases (20 categorías).

| Modelo | Voz | Parámetros | Descarga | WER cotidiano | Frases difíciles correctas |
|---|---|---|---|---|---|
| Phonon 31m (q8) | Easton | 31M | 65 MB | 1,89 % | 88,2 % |
| **Quack TTS** | **Harbor** | **35,5M** | **40 MB** | **1,85 %** | **85,4 %** |
| **Quack TTS** | **Brook** | **35,5M** | **40 MB** | **1,83 %** | **85,0 %** |
| Kokoro 82M | af_heart | 82M | 328 MB | 1,54 % | 73,4 % |
| Pocket TTS | alba | 100M | 219 MB | 1,44 % | 59,8 % |
| Kitten TTS Nano 0.8 (int8) | Jasper | 15M | 28 MB | 2,44 % | 54,6 % |
| Qwen3-TTS 0.6B | Ryan | 0,6B | 2.494 MB | 2,21 % | 51,8 % |
| Supertonic 3 | M1 | 99M | 398 MB | 1,51 % | 50,6 % |

La cuantización int8 no degrada de forma medible el WER en frases cotidianas (float32 → int8: Brook 1,83 % → 1,80 %; el dato de Harbor queda truncado en la información disponible).

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo completo ocupa unos 40 MB en int8 y puede residir en RAM de CPU.
- **GPU recomendadas**: no necesarias. Para aceleración, Apple silicon con MLX (M1/M2/M3/M4) mediante `quack-tts-swift`; no se mencionan requisitos para GPU NVIDIA.
- **Consumer GPU**: no aplica; el objetivo es ejecución en CPU de portátil. Cabe en cualquier equipo con unos pocos cientos de MB de RAM libre.
- **Opciones de despliegue**: paquete Python `quack-tts` (pip), paquete Swift `quack-tts-swift` con MLX, y los ficheros del repo de Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- **Latencia y throughput**: en Apple M4, 13× tiempo real con un solo hilo de CPU y 0,33 s hasta el primer audio de una frase típica; en GPU vía MLX, unos 0,1 s por frase típica.

## Comparativa con modelos similares

| Criterio | Quack TTS | Kokoro 82M | Pocket TTS | Kitten TTS Nano 0.8 |
|---|---|---|---|---|
| Parámetros | 35,5M | 82M | 100M | 15M |
| Descarga | 40 MB | 328 MB | 219 MB | 28 MB |
| WER cotidiano | 1,83–1,85 % | 1,54 % | 1,44 % | 2,44 % |
| Frases difíciles correctas | 85,0–85,4 % | 73,4 % | 59,8 % | 54,6 % |
| Idiomas | Inglés | No disponible en la información | No disponible en la información | No disponible en la información |
| Licencia | Apache 2.0 | No disponible en la información | No disponible en la información | No disponible en la información |
| Ejecución en CPU | Sí, 13× tiempo real (M4, 1 hilo) | No disponible en la información | No disponible en la información | No disponible en la información |

Quack TTS destaca por su manejo de texto difícil (números, fechas, URLs) frente a alternativas de tamaño similar o mayor, a costa de un WER cotidiano ligeramente superior al de Kokoro y Pocket TTS. Los datos de licencia e idiomas de los competidores no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés americano; no hay soporte multilingüe.
- Solo dos voces (Brook y Harbor), ambas mezclas sintéticas de lectores; no permite clonación de voz ni selección de hablantes individuales.
- El repositorio de Hugging Face figura con tamaño 0.0 GB, lo que sugiere que los pesos pueden distribuirse principalmente vía paquetes; conviene verificar la disponibilidad real de los ficheros antes de integrar.
- La evaluación de frases difíciles depende de un juez LLM (Claude Opus 5.5) y de Whisper large-v3, no de escucha humana sistemática; el propio autor reconoce que el juez puede pasar por alto errores que Whisper transcribe en la forma escrita (por ejemplo, un número leído como cantidad).
- Riesgo de alucinación o pronunciación incorrecta en palabras fuera del diccionario CMU y en siglas no contempladas por el G2P.
- No se documentan sesgos de género, acento o prosodia más allá de las dos voces disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el vocoder Vocos se distribuye bajo MIT y su atribución debe respetarse.
- No apto para aplicaciones que requieran contexto largo, razonamiento, tool calling o entrada multimodal; es exclusivamente un modelo TTS.
- La información sobre tokens de entrenamiento, composición exacta del dataset y proceso de alineación no está detallada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/duckwork-ai/quack-tts
- Repositorio Swift/MLX: https://github.com/duckwork-ai/quack-tts-swift
- Vocos (vocoder): https://huggingface.co/charactr/vocos-mel-24khz
- MLX: https://github.com/ml-explore/mlx
- MLX Swift: https://github.com/ml-explore/mlx-swift
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Dataset HiFi-TTS: https://huggingface.co/datasets/MikhailT/hifi-tts
- Dataset Gradium TTS Hard Cases: https://huggingface.co/datasets/gradium/tts-hard-sentences-202610
