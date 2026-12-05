# dandelionchase/canto-tts-nano-int8

## Resumen

canto-tts-nano-int8 es una conversión cuantizada a 8 bits del modelo de síntesis de voz typangaa/canto-tts-nano, un TTS de cantonés de Hong Kong afinado a partir de MOSS-TTS-Nano de OpenMOSS. El modelo original está pensado para síntesis de voz en cantonés con entrada fonémica en jyutping y capacidad de code-switching hacia inglés. Esta versión int8 mantiene intactos los grafos, la voz integrada y las interfaces de entrada y salida, y solo cambia el formato numérico de los pesos.

La relevancia de esta conversión es puramente de despliegue: reduce el tamaño de descarga de los ficheros necesarios para la síntesis de 716 MB a 233 MB (aproximadamente un tercio) y mejora el rendimiento en CPU. En un iPhone 12 Pro Max (A14) con ONNX Runtime en CPU, pasa de 1,2-1,6× tiempo real con el modelo fp32 a 2,45× tiempo real de forma sostenida, con un estado térmico "fair" en lugar de "serious". En un Mac con Apple silicon sube de 6,1× a 7,6-8,1× tiempo real.

El modelo se distribuye en formato ONNX y está orientado a inferencia on-device en dispositivos móviles y equipos de consumo donde el modelo de precisión completa resulta demasiado lento o demasiado grande. La licencia es Apache 2.0, igual que la del modelo original, y el repositorio ocupa 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS basado en MOSS-TTS-Nano (grafos ONNX de prefill, decode step y decodificación de frames de audio) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frase: prefill una vez por frase) |
| Tipos de cuantización | int8 dinámica (pesos int8 con signo, por canal; activaciones cuantizadas en tiempo de ejecución) |
| Idiomas soportados | yue (cantonés de Hong Kong), en (inglés, code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos .onnx con ficheros de datos .onnx.data) |

## Arquitectura y entrenamiento

El modelo es una conversión de formato del TTS original, no un reentrenamiento. La arquitectura subyacente es MOSS-TTS-Nano, un modelo de síntesis de voz de OpenMOSS, afinado por typangaa para cantonés de Hong Kong. La inferencia se organiza en varios grafos ONNX: `moss_tts_prefill` (una vez por frase), `moss_tts_decode_step` y `moss_tts_local_fixed_sampled_frame` (por cada frame de audio, a 12,5 frames por segundo) y `moss_audio_tokenizer_decode_full` para decodificar los frames en audio. El códec de audio (MOSS-Audio-Tokenizer-Nano-ONNX) se mantiene en precisión completa, sin cambios respecto al repositorio original.

La cuantización se aplica con ONNX Runtime 1.32 mediante `quantize_dynamic`: pesos int8 con signo, por canal, sobre operaciones `MatMul`, `Gemm` y `Gather`, incluyendo las que están dentro de subgrafos de bucle. Las activaciones se cuantizan en tiempo de ejecución. Tras la cuantización, los pesos de los grafos de prefill y decode step resultan idénticos byte a byte, por lo que se almacenan una sola vez en `moss_tts_decode_step.onnx.data` y el grafo de prefill los lee desde ahí. No se incluye el codificador del códec (solo necesario para clonación de voz) ni las variantes de grafo que no usa la ruta de muestreo "fixed". No se dispone de información sobre el dataset de entrenamiento, el número de tokens o el proceso de ajuste (RLHF/DPO) en la información proporcionada.

## Capacidades

- Síntesis de voz en cantonés de Hong Kong a partir de entrada fonémica en jyutping; el texto debe convertirse previamente a tokens de fonemas jyutping (por ejemplo, con `canto-hk-g2p` del SDK `canto-tts`).
- Code-switching entre cantonés e inglés dentro de la misma frase.
- Una única voz integrada, definida por los códigos de prompt incluidos en el manifiesto; no se incluye el codificador del códec, por lo que no hay clonación de voz en este repositorio.
- Generación de audio por frames a 12,5 frames por segundo con muestreo aleatorio (dos ejecuciones no suenan exactamente igual).
- Inferencia on-device en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multi-paso ni otras modalidades.

## Casos de uso

- Lectura de textos en cantonés en aplicaciones móviles: el modelo convierte texto a jyutping y sintetiza voz en el propio dispositivo a 2,45× tiempo real en un iPhone 12 Pro Max, sin enviar datos a la nube y con un consumo térmico contenido.
- Asistentes de voz offline para dispositivos con recursos limitados: al ocupar 233 MB de descarga y ejecutarse en CPU con 1-2 hilos en los grafos por frame, encaja en dispositivos embebidos o móviles de gama media donde el modelo fp32 no es viable.
- Accesibilidad para personas con discapacidad visual en entornos de habla cantonesa: lectura de notificaciones, mensajes y contenido de pantalla con una voz integrada y latencia baja en el propio terminal.
- Aprendizaje de cantonés: reproducción de frases con pronunciación jyutping y soporte de términos en inglés intercalados, útil en aplicaciones de idiomas que necesitan audio generado localmente.
- Prototipado web en navegador: el manifiesto `browser_poc_manifest.json` y los grafos ONNX permiten ejecutar la síntesis en el navegador mediante ONNX Runtime Web, sin backend.
- Sistemas de megafonía o kioscos interactivos en Hong Kong: generación de avisos y respuestas habladas en cantonés con code-switching a inglés para terminología técnica, ejecutándose en hardware de bajo coste.
- Pruebas de integración en pipelines de CI: al ser una conversión solo de formato, permite validar la ruta de inferencia int8 frente a la fp32 con el mismo SDK y los mismos grafos.

