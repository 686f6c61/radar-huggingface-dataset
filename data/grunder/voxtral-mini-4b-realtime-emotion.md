# Grunder/voxtral-mini-4b-realtime-emotion

## Resumen

Voxtral Mini 4B Realtime Emotion es un checkpoint de la familia Voxtral de Mistral, adaptado por Grunder Labs para realizar transcripcion de voz en tiempo real junto con reconocimiento de emociones vocales y reacciones no verbales en una sola pasada del codificador de audio causal. El modelo parte de `mistralai/Voxtral-Mini-4B-Realtime-2602` (aproximadamente 4.438 millones de parametros totales) y anade cabezas acusticas causales en FP32 para emocion vocal (8 clases en 8 idiomas) y reacciones no verbales (15 clases), conectadas directamente al `audio_tower` congelado de Voxtral.

La propuesta tecnica clave es que el backbone ASR original de 13 idiomas se mantiene intacto, con una degradacion declarada del 0,0 %, de modo que el modelo conserva la transcripcion multilingue mientras incorpora senales de afecto y reacciones vocales en ventanas deslizantes de 2,4 s y 0,48 s. Esto lo hace relevante para pipelines de atencion al cliente, analisis de llamadas y agentes de voz que necesitan no solo texto, sino tambien informacion paralinguistica en streaming.

