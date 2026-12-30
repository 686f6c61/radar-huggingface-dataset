# getwavery/kotoba-whisper

## Resumen

Kotoba-Whisper en formato GGUF es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) kotoba-tech/kotoba-whisper-v2.0, desarrollado originalmente por Kotoba Technologies. El repositorio, publicado por el usuario getwavery, ofrece los pesos en cuantización Q6_K (6 bits) listos para su uso con el motor transcribe.cpp, una implementación en C/C++ orientada a la transcripción local de audio.

El modelo resuelve la transcripción de voz a texto, con especial orientación al idioma japonés (según el nombre y el modelo base), aunque la ficha del Hub no declara idiomas soportados explícitamente. Su relevancia radica en que permite ejecutar un modelo Whisper afinado de aproximadamente 756 millones de parámetros en entornos sin GPU dedicada o con recursos limitados, gracias a la cuantización a 6 bits y al formato GGUF.

Al tratarse de una conversión de pesos y no de un reentrenamiento, las capacidades son las del modelo original kotoba-whisper-v2.0, si bien el autor advierte de que la cuantización puede producir transcripciones distintas respecto a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) — derivada del modelo base kotoba-tech/kotoba-whisper-v2.0 |
| Parametros totales | 756.431.888 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (6 bits); único archivo publicado |
| Idiomas soportados | no disponible (el modelo base está orientado al japonés según su nombre) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base kotoba-tech/kotoba-whisper-v2.0 emplea la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático del habla. Kotoba Technologies afinó ese modelo para transcripción en japonés; los detalles concretos del proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La contribución de este repositorio es exclusivamente de conversión y cuantización: getwavery transformó los pesos originales a GGUF y los cuantizó a 6 bits (Q6_K) para su uso con transcribe.cpp. No hubo reentrenamiento, por lo que las innovaciones técnicas son las del modelo Whisper original (predicción de tokens de timestamps, multilingüismo mediante tokens de idioma, etc.), sin modificaciones adicionales documentadas.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) sobre audio.
- Transcripción orientada al japonés, heredada del modelo base kotoba-whisper-v2.0.
- Ejecución local mediante transcribe.cpp en formato GGUF cuantizado a 6 bits.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio generation en la información disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés en equipos sin GPU: el modelo en Q6_K ocupa aproximadamente 0,6 GB en disco y puede ejecutarse con transcribe.cpp en CPU, lo que permite transcribir grabaciones localmente sin enviar audio a servicios en la nube.
- Subtitulado de vídeo en japonés: el pipeline automatic-speech-recognition del modelo permite generar transcripciones con marcas de tiempo para vídeos, integrándolo en flujos de postproducción.
- Archivado y búsqueda de contenido audiovisual: transcribir grabaciones históricas o podcasts en japonés para indexarlas y hacerlas buscables por texto.
- Aplicaciones de escritorio y móviles con requisitos de privacidad: al ejecutarse en local con transcribe.cpp, el audio no sale del dispositivo, lo que encaja en escenarios con datos sensibles.
- Prototipado rápido de pipelines ASR: el formato GGUF y el tamaño reducido permiten probar la transcripción en portátiles o Raspberry Pi antes de escalar a infraestructura mayor.
- Investigación en ASR para japonés: servir como punto de partida reproducible y ligero para evaluar el modelo base kotoba-whisper-v2.0 en entornos de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo Q6_K del repositorio ocupa aproximadamente 0,6 GB, por lo que la inferencia debería caber en GPUs con 2-4 GB de memoria o ejecutarse en CPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño del archivo (0,6 GB), es plausible que quepa en cualquier GPU de consumo moderna, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: transcribe.cpp (motor objetivo declarado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/kotoba-whisper (esta ficha) | 756 M | no disponible | GGUF (Q6_K) | Apache 2.0 | Hugging Face, transcribe.cpp |
| kotoba-tech/kotoba-whisper-v2.0 | no disponible en esta ficha | no disponible | pesos originales (safetensors presumiblemente) | Apache 2.0 | Hugging Face |
| Whisper large-v3 de OpenAI | ~1550 M | no disponible | múltiples (incl. GGUF) | MIT | Hugging Face, múltiples motores |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización a 6 bits, el autor advierte explícitamente de que las transcripciones pueden diferir respecto a los pesos originales de kotoba-whisper-v2.0.
- No se documentan los idiomas soportados en la ficha del Hub; aunque el nombre indica orientación al japonés, no hay confirmación oficial en los metadatos.
- Riesgo de alucinación propio de los modelos Whisper en audio con ruido, silencios largos o voces poco claras.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no obstante, el modelo base procede de Kotoba Technologies y conviene revisar también las condiciones del modelo original.
- El repositorio tiene un uso reducido (362 descargas, 0 likes) y no cuenta con evaluación independiente publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/kotoba-whisper
- Modelo base: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
