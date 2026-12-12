# espnet/owsm_v4_clean_esp2_s2t_owsm_v4_medium_1B

## Resumen

OWSM v4 medium (1B) es un modelo de reconocimiento y traducción de voz desarrollado por el equipo ESPnet, empaquetado dentro del sistema esp2_s2t de ESPnet3. Se trata de un checkpoint publicado del modelo OWSM v4, no de un modelo entrenado específicamente con la receta `owsm_v4_clean`; el autor indica explícitamente que será reemplazado por un modelo entrenado con dicha receta cuando esté disponible. El repositorio contiene únicamente configuraciones: los pesos, la configuración y el modelo SentencePiece se descargan desde `espnet/owsm_v4_medium_1B` al cargar el modelo.

El modelo resuelve tareas de speech-to-text (ASR) y traducción de voz (ST) sobre audio de 16 kHz mono, admitiendo entradas de más de 30 segundos. Su relevancia radica en que forma parte del ecosistema OWSM (Open Whisper-style Speech Model), una familia de modelos de voz abiertos de ESPnet que cubren múltiples idiomas y tareas con una única arquitectura encoder-decoder.

La arquitectura combina un encoder E-Branchformer de 18 bloques con 1024 dimensiones de salida y 16 cabezas de atención, junto con un decoder transformer de 18 bloques. El modelo se invoca pasando parámetros de `language` y `task` junto con el audio para fijar el prompt de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder E-Branchformer (18 bloques, 1024 dim, 16 cabezas) + decoder transformer (18 bloques, 16 cabezas) |
| Parametros totales | 1B (aproximado, segun nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de mas de 30 segundos (sin limite explicito documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (se pasa `language`, por ejemplo `eng`, como parametro) |
| Licencia | no disponible |
| Formato de pesos | pesos descargados desde `espnet/owsm_v4_medium_1B`; empaquetado ESPnet3 (configs en el repo) |

## Arquitectura y entrenamiento

El modelo emplea un encoder E-Branchformer con 18 bloques, tamaño de salida de 1024, 16 cabezas de atención, CGMLP con 4096 unidades lineales y kernel convolucional de 31, capa de entrada conv2d8 y atención con FlashAttention. El decoder es un transformer de 18 bloques con 16 cabezas y 4096 unidades lineales. El frontend extrae 128 mel bins con n_fft 512, ventana de 400 y hop de 160 sobre audio de 16 kHz, con normalización global MVN. Se aplica SpecAugment (2 máscaras de frecuencia de hasta 27 bins y 10 máscaras de tiempo de hasta el 5 % de la longitud).

El checkpoint fue entrenado con la receta `egs2/owsm_v4` sobre el conjunto completo de datos OWSM v4. La configuración mostrada en el repositorio corresponde a la receta `owsm_v4_clean` y no fue la utilizada para entrenar este checkpoint. El entrenamiento usa AdamW con learning rate 0.00025, scheduler PiecewiseLinearWarmup (warmup hasta 30000 pasos, luego 60000), pérdida combinada CTC (peso 0.3) más atención, y label smoothing de 0.1. Se emplea tokenización BPE unigram de 50000 tokens con símbolos especiales para timestamps y no-lingüísticos.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe: transcripción de audio de 16 kHz mono, incluyendo grabaciones de más de 30 segundos.
- Traducción de voz (ST): traducción directa de audio a texto en otro idioma mediante la tarea `st_<lang>`.
- Selección de idioma y tarea mediante prompt: se pasa `language` (por ejemplo `eng`) y `task` (`asr` o `st_<lang>`) junto con la entrada de voz.
- Manejo de audio largo: admite entradas superiores a 30 segundos sin truncamiento explícito documentado.
- Soporte de timestamps: la configuración incluye símbolos de tiempo (`<0.00>`, `<30.00>`) y símbolo de ausencia de timestamps.
- Integración con el ecosistema ESPnet3 mediante `InferenceModel.from_pretrained`.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo admite audio de más de 30 segundos y ASR multilingüe, por lo que puede transcribir grabaciones largas seleccionando el idioma correspondiente mediante el parámetro `language`.
- Subtitulado automático de vídeo: combinando ASR con soporte de timestamps, se pueden generar subtítulos sincronizados para contenido audiovisual en distintos idiomas.
- Traducción de voz en tiempo de grabación: usando la tarea `st_<lang>`, se puede traducir directamente el audio de un hablante a texto en otro idioma, útil para podcasts o entrevistas internacionales.
- Atención al cliente con voz: transcripción de llamadas de soporte para su análisis posterior, aprovechando la robustez del modelo en condiciones de audio variables (resultados en test_other con WER 4.38).
- Investigación en ASR multilingüe: el checkpoint sirve como referencia del estado del arte de OWSM v4 para experimentos comparativos y fine-tuning con ESPnet3.
- Generación de actas y resúmenes a partir de audio: la transcripción producida puede alimentar pipelines posteriores de resumen o extracción de información, dado que el modelo entrega texto plano con BPE.
- Evaluación de sistemas de voz en producción: al ser un modelo de 1B con encoder eficiente (E-Branchformer), puede desplegarse para validar calidad de transcripción antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Dataset | CER | TER | WER |
|---|---|---|---|
| test_clean | 0.81 | 2.72 | 2.16 |
| test_other | 1.82 | 5.57 | 4.38 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 1B parámetros en precisión completa requiere del orden de 4 GB solo para pesos, más memoria para activaciones y buffers de audio.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090/4090 de 24 GB) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: probablemente sí en modelos con 16-24 GB de VRAM, aunque no está confirmado en la documentación.
- Opciones de despliegue: ESPnet3 mediante `espnet3.publication.InferenceModel`; requiere el sistema esp2_s2t de ESPnet3 (PR #6846). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OWSM v4 medium 1B (este) | ~1B | audio > 30 s | ASR, ST multilingue | no disponible | Hugging Face (espnet) |
| Whisper large-v3 | ~1.55B | audio 30 s | ASR, traduccion a ingles | MIT (segun OpenAI) | Abierto |
| SeamlessM4T v2 | no disponible | audio variable | ASR, ST, traduccion | CC-BY-NC (no comercial) | Abierto |

No se dispone de datos de benchmarks comparativos directos en la información proporcionada; la comparativa se limita a características generales.

## Limitaciones y advertencias

- El checkpoint es el OWSM v4 publicado, no un modelo entrenado con la receta `owsm_v4_clean`; el autor advierte que será reemplazado y que la configuración mostrada no se usó para entrenarlo.
- El repositorio contiene solo configuraciones; los pesos se descargan en tiempo de carga desde otro repositorio, lo que añade dependencia de red y de disponibilidad del checkpoint original.
- Requiere el sistema esp2_s2t de ESPnet3 (PR #6846), lo que limita su uso a versiones recientes de ESPnet y añade complejidad de integración.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- Idiomas soportados no listados explícitamente; el rendimiento puede variar según el idioma y la calidad del audio.
- Riesgo de alucinación y errores en audio con ruido, acentos o solapamiento de hablantes, aunque los resultados en test_other (WER 4.38) sugieren robustez razonable.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de voz a texto.
- Sin datos de cuantización ni de despliegue en motores de inferencia de alto rendimiento distintos de ESPnet.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/owsm_v4_clean_esp2_s2t_owsm_v4_medium_1B
- Checkpoint base de pesos: https://huggingface.co/espnet/owsm_v4_medium_1B
- PR de ESPnet3 con el sistema esp2_s2t: https://github.com/espnet/espnet/pull/6846
- Repositorio ESPnet: https://github.com/espnet/espnet
