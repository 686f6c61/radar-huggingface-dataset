# hackacharya/cue-mynah-asr

## Resumen

Cue Mynah ASR es una conversión a ONNX e int8 del modelo `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` de NVIDIA, publicada por el desarrollador hackacharya para su uso en sherpa-onnx. Se trata de un reconocedor de voz en streaming para inglés, basado en arquitectura FastConformer con decodificador transducer (RNN-T), pensado para ejecución en dispositivo (on-device) en una aplicación Android de ensayo de guiones llamada Cue Mynah. El repositorio ocupa 0,1 GB y contiene únicamente la rama transducer, con el contexto de atención fijado en 80 ms de look-ahead.

El modelo resuelve el problema de la transcripción de voz en tiempo real con baja latencia en hardware modesto, al eliminar la rama CTC del modelo original y cuantizar los pesos a enteros de 8 bits mediante cuantización dinámica de onnxruntime. La ventana de contexto de atención se ha restringido a `[70, 1]`, lo que implica 80 ms de anticipación, frente a las configuraciones de 0, 480 y 1040 ms que ofrece el modelo original de NVIDIA.

Es relevante para desarrolladores que necesiten integrar ASR en streaming dentro de aplicaciones móviles o entornos con recursos limitados sin depender de servicios en la nube, ya que el formato sherpa-onnx permite despliegue local multiplataforma. La licencia CC-BY-4.0 facilita su reutilización con atribución, aunque el modelo solo cubre inglés y no incluye puntuación en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador transducer (RNN-T) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | contexto de atención fijado en `[70, 1]` (80 ms de look-ahead) |
| Tipos de cuantizacion | int8 (QUInt8, cuantización dinámica de onnxruntime) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` (revisión `ae98143333690bd7ced4bc8ec16769bcb8918374`), desarrollado por NVIDIA con NeMo. La arquitectura original es un FastConformer híbrido que combina una rama transducer (RNN-T) y una rama CTC; en esta conversión solo se conserva la rama transducer, y el encoder, decoder y joiner se exportaron a ONNX con los metadatos que requiere sherpa-onnx. El script de conversión está adaptado de `export-onnx-transducer.py` de sherpa-onnx (Apache-2.0) y se encuentra en el código fuente de Cue Mynah bajo `android/tools/asr-model`.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO; la model card remite a la model card original de NVIDIA para esos detalles. La innovación técnica principal de esta conversión es la reducción de pesos a enteros de 8 bits mediante cuantización dinámica de onnxruntime y la fijación del contexto de atención a 80 ms, lo que reduce el tamaño y la latencia a costa de una posible pérdida leve de precisión.

## Capacidades

- Reconocimiento de voz en streaming para inglés con entrada de audio mono a 16 kHz.
- Decodificación transducer (RNN-T) con búsqueda greedy (`greedy_search`).
- Salida en minúsculas y sin puntuación.
- Ejecución on-device mediante sherpa-onnx, sin dependencia de servicios en la nube.
- Modelo cuantizado a int8 para reducir huella de memoria y requisitos de cómputo.
- No soporta tool calling, function calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.
- No dispone de modo thinking, visión ni audio más allá de la transcripción de voz.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción en tiempo real en aplicaciones Android: el modelo está pensado para ejecutarse en dispositivo dentro de la app Cue Mynah, con 80 ms de look-ahead, lo que permite mostrar texto conforme se habla sin enviar audio a un servidor.
- Ensayo de guiones y teleprompter: la app original lo usa para seguir las líneas que recita el usuario y detectar desviaciones, aprovechando la baja latencia del streaming.
- Subtitulado local de reuniones o clases: al ejecutarse con sherpa-onnx en Python o en móvil, puede generar subtítulos en inglés sin conexión y sin coste de API.
- Asistentes de voz embebidos: integración en dispositivos con recursos limitados (Raspberry Pi, móviles) donde un modelo en la nube no es viable por latencia o privacidad.
- Dictado por voz en aplicaciones de productividad: entrada de texto por voz en inglés con procesamiento local, adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de pipelines ASR: el formato ONNX y la API de sherpa-onnx permiten montar un reconocedor funcional en pocas líneas de Python para pruebas de concepto.
- Transcripción de audio de baja latencia en edge computing: despliegue en dispositivos con CPU modesta gracias a la cuantización int8 y al tamaño reducido de los ficheros (encoder de ~131 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el encoder int8 ocupa 131.415.996 bytes (~131 MB), el decoder 3.955.863 bytes (~4 MB) y el joiner 1.408.183 bytes (~1,4 MB), por lo que la huella de pesos ronda los 137 MB.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en CPU y dispositivos móviles mediante sherpa-onnx.
- Cabe en GPU de consumo: sí, por el reducido tamaño de los pesos, aunque no se documentan requisitos mínimos de GPU.
- Opciones de despliegue: sherpa-onnx (Python y Android), con onnxruntime como motor de inferencia.
- Latencia y throughput estimados: no disponibles; la configuración fija de 80 ms de look-ahead implica una latencia algorítmica mínima de ese orden, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / look-ahead | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hackacharya/cue-mynah-asr | no disponible | 80 ms fijo | en | CC-BY-4.0 | ONNX int8 |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | no disponible | 0, 80, 480 y 1040 ms | en | CC-BY-4.0 | NeMo (.nemo) |
| whisper-large-v3 (OpenAI) | no disponible | no streaming nativo | multilingüe | licencia permisiva de OpenAI | safetensors, GGUF, etc. |

El modelo original de NVIDIA ofrece mayor flexibilidad de look-ahead y ambas ramas (transducer y CTC), mientras que esta conversión sacrifica esa flexibilidad por un despliegue ONNX int8 más ligero. Frente a Whisper, la ventaja es el streaming nativo y la baja latencia, a cambio de cubrir solo inglés y no incluir puntuación.

## Limitaciones y advertencias

- Solo soporta inglés; no es multilingüe.
- La salida es en minúsculas y sin puntuación, lo que requiere postprocesado para texto presentable.
- La cuantización int8 y la fijación del look-ahead a 80 ms pueden reducir ligeramente la precisión respecto al modelo original de NVIDIA.
- En pruebas tempranas del autor, el modelo a veces omitía la primera palabra de enunciados muy cortos.
- La rama CTC no está exportada, por lo que no se dispone de decodificación CTC ni de sus posibles ventajas en precisión.
- Riesgo de alucinación y errores en audio con ruido, acentos no vistos o vocabulario técnico; no se documentan sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución a NVIDIA y al autor de la conversión; no está avalado ni fabricado por NVIDIA.
- No se publican métricas de precisión ni benchmarks en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hackacharya/cue-mynah-asr
- Modelo base original: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
