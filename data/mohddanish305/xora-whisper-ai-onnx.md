# mohddanish305/xora-whisper-ai-onnx

## Resumen

Xora Whisper AI v6 ONNX es la exportación cuantizada a int8 del modelo de reconocimiento de voz en hindi Xora Whisper AI v6, desarrollado por Mohd Danish. Se trata de un ajuste fino de Whisper-tiny (un transformer encoder-decoder de aproximadamente 39 millones de parámetros) orientado específicamente al reconocimiento de voz en hindi para el asistente de comandos por voz Xora. El modelo se distribuye en formato ONNX listo para ejecutarse en dispositivo con sherpa-onnx, con un tamaño total de 63,41 MB, lo que lo hace apto para despliegues móviles y embebidos sin conexión.

La relevancia de esta ficha radica en que el modelo aborda un caso de uso muy concreto: reconocimiento de voz offline en hindi con un presupuesto de cómputo y almacenamiento muy reducido. Frente al Whisper-tiny base, que sobre el conjunto de test FLEURS Hindi obtiene un WER del 261,7 %, esta versión alcanza un 62,8 %, una mejora sustancial aunque el rendimiento absoluto siga siendo limitado para producción de alta exigencia.

El modelo se publica bajo licencia MIT y está pensado para integrarse en la aplicación Flutter del autor mediante el paquete `flutter_voice_intent`. La información disponible es escasa: no hay datos de pipeline, no se detallan composiciones del dataset más allá de los recuentos de muestras, y no se publican resultados de benchmarks más allá del WER en FLEURS Hindi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-tiny ajustado) |
| Parámetros totales | no disponible (Whisper-tiny, ~39 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no confirmada) |
| Tipos de cuantización | int8 (encoder y decoder), embedding del decoder en fp16 |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Whisper-tiny, la variante más pequeña de la familia Whisper de OpenAI, con arquitectura transformer encoder-decoder diseñada para transcripción de audio. La exportación a ONNX se ha realizado en int8 para el encoder (12,84 MB) y el decoder (49,76 MB), con el embedding de tokens del decoder almacenado en fp16 (39,83 MB en lugar de 79,66 MB en fp32) y nodos Cast donde se requiere fp32. Según la model card, esta reducción mantiene la transcripción prácticamente idéntica a la del decoder original de 89,62 MB, con diferencias de unas pocas palabras atribuibles al redondeo fp16.

El entrenamiento consistió en un ajuste fino continuado desde Xora v5 sobre 2.920 muestras (2.120 del conjunto de entrenamiento de FLEURS Hindi y 800 de hi-asr-1k), durante 6 épocas con una tasa de aprendizaje de 5e-6. No se detalla la composición completa del dataset, ni si hubo RLHF o DPO, ni el número total de tokens de audio procesados. El decoder fue trazado para decodificación de un token a la vez: alimentar la secuencia SOT de 4 tokens de golpe provoca un error de Reshape, por lo que es necesario forzar el idioma hindi mediante `model.sot_sequence[1] = model.lang2id["hi"]` y generar token a token de forma greedy.

## Capacidades

- Reconocimiento de voz en hindi (transcripción de audio a texto) offline.
- Ejecución en dispositivo mediante sherpa-onnx, sin dependencia de servicios en la nube.
- Decodificación greedy token a token con forzado de idioma hindi.
- Integración con el paquete Flutter `flutter_voice_intent` para comandos de voz.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hindi; no se reporta soporte de otros idiomas.

## Casos de uso

- Comandos de voz en aplicaciones móviles: el modelo puede transcribir instrucciones cortas en hindi en el propio dispositivo, sin conexión, integrándose mediante sherpa-onnx en apps Flutter a través de `flutter_voice_intent`.
- Asistentes personales offline: dado su tamaño de 63,41 MB, puede empaquetarse dentro de una app Android o iOS para reconocimiento de voz local en hindi, preservando la privacidad del audio del usuario.
- Dictado de notas breves en hindi: adecuado para transcripciones de fragmentos cortos donde el WER del 62,8 % en FLEURS puede ser tolerable si se combina con corrección posterior o confirmación del usuario.
- Prototipado rápido de ASR en hindi: sirve como base para experimentos de reconocimiento de voz de bajo coste en entornos con recursos limitados, al ser un ajuste fino de Whisper-tiny con licencia MIT.
- Sistemas embebidos y dispositivos edge: su reducido tamaño y su formato ONNX int8 permiten desplegarlo en hardware con poca memoria, como Raspberry Pi o microcontroladores con aceleración adecuada, siempre que se respete la decodificación token a token.
- Investigación sobre ajuste fino de Whisper en idiomas de bajos recursos: el modelo y su benchmark en FLEURS Hindi ofrecen un punto de partida reproducible para estudiar técnicas de cuantización y ajuste fino en hindi.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test completo de FLEURS Hindi (418 muestras):

| Modelo | WER |
|---|---|
| Whisper-tiny (base) | 261,7 % |
| Xora v5 | 68,1 % |
| Xora v6 | 62,8 % |

Latencia media de aproximadamente 0,87 s por muestra en una GPU T4. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del bundle (63,41 MB) y la arquitectura Whisper-tiny, el consumo de memoria es muy bajo, del orden de cientos de MB incluyendo activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU moderna es suficiente; el benchmark se realizó en una NVIDIA T4.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en CPU y dispositivos móviles.
- Opciones de despliegue: sherpa-onnx (formato nativo del modelo), con scripts de ejemplo en `sherpa-onnx/scripts/whisper`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no son adecuados para este tipo de modelo ASR.
- Latencia y throughput: ~0,87 s por muestra en T4 según la model card; no se reporta throughput agregado ni latencia en otros hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS Hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xora Whisper AI v6 ONNX | ~39 M (Whisper-tiny) | no disponible | 62,8 % | MIT | Hugging Face (ONNX int8) |
| Whisper-tiny base | ~39 M | no disponible | 261,7 % | MIT | OpenAI / Hugging Face |
| Xora v5 | ~39 M (Whisper-tiny) | no disponible | 68,1 % | no disponible | Hugging Face (safetensors) |

No se dispone de datos de otros modelos comparables de ASR en hindi en la información proporcionada.

## Limitaciones y advertencias

- El WER del 62,8 % en FLEURS Hindi es alto para producción de alta exigencia; el modelo comete errores frecuentes de transcripción y requiere validación o corrección posterior.
- El decoder está trazado para decodificación de un token a la vez; alimentar la secuencia SOT completa provoca un error de Reshape, lo que obliga a adaptar los scripts de sherpa-onnx.
- Solo soporta hindi; no se documenta cobertura de otros idiomas ni code-switching.
- No se detallan sesgos conocidos ni la composición completa del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- La cuantización int8 y el embedding en fp16 introducen pequeñas diferencias en la transcripción respecto al modelo original.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (FLEURS y hi-asr-1k) para asegurar el cumplimiento.
- No se han publicado benchmarks más allá del WER en FLEURS Hindi ni evaluaciones en dominios reales de comandos de voz.

## Enlaces

- Hugging Face: https://huggingface.co/mohddanish305/xora-whisper-ai-onnx
- Modelo base (safetensors): https://huggingface.co/mohddanish305/xora-whisper-ai
- Paquete Flutter: https://pub.dev/packages/flutter_voice_intent
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
