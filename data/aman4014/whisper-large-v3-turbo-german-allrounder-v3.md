# aman4014/whisper-large-v3-turbo-german-allrounder-v3

## Resumen
`whisper-large-v3-turbo-german-allrounder-v3` es un ajuste fino bilingüe (alemán-inglés) de `openai/whisper-large-v3-turbo` publicado por el usuario aman4014. Cubre cuatro tareas en un solo checkpoint: transcripción en alemán, transcripción en inglés, traducción de voz alemán→inglés y traducción de voz inglés→alemán, esta última mediante un token de tarea personalizado (`<|en_to_de|>`, id 51866) añadido al vocabulario.

La arquitectura es la de Whisper Large v3 Turbo: 32 capas de encoder y 4 de decoder con `d_model=1280` y unos 809 millones de parámetros. El modelo se entrenó con un esquema en dos fases (15.000 pasos con encoder congelado y 80.000 pasos de ajuste completo) sobre un dataset corregido con Voxtral en el que se sustituyó el 20,6 % de las traducciones de entrenamiento generadas con Opus-MT tras reverificar audio y texto.

Su relevancia práctica reside en que unifica ASR y traducción bidireccional de voz en un único modelo de menos de 1.000 millones de parámetros, con licencia MIT y pesos en `safetensors` listos para `transformers`, además de un contraparte en CTranslate2 para inferencia optimizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 Turbo (encoder-decoder Transformer: 32 capas de encoder, 4 de decoder, `d_model=1280`) |
| Parametros totales | 808.879.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 s por llamada; `max_length=448` tokens en el decoder |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en `float32`; el contraparte CTranslate2 permite cuantizaciones int8/int16) |
| Idiomas soportados | Alemán (`de`) e inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`float32`, 3.235,6 MB); repositorio de 3,2 GB; contraparte CTranslate2 disponible |

## Arquitectura y entrenamiento
El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder Transformer con 32 capas de encoder y 4 de decoder y dimensión de modelo 1280. El vocabulario tiene 51.867 tokens y se amplía con un token de tarea personalizado, `<|en_to_de|>`, con id 51866, que permite solicitar la traducción inglés→alemán dentro del mismo esquema de prompt multitarea que usa Whisper para las demás tareas.

El entrenamiento siguió un esquema en dos fases: una primera de 15.000 pasos con learning rate 5e-5 y encoder congelado, y una segunda de 80.000 pasos con learning rate 1e-5 (mejor checkpoint en 80.000). Se usó batch efectivo de 32 (4× A30 con 4×2 de acumulación), AdamW con `weight_decay=0.01`, `label_smoothing=0.1`, SpecAugment activado y precisión `bf16`. La mezcla de tareas fue 40 % alemán→inglés, 40 % inglés→alemán, 10 % ASR alemán y 10 % ASR inglés, con `concat_audio_ratio=0.0` y `context_prefix_ratio=0.0`.

El dataset de entrenamiento procede de `aman4014/translated-german-english-asr-distill` y, en su versión usada para `v3`, incorpora la corrección con Voxtral de la versión `v2`: se reemplazó el 20,6 % de las traducciones generadas con Opus-MT tras reverificar audio y texto. La versión `v2` del modelo está retirada.

## Capacidades
- Reconocimiento automático de voz (ASR) en alemán e inglés, con salida de texto sin timestamps (`<|notimestamps|>`).
- Traducción de voz alemán→inglés mediante el prompt estándar `<|de|><|translate|>`.
- Traducción de voz inglés→alemán mediante el token personalizado `<|en_to_de|>` (id 51866).
- Selección explícita de tarea y idioma mediante prompts con tokens especiales de Whisper: `<|startoftranscript|>`, token de idioma, token de tarea y `<|notimestamps|>`.
- Procesamiento de audio de hasta 30 segundos por llamada, muestreado a 16 kHz.
- Decodificación con búsqueda por haz (`num_beams=5` en la evaluación publicada) y `max_length=448`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de voz especializado, no un LLM conversacional.
- No dispone de capacidad de visión ni de salida de audio.

