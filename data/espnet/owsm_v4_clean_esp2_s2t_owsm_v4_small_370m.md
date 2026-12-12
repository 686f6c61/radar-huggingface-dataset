# espnet/owsm_v4_clean_esp2_s2t_owsm_v4_small_370M

## Resumen

OWSM v4 small (370M) es un modelo de reconocimiento y traducción de voz a texto desarrollado dentro del ecosistema ESPnet, concretamente por el equipo de ESPnet (autor del repositorio: `sjin2`). El checkpoint publicado en este repositorio es el OWSM v4 original, empaquetado con el sistema `esp2_s2t` de ESPnet3, no un modelo entrenado con la receta `owsm_v4_clean`. Resuelve tareas de reconocimiento automático del habla (ASR) y traducción de voz a texto (ST) con un único modelo multitarea.

El modelo emplea una arquitectura encoder-decoder de tipo Branchformer (E-Branchformer) con 9 bloques en encoder y 9 en decoder, dimensión oculta de 768 y 12 cabezas de atención, sumando aproximadamente 370 millones de parámetros. Admite audio de 16 kHz mono sin límite estricto de 30 segundos, y requiere fijar el idioma y la tarea mediante prompts (`language` y `task`) junto con la señal de audio.

Es relevante porque ofrece un checkpoint compacto y abierto para ASR y traducción de voz en un solo modelo, integrado en el pipeline de publicación de ESPnet3, lo que facilita su uso reproducible en investigación y prototipado. No obstante, el propio autor advierte que será reemplazado por un modelo entrenado con la receta `owsm_v4_clean` cuando esté disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder E-Branchformer (encoder) + transformer (decoder) |
| Parametros totales | ~370M (según nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de 16 kHz mono, puede superar los 30 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (se pasa `language`, p. ej. `eng`, como prompt) |
| Licencia | no disponible |
| Formato de pesos | Pesos descargados desde `espnet/owsm_v4_small_370M` al cargar (formato ESPnet; no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder. El encoder es un E-Branchformer con 9 bloques, dimensión de salida 768, 12 cabezas de atención, FFN de 3072 unidades, kernel convolucional CGMLP de 31 y atención con FlashAttention. El decoder es un transformer de 9 bloques con 12 cabezas y FFN de 3072. La entrada de audio se procesa con frontend de 128 mels, n_fft 512, ventana 400 y hop 160 (16 kHz), normalización global MVN y SpecAugment durante entrenamiento. El modelo combina pérdida CTC (peso 0,3) con atención, usa tokenizador BPE unigram de 50 000 tokens y símbolos especiales para marcas temporales y no lingüísticas.

Según la model card, este checkpoint fue entrenado con `egs2/owsm_v4` sobre el conjunto completo de datos OWSM v4, no con la receta `owsm_v4_clean` (la configuración mostrada corresponde a esa receta pero no se usó para entrenar este checkpoint). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe fijando el idioma mediante el prompt `language`.
- Traducción de voz a texto (ST) fijando la tarea como `st_<lang>`.
- Procesamiento de audio de 16 kHz mono, incluyendo grabaciones de más de 30 segundos.
- Salida con marcas temporales opcionales (símbolos de tiempo) y tokens BPE.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio más allá del habla: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo acepta audio de más de 30 segundos y devuelve hipótesis de texto, adecuado para generar actas automáticas en un solo paso.
- Subtitulado automático de vídeo: la salida con marcas temporales permite alinear transcripciones con la línea de tiempo para generar subtítulos.
- Traducción de voz para contenido multimedia: usando `task=st_<lang>` se puede traducir directamente el audio a texto en otro idioma, útil para localización de pódcast o vídeos.
- Prototipado de asistentes de voz: el checkpoint compacto de 370M permite desplegar ASR en entornos con recursos limitados para validar flujos de voz a texto antes de escalar.
- Investigación en ASR y traducción de voz: sirve como línea base reproducible dentro de ESPnet3 para comparar recetas y configuraciones.
- Evaluación de pipelines de audio en investigación: al integrarse con `InferenceModel.from_pretrained` de ESPnet3, facilita experimentos controlados sobre LibriSpeech y otros corpus.
- Transcripción de audio largo en entornos de investigación: la ventana flexible de audio permite procesar conferencias completas sin segmentación manual previa.

## Benchmarks y rendimiento

Resultados publicados en la model card (dataset LibriSpeech, presumiblemente):

| Dataset | CER | TER | WER |
|---|---|---|---|
| test_clean | 0.93 | 3.22 | 2.5 |
| test_other | 2.4 | 7.2 | 5.73 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~370M en precisión FP32 se estiman del orden de 1,5-2 GB de pesos, y menos en FP16/BF16, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño (370M), pero no se confirma en la información disponible.
- Opciones de despliegue: el uso documentado es mediante `espnet3.publication.InferenceModel` con `trust_user_code=True`; requiere el sistema `esp2_s2t` de ESPnet3 (PR #6846). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OWSM v4 small 370M (este) | ~370M | >30 s, 16 kHz mono | ASR + ST | no disponible | Hugging Face (ESPnet) |
| OWSM v4 (checkpoint base `espnet/owsm_v4_small_370M`) | ~370M | >30 s | ASR + ST | no disponible | Hugging Face |
| Otros modelos ASR/ST comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado es el OWSM v4 original empaquetado, no un modelo entrenado con la receta `owsm_v4_clean`; será reemplazado cuando exista uno entrenado con esa receta.
- El repositorio contiene solo configuraciones: los pesos, la configuración y el modelo SentencePiece se descargan desde `espnet/owsm_v4_small_370M` al cargar, lo que requiere conectividad y confianza en el código remoto (`trust_user_code=True`).
- Requiere el sistema `esp2_s2t` de ESPnet3 (PR #6846); no funciona con versiones anteriores de ESPnet sin ese sistema.
- El audio debe ser 16 kHz y mono; otras frecuencias o canales requerirán preprocesado.
- Es necesario fijar `language` y `task` en la llamada; sin ellos el prompt no queda determinado.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Idiomas soportados no documentados explícitamente.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible, pero inherente a modelos ASR/ST entrenados sobre corpus concretos.
- No se documentan capacidades de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/owsm_v4_clean_esp2_s2t_owsm_v4_small_370M
- Checkpoint base de pesos: https://huggingface.co/espnet/owsm_v4_small_370M
- PR de ESPnet del sistema `esp2_s2t`: https://github.com/espnet/espnet/pull/6846
