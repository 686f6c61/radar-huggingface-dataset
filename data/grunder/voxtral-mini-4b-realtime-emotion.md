# Grunder/voxtral-mini-4b-realtime-emotion

## Resumen

Voxtral Mini 4B Realtime Emotion es un checkpoint derivado de mistralai/Voxtral-Mini-4B-Realtime-2602, publicado por Grunder Labs, que anade a la cadena de reconocimiento automatico del habla (ASR) en tiempo real de Voxtral dos cabezas acusticas causales en FP32 entrenadas para reconocer emociones vocales y reacciones no verbales. El modelo mantiene intacto el backbone original: el audio_tower causal de Mistral, el proyector multimodal y los 3,4B parametros del LLM no se han modificado, de modo que la degradacion del ASR es del 0,0 % en los 13 idiomas soportados.

La relevancia actual reside en que resuelve, en una sola pasada de codificador de audio causal y con un unico checkpoint autocontenido, tres tareas que habitualmente requieren modelos separados: transcripcion multilingue, clasificacion de tono emocional (8 clases) y deteccion de reacciones vocales no verbales (15 clases) en ventanas deslizantes de 2,4 s / 0,48 s. No necesita un segundo codificador de audio ni un modelo externo de emociones.

Se trata de una publicacion de investigacion no comercial (licencia voxtral-emotion-component-licenses y restricciones de fuentes de datos en docs/DATA.md), con versiones en safetensors (repo de 8,9 GB) y GGUF para streaming por WebSocket con microfono en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal causal (audio_tower causal de Voxtral + proyector multimodal + LLM de 3,4B) con dos cabezas acusticas FP32 anadidas: acoustic_emotion y acoustic_reaction |
| Parametros totales | 4.438.174.524 (4,44B, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en safetensors; versiones cuantizadas en GGUF (repositorio separado) |
| Idiomas soportados | 13 para ASR: en, de, fr, es, pt, ja, ru, zh, it, nl, ar, hi, ko. Emocion evaluada en 8: de, en, es, fr, ja, pt, ru, zh |
| Licencia | voxtral-emotion-component-licenses (other; uso no comercial de investigacion) |
| Formato de pesos | safetensors (2 shards, repo de 8,9 GB) y GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo reutiliza el Voxtral Mini 4B Realtime de Mistral: un codificador de audio causal (audio_tower), un proyector multimodal y un LLM de 3,4B parametros, todos congelados y sin modificar. Sobre ese backbone se anaden dos cabezas acusticas causales en FP32 (acoustic_emotion y acoustic_reaction), incrustadas directamente en los dos shards del checkpoint, de modo que la inferencia se realiza con AutoModel y AutoProcessor con trust_remote_code=True en una sola pasada de audio. La decodificacion es especulativa en su concepcion en tiempo real por el diseno causal de Voxtral, orientado a streaming ASR.

Las cabezas se entrenaron con 120.192 clips verificados, 33.073 negativos de habla leida limpia en 13 idiomas y un contraste duro entre gruñido y bostezo. La cabeza de emocion emplea temperature scaling posterior (T = 1,2514) y abstención calibrada (umbral 0,62, ventana minima de habla de 1,68 s). Las umbrales de reaccion estan calibrados por separado dentro de habla y en audio vocal aislado, con ventanas deslizantes de 2,4 s y 0,48 s. La version evaluada es la v2.4 sobre conjunto de test sellado.

## Capacidades

- Transcripcion ASR en tiempo real en 13 idiomas con degradacion nula (0,0 %) respecto al backbone de Mistral.
- Clasificacion de emocion vocal en 8 clases (neutral, happy, sad, angry, fear, disgust, surprise, other) en 8 idiomas evaluados.
- Deteccion de 15 clases de reacciones vocales y no verbales: speech, [laugh], [cry], [cough], [sigh], [yawn], [throat_clear], [sneeze], [pant], [gasp], [scream], [whisper], [groan], [clap] y [other_vocal] (oculta por defecto en CLI, opcional con --show-other-vocal).
- Abstención calibrada: el modelo emite uncertain: true cuando la prosodia es ambigua en lugar de adivinar.
- Procesamiento en streaming con ventanas deslizantes de 2,4 s y 0,48 s sobre audio causal.
- Checkpoint autocontenido: no requiere un segundo codificador de audio ni un modelo externo de emociones.
- Robustez ante silencio, ruido de fondo y microfono sin puerta (zero-hallucination en las 6 pruebas realizadas).
- Uso con AutoProcessor y AutoModel de transformers con trust_remote_code=True; version GGUF para streaming por WebSocket con microfono en vivo.
- No dispone de tool calling, capacidades de agente ni vision; su dominio es audio y habla.

## Casos de uso

- Transcripcion en tiempo real con afecto: en un call center o en un sistema de notas de reunion, el modelo transcribe el habla en 13 idiomas y anota emocion y reacciones no verbales en la misma pasada, sin segundo modelo de emociones.
- Atencion al cliente con analisis de tono: detectar en directo cambios a angry o fear en llamadas de soporte y escalar la conversacion; las ventanas de 2,4 s y la abstención calibrada reducen falsos positivos sobre habla neutra (99,6 % de estabilidad en habla leida).
- Monitorizacion clinica o de bienestar en llamadas: detectar llanto, suspiros o gruñidos en conversaciones grabadas o en vivo, con precision alta en [cry] y [sigh] (F1 de 89,4 % y 85,9 % en habla natural).
- Analisis de contenido de audio o podcasts: etiquetar risas, aplausos y suspiros sobre transcripciones existentes, con 99,4 % de precision en risa dentro de habla natural y 87,5 % de recall.
- Investigacion en linguistica computacional o afectiva: evaluar correlacion entre prosodia y emocion en 8 idiomas (de, en, es, fr, ja, pt, ru, zh) con un checkpoint reproducible y umbrales calibrados publicados.
- Sistemas de moderacion o monitorizacion de reuniones: detectar gritos, susurros o reacciones vocales en audios largos mediante la version GGUF en streaming WebSocket con microfono.
- Accesibilidad y transcripcion de contenido audiovisual: generar subtitulos con anotaciones de reacciones no verbales para plataformas de video, con 0,2 % de falsas alarmas en habla limpia de 13 idiomas.
- Proteccion de datos en entornos con GPU consumer: la version GGUF requiere 6,0-8,0 GB de VRAM, lo que permite desplegar en una RTX 4090 o similar sin modelos auxiliares.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Alcance |
|---|---|---|
| Preservacion del ASR | 0,0 % de degradacion (pesos del backbone sin modificar) | 13 idiomas de Voxtral Realtime |
| Falsas alarmas en habla limpia (13 idiomas) | 0,2 % ANY nonverbal FP (1/520 clips) | 40 clips no vistos x 13 idiomas (FLEURS/MLS/LS/CV) |
| Estabilidad emocional en habla neutra leida | 518/520 neutral (99,6 %), 0 no-neutral falsos | Mismos 520 clips |
| Emocion vocal multilingue (8 idiomas) | 82,3 % accuracy emitida a 64,2 % cobertura (71,0 % full acc) | 5.475 clips de test de hablantes no vistos (de 99,0 %, ja 100 %, fr 97,8 %, en 80,6 %) |
| Risa en habla natural | 99,4 % precision / 87,5 % recall (93,0 % F1) | 352 positivos en 966 clips |
| Tos / bostezo / suspiro en habla natural | 89,4 % / 95,0 % / 85,9 % F1 (97-100 % precision) | 966 clips no vistos |
| Separacion groan vs yawn (v2.4) | 5,6 % falso [yawn] en gruñidos (n=395); 5,0 % falso [groan] en bostezos (n=179) | Reduccion 5,8x / 6,7x frente al baseline sin contraste; groan P 92,3 % / R 66,6 % |
| Silencio, suelo de microfono y ruido de sala E2E | 6/6 sin alucinacion (0 texto, 0 reacciones, emocion n/a) | Silencio puro, -55 dBFS, zumbido 50 Hz, -42 dBFS sin puerta, 25 s de ruido de sala, teclado |

## Requisitos de hardware

- VRAM estimada: ~9,0 GB en BF16 con CUDA; la version GGUF reduce el consumo a ~6,0-8,0 GB totales.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para BF16; RTX 3090 y 4090 para GGUF.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y en GPUs de 12-16 GB usando GGUF; en 8 GB con cuantizacion GGUF de menor tamano.
- Opciones de despliegue: transformers con trust_remote_code=True; llama.cpp/Ollama a traves del formato GGUF del repo Grunder/voxtral-mini-4b-realtime-emotion-GGUF; streaming por WebSocket con microfono en vivo segun la documentacion del repo GGUF.
- Latencia y throughput: streaming en tiempo real mediante ventanas deslizantes de 2,4 s / 0,48 s; no se publican cifras de latencia ni tokens/s.
- Requisitos de entorno: Python 3.10+ y PyTorch, con requirements.txt del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Emocion/reacciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral Mini 4B Realtime Emotion (este) | 4,44B | no disponible | Si: 8 emociones + 15 reacciones | other (no comercial) | Hugging Face (safetensors + GGUF) |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | 4B | no disponible | No (solo ASR) | Apache 2.0 (modelo base) | Hugging Face |
| Whisper large-v3 | 1,55B | no disponible | No (solo ASR) | MIT | Hugging Face / OpenAI |
| Qwen2-Audio | 7B | no disponible | Analisis de audio general, sin emocion etiquetada | Apache 2.0 (segun su model card) | Hugging Face |

No se dispone de datos publicados de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparativa anterior es cualitativa y se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Cobertura de emociones: el entrenamiento y evaluacion de emocion cubren solo 8 idiomas (de, en, es, fr, ja, pt, ru, zh); los otros 5 idiomas ASR (it, nl, ar, hi, ko) son zero-shot y no estan evaluados.
- Abstención: el 35,8 % de los clips en ventanas deslizantes se abstienen (uncertain: true) en lugar de clasificar prosodia ambigua; en conjuntos de menos recursos la cobertura cae (pt 68,9 %, zh 69,6 %).
- Sesgos: no se publica informacion sobre sesgos conocidos; al derivar de datos de habla leida de 13 idiomas, puede presentar sesgo por acento, edad, genero y dominio.
- Riesgo de alucinacion: bajo en condiciones de silencio y ruido controladas (6/6 sin alucinacion), pero no se documentan pruebas con audios largos o dominios muy distintos.
- Restricciones de licencia: uso no comercial de investigacion; aplican las licencias de componentes (voxtral-emotion-component-licenses) y restricciones de fuentes de datos (docs/DATA.md). Verificar antes de cualquier despliegue en produccion.
- Codigo personalizado: requiere trust_remote_code=True en transformers, con el riesgo de seguridad asociado que implica.
- Idiomas y contexto: no se especifica la longitud de contexto del LLM base; limitarse a lo documentado.
- Uso en produccion: no se recomienda sin evaluacion adicional en el dominio objetivo, dado que se trata de una publicacion de investigacion no comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion
- Version GGUF: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF
- Coleccion del modelo: https://huggingface.co/collections/Grunder/voxtral-mini-4b-realtime-emotion-6b284cd17bdec01078daad42
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Licencia: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion/blob/main/LICENSE.md
- Procedencia de datos: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion/blob/main/docs/DATA.md
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