## Benchmarks y rendimiento

Los datos disponibles son medidas de velocidad de inferencia y tamaño, no benchmarks de calidad objetiva:

| Métrica | Original (fp32) | Este repositorio (int8) |
|---|---|---|
| Descarga (ficheros necesarios para síntesis) | 716 MB | 233 MB |
| iPhone 12 Pro Max (A14), ONNX Runtime CPU, ejecución bloqueada de 30 min | 1,2-1,6× tiempo real, estado térmico "serious" | 2,45× tiempo real sostenido, estado térmico "fair" |
| Mac con Apple silicon, ONNX Runtime CPU | 6,1× tiempo real | 7,6-8,1× tiempo real |

La calidad se evaluó mediante escucha comparativa con el original en frases cotidianas, de noticias y coloquiales: los tonos se mantienen aceptablemente para escucha diaria, aunque el autor recomienda el modelo original si la fidelidad tonal es prioritaria. No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU mediante ONNX Runtime. El modelo completo en int8 ocupa 233 MB en disco para los ficheros de síntesis.
- GPU: no se documenta uso de GPU; las medidas publicadas son todas en CPU (A14 y Apple silicon).
- Cabe en cualquier dispositivo de consumo con al menos unos 233 MB de almacenamiento libre y CPU compatible con ONNX Runtime; validado en iPhone 12 Pro Max y Mac con Apple silicon.
- Despliegue: ONNX Runtime (CPU y Web). El SDK de referencia es `canto-tts` (`ort_cpu_runtime.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Ajustes recomendados por el autor: desactivar el arena de memoria de CPU y los patrones de memoria (la caché key/value cambia de tamaño en cada paso), desactivar el prepacking de pesos en los grafos que se ejecutan una vez por frase (prefill y códec) y usar 1-2 hilos en los grafos por frame.
- Throughput: 2,45× tiempo real en iPhone 12 Pro Max y 7,6-8,1× tiempo real en Mac con Apple silicon. Latencia por frase no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canto-tts-nano-int8 (este) | no disponible | no disponible | 2,45× TR en A14; 7,6-8,1× TR en Mac | Apache 2.0 | ONNX, 233 MB |
| typangaa/canto-tts-nano (fp32) | no disponible | no disponible | 1,2-1,6× TR en A14; 6,1× TR en Mac | Apache 2.0 | ONNX, 716 MB |
| MOSS-TTS-Nano (OpenMOSS) | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Repositorio GitHub de OpenMOSS |

La comparativa se limita al modelo base y al modelo del que deriva; no se dispone de datos de otros TTS en cantonés en la información proporcionada.

## Limitaciones y advertencias

- La calidad tonal puede degradarse respecto al modelo fp32; el autor recomienda usar el original cuando la fidelidad de los tonos sea prioritaria.
- El muestreo es aleatorio: dos ejecuciones no producen exactamente el mismo audio, con cualquiera de los dos modelos.
- Requiere convertir el texto a jyutping antes de la síntesis; no acepta texto en caracteres chinos directamente.
- Solo una voz integrada; no hay clonación de voz porque no se incluye el codificador del códec.
- El manifiesto y los metadatos se copian sin cambios del original y siguen listando ficheros que no están incluidos (codificador del códec y variantes de grafo no usadas), lo que puede confundir en integraciones automáticas.
- Los grafos localizan sus ficheros de pesos por ruta relativa: es obligatorio mantener la estructura de carpetas.
- Idiomas limitados a cantonés e inglés; no se documenta soporte de mandarín ni de otras lenguas.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad objetiva.
- Licencia Apache 2.0, que permite uso comercial con atribución; el repositorio incluye `LICENSE` y `NOTICE` con la atribución a typangaa y OpenMOSS. No está afiliado ni respaldado por los autores de los modelos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dandelionchase/canto-tts-nano-int8
- Modelo base: https://huggingface.co/typangaa/canto-tts-nano
- MOSS-TTS (OpenMOSS): https://github.com/OpenMOSS/MOSS-TTS
- SDK canto-tts: https://github.com/typangaa/canto-tts
- Convertidor texto-jyutping canto-hk-g2p: https://github.com/typangaa/canto-hk-g2p
