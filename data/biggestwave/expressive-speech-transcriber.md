# BiggestWave/Expressive-Speech-Transcriber

## Resumen

Expressive-Speech-Transcriber es un ajuste fino de Whisper-small desarrollado por BiggestWave que realiza transcripcion de voz enriquecida: ademas del texto transcrito, inserta etiquetas en linea que describen caracteristicas paralinguisticas y eventos no verbales del habla (susurros, risas, llantos, toses, suspiros, canto, gritos, etc.). El modelo cubre 21 etiquetas WESR-21, divididas en 6 spans continuos y 15 eventos discretos, y funciona en un unico pase sin necesidad de un etiquetador separado ni de postprocesado.

Con 241,7 millones de parametros y basado en la arquitectura encoder-decoder de Whisper-small, el modelo acepta audio mono de 16 kHz troceado en segmentos de hasta 30 segundos y produce texto plano con etiquetas incrustadas. Soporta ingles y chino, con enrutamiento automatico de idioma o seleccion explicita. Su relevancia radica en que unifica transcripcion y analisis paralinguistico en un modelo compacto con licencia MIT, lo que facilita su integracion en pipelines de indexacion de audio, accesibilidad y analisis de emociones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) |
| Parametros totales | 241.779.456 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Segmentos de audio de hasta 30 s (ventana estandar de Whisper) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder disenado para reconocimiento automatico del habla. Sobre esa base, BiggestWave realizo un ajuste fino orientado a la transcripcion enriquecida con etiquetas WESR-21: 6 spans continuos (`singing`, `whispering`, `crying`, `shouting`, `laughing`, `panting`) y 15 eventos discretos (`cough`, `laughs`, `sigh`, `clear_throat`, `cry`, `scream`, `inhale`, `breathing`, `crowd_laughter`, `chuckle`, `exhale`, `giggle`, `roar`, `shout`, `sobbing`).

La innovacion tecnica destacable es el uso de un checkpoint soup: varios checkpoints ajustados de Whisper-small se promedian en un unico conjunto de pesos para mejorar la estabilidad y el rendimiento en la cola larga de etiquetas. La decodificacion recomendada emplea seleccion automatica de idioma EN/ZH, busqueda por haz con 5 haces y supresion de los marcadores inestables `laughing` y `breathing`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en ingles y chino con deteccion automatica de idioma o seleccion explicita.
- Etiquetado paralinguistico en linea con 21 etiquetas WESR-21 (spans continuos y eventos discretos).
- Deteccion de estilo de habla: susurro, canto, llanto, grito, risa, jadeo.
- Deteccion de eventos vocales no verbales: tos, suspiro, carraspeo, estornudo, bostezo, respiracion, etc.
- Salida en texto plano con etiquetas incrustadas, sin necesidad de pipeline adicional.
- Compatible con la API estandar de `transformers` y con endpoints compatibles.
- Procesamiento de audio mono a 16 kHz en segmentos de hasta 30 segundos.

## Casos de uso

- Indexacion de podcasts y videos: el modelo transcribe el contenido y anota automaticamente momentos de risa, canto o gritos, lo que permite generar indices navegables y busquedas por tipo de expresion vocal.
- Analisis de llamadas de atencion al cliente: detectar episodios de gritos, llanto o susurros en grabaciones permite priorizar revisiones de calidad y detectar situaciones de conflicto o insatisfaccion.
- Herramientas de accesibilidad: generar subtitulos enriquecidos que incluyan informacion sobre tono y eventos no verbales para personas con discapacidad auditiva.
- Investigacion en eventos vocales no verbales: el modelo proporciona etiquetado automatico de corpus de audio para estudios de paralinguistica y analisis de emociones.
- Percepcion para asistentes de voz: dotar a un asistente de la capacidad de distinguir si el usuario susurra, grita o rie, lo que permite adaptar la respuesta.
- Analisis de contenido en redes sociales y plataformas de audio: clasificacion automatica de clips por presencia de canto, risas o gritos para moderacion y recomendacion.
- Generacion de datos de entrenamiento: usar las transcripciones etiquetadas como pseudoetiquetas para entrenar otros modelos de analisis de audio.

