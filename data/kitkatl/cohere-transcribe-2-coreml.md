# KitKatL/cohere-transcribe-2-coreml

## Resumen

Cohere Transcribe 2 — Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs. La conversión la ha realizado el usuario KitKatL para integrar el modelo en la aplicación LiveTranscriber, orientada a dispositivos Apple con iOS 18 o macOS 15 y versiones posteriores. El resultado es un paquete de 1,2 GB que conserva los pesos originales cuantizados a 4 bits mediante quantización paletizada, sin reentrenamiento alguno.

El modelo resuelve la transcripción de voz a texto en local sobre hardware Apple, aprovechando la aceleración nativa de Core ML (CPU, GPU y Neural Engine) en lugar de depender de servicios en la nube. La conversión divide la red en dos componentes compilados: un encoder que recibe características log-mel y emite claves y valores de atención cruzada, logits CTC y logits de límites de palabra, y un decoder que ejecuta un paso autorregresivo manteniendo la caché de autoatención en el estado de Core ML (MLState).

Es relevante porque demuestra un patrón de despliegue de ASR de extremo a extremo en el ecosistema Apple, con licencia Apache 2.0 y sin necesidad de infraestructura de servidor. Al tratarse de una conversión derivada, hereda las capacidades del modelo base pero no publica métricas propias ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (encoder con atención cruzada y salida CTC; decoder autorregresivo con caché de autoatención en MLState) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con quantización paletizada (palettized) |
| Idiomas soportados | no disponible (el paquete incluye prompts de idioma en model.json) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (.mlmodelc), acompañado de model.json y tokenizer.json |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo base CohereLabs/cohere-transcribe-2.0 (revisión 48365bd792a8542f8a833ee468c261106a9dc80d), un sistema de reconocimiento del habla de tipo encoder-decoder. El encoder procesa características log-mel y produce claves y valores para la atención cruzada, además de logits CTC y logits de límites de palabra, lo que sugiere un enfoque híbrido que combina decodificación CTC con decodificación autorregresiva. El decoder ejecuta un paso de decodificación autorregresiva por invocación, con la caché de autoatención almacenada en el estado de Core ML (MLState) para evitar recomputaciones entre pasos.

No se ha reentrenado el modelo: la conversión solo aplica quantización paletizada a 4 bits y exporta la red como dos modelos Core ML compilados (Encoder.mlmodelc y Decoder.mlmodelc). Se incluyen los tokenizadores originales sin modificar (tokenizer.json y alignment_tokenizer/tokenizer.json) y un model.json con formas, tokens especiales y prompts de idioma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) de voz a texto mediante pipeline automatic-speech-recognition.
- Procesamiento de características log-mel como entrada del encoder.
- Decodificación autorregresiva con caché de estado persistente entre pasos.
- Salida de logits CTC y logits de límites de palabra, útil para alineación temporal y segmentación.
- Soporte de prompts de idioma definidos en model.json (los idiomas concretos no están disponibles en la información proporcionada).
- Ejecución local en dispositivos Apple con iOS 18 o macOS 15 y posteriores, con aceleración por Core ML.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en local: la aplicación LiveTranscriber puede ejecutar el encoder y el decoder sobre el dispositivo, evitando enviar audio a servidores y reduciendo el riesgo de filtraciones de datos sensibles.
- Subtitulado en tiempo real en macOS: el decoder autorregresivo con caché en MLState permite generar tokens de forma incremental, adecuado para mostrar subtítulos conforme se habla.
- Dictado por voz en aplicaciones iOS: integración del paquete Core ML en apps de productividad para convertir voz en texto sin conexión a internet.
- Generación de actas y notas de voz: uso de los logits de límites de palabra para segmentar el audio en palabras y facilitar la alineación con marcas de tiempo.
- Accesibilidad: transcripción de conversaciones para personas con dificultades auditivas en dispositivos Apple, aprovechando la ejecución local y la privacidad asociada.
- Procesamiento por lotes de archivos de audio en macOS: ejecución del encoder sobre lotes de características log-mel y decodificación posterior para transcribir archivos pregrabados.
- Investigación en ASR sobre Apple Silicon: base para experimentar con quantización paletizada a 4 bits y medir el impacto en calidad frente al modelo original en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el paquete ocupa 1,2 GB en disco y se ejecuta en memoria unificada de los dispositivos Apple.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en Apple Silicon (CPU, GPU y Neural Engine mediante Core ML).
- Compatibilidad con GPU de consumo: no está orientado a GPU NVIDIA ni AMD; requiere iOS 18 o macOS 15 y posteriores.
- Opciones de despliegue: Core ML de forma nativa; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 — Core ML (este) | no disponible | no disponible | Apache 2.0 | Core ML (.mlmodelc) | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | Apache 2.0 | no disponible en la informacion | Hugging Face |
| Whisper (variantes de OpenAI) | no disponible en la informacion | no disponible | licencia de OpenAI (no verificada aqui) | multiples | amplia |

No se dispone de datos suficientes para comparar rendimiento, parámetros o contexto con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una conversión derivada: no se ha reentrenado, por lo que hereda los sesgos y errores del modelo base CohereLabs/cohere-transcribe-2.0.
- La quantización paletizada a 4 bits puede degradar la precisión de transcripción frente al modelo original; no se publican métricas que cuantifiquen esa pérdida.
- Requiere iOS 18 o macOS 15 y posteriores; no es portable a otras plataformas sin reconversión.
- Solo se documenta la tarea de ASR; no hay soporte declarado de otras modalidades.
- No se especifican los idiomas soportados ni el rendimiento por idioma.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, propio de los sistemas ASR.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los tokenizadores incluidos.
- El repositorio tiene 0 descargas y 0 likes, y se creó y actualizó el mismo día; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- [KitKatL/cohere-transcribe-2-coreml en Hugging Face](https://huggingface.co/KitKatL/cohere-transcribe-2-coreml)
- [CohereLabs/cohere-transcribe-2.0 (modelo base)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Cohere Labs en Hugging Face](https://huggingface.co/CohereLabs)
