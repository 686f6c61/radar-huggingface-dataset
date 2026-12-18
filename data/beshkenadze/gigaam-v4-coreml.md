# beshkenadze/gigaam-v4-coreml

## Resumen

GigaAM v4 Core ML es una conversión del checkpoint oficial GigaAM v4 RNN-T de ai-sage a Core ML, orientada a ejecución local en Apple Silicon. El autor, beshkenadze, mantiene el encoder en Core ML con pesos FP16 y reimplementa en Swift y Accelerate el frontend log-mel y las redes de predicción y conjunción del RNN-T en FP32. No hay fine-tuning: se usa la cabeza E2E original para puntuación, mayúsculas y números.

El modelo resuelve reconocimiento automático de voz (ASR) en ruso completamente offline, con una ventana de 30 segundos por fragmento y un vocabulario de 1.024 piezas más el token blank. Es relevante porque permite dictado en dispositivo en macOS/iOS 17+ sin depender de servicios en la nube, con una precisión equivalente al modelo PyTorch original en GPU (WER normalizado del 6,48 % en FLEURS ruso con CPU+GPU frente al 6,48 % en RTX 4090 FP16).

El repositorio ocupa 0,5 GB e incluye el encoder compilado, la cabeza en `head.bin`, los ficheros `gigaam.json` y `vocab.json`, y el código Swift de ejecución. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder + prediction network + joint network); encoder exportado a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (480.000 muestras a 16 kHz); entradas más largas se trocean en fronteras fijas reiniciando el estado recurrente |
| Tipos de cuantizacion | encoder en FP16; redes de predicción y conjunción en FP32; frontend log-mel en FP32 |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT (copyright 2026 Giga) |
| Formato de pesos | Core ML (`Encoder.mlmodelc` o `Encoder.mlpackage`), `head.bin` (Float32 little-endian), `gigaam.json`, `vocab.json` |

## Arquitectura y entrenamiento

La conversión parte del checkpoint oficial GigaAM v4 RNN-T de ai-sage, sin fine-tuning adicional. El encoder se exporta a Core ML con pesos FP16 y recibe características log-mel de 64 bandas HTK, ventana Hann periódica, FFT de tamaño 320, hop 160 y sin centrado; la entrada tiene forma `[1, 64, 2999]` en Float32 junto con `length` (Int32) indicando el número real de frames mel. Las salidas son `encoded` (Float32, `[1, 750, 768]`) y `encoded_len` (Int32).

El frontend log-mel y las redes de predicción y conjunción se ejecutan en CPU mediante Swift y Accelerate en FP32. El decodificador greedy usa un vocabulario de 1.024 piezas con blank ID 1024 y un máximo de 10 símbolos no blank por frame. Los offsets de tensor en `gigaam.json` son bytes dentro de `head.bin`. La exportación es solo offline: no expone la API de streaming ni la cabeza cruda del modelo original. El script `tools/convert.py` verifica los ficheros upstream contra sumas SHA-256 fijadas antes de importar el código de modelado y compara el wrapper exportado con el encoder PyTorch original.

## Capacidades

- Reconocimiento automático de voz en ruso, offline, sobre audio mono a 16 kHz en Float32 PCM.
- Puntuación, mayúsculas y normalización de números mediante la cabeza E2E del checkpoint original.
- Decodificación greedy RNN-T con vocabulario de 1.024 piezas y blank ID 1024.
- Ejecución en dispositivo en Apple Silicon con Core ML (CPU, GPU o Neural Engine configurables).
- Procesamiento por ventanas de hasta 30 segundos; entradas más largas se segmentan en fronteras fijas reiniciando el estado recurrente.
- No expone streaming, tool calling, agentes, visión ni capacidades multilingües más allá del ruso.

## Casos de uso

- Dictado en macOS: integrar el reconocedor en una app de escritorio que capture audio del micrófono a 16 kHz y llame a `GigaAMV4.correct(samples)` fuera del actor principal, reutilizando una única instancia de forma serial. Adecuado por su ejecución completamente local y su WER del 6,48 % en FLEURS ruso.
- Transcripción de reuniones en ruso: segmentar la grabación con detección de actividad de voz y pasar cada segmento de hasta 30 s al modelo, evitando los cortes en fronteras fijas que reinician el estado recurrente.
- Subtitulado offline de contenido en ruso: procesar lotes de audio en un Mac con M1 Max o superior usando `.cpuAndGPU` para el encoder, con la cabeza y el frontend en CPU.
- Aplicaciones iOS 17+ sin conexión: compilar `Encoder.mlpackage` con Xcode y empaquetar el runtime Swift para dictado en dispositivo; el autor advierte de que no hay validación en iPhone físico.
- Preprocesado de corpus en investigación: transcribir conjuntos de audio en ruso localmente para etiquetado o evaluación, aprovechando la reproducibilidad verificada (774 de 775 transcripciones idénticas al run CUDA FP16).
- Integración en pipelines de accesibilidad: dictado para usuarios con movilidad reducida en entornos sin red, con latencia determinista al no depender de servicios externos.

