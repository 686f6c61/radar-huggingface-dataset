# abishek-aiml/ada-tiny-voice

## Resumen

ADA-TTS 4.5M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario de Hugging Face abishek-aiml. Se trata de un modelo extremadamente compacto, con 4,5 millones de parámetros y un peso de repositorio de 21 MB en formato ONNX, diseñado para ejecutarse en CPU de portátiles convencionales sin necesidad de GPU ni de PyTorch, empleando únicamente `onnxruntime` y `numpy`.

El modelo ofrece una única voz femenina en inglés y se presenta como una alternativa ultraligera a sistemas TTS más pesados como Kokoro (82M), Piper o Pocket TTS. Según la model card, alcanza una velocidad aproximada de 150 veces el tiempo real en un procesador de portátil, lo que lo hace adecuado para despliegues en dispositivos con recursos muy limitados.

Su relevancia actual radica en la combinación de tamaño mínimo (21 MB), licencia Apache 2.0 permisiva y dependencias mínimas, lo que facilita la integración en aplicaciones de escritorio, sistemas embebidos o entornos sin aceleración hardware. El entrenamiento se realizó íntegramente con voz sintética generada por Qwen3-TTS, sin grabaciones de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (red neuronal TTS propietaria del autor, 4,5M parámetros) |
| Parametros totales | 4,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto oración a oración) |
| Tipos de cuantizacion | no disponible (pesos ya en formato ONNX compacto de 21 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo de salida | 24.000 Hz (float32) |
| Estilos de voz | warm (por defecto), intimate, happy, sad (experimentales) |
| Dependencias | onnxruntime, numpy, huggingface_hub |

## Arquitectura y entrenamiento

El modelo emplea la receta y red denominada **tiny-voca**, con 4,5 millones de parámetros, entrenada desde cero durante 60.000 pasos en una única GPU de portátil. El pipeline incluye el fonemizador **dizione**, también de Muhammed Nazeem, que convierte el texto en fonemas antes de la síntesis. La salida es audio float32 a 24 kHz.

Los datos de entrenamiento consisten en 21,4 horas de voz **completamente sintética** generada con Qwen3-TTS a partir de una descripción escrita de la voz; no se grabó ni clonó a ninguna persona real. El checkpoint guardado se seleccionó mediante un conjunto de validación separado. Las fuentes de texto para construir las frases de entrenamiento incluyen SODA (Allen Institute for AI, CC BY 4.0), LJSpeech (dominio público) y Taskmaster (Google, CC BY 4.0), y la pronunciación de palabras se apoya en el CMU Pronouncing Dictionary (BSD). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con una única voz femenina.
- Conversión automática de números, importes monetarios y horas a palabras (por ejemplo, "Dr. Rao paid $250 at 10:30").
- Procesamiento de textos largos dividiéndolos oración por oración.
- Estilos de voz experimentales: `warm` (por defecto), `intimate`, `happy` y `sad`; según la model card, solo `sad` se distingue claramente por tono.
- Ejecución en CPU sin GPU, sin PyTorch y sin eSpeak.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- Rechaza texto en alfabetos distintos del latino/inglés.

## Casos de uso

- **Lectura de notificaciones en aplicaciones de escritorio**: el modelo sintetiza avisos breves en CPU con dependencias mínimas (`onnxruntime` + `numpy`), adecuado para apps Electron o nativas que necesiten leer alertas sin añadir un runtime pesado.
- **Sistemas embebidos y dispositivos IoT**: con 21 MB de pesos y ejecución en CPU a ~150x tiempo real, cabe en dispositivos con poca RAM y sin acelerador, por ejemplo asistentes de voz para electrodomésticos o terminales de punto de venta.
- **Accesibilidad en herramientas de línea de comandos**: integración en scripts CLI que conviertan la salida de texto en audio para usuarios con discapacidad visual, sin requerir servicios en la nube.
- **Generación de audiolibros o podcasts de bajo coste**: el procesamiento oración a oración permite narrar textos largos en local, útil para prototipos o contenido interno donde no se requiere calidad de estudio.
- **Locuciones para vídeos de prototipado y demos**: al convertir correctamente números, dinero y horas a palabras, resulta práctico para generar narraciones de maquetas o tutoriales internos.
- **Pruebas automatizadas de pipelines de audio**: su velocidad (150x tiempo real) permite generar grandes lotes de audio sintético en CI para validar sistemas de ASR, detección de voz o procesado de señal.
- **Sustitución de Piper en entornos con restricciones de licencia o tamaño**: al ser Apache 2.0 y ocupar 21 MB frente a los 63 MB de Piper lessac medium, encaja en despliegues donde el espacio o la licencia son críticos.

## Benchmarks y rendimiento

La model card publica una comparativa de tasa de errores de palabra (%) evaluada con dos reconocedores de voz (uno propio y wav2vec2) sobre 498 frases de LJSpeech y 200 frases de FLORES. Menor es mejor. Formato: reconocedor propio / wav2vec2.

| Voz | Tamano | LJSpeech | FLORES |
|---|---|---|---|
| ADA-TTS 4.5M | 21 MB | 4,6 / 3,0 | 6,9 / 11,4 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Kokoro 82M | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Piper, lessac medium | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Según el autor, ADA-TTS 4.5M es más claro que Piper en las 4 comprobaciones, no muestra diferencias claras frente a Kitten, Pocket TTS y Supertonic, y Kokoro es más claro en 1 de 4 comprobaciones sin diferencias claras en el resto. Los datos completos están en el dataset `abishek-aiml/ada-tts-english-bench`. La métrica mide inteligibilidad, no naturalidad percibida.

## Requisitos de hardware

- **VRAM**: no requiere GPU; ejecución en CPU con `onnxruntime`. El repositorio ocupa 21 MB, por lo que la RAM necesaria es mínima (del orden de decenas de MB en inferencia).
- **GPU recomendadas**: no aplica; el modelo está pensado para CPU. Puede ejecutarse en cualquier CPU x86 o ARM moderna.
- **Consumer GPU**: no es necesario; funciona en portátiles convencionales.
- **Opciones de despliegue**: `onnxruntime` + `numpy` + `huggingface_hub` (flujo oficial mediante `ada_voice.py` o la clase `Voice`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- **Latencia y throughput**: aproximadamente 150 veces más rápido que el tiempo real en un procesador de portátil, según la model card.
- **Demo online**: disponible en el Space `abishek-aiml/ada-playground` (pestaña Voices, opción "English, tiny").

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Licencia | Formato | Notas |
|---|---|---|---|---|
| ADA-TTS 4.5M | 4,5M / 21 MB | Apache 2.0 | ONNX | Una voz inglesa, CPU, 150x tiempo real |
| Kitten TTS mini 0.8 | 78 MB | no disponible | no disponible | Inteligibilidad similar según la tabla del autor |
| Pocket TTS | 219 MB | no disponible | no disponible | Inteligibilidad similar según la tabla del autor |
| Kokoro 82M | 82M / 327 MB | no disponible | no disponible | Ligeramente más claro en 1 de 4 comprobaciones |
| Piper lessac medium | 63 MB | no disponible | ONNX (habitual) | Peor inteligibilidad que ADA en las 4 comprobaciones |
| Supertonic 3 | 398 MB | no disponible | no disponible | Inteligibilidad similar según la tabla del autor |

La principal ventaja de ADA-TTS 4.5M es la relación tamaño/inteligibilidad: ocupa entre 3 y 19 veces menos que sus competidores con métricas comparables. La desventaja es que solo ofrece inglés y una única voz, frente a sistemas como Kokoro o Piper que suelen soportar múltiples voces e idiomas.

## Limitaciones y advertencias

- **Solo inglés y una única voz**: el modelo rechaza texto en otros alfabetos y no permite cambiar de hablante.
- **Nombres raros y palabras extranjeras**: pueden pronunciarse incorrectamente.
- **Estilos poco diferenciados**: `intimate`, `happy` y `sad` suenan parecidos; solo `sad` se distingue claramente por tono.
- **Voz sintética**: la model card advierte explícitamente de no usar el modelo para hacer pasar el audio generado por la grabación de una persona real.
- **Riesgo de alucinación**: no aplica en el sentido de LLM, pero sí puede haber errores de pronunciación o prosodia en textos atípicos.
- **Licencia Apache 2.0**: permisiva para uso comercial, con obligación de mantener avisos de copyright y atribución; las dependencias (tiny-voca, dizione, Qwen3-TTS, CMUdict, SODA, LJSpeech, Taskmaster) tienen sus propias licencias que deben respetarse.
- **Métricas limitadas**: los benchmarks publicados miden inteligibilidad con dos ASR, no naturalidad percibida; no hay comparación frente a voces de menos de 10M parámetros de otros autores.
- **Madurez**: repositorio con 86 descargas y 0 likes; creado y actualizado en diciembre de 2026, sin comunidad consolidada ni soporte documentado más allá de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
- Página del autor: https://huggingface.co/abishek-aiml
- Demo (Space): https://huggingface.co/spaces/abishek-aiml/ada-playground
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-tts-english-train
- Dataset de benchmarks: https://huggingface.co/datasets/abishek-aiml/ada-tts-english-bench
- Muestra de audio: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m/resolve/main/samples/hello.wav
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
