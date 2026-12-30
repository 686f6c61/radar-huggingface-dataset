# abishek-aiml/ada-tts-english-4.5m

## Resumen

ADA-TTS 4.5M es un modelo de síntesis de voz (text-to-speech) en inglés con 4,5 millones de parámetros, desarrollado por abishek-aiml y distribuido en formato ONNX con un tamaño de repositorio de 21 MB. Resuelve la síntesis de voz en dispositivo (on-device) sobre CPU sin necesidad de GPU, PyTorch ni dependencias pesadas: solo requiere `onnxruntime` y `numpy`.

El modelo genera una única voz femenina en inglés, procesa números, importes y horas como palabras, y lee textos largos frase a frase. Según la model card, se ejecuta en un procesador de portátil común a unas 150 veces más rápido que el tiempo real.

Su relevancia actual radica en la relación tamaño/prestaciones: con 21 MB obtiene una claridad (tasa de error de palabras, WER) comparable a voces de referencia como Kitten TTS mini 0.8 (78 MB), Pocket TTS (219 MB) y Supertonic 3 (398 MB), y claramente mejor que Piper lessac medium (63 MB) en 4 de 4 comprobaciones. Fue entrenado desde cero con 21,4 horas de voz sintética generada con Qwen3-TTS, sin grabaciones de personas reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal tiny-voca (familia de síntesis de voz; detalles de capas no disponibles) |
| Parámetros totales | 4,5 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto frase a frase) |
| Tipos de cuantización | no disponible (pesos ONNX; tamaño del artefacto 21 MB) |
| Idiomas soportados | Inglés (en); rechaza texto en otros alfabetos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo utiliza la receta y red **tiny-voca** con 4,5 millones de parámetros, entrenada desde cero durante 60.000 pasos en una única GPU de portátil. La fonemización corre a cargo de **dizione** (Apache 2.0), con las pronunciaciones de palabras tomadas del **CMU Pronouncing Dictionary** (BSD). No se especifica en la información disponible si la arquitectura emplea transformer, convolucional o híbrida.

Los datos de entrenamiento consisten en 21,4 horas de habla completamente sintética generada con **Qwen3-TTS** (Apache 2.0), con una voz diseñada a partir de una descripción escrita: no se grabó ni se copió ninguna voz humana. Las frases de texto provienen de **SODA** (CC BY 4.0), **LJSpeech** (dominio público) y **Taskmaster** (CC BY 4.0). El checkpoint final se seleccionó sobre frases de validación separadas. No se menciona en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en inglés con una única voz femenina ("warm" por defecto).
- Salida de audio float32 a 24.000 Hz.
- Normalización de números, dinero y horas a palabras ("Dr. Rao paid $250 at 10:30").
- Procesamiento de textos largos frase a frase.
- Estilos experimentales: `warm` (por defecto), `intimate`, `happy` y `sad`; medido por tono, solo `sad` se diferencia claramente y los demás suenan parecidos entre sí.
- Ejecución en CPU con solo `onnxruntime` y `numpy`, sin GPU, PyTorch ni eSpeak.
- Soporte de tool calling, function calling, agentes y razonamiento multistep: no disponible (modelo exclusivamente TTS).

## Casos de uso

- **Aplicaciones de escritorio y móviles sin GPU**: integrar la voz en apps locales que no pueden asumir el peso de un TTS de cientos de megabytes; 21 MB caben en cualquier instalación y corren sobre CPU con `onnxruntime`.
- **Lectores de pantalla y accesibilidad**: convertir texto de interfaces, documentos o notificaciones en audio al vuelo en dispositivos de bajos recursos, aprovechando el procesamiento frase a frase de textos largos.
- **Asistentes y avisos embebidos en Raspberry Pi u otros dispositivos con CPU limitada**: generar avisos de voz locales para automatización doméstica o industrial sin servicios en la nube y con latencia mínima ("150 veces más rápido que tiempo real" según el autor).
- **Pruebas y prototipado de pipelines de TTS**: como voz ligera para validar flujos de audio en CI o en entornos sin red, al eliminar dependencias de GPU y de frameworks pesados.
- **Síntesis de locuciones para demos y maquetas**: generar narraciones en inglés para vídeos de producto o prototipos con la normalización de números, importes y horas ya resuelta.
- **Conversión de documentos técnicos cortos a audio offline**: leer resúmenes, correos o registros en inglés en entornos aislados donde no se puede llamar a una API externa.

## Benchmarks y rendimiento

La model card publica errores de palabra (%) medidos con dos reconocedores de habla sobre 498 frases de LJSpeech y 200 de FLORES. En cada celda, el primer número corresponde al reconocedor propio del autor y el segundo a wav2vec2 (externo).

