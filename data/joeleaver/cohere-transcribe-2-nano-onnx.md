# joeleaver/cohere-transcribe-2-nano-onnx

## Resumen

Cohere Transcribe 2 Nano ONNX int8 es una exportación cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs. La conversión la firma joeleaver, autor de la aplicación de dictado beardictate, que distribuye esta variante como opción de reconocimiento de voz "Nano" dentro de su aplicación. El modelo original es un sistema ASR de tipo encoder-decoder con atención cruzada, pensado para transcripción de audio en inglés con puntuación y formato verbo.

El interés de esta ficha no está en el modelo base, sino en el empaquetado: dos grafos ONNX (encoder y decoder) con pesos cuantizados a int8 mediante cuantización dinámica, lo que reduce el tamaño del repositorio a unos 0,5 GB y permite ejecutar la inferencia con ONNX Runtime sin depender de PyTorch. Esto lo hace adecuado para aplicaciones de escritorio, integraciones en Rust o C++ y despliegues con requisitos de huella de memoria ajustados.

La licencia Apache 2.0 se hereda del modelo original, lo que facilita el uso comercial. La contrapartida es que el export solo ha sido validado en inglés y no se han publicado métricas propias del autor más allá de una comparación con el modelo original en fp32 sobre LibriSpeech, que muestra una degradación mínima en ruido de fondo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atención cruzada (exportado como dos grafos ONNX: `encoder.int8.onnx` y `decoder.int8.onnx`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del encoder; no especificada) |
| Tipos de cuantización | int8 dinámica (QInt8, una escala por tensor, sobre pesos de MatMul) |
| Idiomas soportados | inglés (único idioma verificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), int8; vocabulario en `vocab.txt` (SentencePiece BPE con byte fallback) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder. El encoder procesa un frontend log-Mel a partir de audio de entrada `wav` con forma `[1, n]`, 16 kHz mono en float32, y produce las claves y valores de atención cruzada para cada capa del decoder con forma `[4, 1, 8, s, 128]` (4 capas, batch 1, 8 cabezas, longitud de secuencia `s`, dimensión de cabeza 128). El decoder ejecuta un paso autoregresivo con caché de autoatención: recibe `tokens` `[b, t]`, un `offset` escalar que indica la longitud de la caché menos uno, y los tensores `self_k`/`self_v` `[4, b, 4, p, 128]` junto con `cross_k`/`cross_v`; devuelve `logits` `[b, 16384]` para la última posición y la caché actualizada. El vocabulario de 16.384 tokens corresponde a SentencePiece BPE con byte fallback.

La exportación se realizó con `torch.onnx.export` (opset 17) reutilizando los pesos de transformers y reexpresando el modelo en dos módulos; las convoluciones pointwise del encoder se convierten en capas lineales para que la cuantización las cubra. Después se aplicó `onnxruntime.quantization.quantize_dynamic` sobre los pesos de MatMul con QInt8 y una escala por tensor. Los scripts de exportación están en el repositorio de beardictate (`scripts/nano-export/`). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