## Casos de uso
- Transcripción de reuniones y llamadas en alemán: el modelo transcribe audio de hasta 30 s por fragmento con un WER declarado del 7,12 % en FLEURS `de_de`, adecuado para actas y subtitulado interno en entornos germanoparlantes.
- Atención al cliente en alemán e inglés: permite transcribir las intervenciones del usuario y, en el mismo modelo, traducir al inglés para agentes o sistemas posteriores, reduciendo el número de componentes desplegados.
- Subtitulado y doblaje de contenido alemán a inglés: la tarea `de`→`en` con BLEU 31,39 y COMET 83,95 sobre FLEURS permite generar traducciones automáticas de voz para vídeo y formación corporativa.
- Localización de contenido en inglés hacia el mercado alemán: la tarea `en`→`de` con token `<|en_to_de|>` facilita doblaje o subtitulado rápido de material formativo y marketing grabado en inglés.
- Pipelines de investigación en ASR multilingüe: el checkpoint sirve como punto de partida para experimentos de ajuste fino o evaluación comparativa de ASR y traducción de voz alemán-inglés con un único modelo de 809 M de parámetros.
- Integración en aplicaciones de dictado bilingüe: al elegir el token de idioma en el prompt, una misma aplicación puede transcribir tanto dictados en alemán como en inglés sin cambiar de checkpoint.
- Evaluación de sistemas de traducción de voz: el contraparte CTranslate2 y los resultados en FLEURS permiten montar servicios de inferencia con menor latencia para comparar calidad frente a modelos más grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados), evaluados sobre `google/fleurs` split `test`, con `beam_size=5`, `max_length=448` y `without_timestamps=True`. WER/CER con `BasicTextNormalizer` de Whisper y `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` en escala 0-100.

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR alemán (`de` → `de`) | 862 | 7,12 % | 3,72 % | — | — | — |
| ASR inglés (`en` → `en`) | 641 | 9,33 % | 5,87 % | — | — | — |
| Traducción alemán → inglés (`de` → `en`) | 862 | — | — | 31,39 | 60,48 | 83,95 |
| Traducción inglés → alemán (`en` → `de`) | no disponible | — | — | 26,50 | 57,69 | 78,02 |

No se han publicado en la información disponible resultados de benchmarks comparativos frente a otros modelos.

## Requisitos de hardware
- Inferencia en `float32` (formato publicado): aproximadamente 3,2 GB de pesos; con overhead de activaciones se recomienda al menos 4-6 GB de VRAM.
- Inferencia en `float16`/`bf16`: alrededor de 1,6 GB de pesos; cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090.
- Uso en CPU: viable mediante el contraparte CTranslate2 (`aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2`) con cuantización int8, aunque la model card no detalla cifras de latencia.
- GPU recomendadas para producción: A30 (usadas en el entrenamiento), A100, H100 o L40S para mayor throughput; RTX 4090 suficiente para cargas de un solo flujo.
- Opciones de despliegue: `transformers` (ejemplo oficial de la model card), CTranslate2 y, potencialmente, servidores compatibles con Whisper (no se documentan integraciones con vLLM, Ollama o TGI en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aman4014/whisper-large-v3-turbo-german-allrounder-v3` | 808.879.360 | 30 s por llamada | `de`, `en` | MIT | Hugging Face, `safetensors` y CTranslate2 |
| `openai/whisper-large-v3-turbo` (modelo base) | 809 M | 30 s por llamada | Multilingüe (incluye `de` y `en`) | MIT | Hugging Face, `safetensors` |
| `aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2` | 809 M (misma arquitectura) | 30 s por llamada | `de`, `en` | MIT | Hugging Face, CTranslate2 |

Frente al base, el modelo ajustado añade la tarea inglés→alemán mediante el token `<|en_to_de|>` y se especializa en el par alemán-inglés, a costa de renunciar al resto de idiomas del modelo original. No se dispone de datos de benchmarks del modelo base en la información proporcionada para comparar directamente el rendimiento.

## Limitaciones y advertencias
- Rendimiento restringido a alemán e inglés: aunque el modelo base es multilingüe, el ajuste se centró en `de` y `en`, por lo que otros idiomas no han sido evaluados.
- Ventana de audio de 30 s por llamada: audios más largos requieren segmentación manual y ensamblado posterior.
- El token `<|en_to_de|>` no se selecciona con los parámetros `language=`/`task=` de `transformers`; hay que pasar el prompt explícitamente como `decoder_input_ids`, tal como advierte la model card.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o habla superpuesta; no se documentan medidas mitigadoras específicas.
- Licencia MIT, por lo que el uso comercial está permitido, pero la model card no incluye advertencias adicionales sobre datos de entrenamiento ni sobre sesgos.
- El modelo tiene solo 57 descargas y 0 likes en el Hub: es un checkpoint de autor individual, sin validación por parte de terceros.
- La versión `v2` está retirada; quien dependa de ella debería migrar a `v3` o al repositorio de dataset con las columnas `translation_v2` y `translation_original`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Contraparte CTranslate2: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2
- Dataset de entrenamiento: https://huggingface.co/datasets/aman4014/translated-german-english-asr-distill
- Dataset de evaluación (FLEURS): https://huggingface.co/datasets/google/fleurs
