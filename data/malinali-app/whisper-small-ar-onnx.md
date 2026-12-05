# malinali-app/whisper-small-ar-onnx

## Resumen

Whisper-small-ar-onnx es una conversión a ONNX del modelo de reconocimiento automático de voz arbml/whisper-small-ar, un ajuste fino de Whisper Small de OpenAI especializado en árabe. Lo publica el proyecto Malinali (malinali-app) como paquete para inferencia en dispositivo ("on-device") mediante sherpa-onnx, con pesos cuantizados a int8 en las operaciones MatMul. El modelo resuelve la transcripción de audio en árabe en entornos donde no se dispone de GPU ni de conexión a servicios en la nube.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es mínima, limitada a listar los tres ficheros que componen el paquete. No se aportan datos de evaluación, composición del dataset de ajuste ni detalles del proceso de exportación más allá de la mención a sherpa-onnx.

Arquitectura y tamano heredan de Whisper Small (transformer encoder-decoder, aproximadamente 244 millones de parámetros en el modelo original), aunque la model card no confirma explícitamente esa cifra para esta conversión. La licencia es Apache 2.0, lo que facilita su uso comercial con las obligaciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small), exportado a grafos ONNX para sherpa-onnx |
| Parametros totales | no disponible (el modelo base Whisper Small tiene ~244 M; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small original: ventana de audio de 30 s) |
| Tipos de cuantizacion | int8 en operaciones MatMul (ficheros `encoder.int8.onnx` y `decoder.int8.onnx`) |
| Idiomas soportados | arabe (según el modelo base arbml/whisper-small-ar); la model card no lista idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos de sherpa-onnx) + `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small de OpenAI: un transformer encoder-decoder con atención multi-cabeza, entrenado originalmente para transcripción y traducción de voz multilingüe. El modelo base arbml/whisper-small-ar es un ajuste fino de ese checkpoint sobre datos en árabe, aunque la model card de esta conversión no documenta el volumen de datos, la composición del corpus ni si se aplicaron técnicas de aumento de datos o corrección de etiquetas.

La aportación de este repositorio es puramente de despliegue: exportación de los grafos de encoder y decoder a ONNX con cuantización int8 en las multiplicaciones matriciales, siguiendo el formato de sherpa-onnx. Esto reduce el peso del paquete a 0,4 GB y permite ejecución en CPU sin dependencias de PyTorch. No se documentan innovaciones de decodificación, atención lineal ni técnicas de entrenamiento adicionales.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe, heredado del ajuste fino arbml/whisper-small-ar.
- Transcripción de audio de hasta 30 segundos por ventana, según la arquitectura Whisper Small (no confirmado en la model card de esta conversión).
- Inferencia en dispositivo mediante sherpa-onnx, sin necesidad de GPU ni de servicios externos.
- Ejecución en CPU con pesos int8, orientada a dispositivos con recursos limitados.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio más allá de ASR ni modo "thinking".
- Capacidades multilingües: no confirmadas; el ajuste fino está orientado a árabe.

## Casos de uso

- Transcripción de reuniones y notas de voz en árabe en aplicaciones móviles: el paquete ONNX int8 se integra con sherpa-onnx y permite procesar audio localmente sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo en árabe en herramientas de escritorio: el modelo puede ejecutarse en CPU y generar transcripciones por ventanas de audio, integrándose en pipelines de posprocesado de subtítulos.
- Asistentes de voz para hablantes de árabe en dispositivos embebidos: al no requerir GPU, encaja en Raspberry Pi o dispositivos similares con recursos limitados, siempre que se valide la latencia en el hardware objetivo.
- Digitalización de archivos de audio históricos en árabe: la inferencia local facilita el procesamiento por lotes de colecciones sin depender de APIs externas.
- Accesibilidad para personas con discapacidad auditiva en contenido en árabe: transcripción en tiempo casi real en aplicaciones de escritorio o móviles con sherpa-onnx.
- Investigación en ASR para árabe: sirve como punto de partida reproducible para comparar variantes cuantizadas frente al checkpoint original en PyTorch, aunque carece de métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, CER ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el paquete está pensado para ejecución sin GPU. En GPU, el modelo base Whisper Small requiere del orden de 1-2 GB en fp16, pero no se documenta el comportamiento de esta conversión.
- GPU recomendadas: no documentadas. El formato sherpa-onnx int8 está orientado a CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamano del modelo base (~244 M de parámetros), aunque no se confirma para esta conversión.
- Opciones de despliegue: sherpa-onnx (formato nativo del paquete). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| malinali-app/whisper-small-ar-onnx | no disponible (~244 M en el base) | no disponible (30 s en Whisper Small) | arabe | apache-2.0 | ONNX int8 |
| arbml/whisper-small-ar | ~244 M (Whisper Small) | 30 s de audio | arabe | no disponible en esta ficha | PyTorch / safetensors |
| openai/whisper-small | ~244 M | 30 s de audio | multilingüe | apache-2.0 | PyTorch / safetensors |
| openai/whisper-small.en | ~244 M | 30 s de audio | inglés | apache-2.0 | PyTorch / safetensors |

La comparación se limita a parámetros y formato porque la model card no publica métricas de rendimiento. Frente al checkpoint original de arbml, esta versión sacrifica presumiblemente algo de precisión por la cuantización int8 a cambio de un despliegue más ligero en CPU.

## Limitaciones y advertencias

- La model card es mínima: no documenta dataset de ajuste fino, métricas de evaluación ni proceso de cuantización, lo que dificulta estimar la calidad real de la transcripción.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni validación por la comunidad.
- La cuantización int8 puede degradar la precisión respecto al modelo base en fp32 o fp16; no se aportan datos que lo cuantifiquen.
- El modelo está especializado en árabe; su uso en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a Whisper en segmentos de silencio, ruido o audio de baja calidad; no se documentan mitigaciones.
- Sesgos: no se documenta la composición del corpus de entrenamiento, por lo que no es posible evaluar sesgos dialectales, de género o de acento.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; conviene verificar la licencia del modelo base arbml/whisper-small-ar, no incluida en esta información.
- Al ser un paquete para sherpa-onnx, su integración está limitada a ese runtime; no es directamente utilizable en frameworks de ASR convencionales sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/malinali-app/whisper-small-ar-onnx
- Modelo base: https://huggingface.co/arbml/whisper-small-ar
- Proyecto Malinali: https://github.com/malinali-app/malinali-app
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
