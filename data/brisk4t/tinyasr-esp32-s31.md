# Brisk4t/TinyASR-ESP32-S31

## Resumen

TinyASR-ESP32-S31 es una variante cuantizada y recortada al inglés del modelo de reconocimiento automático del habla TinyASR, publicado originalmente por Telegram Messenger. El autor de esta derivación es Brisk4t y el modelo base es `TelegramMessenger/TinyASR`, del que se conserva la licencia Apache 2.0. El objetivo es disponer de un ASR extremadamente pequeño (23,6 MB) capaz de ejecutarse en microcontroladores de la familia ESP32-S31 dentro del firmware TinyASR-Mosaico.

La versión original de TinyASR cubre el paquete en-ru-uk; esta variante elimina ruso y ucraniano, deja únicamente inglés y aplica cuantización de 2 y 4 bits al encoder. Según la model card del autor, alcanza un 6,57 % de WER sobre 200 clips de LibriSpeech test-clean. El repositorio ocupa 0,0 GB en disco según los metadatos de Hugging Face, lo que concuerda con un artefacto único de 23,6 MB en formato `.tasr`.

Es relevante porque muestra una tendencia práctica: destilar y cuantizar modelos de voz para inferencia en el borde (TinyML), con el formato propietario `.tasr` y un firmware específico como única vía de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TinyASR de Telegram; encoder cuantizado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits y 4 bits en el encoder |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.tasr` (propietario, solo compatible con el firmware TinyASR-Mosaico) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base `TelegramMessenger/TinyASR` (si es transformer, convolution-based, híbrido u otra variante). Tampoco hay datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La innovación documentada en esta ficha es la propia derivación: se parte del paquete multilingüe en-ru-uk de TinyASR y se recorta al inglés, aplicando cuantización mixta de 2 y 4 bits al encoder. El resultado pesa 23,6 MB y se empaqueta como `.tasr`. La model card reporta 6,57 % de WER evaluado en 200 clips de LibriSpeech test-clean, lo que sugiere una degradación controlada tras cuantizar.

## Capacidades

- Reconocimiento automático de voz en inglés (`pipeline_tag: automatic-speech-recognition`).
- Inferencia en microcontrolador: el `.tasr` está pensado para ejecutarse en ESP32-S31 con el firmware TinyASR-Mosaico.
- Modelo cuantizado: encoder en 2 y 4 bits para reducir huella de memoria a 23,6 MB.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodal más allá del audio.
- No se menciona capacidad de traducción, diarización ni detección de hablante.

## Casos de uso

- Asistente de voz en placa ESP32-S31: integrar el `.tasr` en el firmware TinyASR-Mosaico para capturar comandos hablados en inglés sin conexión a la nube, dado que el modelo cabe en 23,6 MB de almacenamiento y no requiere GPU.
- Domótica embebida con reconocimiento local: procesar frases cortas ("turn on the light", "set timer") en un dispositivo alimentado por batería usando un encoder de 2 bits donde el presupuesto de RAM es crítico.
- Prototipado de wearables e IoT: validar pruebas de concepto de dictado en inglés con un coste de memoria mínimo antes de decidir si se necesita un modelo mayor.
- Clientes de voz offline en entornos sin red: transcripción de notas breves en inglés para dispositivos industriales o de campo, usando inferencia local al no depender de servicios externos.
- Evaluación de TinyML y experimentación académica: usar un artefacto de 23,6 MB con WER publicado (6,57 % en LibriSpeech test-clean) como referencia reproducible al estudiar cuantización 2/4 bits en encoders ASR.
- Componente de wake-word + transcripción en juguetes o dispositivos educativos: transcribir comandos cortos en inglés con un firmware dedicado, dado el formato propietario `.tasr` y su dependencia de TinyASR-Mosaico.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|
| WER | 6,57 % | LibriSpeech test-clean (200 clips) |

No se han publicado resultados adicionales de benchmarks en la información disponible. No hay comparación con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- Objetivo de despliegue: microcontrolador ESP32-S31 con el firmware TinyASR-Mosaico (https://github.com/Brisk4t/TinyASR-Mosaico).
- Huella en almacenamiento: 23,6 MB para el fichero `.tasr`.
- VRAM para GPU: no disponible. El formato `.tasr` no parece cargarse con runtimes estándar como vLLM, llama.cpp, Ollama o TGI; la model card indica que el fichero solo funciona con TinyASR-Mosaico.
- GPU de escritorio recomendada: no disponible; el modelo no está pensado para GPU consumer.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables con formato `.tasr` o dirigidos específicamente a ESP32-S31.

| Modelo | Idiomas | Cuantizacion | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| TinyASR-ESP32-S31 | en | 2 y 4 bits (encoder) | `.tasr` | apache-2.0 | ESP32-S31 + TinyASR-Mosaico |
| TelegramMessenger/TinyASR | en, ru, uk | no disponible | no disponible | no disponible | no disponible |
| Whisper tiny | no disponible | no disponible | safetensors/GGUF | MIT | CPUs, GPUs, llama.cpp |

## Limitaciones y advertencias

- Solo inglés: el modelo se ha recortado desde el paquete en-ru-uk, por lo que no reconoce español, ruso ni ucraniano.
- Formato `.tasr` propietario: no es compatible con toolchains estándar (ONNX, GGUF, safetensors para Transformers); requiere el firmware TinyASR-Mosaico, lo que limita la portabilidad.
- Cuantización agresiva (2/4 bits en el encoder): puede degradar la precisión en audio ruidoso, con acentos o micrófonos de baja calidad; solo se ha reportado WER en LibriSpeech test-clean, no en condiciones adversas.
- Sin datos sobre sesgos, alucinaciones o comportamiento en dominios fuera de LibriSpeech.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una publicación reciente sin validación pública independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `TelegramMessenger/TinyASR`, que no aparece detallada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Brisk4t/TinyASR-ESP32-S31
- Firmware TinyASR-Mosaico (GitHub): https://github.com/Brisk4t/TinyASR-Mosaico
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