Un detalle de implementación relevante: la caché de autoatención arranca con una ranura ficticia (`p = 1`, ceros) porque ONNX Runtime rechaza tensores de longitud cero; la máscara siempre la oculta. Para transcribir inglés con puntuación se debe alimentar el prompt con los ids 13764, 7, 4, 5, 221 y 62 (`▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|> <|en|>`) y decodificar hasta `<|endoftext|>` (id 3).

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de 16 kHz mono.
- Transcripción con puntuación y formato verbo, activable mediante el prompt de control correspondiente.
- Decodificación greedy y beam search, según la implementación de referencia en Rust de beardictate.
- Tokenizador SentencePiece BPE con byte fallback incluido en `vocab.txt`.
- Soporte de sesgo hacia palabras especiales (bias towards special words) en la decodificación, útil para vocabulario técnico o nombres propios.
- Ejecución mediante ONNX Runtime sin dependencia de PyTorch.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Aplicaciones de dictado de escritorio: es exactamente el escenario para el que se creó, ya que beardictate lo descarga cuando el usuario selecciona Nano como reconocedor. El tamaño de 0,5 GB y la ejecución con ONNX Runtime permiten distribuirlo en equipos sin GPU dedicada.
- Transcripción local con requisitos de privacidad: al ejecutarse íntegramente en local mediante ONNX Runtime, el audio no sale del dispositivo, lo que encaja en entornos sanitarios, legales o corporativos con políticas estrictas de tratamiento de datos.
- Integración en aplicaciones nativas en Rust o C++: el decoder de referencia en Rust (MIT) en `crates/bd-asr/src/nano/` sirve como ejemplo directo para incorporar el modelo a un binario sin runtime de Python.
- Subtitulado y actas de reuniones en inglés: la salida con puntuación y formato verbo reduce el postprocesado necesario para generar texto legible en notas de reunión o subtítulos.
- Procesamiento por lotes de audio de campo cercano y lejano: los resultados reportados en LibriSpeech (2,04 % de WER en audio far-field) sugieren un comportamiento razonable en grabaciones de sala, aunque sin garantías fuera del conjunto de evaluación.
- Prototipado rápido de pipelines ASR: al ser un único repositorio de 0,5 GB con dos grafos ONNX y vocabulario, permite montar un servicio de transcripción mínimo con ONNX Runtime en contenedores ligeros.
- Preprocesado de voz para asistentes o sistemas de notas: la decodificación por pasos con caché facilita la integración en bucles de streaming controlados por la aplicación.

## Benchmarks y rendimiento

El autor reporta una comparación contra el modelo original en transformers (fp32) sobre LibriSpeech:

| Condición | WER ONNX int8 | WER original fp32 |
|---|---|---|
| Habla limpia | 1,49 % | 1,49 % |
| Ruido de ventilador a +5 dB | 2,30 % | 2,18 % |
| Audio far-field | 2,04 % | 2,04 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,5 GB, por lo que la huella en memoria es del orden de cientos de MB en int8.
- GPU recomendadas: no especificadas. Al ser ONNX Runtime, puede ejecutarse en CPU y, opcionalmente, en GPU con los execution providers correspondientes (CUDA, DirectML, CoreML).
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del repositorio; también en CPU de portátil.
- Opciones de despliegue: ONNX Runtime (Python, Rust, C++, C#), con los grafos `encoder.int8.onnx` y `decoder.int8.onnx`; requiere un bucle de decodificación propio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| joeleaver/cohere-transcribe-2-nano-onnx (esta ficha) | no disponible | no disponible | inglés | Apache 2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | no disponible | no disponible | inglés | Apache 2.0 | safetensors (transformers) |
| Whisper (variantes pequeñas) | no disponible en la información proporcionada | no disponible | multilingüe | MIT | safetensors, GGUF, ONNX |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se conoce la comparación contra el propio modelo base en fp32 recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Solo se ha verificado el inglés; el comportamiento en otros idiomas no está validado y el prompt de control incluye un token de idioma fijo (`<|en|>`).
- La cuantización int8 introduce una degradación medible en condiciones de ruido: 2,30 % frente a 2,18 % de WER con ruido de ventilador a +5 dB.
- No es un transcriptor autónomo: los ficheros ONNX requieren un bucle de decodificación externo, gestión de caché y tokenizador; un uso incorrecto del `offset` o del prompt produce salidas degeneradas.
- La caché arranca con una ranura ficticia por limitaciones de ONNX Runtime; implementaciones que no repliquen este comportamiento pueden fallar.
- Riesgo de alucinación y de errores en nombres propios, siglas y vocabulario especializado, habitual en modelos ASR; el sesgo hacia palabras especiales mitiga parcialmente el problema pero no lo elimina.
- No se documentan sesgos demográficos, acentos ni variedades dialectales evaluadas.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los términos del modelo original y del exportador antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se especifican límites de duración de audio ni de longitud de secuencia del encoder.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joeleaver/cohere-transcribe-2-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicación beardictate: https://github.com/joeleaver/beardictate
- Código del decoder en Rust: `crates/bd-asr/src/nano/` en https://github.com/joeleaver/beardictate
- Scripts de exportación: `scripts/nano-export/` en https://github.com/joeleaver/beardictate
