# danyalmalik/Qwen3-ASR-1.7B-ONNX-WebGPU

## Resumen

Qwen3-ASR-1.7B-ONNX-WebGPU es una exportación a ONNX del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B de Alibaba Qwen, preparada por el desarrollador independiente danyalmalik para ejecutarse directamente en el navegador mediante el backend WebGPU de ONNX Runtime Web. El objetivo es claro: llevar un ASR de 1.700 millones de parámetros a inferencia local en cliente web, sin servidor, con audio de 16 kHz como entrada y texto como salida, en 30 idiomas seleccionables y otros tantos detectables automáticamente.

El modelo original combina un encoder de audio (procesa chunks de 1 segundo mediante tres convoluciones y atención en ventanas de 8 segundos) con un proyector que inyecta las representaciones acústicas en el modelo de lenguaje Qwen3, que actúa como decodificador autorregresivo. Esta exportación divide el pipeline en tres grafos ONNX independientes: encoder de audio, lookup de embeddings y modelo de lenguaje, con cuantizaciones mixtas (8 bits para convoluciones y capas lineales del encoder, 4 bits para embeddings y LM) y activaciones en float16.

La relevancia es práctica: demuestra que un ASR de tamaño medio puede desplegarse en el navegador con una degradación mínima de calidad (3,3 % WER frente a 3,2 % del original en 73 clips de validación de LibriSpeech) y una licencia permisiva Apache 2.0. Es una pieza útil para aplicaciones de dictado, subtitulado o asistentes de voz que requieren privacidad y baja latencia sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio convolucional + atención en ventanas de 8 s, proyector y decodificador Qwen3 (transformer) |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de atención de audio de 8 s por chunk; contexto de texto no especificado) |
| Tipos de cuantizacion | Encoder: 8 bits en lineales y convoluciones; embeddings: 4 bits (GatherBlockQuantized); LM: 4 bits con block size 32, activaciones y KV cache en float16 |
| Idiomas soportados | 30 idiomas seleccionables explícitamente, más detección automática de otros |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (audio.onnx, embed.onnx, lm/model.onnx + lm/model.onnx.data) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño del Qwen3-ASR original: un encoder de audio que recibe log-mel de 128 bandas (estilo Whisper) con frames múltiplos de 100, procesa chunks de 1 segundo mediante tres convoluciones y aplica atención dentro de ventanas de 8 segundos, seguido de un proyector que genera 13 embeddings por segundo completo de audio. Estos embeddings se inyectan en el modelo de lenguaje Qwen3, que decodifica de forma autorregresiva condicionado por un prompt de chat con marcadores de audio (audio_start, audio_pad, audio_end) y una línea de idioma opcional.

En esta exportación, el LM se construye con el model builder de ONNX Runtime GenAI a partir de embeddings (exclude_embeds, precisión int4, backend webgpu, block size 32), con redondeo round-to-nearest en lugar de k-quant por limitaciones de memoria de la máquina de exportación. La atención incorpora las q/k norms por cabeza propias de Qwen3, que ONNX Runtime ejecuta en WebGPU y CUDA pero no en su backend CPU. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo original en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) con audio de entrada a 16 kHz y salida de texto.
- Selección explícita de idioma mediante la línea "language X" en el prompt; sin ella, el modelo genera esa línea por sí mismo.
- Detección automática de idiomas adicionales más allá de los 30 seleccionables.
- Decodificación greedy hasta el token de fin (im_end o endoftext), con extracción del texto posterior a asr_text.
- Ejecución en navegador con ONNX Runtime Web sobre WebGPU, sin backend de servidor.
- Inferencia con KV cache en float16 y activaciones float16 para reducir memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado por voz en aplicaciones web: el modelo se ejecuta en el navegador del usuario y transcribe audio de 16 kHz en tiempo real o por lotes, sin enviar datos de voz a un servidor, lo que simplifica el cumplimiento de privacidad.
- Subtitulado de vídeo en cliente: integrado en un reproductor web, permite generar subtítulos en 30 idiomas seleccionables a partir de la pista de audio, con la ventaja de que el procesamiento ocurre en la máquina del usuario.
- Asistentes de voz en aplicaciones de escritorio o web (PWA): la salida de texto puede alimentar un pipeline posterior de NLU o un LLM local, manteniendo toda la cadena en el dispositivo.
- Transcripción de reuniones y notas de voz: para grabaciones cortas o moderadas, el modelo puede transcribir en local con WER cercano al del original (3,3 % frente a 3,2 % en LibriSpeech), adecuado para actas y resúmenes.
- Herramientas de accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva, ejecutada en el navegador sin dependencia de servicios externos.
- Prototipado e investigación en ASR: al ser ONNX con grafos separados y cuantización documentada, sirve como banco de pruebas para estudiar el impacto de cuantizaciones mixtas (8 bits en encoder, 4 bits en LM) en la calidad de transcripción.
- Aplicaciones educativas de idiomas: transcripción y comparación de pronunciación en 30 idiomas, con la posibilidad de forzar el idioma esperado mediante el prompt.

