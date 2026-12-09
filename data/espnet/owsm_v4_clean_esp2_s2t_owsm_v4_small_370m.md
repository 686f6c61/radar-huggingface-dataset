# espnet/owsm_v4_clean_esp2_s2t_owsm_v4_small_370M

## Resumen

OWSM v4 small (370M) es un modelo de reconocimiento y traducción de voz desarrollado por el equipo ESPnet, empaquetado aquí con el sistema `esp2_s2t` de ESPnet3. Se trata de un sistema de voz a texto (speech-to-text) que combina un encoder E-Branchformer con un decoder transformer, diseñado para transcribir audio y traducirlo a otro idioma dentro de un mismo modelo multitarea. El checkpoint es el OWSM v4 small publicado originalmente, no un modelo entrenado con la receta `owsm_v4_clean`.

Este repositorio concreto contiene únicamente configuraciones: los pesos, la configuración y el modelo SentencePiece se descargan desde `espnet/owsm_v4_small_370M` al cargar el modelo. Está pensado para usarse con el sistema `esp2_s2t` de ESPnet3, introducido en el PR #6846 de ESPnet, y acepta audio de 16 kHz mono de duración superior a 30 segundos.

Su relevancia radica en que unifica ASR y traducción de voz en un único modelo de 370M parámetros con un vocabulario BPE de 50.000 tokens, lo que permite desplegar transcripción y traducción con un solo checkpoint en lugar de dos sistemas separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder E-Branchformer + decoder transformer (seq2seq) |
| Parametros totales | 370M (según nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio mayor de 30 s admitido; ventana de entrenamiento de 30 s (`speech_length: 30`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multitarea con selección de idioma vía prompt (`language`, p. ej. `eng`); lista completa no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos descargados desde `espnet/owsm_v4_small_370M`; modelo SentencePiece unigram 50k) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura seq2seq encoder-decoder. El encoder es un E-Branchformer con `output_size` de 768, 12 cabezas de atención, 9 bloques, capas CGMLP con 3072 unidades y kernel convolucional de 31, atención con posiciones absolutas y Flash Attention. El decoder es un transformer también de 9 bloques, 12 cabezas y 3072 unidades lineales, con atención cruzada sobre el encoder. El frontend usa 128 filtros mel, `n_fft` 512, ventana de 400 y hop de 160 (16 kHz), con normalización global MVN y SpecAugment durante el entrenamiento. La pérdida combina CTC (peso 0.3) con atención, y el vocabulario es BPE unigram de 50.000 tokens.

Según la model card, este checkpoint fue entrenado con `egs2/owsm_v4` sobre el conjunto completo de datos OWSM v4, no con la receta `owsm_v4_clean`. La configuración de entrenamiento incluida en el repositorio corresponde a la receta (LibriSpeech train/dev, batch de 20, AdamW con LR 0.001, scheduler piecewise linear warmup, 2 dispositivos) pero no se usó para entrenar este checkpoint. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en formato speech-to-text.
- Traducción de voz (speech translation) mediante tareas `st_<lang>`.
- Selección de idioma y tarea mediante prompt (`language`, `task`) junto a la entrada `speech`.
- Procesamiento de audio de 16 kHz mono, incluyendo grabaciones de más de 30 segundos.
- Modelo multitarea que unifica transcripción y traducción en un único checkpoint.
- Soporte de marcas de tiempo en la salida (símbolos de tiempo configurados en el preprocesador).
- No se documenta soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar audio de más de 30 segundos y generar transcripciones con marcas de tiempo, adecuado para generar actas automáticas en entornos corporativos.
- Subtitulado automático de vídeo: usando la tarea `asr` con marcas de tiempo, se pueden generar subtítulos sincronizados para contenido audiovisual en inglés u otros idiomas configurados.
- Traducción de voz en atención al cliente: con la tarea `st_<lang>` se puede transcribir y traducir en un solo paso una llamada de un cliente, útil en centralitas multilingües.
- Generación de transcripciones para análisis de llamadas: integrar el modelo en un pipeline de post-procesado para extraer texto de grabaciones y alimentar sistemas de análisis de sentimiento o búsqueda.
- Localización de contenido educativo: traducir automáticamente clases o pódcasts grabados a otro idioma mediante la tarea de traducción de voz.
- Investigación en ASR y traducción de voz: al ser un checkpoint ESPnet3 con configuración reproducible, sirve como base para experimentos de fine-tuning y comparación de recetas.

## Benchmarks y rendimiento

| Dataset | CER | TER | WER |
|---|---|---|---|
| test_clean | 0.93 | 3.22 | 2.5 |
| test_other | 2.4 | 7.2 | 5.73 |

Estos resultados corresponden a la model card del checkpoint publicado. No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 370M parámetros, en fp16 se estima alrededor de 1-2 GB de pesos, más memoria de activaciones.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer con al menos 4-8 GB de VRAM.
- Cabe en GPU consumer: previsiblemente sí, aunque no se confirma en la información disponible.
- Opciones de despliegue: el modelo se carga mediante `espnet3.publication.InferenceModel` y requiere el sistema `esp2_s2t` de ESPnet3 (PR #6846). No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (ASR/traducción de voz de tamaño similar) ni sus métricas.

## Limitaciones y advertencias

- Este repositorio contiene solo configuraciones; los pesos se descargan en tiempo de carga desde `espnet/owsm_v4_small_370M`, por lo que depende de la disponibilidad de ese repositorio.
- El checkpoint no fue entrenado con la receta `owsm_v4_clean`; la propia model card advierte que será reemplazado cuando exista un modelo entrenado con esa receta.
- Requiere el sistema `esp2_s2t` de ESPnet3 (PR #6846), lo que limita su uso a esa versión del framework.
- El audio debe ser 16 kHz y mono; no se documenta el comportamiento con otras frecuencias o canales.
- Licencia no disponible, por lo que no se puede confirmar el uso comercial.
- Lista de idiomas soportados no disponible; solo se ejemplifica `eng`.
- No se documentan sesgos, riesgo de alucinación ni métricas de robustez en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/owsm_v4_clean_esp2_s2t_owsm_v4_small_370M
- Checkpoint base OWSM v4 small: https://huggingface.co/espnet/owsm_v4_small_370M
- PR de ESPnet que añade el sistema esp2_s2t: https://github.com/espnet/espnet/pull/6846
