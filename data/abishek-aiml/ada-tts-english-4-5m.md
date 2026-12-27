# abishek-aiml/ada-tts-english-4.5m

## Resumen

ADA-TTS 4.5M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario de Hugging Face abishek-aiml. Se trata de un modelo extremadamente compacto: 4,5 millones de parámetros que ocupan aproximadamente 21 MB en formato ONNX, diseñado para ejecutarse en la CPU de un portátil convencional sin necesidad de GPU, PyTorch ni dependencias pesadas (solo `onnxruntime` y `numpy`).

El modelo genera una única voz femenina en inglés y resuelve el problema de la síntesis de voz en dispositivos con recursos muy limitados (on-device, CPU-only), donde los modelos habituales de TTS (Piper, Kokoro, etc.) requieren entre 63 MB y 327 MB. Según el autor, se ejecuta unas 150 veces más rápido que el tiempo real.

Su relevancia radica en que demuestra que es posible obtener una inteligibilidad (medida como tasa de error de palabras mediante reconocedores automáticos) comparable a modelos de hasta 80 veces más parámetros con solo 21 MB de peso, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (red neuronal TTS propietaria del autor, 4,5M parámetros); detalles internos no disponibles |
| Parametros totales | 4,5 millones (4.5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa el texto frase a frase) |
| Tipos de cuantizacion | No disponible (distribución en ONNX, 21 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la receta y red **tiny-voca** (4,5M parámetros), entrenada desde cero durante 60.000 pasos en una única GPU de portátil. Incluye un fonemizador propio llamado **dizione**, del mismo autor (Muhammed Nazeem, Apache 2.0), que se distribuye dentro del repositorio. La arquitectura interna concreta (transformer, difusión, etc.) no está detallada en la información disponible.

Los datos de entrenamiento consisten en 21,4 horas de audio **íntegramente sintético**, generado con **Qwen3-TTS** a partir de una descripción textual de la voz; no se grabó ni clonó a ninguna persona. Las frases de texto proceden de SODA (Allen Institute for AI, CC BY 4.0), LJSpeech (dominio público) y Taskmaster (Google, CC BY 4.0), y los fonemas del CMU Pronouncing Dictionary (BSD). El checkpoint final se seleccionó sobre un conjunto de validación separado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en inglés con una única voz femenina ("warm" por defecto).
- Normalización de números, monedas y horas a palabras (por ejemplo, "Dr. Rao paid $250 at 10:30").
- Procesamiento de textos largos frase a frase.
- Estilos experimentales: `warm` (por defecto), `intimate`, `happy` y `sad`; según el autor, solo `sad` se distingue claramente por tono.
- Ejecución en CPU con solo `onnxruntime` y `numpy`; sin GPU ni PyTorch.
- Salida de audio float32 a 24.000 Hz.
- No soporta otros idiomas ni otros guiones; el texto en otros alfabetos se rechaza.

## Casos de uso

- **Lectura de notificaciones y accesibilidad en aplicaciones de escritorio o móviles**: el modelo cabe en 21 MB y se ejecuta en CPU, por lo que puede empaquetarse en aplicaciones locales para leer avisos, correos o mensajes sin conexión a la nube.
- **Asistentes de voz embebidos en dispositivos IoT o Raspberry Pi**: al requerir solo `onnxruntime` y `numpy`, es viable en placas sin GPU, con latencia muy baja (según el autor, unas 150 veces más rápido que el tiempo real).
- **Síntesis de voz para pruebas y desarrollo**: permite generar audios de prueba en pipelines de CI sin GPU ni servicios externos, al ser un único bloque ONNX de 21 MB.
- **Lectura de documentos y artículos largos**: el modelo divide el texto en frases y lee secuencialmente, adecuado para lectores de pantalla o convertidores de texto a audio en el navegador o en local.
- **Sistemas de megafonía o interfaces de voz offline**: para entornos sin conectividad (aulas, fábricas, transporte) donde se necesita una voz femenina en inglés con normalización de números y horas.
- **Prototipado de interfaces conversacionales**: como componente TTS en prototipos de asistentes que combinan un LLM y un módulo de voz local, sin depender de API de terceros.
- **Generación de audiotutoriales o podcasts sintéticos en inglés a partir de texto**: con la advertencia de no presentar la voz como una grabación real de una persona.

## Benchmarks y rendimiento

El autor publica una medición de claridad en términos de **tasa de error de palabras (%)** usando dos reconocedores automáticos sobre 498 frases de LJSpeech y 200 de FLORES. En cada celda, el primer valor corresponde al reconocedor propio del autor y el segundo a wav2vec2 (menor es mejor).

| Voz | Tamano | LJSpeech (propio / wav2vec2) | FLORES (propio / wav2vec2) |
|---|---|---|---|
| **ADA-TTS 4.5M** | 21 MB | 4,6 / 3,0 | 6,9 / 11,4 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Kokoro 82M | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Piper, lessac medium | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Conclusiones declaradas por el autor: ADA-TTS 4.5M es más claro que Piper en 4 de 4 comprobaciones; no hay diferencia clara frente a Kitten, Pocket TTS y Supertonic en ninguna de las 4 comprobaciones; Kokoro es más claro en 1 de 4 comprobaciones. No se comparan otras voces de menos de 10M parámetros. El autor subraya que la tabla mide inteligibilidad, no naturalidad. Los datos completos están en el dataset [ada-tts-english-bench](https://huggingface.co/datasets/abishek-aiml/ada-tts-english-bench).

## Requisitos de hardware

- No requiere GPU: pensado para CPU con `onnxruntime` y `numpy`.
- Peso en disco: ~21 MB (formato ONNX).
- Consumo de memoria de inferencia: no disponible explícitamente; por tamaño de pesos (<25 MB) y activaciones típicas de TTS, previsiblemente por debajo de 1 GB en CPU, aunque no se publica cifra exacta.
- GPU recomendadas: no aplica; puede ejecutarse en cualquier CPU x86/ARM con Python.
- Cabe en cualquier consumer GPU o incluso sin GPU; no requiere VRAM dedicada.
- Opciones de despliegue: Python con `onnxruntime` (script incluido `ada_voice.py` y clase `Voice`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no son aplicables a TTS).
- Latencia y rendimiento: el autor indica que se ejecuta aproximadamente **150 veces más rápido que el tiempo real** en un portátil convencional; no se publica un valor de RTF más preciso ni throughput en segundos de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Peso | Licencia | Idiomas | Formato | Claridad (según tabla del autor) |
|---|---|---|---|---|---|---|
| **ADA-TTS 4.5M** | 4,5M | 21 MB | Apache 2.0 | en | ONNX | 4,6 / 3,0 (LJ) · 6,9 / 11,4 (FLORES) |
| Kitten TTS mini 0.8 | No disponible | 78 MB | No disponible en esta ficha | No disponible | No disponible | 4,5 / 2,9 · 6,5 / 11,1 |
| Pocket TTS | No disponible | 219 MB | No disponible en esta ficha | No disponible | No disponible | 4,7 / 3,0 · 6,8 / 11,3 |
| Kokoro 82M | 82M | 327 MB | No disponible en esta ficha | No disponible | No disponible | 4,4 / 2,6 · 6,5 / 11,6 |
| Piper (lessac medium) | No disponible | 63 MB | No disponible en esta ficha | No disponible | No disponible | 5,8 / 3,6 · 8,4 / 13,8 |

Otros datos de los modelos comparados (arquitectura, contexto, disponibilidad en hub) no están disponibles en la información proporcionada. La tabla se basa exclusivamente en las cifras publicadas por el autor.

## Limitaciones y advertencias

- **Un solo idioma y una sola voz**: solo inglés; rechaza texto en otros alfabetos. No soporta clonación ni multi-hablante.
- **Naturalidad no evaluada**: las métricas miden inteligibilidad (tasa de error de palabras), no calidad percibida; el propio autor lo advierte.
- **Estilos poco diferenciados**: `intimate` y `happy` suenan muy parecidos a `warm`; solo `sad` se distingue por tono.
- **Errores en nombres raros y palabras extranjeras**: el modelo puede leerlos incorrectamente.
- **Alucinación/artefactos**: propio de modelos TTS; no se documenta tasa de errores en frases fuera de distribución más allá de las pruebas citadas.
- **Procedencia del audio**: la voz se diseñó a partir de una descripción textual con Qwen3-TTS; el autor exige no usarla para hacerse pasar por la grabación de una persona real.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero se deben respetar las atribuciones de dependencias (tiny-voca, dizione, Qwen3-TTS Apache 2.0; CMUdict BSD; SODA y Taskmaster CC BY 4.0).
- **Madurez**: repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño de repo reportado 0.0 GB (inconsistente con los 21 MB citados), lo que sugiere un proyecto muy reciente o en construcción.
- **Ausencia de datos de arquitectura detallada**: no hay paper ni descripción técnica del interior de tiny-voca en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-tts-english-train
- Dataset de benchmarks: https://huggingface.co/datasets/abishek-aiml/ada-tts-english-bench
- Muestra de audio: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m/resolve/main/samples/hello.wav
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
