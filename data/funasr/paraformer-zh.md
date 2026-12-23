# funasr/paraformer-zh

## Resumen

Paraformer-zh es un modelo de reconocimiento automático del habla (ASR) en chino mandarín, con capacidad para transcribir también fragmentos en inglés dentro de una misma locución. Lo desarrolla el equipo de FunASR (ModelScope, Alibaba), y se publica bajo licencia Apache 2.0 en Hugging Face. Su arquitectura es un transformer no autorregresivo de 220 millones de parámetros, diseñado para emitir la transcripción completa en paralelo en lugar de token a token, lo que reduce la latencia frente a los modelos ASR autorregresivos clásicos.

El modelo trabaja sobre audio de 16 kHz y se entrenó con más de 60.000 horas de datos. Se integra en el ecosistema FunASR, que permite encadenarlo con detección de actividad de voz (fsmn-vad), restauración de puntuación (ct-punc) y verificación de hablante (campplus) para construir pipelines de transcripción con etiquetas de hablante. Es relevante ahora porque ofrece una alternativa abierta y ligera para transcripción en producción, con inferencia viable en CPU y una versión streaming separada (paraformer-zh-streaming) para audio en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (transformer no autorregresivo) |
| Parametros totales | 220M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; opera sobre audio de 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,9 GB en la libreria funasr) |

## Arquitectura y entrenamiento

Paraformer es un transformer no autorregresivo para reconocimiento de voz extremo a extremo. A diferencia de los modelos ASR autorregresivos, que generan cada token condicionado en el anterior, Paraformer predice la secuencia de salida en paralelo. La arquitectura incorpora mecanismos de predicción de longitud y de alineamiento (glancing language model y predictor de longitud en el paper original) para resolver el problema de la no monotonicidad y la longitud variable de la transcripción. El checkpoint de Hugging Face tiene 220 millones de parámetros y trabaja con audio muestreado a 16 kHz.

El entrenamiento se realizó sobre más de 60.000 horas de datos según la model card. No se detalla en la información disponible la composición exacta del dataset, ni si hubo etapas de ajuste con RLHF o DPO (poco habitual en ASR). Tampoco se documenta en la model card el uso de decodificación especulativa u otras optimizaciones de inferencia. La innovación principal es el propio esquema no autorregresivo, que permite transcripción en paralelo y menor latencia que un decodificador autorregresivo equivalente.

## Capacidades

- Transcripción de voz en chino mandarín, incluyendo habla mixta chino-inglés.
- Reconocimiento de voz sobre audio de 16 kHz en formato WAV mono.
- Inferencia en CPU y GPU mediante la librería FunASR (clase `AutoModel`).
- Encadenamiento opcional con otros modelos FunASR para obtener puntuación, marcas de tiempo por segmento y etiquetas de hablante (fsmn-vad, ct-punc, campplus).
- Salida de texto sin marcas de tiempo de token en este checkpoint concreto (las marcas de tiempo por segmento provienen del VAD en el pipeline compuesto).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de modo thinking, visión ni audio generativo.
- Versión streaming disponible por separado (paraformer-zh-streaming) para entrada en vivo.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio grabado en texto y, combinado con fsmn-vad y campplus, permite segmentar por hablante y añadir puntuación, útil para actas automáticas de reuniones en chino.
- Subtitulado de vídeo en chino: al procesar audio de 16 kHz en CPU o GPU, se puede generar texto para subtítulos de contenido en mandarín, con la versión streaming para emisión en directo.
- Atención al cliente en centros de contacto: transcripción de grabaciones de llamadas en chino para análisis de calidad, búsqueda de palabras clave y cumplimiento normativo, aprovechando la licencia Apache 2.0 para uso comercial.
- Procesamiento por lotes de archivos de audio: el modelo no autorregresivo permite transcribir grandes volúmenes de grabaciones con mayor rendimiento que un decodificador autorregresivo, adecuado para pipelines de archivado o indexación.
- Integración en asistentes de voz y sistemas de dictado: como módulo ASR dentro de una aplicación de dictado en chino, con la variante streaming para retroalimentación en tiempo real.
- Investigación en ASR y habla mixta chino-inglés: el checkpoint sirve como línea base reproducible (220M parámetros, Apache 2.0) para experimentos de reconocimiento de habla bilingüe.
- Análisis de contenido multimedia: indexación de podcasts, vídeos o audios en chino para búsqueda posterior sobre el texto transcrito.

## Benchmarks y rendimiento

La model card declara la métrica CER (character error rate) en los metadatos, pero no publica valores numéricos de CER ni resultados de benchmarks concretos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 220M parámetros el checkpoint requiere del orden de 1 GB en precisión completa, y el pipeline completo con VAD, puntuación y hablante ocupa aproximadamente 2 GB según la model card.
- GPU recomendadas: no se especifican en la información disponible; al tratarse de un modelo de 220M parámetros es viable en GPU consumer (por ejemplo, RTX 3090 o RTX 4090) y en GPU de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: sí, con margen amplio dado el tamaño del modelo.
- Opciones de despliegue: librería FunASR (`AutoModel` con `hub="hf"`), con soporte de ejecución en CPU o GPU; no se documentan en la información disponible otras opciones como vLLM, llama.cpp o Ollama (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput estimados: no disponible; la model card destaca la naturaleza no autorregresiva como ventaja de latencia, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paraformer-zh | 220M | audio 16 kHz | zh, en | Apache 2.0 | Hugging Face, FunASR |
| paraformer-zh-streaming | no disponible | audio 16 kHz (streaming) | zh, en | Apache 2.0 (según repo) | Hugging Face, FunASR |
| Whisper (variantes) | no disponible en la información | audio 16 kHz | multilingüe | no disponible en la información | no disponible en la información |

La comparativa de rendimiento (CER, WER) entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse con más de 60.000 horas de datos de origen no detallado, el comportamiento en dominios muy específicos o acentos no representados no está garantizado.
- Riesgo de alucinación: como todo modelo ASR, puede producir transcripciones incorrectas en audio con ruido, solapamiento de voces o baja calidad; no se aportan tasas de error.
- Limitaciones de contexto o idioma: el modelo está orientado a chino mandarín con fragmentos en inglés; no se garantiza el rendimiento en otros idiomas ni en variedades dialectales no cubiertas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones de atribución y aviso de licencia correspondientes.
- Caveats para producción: este checkpoint devuelve texto sin marcas de tiempo de token; las marcas de tiempo por segmento solo aparecen al usar el pipeline con VAD. Los identificadores de hablante son locales a cada grabación. Para entrada en vivo hay que usar la versión streaming separada. No se documentan cuantizaciones ni formatos alternativos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/funasr/paraformer-zh
- Paper (arXiv): https://arxiv.org/abs/2206.08317
- FunASR en GitHub: https://github.com/modelscope/FunASR
- Guía de implementación (Python API): https://www.funasr.com/en/docs/python-api.html
- Modelo relacionado (VAD): https://huggingface.co/funasr/fsmn-vad
- Modelo relacionado (puntuación): https://huggingface.co/funasr/ct-punc
- Modelo relacionado (hablante): https://huggingface.co/funasr/campplus
- Versión streaming: https://huggingface.co/funasr/paraformer-zh-streaming
