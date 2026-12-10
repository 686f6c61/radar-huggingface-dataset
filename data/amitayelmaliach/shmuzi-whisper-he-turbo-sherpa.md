# Amitayelmaliach/shmuzi-whisper-he-turbo-sherpa

## Resumen

Shmuzi-whisper-he-turbo-sherpa es una exportación en formato ONNX con cuantización int8 del modelo ivrit-ai/whisper-large-v3-turbo, un Whisper large-v3-turbo ajustado para hebreo por ivrit.ai. Lo publica Amitayelmaliach como artefacto listo para sherpa-onnx, pensado para transcripción de voz en hebreo en dispositivos (on-device), concretamente para la aplicación Android Shmuzi. No se trata de un modelo reentrenado: los pesos originales se convierten al formato de openai-whisper y se exportan con sherpa-onnx v2.0.3 mediante cuantización dinámica int8 de los pesos de MatMul.

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo, con aproximadamente 809 millones de parámetros en su variante turbo (frente a los 1.550 millones de large-v3). El repositorio ocupa 1,0 GB e incluye tres ficheros: encoder int8 (674.622.353 bytes), decoder int8 (361.070.805 bytes) y el vocabulario de tokens (866.987 bytes), con sus correspondientes hashes SHA-256 publicados.

Su relevancia radica en ofrecer una vía de despliegue ligera y portable para ASR en hebreo sobre sherpa-onnx, sin dependencia de frameworks de deep learning pesados y con pesos cuantizados que reducen el coste de memoria e inferencia en dispositivos móviles. La licencia Apache-2.0 facilita su redistribución y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) exportado a ONNX |
| Parametros totales | no disponible (heredados de whisper-large-v3-turbo, ~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | int8 dinamica sobre pesos MatMul |
| Idiomas soportados | hebreo (he) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (encoder y decoder int8) + tokens.txt |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo: un transformer encoder-decoder con atención completa, entrenado originalmente por OpenAI para reconocimiento automático de voz multitarea. La variante turbo reduce el número de capas del decoder respecto a large-v3, lo que rebaja el coste computacional a cambio de una ligera pérdida de precisión. ivrit.ai realizó el ajuste fino sobre esta base para hebreo; este repositorio no añade entrenamiento adicional.

La contribución específica de esta ficha es puramente de conversión y cuantización: los pesos se transforman al formato de openai-whisper y se exportan con el script `scripts/whisper/export-onnx.py` de sherpa-onnx v2.0.3, aplicando cuantización dinámica int8 a los pesos de las operaciones MatMul. No se documentan en la información disponible detalles sobre el dataset de ajuste fino, número de tokens de entrenamiento ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Transcripción de voz a texto en hebreo (tarea `transcribe`).
- Reconocimiento automático de voz sobre ventanas de audio de 30 segundos, según el diseño estándar de Whisper.
- Ejecución on-device mediante sherpa-onnx, sin necesidad de GPU dedicada.
- Inferencia con pesos int8, orientada a entornos con memoria limitada.
- Integración como modelo Whisper dentro del ecosistema sherpa-onnx con `language = "he"`.
- No se documentan capacidades de traducción, diarización, tool calling ni agentes en la información disponible.

## Casos de uso

- Transcripción de audio en hebreo en aplicaciones Android: es el escenario original (app Shmuzi); el formato sherpa-onnx y la cuantización int8 permiten ejecutar la inferencia en el propio dispositivo sin enviar audio a un servidor.
- Subtitulado automático de contenido en hebreo: el modelo puede generar transcripciones de vídeos o pódcasts procesando el audio en segmentos de 30 segundos.
- Actas y notas de reuniones en hebreo: transcripción de grabaciones de voz para generar texto revisable, con la ventaja de procesamiento local y privacidad de los datos.
- Asistentes de voz offline: integración en aplicaciones de dictado o comandos por voz que requieran funcionar sin conexión.
- Archivado y búsqueda de audio: conversión de archivos de audio en hebreo a texto indexable para sistemas de búsqueda internos.
- Prototipado rápido de ASR en hebreo: al ser un artefacto ONNX con hashes publicados, facilita la validación de pipelines de reconocimiento de voz sin montar infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros int8 suman aproximadamente 1,0 GB (encoder 674 MB + decoder 361 MB), por lo que la inferencia requiere del orden de 1 GB de memoria más el overhead del runtime.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y ejecución on-device.
- Cabe en GPU de consumo: sí, por tamaño de memoria; sin embargo, el target declarado es sherpa-onnx en dispositivos, no GPU de escritorio.
- Opciones de despliegue: sherpa-onnx (runtime nativo y bindings, incluido Android); no se documentan exportaciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Shmuzi-whisper-he-turbo-sherpa | ~809 M (heredados) | no disponible | he | apache-2.0 | ONNX int8 |
| ivrit-ai/whisper-large-v3-turbo (base) | ~809 M | no disponible | he | apache-2.0 | safetensors/PyTorch |
| openai/whisper-large-v3-turbo | ~809 M | no disponible | multilingue | apache-2.0 | safetensors/PyTorch |

La comparativa se limita a la variante base y al modelo original de OpenAI; no se dispone de datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en hebreo; no debe esperarse buen rendimiento en otros idiomas.
- La cuantización int8 puede introducir una degradación de precisión respecto a los pesos originales en punto flotante; no se documenta la magnitud de esa pérdida.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o solapamiento de hablantes.
- Ventana de audio de 30 segundos propia de Whisper; audios más largos requieren segmentación externa.
- No se documentan sesgos específicos, pero al derivar de un ajuste fino sobre datos de hebreo puede reflejar los sesgos de ese corpus.
- Licencia Apache-2.0 permite uso comercial y redistribución, manteniendo la atribución correspondiente a ivrit.ai.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Amitayelmaliach/shmuzi-whisper-he-turbo-sherpa
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- ivrit.ai: https://huggingface.co/ivrit-ai
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