| Voz | Tamaño | LJSpeech (propio / wav2vec2) | FLORES (propio / wav2vec2) |
|---|---|---|---|
| ADA-TTS 4.5M | 21 MB | 4,6 / 3,0 | 6,9 / 11,4 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Kokoro 82M | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Piper, lessac medium | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Según el autor, ADA-TTS 4.5M es más claro que Piper en 4 de 4 comprobaciones, no difiere claramente de Kitten, Pocket TTS ni Supertonic en ninguna, y Kokoro es más claro en 1 de 4. No se han comparado voces de otros autores con menos de 10 millones de parámetros. La métrica mide claridad, no naturalidad percibida. Los resultados completos están en el dataset `ada-tts-english-bench`.

## Requisitos de hardware

- **VRAM**: no requiere GPU; la inferencia se ejecuta en CPU con `onnxruntime` y `numpy`.
- **GPU recomendadas**: no disponible (no se contempla GPU por diseño).
- **Consumer GPU**: no aplica; funciona en cualquier CPU de portátil convencional.
- **Despliegue**: ejecución local con el script incluido `ada_voice.py` o mediante la clase `Voice` en Python; despliegue web disponible en el Space `ada-playground`.
- **Latencia y throughput**: según el autor, aproximadamente 150 veces más rápido que el tiempo real en un procesador de portátil ordinario; no se publican cifras de latencia absolutas.
- **Almacenamiento**: 21 MB para los pesos ONNX más las dependencias de Python.

## Comparativa con modelos similares

| Modelo | Tamaño | Parámetros | Contexto | Licencia | WER LJSpeech (propio / wav2vec2) | WER FLORES (propio / wav2vec2) |
|---|---|---|---|---|---|---|
| ADA-TTS 4.5M | 21 MB | 4,5M | no disponible | Apache 2.0 | 4,6 / 3,0 | 6,9 / 11,4 |
| Kitten TTS mini 0.8 | 78 MB | no disponible | no disponible | no disponible | 4,5 / 2,9 | 6,5 / 11,1 |
| Pocket TTS | 219 MB | no disponible | no disponible | no disponible | 4,7 / 3,0 | 6,8 / 11,3 |
| Kokoro 82M | 327 MB | 82M | no disponible | no disponible | 4,4 / 2,6 | 6,5 / 11,6 |
| Piper, lessac medium | 63 MB | no disponible | no disponible | no disponible | 5,8 / 3,6 | 8,4 / 13,8 |

Los datos de parámetros, licencia y contexto de los modelos comparados no aparecen en la información proporcionada. ADA-TTS destaca por ser el más pequeño (21 MB frente a 63-327 MB) con WER comparable a Kitten, Pocket y Supertonic y mejor que Piper.

## Limitaciones y advertencias

- **Solo inglés y una única voz**: el texto en otros alfabetos se rechaza, lo que descarta aplicaciones multilingües sin un paso de traducción o normalización previo.
- **Pronunciación incorrecta de nombres poco comunes y palabras extranjeras**, según reconoce el autor.
- **Estilos experimentales poco separados**: `intimate`, `happy` y `warm` suenan parecidos; solo `sad` se distingue en medidas de tono.
- **Riesgo de alucinación**: no se reporta explícitamente una tasa de contenido inventado, aunque las métricas de WER (3,0-11,4%) indican errores de pronunciación detectables por reconocedores ASR.
- **Uso ético**: el autor prohíbe explícitamente usar la voz para suplantar a una persona real.
- **Entrenamiento con voz sintética**: la voz no corresponde a ningún locutor grabado, pero su procedencia (Qwen3-TTS) debe tenerse en cuenta en requisitos de atribución.
- **Tamaño del repositorio de 0,0 GB en Hugging Face** frente a los 21 MB indicados en la model card: posible discrepancia entre el artefacto publicado y el descrito, a verificar antes de producción.
- **Escasa tracción**: 86 descargas y 0 likes en el momento de la consulta; no hay historial de mantenimiento ni garantía de soporte.
- **Licencia Apache 2.0**: permite uso comercial y derivados con atribución, pero las dependencias (tiny-voca, dizione, Qwen3-TTS, CMUdict, SODA, LJSpeech, Taskmaster) imponen sus propias condiciones de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Space de demo: https://huggingface.co/spaces/abishek-aiml/ada-playground
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-tts-english-train
- Dataset de benchmarks: https://huggingface.co/datasets/abishek-aiml/ada-tts-english-bench
- Muestra de audio: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m/resolve/main/samples/hello.wav
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
