# ARTPARK-IISc/SraVaani-1.5

## Resumen

SraVaani-1.5 es un modelo de reconocimiento automático del habla (ASR) desarrollado por ARTPARK-IISc, una colaboración entre el Indian Institute of Science y el centro de innovación ARTPARK. Se trata de un ajuste fino (finetune) de SraVaani-1.0 orientado a la transcripción de voz en 24 idiomas, con especial énfasis en lenguas indias (hindi, kannada, malayalam, télugu, guyaratí, panyabí, odia, bengalí, tamil, asamés, sánscrito, nepalí, maratí, maithili, konkani, bodo, dogri, manipuri, sánscrito, sindhi, urdu, cachemir y otras) además del inglés.

El modelo emplea una arquitectura de tipo TDT (Token-and-Duration Transducer), una variante de los transductores de secuencia que predice de forma conjunta tokens y duraciones, lo que permite una decodificación más eficiente que los modelos CTC o attention-based clásicos. El repositorio ocupa 0,9 GB y se distribuye con licencia MIT, lo que facilita su uso comercial, aunque el acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

Su relevancia radica en cubrir un hueco importante: la transcripción precisa de lenguas indias de bajos recursos, muchas de ellas con poca representación en modelos ASR multilingües comerciales. Al estar entrenado sobre el corpus Vaani de ARTPARK-IISc, ofrece una alternativa abierta para aplicaciones de voz en el sur de Asia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), ASR |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 24 idiomas: hi, kn, ml, te, en, gu, pa, or, bn, ta, as, sa, ne, mr, mai, kok, brx, doi, mni, sat, sd, ur, ks |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,9 GB, probablemente safetensors/PyTorch, no confirmado) |

## Arquitectura y entrenamiento

SraVaani-1.5 se basa en una arquitectura TDT (Token-and-Duration Transducer), una familia de modelos de transducción de secuencias que combina un predictor de tokens con un predictor de duración. Frente a los enfoques CTC o de atención encoder-decoder, el TDT permite saltos de tiempo adaptativos durante la decodificación, lo que reduce el coste computacional y mejora la alineación temporal en audio de distinta duración.

El modelo es un ajuste fino de SraVaani-1.0, entrenado sobre los conjuntos de datos Vaani y Vaani-transcription-part de ARTPARK-IISc, que recogen grabaciones de voz en lenguas indias. No se dispone en la información proporcionada de detalles sobre el número de tokens de audio, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (poco habituales en ASR). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 24 idiomas, con foco en lenguas indias.
- Soporte multilingüe amplio: hindi, kannada, malayalam, télugu, inglés, guyaratí, panyabí, odia, bengalí, tamil, asamés, sánscrito, nepalí, maratí, maithili, konkani, bodo, dogri, manipuri, sánscrito, sindhi, urdu y cachemir.
- Decodificación TDT con predicción conjunta de tokens y duraciones, adecuada para audio de longitud variable.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Capacidad de transcripción de audio en tiempo real o por lotes (según el pipeline de despliegue, no confirmado).

## Casos de uso

- Transcripción de reuniones y llamadas en lenguas indias: el modelo puede convertir grabaciones de voz en texto para actas y resúmenes, cubriendo idiomas como hindi, tamil o bengalí que los ASR comerciales suelen tratar con menor precisión.
- Subtitulado automático de vídeo y audio: generación de subtítulos en 24 idiomas para contenido educativo o divulgativo producido en el sur de Asia.
- Atención al cliente en centros de contacto: transcripción de llamadas en tiempo real para análisis de calidad, detección de intenciones y cumplimiento normativo en mercados multilingües indios.
- Accesibilidad para personas con discapacidad auditiva: conversión de audio a texto en aplicaciones de mensajería y videollamadas con soporte para lenguas regionales.
- Documentación clínica y legal dictada: transcripción de notas de voz de profesionales sanitarios o jurídicos en hindi, maratí o urdu, reduciendo el trabajo manual de transcripción.
- Investigación lingüística y creación de corpus: generación de transcripciones para estudios de fonética, dialectología o entrenamiento de modelos posteriores en lenguas de bajos recursos.
- Integración en asistentes de voz locales: como componente ASR en pipelines de voz a texto para dispositivos con requisitos de privacidad, al ser un modelo abierto con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,9 GB, lo que sugiere que el modelo puede ejecutarse en GPU de gama media (8-16 GB) en precisión completa o cuantizado.
- GPU recomendadas: no se especifican; por tamaño, cabría en RTX 3060/4060, RTX 4090, A100 o H100, aunque no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo (0,9 GB), pero no confirmado.
- Opciones de despliegue: no se documentan; al ser un modelo con `custom_code` y pipeline `automatic-speech-recognition`, podría requerir transformers con código personalizado. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI (estos últimos orientados a LLM, no a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani-1.5 | no disponible | no disponible | 24 (foco India) | MIT | Gated en HF |
| Whisper (OpenAI) | 39M-1.55B | 30 s audio | ~99 | MIT | Abierto |
| IndicWav2Vec / IndicWhisper | no disponible | no disponible | lenguas indias | variable | Abierto (AI4Bharat) |
| MMS (Meta) | 300M-1B | variable | >1000 | CC-BY-NC | Abierto |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- No se han publicado métricas de WER/CER ni benchmarks, por lo que el rendimiento real frente a Whisper o MMS no está verificado.
- Riesgo de alucinación en transcripciones de audio ruidoso o con acentos no representados en el corpus Vaani.
- Cobertura desigual entre los 24 idiomas: las lenguas con menos datos (p. ej., cachemir, manipuri, sánscrito) probablemente tengan peor precisión.
- Licencia MIT permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- Requiere código personalizado (`custom_code`), lo que puede complicar la integración en pipelines estándar y la exportación a formatos como ONNX.
- El modelo es solo ASR: no incluye puntuación, diarización de hablantes ni traducción, que habría que añadir con componentes externos.

## Enlaces

- Hugging Face: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Dataset Vaani transcription part: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Paper (arXiv): https://arxiv.org/abs/2608.08235
