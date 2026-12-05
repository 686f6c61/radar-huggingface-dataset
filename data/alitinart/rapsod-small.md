# alitinart/rapsod-small

## Resumen

Rapsod Small es un modelo de reconocimiento automático del habla (ASR) especializado en albanés, desarrollado por el usuario alitinart. Se trata de un ajuste fino (fine-tuning) de openai/whisper-small, un transformer encoder-decoder de 241,7 millones de parámetros, sobre 252 horas de audio en albanés. El modelo resuelve el problema de la baja cobertura del albanés en los sistemas ASR multilingües: Whisper small sin ajuste obtiene un WER del 92,7 % en Common Voice albanés, mientras que Rapsod Small lo reduce al 19,4 %.

La relevancia del modelo reside en la magnitud de la mejora: supera a Whisper large-v3 (50,9 % WER) pese a tener menos de una décima parte de sus parámetros, gracias a un corpus de entrenamiento específico compuesto mayoritariamente por grabaciones del Parlamento albanés con transcripciones oficiales. El modelo se publica bajo licencia Apache 2.0 y está disponible en formato safetensors para su uso con la librería transformers.

El contexto es limitado a clips de audio de hasta 30 segundos, una restricción heredada de la arquitectura Whisper. El modelo fue entrenado en una única GPU RTX 3060 durante 12.000 pasos, lo que demuestra que el ajuste fino especializado puede compensar la falta de escala en idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Clips de audio de hasta 30 segundos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Albanés (sq) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rapsod Small hereda la arquitectura completa de openai/whisper-small: un transformer encoder-decoder con atención estándar, diseñado originalmente para ASR multilingüe y traducción de voz. El ajuste fino se realizó sobre 252 horas de audio en albanés, distribuidas en cuatro fuentes: 220 horas de grabaciones del Parlamento albanés con transcripciones oficiales, 18,6 horas de vídeos de YouTube con subtítulos humanos, 11,8 horas de Common Voice, Gheg Spontaneous Speech y VoxForge, y 1,8 horas de clips largos en gheg cortados en pausas.

El entrenamiento consistió en 12.000 pasos con un tamaño de lote de 16, ejecutado en una única GPU RTX 3060. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa. La innovación principal no es arquitectónica sino de datos: el uso masivo de grabaciones parlamentarias con transcripciones oficiales proporciona una señal de supervisión de alta calidad y dominio formal que explica la drástica reducción del WER frente al modelo base.

## Capacidades

- Transcripción de voz a texto en albanés (estándar y, con menor precisión, gheg).
- Reconocimiento automático del habla sobre clips de audio de hasta 30 segundos.
- Integración con el pipeline `automatic-speech-recognition` de transformers.
- Soporte de los parámetros `language` y `task` en la generación (transcripción).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al albanés; no se documenta soporte de otros idiomas.

## Casos de uso

- Transcripción de sesiones parlamentarias: el modelo se entrenó con 220 horas de grabaciones del Parlamento albanés, por lo que es adecuado para digitalizar y buscar actas oficiales con alta fidelidad en dominio formal.
- Subtitulado de vídeos en albanés: permite generar subtítulos automáticos para contenido de YouTube u otras plataformas, segmentando el audio en clips de menos de 30 segundos.
- Archivado y búsqueda de audio histórico: transcripción de grabaciones para indexación textual y recuperación de información en archivos sonoros albaneses.
- Asistentes de voz para albanés: base para sistemas de dictado o comandos de voz en aplicaciones dirigidas a hablantes de albanés.
- Investigación lingüística: generación de transcripciones para análisis de corpus orales, con la advertencia de que el gheg y el habla informal presentan alta tasa de error.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contenido en albanés.
- Evaluación comparativa de ASR de bajos recursos: referencia para medir el impacto del ajuste fino especializado frente a modelos multilingües grandes.

## Benchmarks y rendimiento

Datos publicados en la model card. WER es la proporción de palabras erróneas y CER la de caracteres erróneos; menor es mejor. La puntuación ignora mayúsculas y puntuación pero conserva ë y ç.

| Modelo | Common Voice WER | Common Voice CER | Gheg WER | Gheg CER |
|---|---|---|---|---|
| Whisper small | 92,7 | 34,4 | 98,8 | 55,3 |
| Whisper large-v3-turbo | 62,7 | 20,9 | 91,4 | 47,8 |
| Whisper large-v3 | 50,9 | 14,0 | 76,4 | 35,9 |
| Rapsod Small | 19,4 | 5,4 | 47,0 | 21,0 |

Las filas de Whisper corresponden a modelos sin ajuste fino en albanés.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 para los 241,7 millones de parámetros; menos de 1 GB en fp16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entrenó en una RTX 3060, por lo que esa GPU es suficiente para inferencia y ajuste fino ligero.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, GTX 1660 y superiores; también puede ejecutarse en CPU para volúmenes bajos.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documenta soporte explícito de vLLM, llama.cpp u Ollama (estas herramientas están orientadas a modelos de texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER Common Voice (albanés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rapsod Small | 241,7 M | 30 s de audio | 19,4 | Apache 2.0 | Hugging Face |
| Whisper small | 241,7 M | 30 s de audio | 92,7 | MIT | Hugging Face |
| Whisper large-v3 | 1.550 M | 30 s de audio | 50,9 | MIT | Hugging Face |
| Whisper large-v3-turbo | 809 M | 30 s de audio | 62,7 | MIT | Hugging Face |

Rapsod Small supera en precisión a modelos con hasta seis veces más parámetros en albanés, aunque su ventaja se limita al dominio formal y al idioma albanés.

## Limitaciones y advertencias

- El gheg y el habla informal son puntos débiles: en un hablante de Prishtina, aproximadamente el 74 % de las palabras fueron erróneas.
- El conjunto de prueba en gheg solo contiene 3 hablantes, por lo que las métricas en ese dialecto tienen baja fiabilidad estadística.
- La mayor parte del audio de entrenamiento es formal (grabaciones parlamentarias), lo que puede degradar el rendimiento en conversaciones coloquiales.
- Riesgo de alucinación en la transcripción, especialmente con audio ruidoso o acentos no representados en el corpus.
- Restricción de 30 segundos por clip; el audio más largo debe cortarse en pausas antes de la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper tiene licencia MIT, compatible con la redistribución.
- Solo soporta albanés; no debe usarse para otros idiomas sin un ajuste fino adicional.
- Sin datos publicados sobre sesgos demográficos ni sobre rendimiento en hablantes femeninos frente a masculinos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alitinart/rapsod-small
- Repositorio de código: https://github.com/alitinart/rapsod
- Modelo base: https://huggingface.co/openai/whisper-small
- Licencia Apache 2.0: https://huggingface.co/alitinart/rapsod-small/blob/main/LICENSE
