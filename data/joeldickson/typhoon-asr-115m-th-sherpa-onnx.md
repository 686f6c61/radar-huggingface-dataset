# joeldickson/typhoon-asr-115m-th-sherpa-onnx

## Resumen

Typhoon ASR 115M (Thai) para sherpa-onnx es una exportación a ONNX con cuantización int8 del modelo de reconocimiento automático del habla `typhoon-ai/typhoon-asr-streaming-115m`, desarrollado originalmente por Typhoon (SCB 10X). El repositorio, publicado por el usuario joeldickson, no entrena ningún modelo nuevo: únicamente convierte los pesos originales al formato ONNX y los cuantiza a int8 para que puedan cargarse con la librería sherpa-onnx bajo el tipo de modelo `nemo_transducer`. Está pensado para transcripción de voz en tailandés en entornos de inferencia ligera y despliegue local.

El modelo base es un FastConformer-Transducer de 115 millones de parámetros con arquitectura de transductor (encoder, decoder y joiner separados), descrito en el artículo *Typhoon ASR Real-time: FastConformer-Transducer for Thai Automatic Speech Recognition* (arXiv:2601.13044). El encoder es un FastConformer cache-aware exportado en su forma offline, con contexto de atención [70, 13]. El resultado es un paquete de unos 0,1 GB con tres ficheros ONNX int8 y el vocabulario de tokens.

Su relevancia práctica es doble: por un lado, ofrece una vía sencilla de integrar ASR tailandés en aplicaciones mediante sherpa-onnx sin depender de frameworks de deep learning pesados; por otro, demuestra el flujo de conversión de modelos NeMo a ONNX cuantizado para despliegue en CPU. Al ser una conversión no oficial, conviene tratar los resultados como una alternativa de despliegue del modelo original, no como un modelo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-Transducer (encoder, decoder y joiner); encoder cache-aware exportado en forma offline, contexto de atención [70, 13] |
| Parametros totales | 115 M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; contexto de atención [70, 13] en el encoder) |
| Tipos de cuantizacion | int8 (los tres ficheros ONNX están cuantizados a int8) |
| Idiomas soportados | tailandés (th) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX int8 (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transductor NeMo basado en FastConformer. La arquitectura separa el encoder (FastConformer cache-aware), el decoder (predicción) y el joiner, que combina las representaciones de ambos para producir la secuencia de tokens. En esta exportación, el encoder se ha convertido a su forma offline con un contexto de atención de [70, 13], y los tres componentes se han cuantizado a int8 para reducir el tamaño y acelerar la inferencia en CPU.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de ajuste. El repositorio no documenta ningún entrenamiento adicional: solo la conversión de pesos y la cuantización. La innovación técnica relevante es la propia cadena de exportación a ONNX int8 compatible con sherpa-onnx, que permite ejecutar un transductor NeMo sin el stack completo de NeMo.

## Capacidades

- Reconocimiento automático del habla en tailandés, en modalidad offline (el modelo se carga con `OfflineRecognizer.from_transducer`).
- Transcripción de audio a texto con arquitectura de transductor, adecuada para habla continua.
- Inferencia ligera en CPU gracias a la cuantización int8 y al formato ONNX.
- Integración directa con sherpa-onnx mediante el tipo de modelo `nemo_transducer`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento; es exclusivamente un modelo ASR.
- Capacidad multilingüe limitada al tailandés según la model card.

## Casos de uso

- Transcripción de reuniones y notas de voz en tailandés: el modelo convierte audio en texto con un paquete de 0,1 GB, lo que permite ejecutarlo en un portátil o servidor modesto sin GPU.
- Subtitulado de vídeo y podcasts en tailandés: al ser un modelo offline de bajo coste, se puede procesar por lotes el audio y generar subtítulos en un pipeline automatizado.
- Atención al cliente por voz en tailandés: integrado en un sistema de telefonía, transcribe las llamadas para su análisis posterior o para alimentar un motor de intenciones.
- Dictado y accesibilidad: aplicaciones de escritorio o móviles que convierten voz a texto en tailandés para usuarios con dificultades de escritura.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para construir índices de búsqueda textual sobre el contenido hablado.
- Despliegue en dispositivos de borde: la cuantización int8 y el formato ONNX permiten ejecutar el reconocedor en hardware con recursos limitados, como mini-PC o sistemas embebidos con CPU.
- Prototipado rápido de ASR tailandés: sirve como línea base para evaluar la calidad del modelo base antes de invertir en infraestructura NeMo completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; al ser ONNX int8 y un modelo de 115 M de parámetros, el uso de memoria es reducido (el repositorio ocupa 0,1 GB). No se dispone de cifras exactas de memoria en ejecución.
- GPU recomendadas: no disponible; el modelo está pensado para inferencia en CPU mediante sherpa-onnx.
- ¿Cabe en GPU de consumo? Sí, por tamaño, aunque no se documentan requisitos ni rendimiento en GPU.
- Opciones de despliegue: sherpa-onnx (librería indicada en la model card) con `OfflineRecognizer.from_transducer` y `model_type="nemo_transducer"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| joeldickson/typhoon-asr-115m-th-sherpa-onnx | 115 M | no disponible | tailandés | CC-BY-4.0 | ONNX int8 |
| typhoon-ai/typhoon-asr-streaming-115m (modelo base) | 115 M | no disponible | tailandés | CC-BY-4.0 | pesos NeMo |
| Otros modelos ASR tailandeses | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: los autores originales (Typhoon, SCB 10X) no han respaldado esta exportación, por lo que los posibles fallos de conversión o cuantización no están cubiertos por ellos.
- Solo soporta tailandés; no es multilingüe.
- La cuantización int8 puede degradar ligeramente la precisión frente a los pesos originales en punto flotante; no se documenta la magnitud de esa pérdida.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario especializado, inherente a los modelos ASR.
- No se documentan sesgos específicos del modelo base ni del proceso de conversión.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar la autoría original (Typhoon / SCB 10X) y respetar los términos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se documentan requisitos de memoria, latencia ni límites de longitud de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joeldickson/typhoon-asr-115m-th-sherpa-onnx
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-asr-streaming-115m
- Artículo: *Typhoon ASR Real-time: FastConformer-Transducer for Thai Automatic Speech Recognition* (arXiv:2601.13044)
- Librería sherpa-onnx: no disponible en la información proporcionada