Es una publicacion de investigacion no comercial con licencia `voxtral-emotion-component-licenses` y restricciones de fuentes de datos; existe una variante GGUF separada para despliegue de baja latencia en torno a 6-8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de audio causal (`audio_tower`) + proyector multimodal + LLM de 3,4B; cabezas acusticas causales adicionales para emocion y reacciones |
| Parametros totales | 4.438.174.524 (aproximadamente 4,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el checkpoint principal; existe variante GGUF publicada aparte |
| Idiomas soportados | ASR: en, de, fr, es, pt, ja, ru, zh, it, nl, ar, hi, ko (13); emocion evaluada: de, en, es, fr, ja, pt, ru, zh (8) |
| Licencia | `voxtral-emotion-component-licenses` (licencia "other", uso no comercial de investigacion) |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `mistralai/Voxtral-Mini-4B-Realtime-2602`, un checkpoint de Voxtral Realtime con un encoder de audio causal, un proyector multimodal y un LLM de 3,4B parametros. Grunder Labs congela el `audio_tower`, el proyector y los pesos del LLM, y anade cabezas acusticas causales en FP32 para dos tareas: clasificacion de emocion vocal en 8 clases (`neutral`, `happy`, `sad`, `angry`, `fear`, `disgust`, `surprise`, `other`) y deteccion de 15 clases de reacciones vocales y no verbales (`speech`, `[laugh]`, `[cry]`, `[cough]`, `[sigh]`, `[yawn]`, `[throat_clear]`, `[sneeze]`, `[pant]`, `[gasp]`, `[scream]`, `[whisper]`, `[groan]`, `[clap]` y `[other_vocal]` como clase interna).

El entrenamiento de las cabezas se realizo sobre 120.192 clips verificados, con 33.073 negativos de habla leida limpia en 13 idiomas y un contraste duro entre `groan` y `yawn`. Se aplica escalado de temperatura post-hoc (T = 1,2514) y abstencion calibrada (umbral 0,62, ventana minima de habla de 1,68 s). Las puntuaciones de reacciones se calculan en ventanas deslizantes de 2,4 s y 0,48 s, con umbrales separados para habla y audio vocal aislado, y endurecimiento frente a silencio y ruido de sala. No se especifica en la informacion disponible el numero total de tokens de entrenamiento del backbone ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion automatica de voz (ASR) en streaming en 13 idiomas: en, de, fr, es, pt, ja, ru, zh, it, nl, ar, hi, ko.
- Reconocimiento de emocion vocal en 8 clases y 8 idiomas evaluados (de, en, es, fr, ja, pt, ru, zh).
- Deteccion de 15 clases de reacciones vocales y no verbales en ventanas deslizantes de 2,4 s y 0,48 s.
- Abstencion calibrada ante prosodia ambigua (marca `uncertain: true` en lugar de forzar una prediccion).
- Funcionamiento en una sola pasada del encoder de audio causal, sin encoder adicional ni modelo de emocion externo.
- Interfaz Python via `AutoModel` y `AutoProcessor` con `trust_remote_code=True`; metodo `transcribe_with_affect` que devuelve texto, reacciones y emocion.
- Interfaz CLI (`infer.py`) con opciones como `--show-other-vocal`.
- Soporte de streaming de baja latencia mediante variante GGUF y WebSocket para microfono en vivo.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Analisis de llamadas de atencion al cliente: el modelo transcribe la conversacion y anade etiquetas de emocion y reacciones (por ejemplo `[laugh]`, `[sigh]`) en la misma pasada, lo que permite enrutar llamadas con clientes frustrados o medir satisfaccion sin un segundo modelo.
- Moderacion de contenido en audio en tiempo real: la deteccion de `[scream]`, `[cry]` o `[angry]` en ventanas de 2,4 s permite activar alertas en plataformas de voz o centros de emergencia.
- Subtitulado en directo con informacion paralinguistica: la preservacion del ASR en 13 idiomas y las ventanas de 0,48 s permiten emitir subtitulos con marcas de reacciones no verbales para accesibilidad.
- Investigacion en linguistica computacional: el modelo ofrece etiquetas de emocion vocal y reacciones alineadas con la transcripcion, util para estudios comparativos entre idiomas (8 idiomas evaluados).
- Agentes de voz con senales de afecto: un agente conversacional puede consultar `emotion` y `reactions` para adaptar su respuesta (por ejemplo, cambiar de tono si detecta `sad` o `angry`), gracias a la salida estructurada de `transcribe_with_affect`.
- Monitorizacion de calidad en centros de contacto: las metricas de reacciones (`[cough]`, `[yawn]`, `[sigh]`) y emociones permiten auditar llamadas de forma automatica y detectar fatiga o problemas de audio.
- Despliegue en dispositivos con recursos limitados: la variante GGUF con streaming WebSocket en torno a 6-8 GB de VRAM permite ejecutar el modelo en estaciones de trabajo con GPU consumer para prototipos de investigacion.

## Benchmarks y rendimiento

Resultados declarados en la model card (version v2.4, ventanas deslizantes de 2,4 s, conjunto de test sellado):

| Evaluacion | Resultado | Alcance |
|---|---|---|
| Preservacion ASR | 0,0 % de degradacion (pesos del backbone sin modificar) | 13 idiomas de Voxtral Realtime |
| Falsas alarmas de reacciones en habla limpia | 0,2 % ANY nonverbal FP (1 / 520 clips) | 40 clips no vistos x 13 idiomas (FLEURS/MLS/LS/CV) |
| Estabilidad de emocion en habla leida neutra | 518 / 520 `neutral` (99,6 %), 0 falsos no neutros | Mismos 520 clips |
| Emocion vocal multilingue (8 idiomas) | 82,3 % de precision emitida con 64,2 % de cobertura (71,0 % precision total) | 5.475 clips de test con hablantes no vistos (de 99,0 %, ja 100 %, fr 97,8 %, en 80,6 %) |
| Risa dentro de habla natural | 99,4 % precision / 87,5 % recall (F1 93,0 %) | 352 positivos en 966 clips de habla natural |
| Tos / bostezo / suspiro dentro de habla natural | F1 89,4 % / 95,0 % / 85,9 % (precision 97-100 %) | 966 clips de reacciones en habla natural no vista |
| Separacion `groan` vs `yawn` (v2.4) | 5,6 % falso `[yawn]` sobre gruñidos (n=395); 5,0 % falso `[groan]` sobre bostezos (n=179) | Reduccion 5,8x / 6,7x frente a baseline sin contraste; `groan` P 92,3 % / R 66,6 % |
| Silencio, ruido de microfono y ruido de sala E2E | 6 / 6 sin alucinacion (0 texto, 0 reacciones, emocion `n/a`) | Silencio puro, -55 dBFS, zumbido 50 Hz, -42 dBFS sin gate, 25 s de ruido de sala, teclado |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el checkpoint principal; la model card indica que la variante GGUF funciona en torno a 6-8 GB de VRAM para streaming de baja latencia.
- GPU recomendadas: no disponible de forma explicita; la model card usa `device cuda:0` en los ejemplos y menciona GPU consumer para la variante GGUF.
- Cabe en GPU consumer: si, segun la model card, mediante la variante GGUF (aproximadamente 6-8 GB de VRAM). Para el checkpoint principal en bfloat16 no se especifica.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (checkpoint principal), variante GGUF publicada en `Grunder/voxtral-mini-4b-realtime-emotion-GGUF`, y streaming por WebSocket para microfono en vivo. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible; la model card menciona streaming de baja latencia con ventanas de 2,4 s y 0,48 s, pero sin cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral Mini 4B Realtime Emotion (Grunder) | ~4,44B | no disponible | ASR streaming + emocion vocal + reacciones no verbales | `voxtral-emotion-component-licenses` (no comercial de investigacion) | Hugging Face, transformers y GGUF |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | ~4B | no disponible | ASR streaming multilingue (13 idiomas) | licencia de Mistral (no disponible en la informacion) | Hugging Face |
| Voxtral Mini 4B Realtime Emotion GGUF (Grunder) | ~4,44B | no disponible | Misma arquitectura en formato GGUF para streaming de baja latencia | `voxtral-emotion-component-licenses` | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros modelos de reconocimiento de emocion vocal o ASR con paralinguistica en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura de emocion limitada a 8 idiomas (de, en, es, fr, ja, pt, ru, zh); el rendimiento en los otros 5 idiomas de ASR (it, nl, ar, hi, ko) es zero-shot y no esta evaluado.
- Tasa de abstencion del 35,8 % en ventanas deslizantes: el modelo prefiere marcar `uncertain: true` antes que predecir con prosodia ambigua.
- Precision inferior en conjuntos de emocion de bajos recursos: `pt` 68,9 % y `zh` 69,6 % de precision emitida, frente a `de` 99,0 % y `ja` 100,0 %.
- Licencia no comercial de investigacion con restricciones de fuentes de datos (`docs/DATA.md`); no apto para uso comercial sin revisar los terminos.
- Riesgo de alucinacion mitigado en silencio y ruido (6/6 sin alucinacion en pruebas E2E), pero no se documentan pruebas exhaustivas en otros entornos.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor.
- La separacion `groan` vs `yawn` aun presenta tasas de confusion del 5-6 % en v2.4.
- No se documentan capacidades de tool calling, agentes, vision ni generacion de audio.
- El checkpoint principal no incluye informacion sobre cuantizacion ni requisitos de VRAM; para despliegues ajustados hay que usar la variante GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion
- Variante GGUF: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF
- Coleccion del modelo: https://huggingface.co/collections/Grunder/voxtral-mini-4b-realtime-emotion-6b284cd17bdec01078daad42
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Documentacion de uso: `docs/USAGE.md` (referenciado en la model card)
- Documentacion de entrenamiento: `docs/TRAINING.md` (referenciado en la model card)
- Benchmarks: `docs/BENCHMARKS.md` (referenciado en la model card)
- Datos: `docs/DATA.md` (referenciado en la model card)
- Licencia: `LICENSE.md` (referenciado en la model card)