## Benchmarks y rendimiento

| Metrica | Modelo original (transformers, float32) | Esta exportacion (ONNX WebGPU, grafos tal cual) |
|---|---|---|
| WER en 73 clips de validacion de LibriSpeech (greedy, normalizador de texto ingles de Whisper) | 3,2 % | 3,3 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni métricas de latencia o throughput. La única comparación cuantitativa es la del WER en LibriSpeech descrita en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,5 GB, lo que da una cota superior aproximada del peso de los grafos. Con LM en 4 bits, embeddings en 4 bits y encoder en 8 bits, la huella de memoria es moderada para un modelo de 1,7B.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (Chrome es el navegador citado en la validación). En servidor, ONNX Runtime puede ejecutar los grafos en CUDA, aunque la atención con q/k norms por cabeza no está soportada en el backend CPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con WebGPU y memoria suficiente; no se especifican modelos concretos (RTX 4090, etc.) en la documentación.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en navegador; ONNX Runtime GenAI para el LM; el runtime de referencia es qi-runtime, usado por Quick Inference.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-ONNX-WebGPU | 1,7B | Atención de audio en ventanas de 8 s | 30 seleccionables + detección | Apache 2.0 | ONNX, WebGPU en navegador |
| Qwen3-ASR-1.7B (original) | 1,7B | Igual | Igual | Apache 2.0 | Transformers (PyTorch), float32 |
| Whisper large-v3 (referencia de la categoría) | 1,55B | Ventanas de 30 s | ~99 idiomas | MIT | PyTorch, GGUF, ONNX, CTranslate2 |

La comparación con Whisper large-v3 se ofrece como referencia de categoría; no se dispone de resultados de benchmarks comparativos directos entre ambos en la información proporcionada. La ventaja diferencial de esta exportación frente al original es la ejecución en navegador con WebGPU y una pérdida de calidad mínima (0,1 puntos de WER en la muestra evaluada).

## Limitaciones y advertencias

- Los archivos son modificados: sus salidas son cercanas pero no idénticas a las del modelo original, como reconoce el autor.
- La evaluación de calidad se limita a 73 clips de validación de LibriSpeech en inglés; no hay evidencia publicada sobre otros idiomas ni sobre dominios con ruido, acentos o audio espontáneo.
- La atención con q/k norms por cabeza no está soportada en el backend CPU de ONNX Runtime; el despliegue efectivo requiere WebGPU o CUDA.
- La cuantización del LM usa round-to-nearest en lugar de k-quant por limitaciones de memoria del entorno de exportación; puede haber diferencias adicionales frente a una cuantización más fina.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; se trata de una exportación reciente y poco validada por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3-ASR-1.7B-hf y citar adecuadamente al autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danyalmalik/Qwen3-ASR-1.7B-ONNX-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Runtime qi-runtime: https://github.com/mdanyalmalik/qi-runtime
- Quick Inference: https://github.com/mdanyalmalik/quick-inf
- Script de exportación: tools/export/export_qwen3_asr.py (dentro de qi-runtime)
