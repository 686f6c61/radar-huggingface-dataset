# ankitsundriyal48032/hinglish-telephony-asr-nemotron-0.6b

## Resumen

`hinglish-telephony-asr-nemotron-0.6b` es un ajuste fino experimental del modelo de reconocimiento automático del habla `nvidia/nemotron-3.5-asr-streaming-0.6b` (0,6 mil millones de parámetros), desarrollado por el usuario ankitsundriyal48032 y publicado en Hugging Face. Su objetivo es transcribir conversaciones telefónicas de negocios en *Hinglish* (code-switching hindi-inglés) propias de las líneas telefónicas de la India, un dominio con ruido de canal, voces superpuestas y vocabulario mixto que los modelos generalistas suelen resolver con errores.

El repositorio conserva todos los checkpoints intermedios del experimento (`v2`, `v3`, `v3b`, `v3c`) para permitir su reproducción o continuación; el autor recomienda explícitamente `v3c/finetuned.nemo` como versión final. El entrenamiento combinó audio telefónico propio (no publicado), IndicVoices, Vaani y otras fuentes abiertas de hindi y hindi-inglés, hasta aproximadamente 421 horas en la iteración `v3b`.

Es relevante ahora porque los modelos ASR especializados en dominios de *call center* y code-switching siguen siendo escasos en abierto, y este checkpoint ofrece una línea base reproducible (con sumas SHA256 de todos los ficheros) para quien necesite evaluar ASR telefónico en hindi-inglés sin partir de cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR de streaming de la familia NVIDIA Nemotron (arquitectura concreta no disponible) |
| Parametros totales | 0,6 mil millones (0.6B, segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato NeMo `.nemo`) |
| Idiomas soportados | Hindi (hi) e ingles (en), con code-switching Hinglish |
| Licencia | OpenMDW-1.1 (`other`) |
| Formato de pesos | `.nemo` (NeMo); tamano del repo 23,0 GB |
| Modelo base | `nvidia/nemotron-3.5-asr-streaming-0.6b` |
| Biblioteca | NeMo |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `nvidia/nemotron-3.5-asr-streaming-0.6b`, un ASR de streaming de 0,6B parámetros de NVIDIA. La model card no detalla la arquitectura interna (tipo de encoder, mecanismo de atención, etc.), por lo que ese dato queda como no disponible.

El entrenamiento se organizó en cuatro iteraciones documentadas:

- `v2`: audio telefónico propio más IndicVoices; primera versión claramente mejor que el modelo base en llamadas.
- `v3`: se añade más habla pública en hindi; mejora amplia sobre `v2`.
- `v3b`: continuación hasta aproximadamente 421 horas; resultado similar a `v3`.
- `v3c`: continuación con datos sesgados hacia llamadas; mejor resultado, por un margen pequeño.

Las fuentes de datos incluyen audio telefónico propio (no publicado), IndicVoices, Vaani y otros corpus abiertos de hindi y hindi-inglés. Parte del texto de entrenamiento propio fue transcrito automáticamente, no corregido por humanos. No se especifica si hubo etapas de RLHF o DPO (no aplica habitualmente en ASR). El autor señala que un detector de actividad de voz suave (umbral bajo, unos 400 ms de padding) ayudó más que entrenamiento adicional al final.

## Capacidades

- Transcripción de voz a texto (ASR) en hindi, inglés y Hinglish con alternancia de idiomas dentro de una misma frase.
- Diseñado para audio telefónico de 16 kHz mono; en llamadas estéreo se recomienda transcribir cada canal por separado.
- Soporte de streaming heredado del modelo base (según el nombre del checkpoint `streaming`).
- Integración con el ecosistema NeMo (`ASRModel.restore_from`).
- No se documentan capacidades de visión, audio aparte de ASR, tool calling ni agentes.

## Casos de uso

- Transcripción de llamadas de atención al cliente en la India: el modelo está ajustado sobre audio telefónico real de negocios en Hinglish, por lo que es adecuado para volcar conversaciones de *call center* a texto para análisis de calidad.
- Generación de subtítulos y actas de reuniones telefónicas bilingües: al soportar code-switching hindi-inglés, permite transcribir conversaciones donde el hablante alterna idiomas sin segmentar manualmente.
- Análisis de sentimiento y minería de motivos de llamada: las transcripciones alimentan pipelines de NLP posteriores para clasificar incidencias, quejas o solicitudes.
- Evaluación comparativa de ASR telefónico: el repositorio conserva todos los checkpoints (`v2` a `v3c`), lo que permite reproducir el experimento y medir el efecto de cada conjunto de datos.
- Investigación sobre code-switching: sirve como línea base pública para estudiar ASR en dominios con mezcla de idiomas y ruido de canal telefónico.
- Prototipado de agentes de voz: puede usarse como componente de reconocimiento en un pipeline de voz a texto para pruebas de concepto, siempre con verificación humana en entidades críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece comparaciones cualitativas entre iteraciones (`v2` mejor que el base, `v3` mucho mejor que `v2`, `v3c` ligeramente mejor que `v3b`) y advierte que los mejores motores comerciales siguen siendo claramente más precisos en audio de *call center* indio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 0,6B parámetros, el peso en precisión completa ronda 1,2 GB (2,4 GB en fp16), pero el repo ocupa 23 GB porque incluye todos los checkpoints.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar el modelo.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4090, etc.), aunque no hay confirmación oficial.
- Opciones de despliegue: NeMo (`ASRModel.restore_from`); no se documentan exportaciones a GGUF, ONNX, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hinglish-telephony-asr-nemotron-0.6b` (este) | 0,6B | No disponible | hi, en (Hinglish) | OpenMDW-1.1 | Hugging Face, formato `.nemo` |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (base) | 0,6B | No disponible | No disponible | No disponible | Hugging Face |
| Otros ASR multilingues (p. ej. Whisper de OpenAI) | No disponible | No disponible | Multilingue | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los mejores motores comerciales siguen siendo claramente más precisos en audio de *call center* indio.
- Punto débil principal: correos electrónicos deletreados, nombres propios y números; no deben usarse sin verificación humana.
- Respuestas cortas como "haan" o "nahi" a veces se omiten en la transcripción.
- Gran parte del texto de entrenamiento propio fue transcrito automáticamente, no corregido por humanos, lo que puede introducir errores sistemáticos.
- Algunas fuentes de datos de entrenamiento no declaran licencia; el autor recomienda revisar la propia posición legal antes de un uso comercial.
- La licencia OpenMDW-1.1 es de tipo `other`; conviene revisar sus términos antes de desplegar en producción.
- El repositorio no incluye audio ni transcripciones, solo los checkpoints y las sumas SHA256.
- Es un experimento de un autor individual, sin métricas publicadas ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ankitsundriyal48032/hinglish-telephony-asr-nemotron-0.6b
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