## Benchmarks y rendimiento

Evaluación sobre Omni Bench `asr.fleurs.ru.v1`, split de test ruso de Google FLEURS: 775 grabaciones y 14.752 palabras de referencia normalizadas, mismo audio y troceado de 30 s. Menor WER es mejor.

| Ejecución | Errores de palabra | WER normalizado | WER ortográfico |
|---|---:|---:|---:|
| PyTorch original, RTX 4090, encoder FP16 | 956 | 6,48 % | 9,49 % |
| PyTorch original, RTX 4090, encoder FP32 | 957 | 6,49 % | 9,49 % |
| Esta exportación, CPU + GPU | 956 | 6,48 % | 9,49 % |
| Esta exportación, solo CPU | 954 | 6,47 % | 9,48 % |
| Esta exportación, CPU + Neural Engine | 1.226 | 8,31 % | 13,60 % |

En un M1 Max (macOS 27.2.1, Xcode 27.3), las ejecuciones CPU + GPU y CUDA FP16 coincidieron en 774 de 775 transcripciones normalizadas y el recuento de errores fue idéntico en todas las grabaciones. El build final reprodujo las 775 transcripciones CPU + GPU literalmente. Con `.all` y `.cpuAndNeuralEngine`, MLComputePlan prefirió el Neural Engine para 1.479 de 1.487 operaciones no constantes; con `.cpuAndGPU`, prefirió la GPU para las 1.487. Estos datos describen planes de ejecución, no miden utilización de hardware ni aíslan la causa de la diferencia de precisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB y el encoder se ejecuta en FP16, por lo que la huella es reducida.
- GPU recomendadas: Apple Silicon (M1 Max probado por el autor); en el modelo original, RTX 4090 con encoder FP16 o FP32.
- Cabe en GPU de consumo: sí, en Apple Silicon; el modelo original cabe en RTX 4090.
- Opciones de despliegue: Core ML en macOS/iOS 17+ con el runtime Swift incluido; el checkpoint original se ejecuta con PyTorch/CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuración recomendada: `.cpuAndGPU` para el encoder en M1 Max; permitir el Neural Engine elevó el WER de 6,48 % a 8,31 % en las pruebas del autor.
- Nota de ejecución: pasar audio mono a 16 kHz en Float32 PCM, ejecutar fuera del actor principal y reutilizar una instancia de forma serial.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM v4 Core ML (este) | RNN-T en Core ML, offline | ru | 30 s por ventana | MIT | Hugging Face, repo de 0,5 GB |
| GigaAM v4 original (ai-sage) | RNN-T PyTorch, con streaming | ru | no disponible | MIT (según este repo) | Hugging Face |
| Whisper (OpenAI) | Encoder-decoder transformer | multilingüe | 30 s por ventana | MIT | Hugging Face, múltiples runtimes |

No se dispone de datos de benchmarks de Whisper ni del GigaAM v4 original en la información proporcionada para comparar WER directamente.

## Limitaciones y advertencias

- Solo reconoce ruso; no hay soporte multilingüe.
- Exportación exclusivamente offline: no expone la API de streaming ni la cabeza cruda del modelo original.
- Ventana máxima de 30 s (480.000 muestras); las entradas más largas se trocean en fronteras fijas reiniciando el estado recurrente, lo que puede degradar la precisión en grabaciones largas. El autor recomienda segmentación consciente del habla.
- En M1 Max, habilitar el Neural Engine degradó el WER de 6,48 % a 8,31 %; el resultado es específico del modelo, sistema operativo y hardware probados y debe revalidarse en cada dispositivo objetivo.
- La conversión apunta a iOS 17+ y el runtime Swift solo se ha probado en macOS, sin validación en iPhone físico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de usuarios y soporte limitado.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- Licencia MIT permite uso comercial, pero se recomienda revisar la licencia del checkpoint upstream ai-sage/GigaAM-v4.

## Enlaces

- Hugging Face: https://huggingface.co/beshkenadze/gigaam-v4-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Checkpoint upstream concreto: https://huggingface.co/ai-sage/GigaAM-v4/tree/180301a192bb45bc2b2ca122e0d4aab24ffe7a96
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