## Benchmarks y rendimiento

Resultados en WESR-Bench (927 enunciados, ingles y chino, 2,29 h) con la configuracion recomendada (seleccion automatica de idioma, beam search de 5 haces, supresion de `laughing` y `breathing`):

| Metrica | Valor |
|---|---|
| Combined micro-F1 | 0.6649 (P 0.7817 / R 0.5785) |
| Macro-F1 (21 etiquetas) | 0.2338 |
| Micro-F1 de spans continuos | 0.6717 |
| Micro-F1 de eventos discretos | 0.2921 |
| Combined F1 en ingles | 0.6575 |
| Combined F1 en chino | 0.6689 |
| WER sin etiquetas en ingles | 16,98 % |
| WER sin etiquetas en chino | 18,34 % |

Referencia con decodificacion greedy: combined micro-F1 0.6597, WER EN 18,84 % / ZH 19,36 %. La busqueda por haz mejora tanto las etiquetas como el texto.

Rendimiento por etiqueta (mejor configuracion): `singing` 0.948, `whispering` 0.771, `cough` 0.598, `crying` 0.568, `sigh` 0.431, `laughs` 0.415, `scream` 0.300, `clear_throat` 0.274, `cry` 0.264, `shouting` 0.182, `inhale` 0.160. Las etiquetas `laughing` y `breathing` se suprimen por inestabilidad, y `panting`, `crowd_laughter`, `sobbing`, `roar`, `shout`, `chuckle`, `giggle` y `exhale` no producen predicciones fiables (F1 0.000).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32 (241,7 M de parametros); menos de 1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` (API estandar), endpoints compatibles; no se mencionan integraciones especificas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card incluye una comparativa parcial con Whisper-small zero-shot (sin entrenamiento en etiquetas), pero los datos de esa fila estan truncados en la informacion disponible.

| Modelo | Backbone | Micro F1 | Macro F1 | WER EN | WER ZH | Licencia |
|---|---|---|---|---|---|---|
| Expressive-Speech-Transcriber | Whisper-small fine-tune | 0.6649 | 0.2338 | 16,98 % | 18,34 % | MIT |
| Whisper-small (zero-shot, sin entrenamiento en etiquetas) | Whisper-small | no disponible (dato truncado) | no disponible | no disponible | no disponible | MIT |

No se dispone de datos comparativos con otros modelos de transcripcion enriquecida en la informacion proporcionada.

## Limitaciones y advertencias

- 10 de las 21 etiquetas no producen predicciones fiables (F1 0.000): `panting`, `crowd_laughter`, `sobbing`, `roar`, `shout`, `chuckle`, `giggle`, `exhale`, `laughing` y `breathing`. El macro-F1 de 0.2338 refleja esta debilidad en la cola larga.
- El micro-F1 agregado de 0.6649 esta dominado por tres spans de alto volumen (`whispering`, `singing`, `crying`, que suman el 74,9 % de las posiciones anotadas); los eventos discretos tienen un micro-F1 de solo 0.2921.
- La recuperacion (recall) es baja (0.5785): el modelo tiende a omitir etiquetas mas que a inventarlas (precision 0.7817).
- Solo soporta ingles y chino; no hay soporte multilingue mas alla de esos dos idiomas.
- El WER sin etiquetas (16,98 % EN / 18,34 % ZH) es superior al de Whisper-small original, lo que sugiere una posible degradacion de la transcripcion base a cambio del etiquetado.
- Riesgo de alucinacion en segmentos de audio con ruido o silencios largos, comun en modelos Whisper.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el modelo base Whisper-small tambien es MIT.
- El modelo tiene muy poca traccion en el Hub (57 descargas, 0 likes), por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/BiggestWave/Expressive-Speech-Transcriber
- Modelo base: https://huggingface.co/openai/whisper-small
- Articulo arXiv referenciado en los tags: arxiv:2601.04508
- README en chino: https://huggingface.co/BiggestWave/Expressive-Speech-Transcriber/blob/main/README.zh.md
