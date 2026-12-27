# algerian-nlp/Hadra-ASR-whisper-medium

## Resumen

EL-ANKA es un adaptador LoRA de reconocimiento automático del habla (ASR) para dariya argelina (`arq`), desarrollado por Kamel Touati y Algerian NLP Collective. Se construye sobre el backbone encoder-decoder Whisper-medium de OpenAI (763,9 M de parámetros congelados) y añade 69,2 M de parámetros entrenables con rango 64, lo que da un total de 833,1 M de parámetros. El modelo se publica en el repositorio `algerian-nlp/Hadra-ASR-whisper-medium` en formato PEFT/safetensors, con un tamaño de repo de 0,3 GB.

El problema que aborda es la transcription de audio en dariya argelina, una variante dialectal del árabe magrebí con escasa representación en los sistemas ASR multilingües estándar. El adaptador se entrenó con un currículo de tres fases sobre 77.150 enunciados de habla argelina (31.661 pasos acumulados) y declara tasas de error de palabra (WER) del 0,68 % en pódcasts conversacionales, 0,34 % en narración expresiva y 0,95 % en folclore oral, medidas con un normalizador de texto específico para dariya.

Es relevante porque cubre un caso de uso poco atendido (ASR en un dialecto árabe concreto) con una huella de despliegue pequeña (0,3 GB de adaptador sobre un backbone de 763,9 M), y porque puede servir como punto de partida para adaptaciones regionales o de dominio. Los valores de WER declarados son de una sola ejecución y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper-medium encoder-decoder + adaptador LoRA (r=64, alpha=128) |
| Parámetros totales | 833,1 M (763,9 M congelados + 69,2 M entrenables, 8,31 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por chunk (chunk_length_s=30) |
| Tipos de cuantización | no disponible (no se documentan cuantizaciones publicadas del adaptador) |
| Idiomas soportados | arq (dariya argelina); transcripción forzada con language="arabic", task="transcribe" |
| Licencia | algerian-nlp-community-model-1.0 (con términos upstream de Whisper aplicables) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder Whisper-medium de OpenAI con un adaptador LoRA acoplado sobre el backbone congelado. El adaptador tiene rango 64 y alpha 128, lo que añade 69,2 M de parámetros entrenables sobre los 763,9 M del modelo base, es decir, un 8,31 % del total. La entrada es audio mono a 16 kHz procesado en fragmentos de 30 segundos, con extracción de características de 80 mel bins y 3000 frames por segundo de audio en el ejemplo de la model card.

El entrenamiento sigue un currículo de tres fases sobre 77.150 enunciados de habla argelina (31.661 pasos acumulados), con particiones de entrenamiento de 23.264, 48.590 y 5.296 filas. La model card menciona etiquetas LoRA y QLoRA y hace referencia a un currículo compartido con la variante EL-ANKA-Lite. No se detallan la composición del dataset, el número total de tokens de audio, ni si se empleó RLHF o DPO. La evaluación se realizó con un normalizador de texto dariya que elimina diacríticos árabes, tatweel, normaliza alif y ya, y elimina puntuación.

## Capacidades

- Transcripción de voz a texto en dariya argelina (`arq`) para audio de hasta 30 segundos por fragmento, con encadenamiento de chunks mediante `chunk_length_s`.
- Procesamiento de audio mono a 16 kHz con `WhisperFeatureExtractor` y salida de texto en árabe forzado (`language="arabic"`, `task="transcribe"`).
- Segmentación y transcripción de contenido largo mediante el pipeline de `transformers` con chunking.
- No dispone de soporte declarado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio generativo, síntesis de voz ni traducción automática (fuera de alcance según la model card).
- Capacidad multilingüe limitada al dialecto argelino documentado; no se declaran otros idiomas.

## Casos de uso

- Transcripción de pódcasts en dariya argelina: el modelo está evaluado específicamente en pódcasts conversacionales (WER declarado del 0,68 % con el normalizador), por lo que encaja en pipelines de subtitulado o indexación de contenido hablado.
- Subtitulado de vídeo en YouTube: con `chunk_length_s=30` y el pipeline de ASR se pueden generar subtítulos para contenido en dariya, un idioma con cobertura escasa en sistemas ASR comerciales.
- Entrevistas y grabaciones de campo: la ventana de 30 segundos por chunk y el formato PEFT de 0,3 GB permiten desplegar la transcripción en entornos con recursos limitados.
- Transcripción de narración expresiva: el modelo declara un WER del 0,34 % en storytelling expresivo, adecuado para preservar contenido oral con entonación variable.
- Documentación de folclore oral argelino: el WER declarado del 0,95 % en folclore oral lo hace candidato para proyectos de digitalización de patrimonio oral.
- Punto de partida para adaptación regional: el adaptador LoRA de rango 64 sobre Whisper-medium congelado permite reentrenar o afinar el adaptador para otras variantes dialectales argelinas o dominios específicos sin tocar el backbone.
- Entrada de voz para aplicaciones en dariya: el modelo puede integrarse como componente ASR en interfaces de voz siempre que el audio se remuestree a 16 kHz mono float32.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index de la model card). Todos los valores se midieron con el normalizador `normalize_darja_text`, en una única ejecución y sin semilla registrada; los recuentos de filas del conjunto de test no están documentados.

| Sistema | Pódcasts conversacionales | Narración expresiva | Folclore oral |
|---|---:|---:|---:|
| EL-ANKA (LoRA) | 0,68 % WER | 0,34 % WER | 0,95 % WER |
| EL-ANKA-Lite (LoRA) | 34,85 % WER | 14,87 % WER | 27,54 % WER |

Nota de la model card: los benchmarks `DZ-Eval`, `DZ-MMLU` y `MADAR` son de texto y no cubren reconocimiento de voz. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de ASR multilingüe estándar para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Whisper-medium tiene 763,9 M de parámetros; en fp16 se sitúa en el entorno de 1,5-2 GB de pesos, y en fp32 en unos 3 GB, más el adaptador LoRA de 69,2 M (unos 140 MB en fp16). La model card muestra alternancia entre `float16` en CUDA y `float32` en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia; se ha probado con `torch.cuda.is_available()` y `torch.float16`, sin modelos de GPU específicos listados en la información.
- Cabe en GPU de consumo: sí, con fp16 en tarjetas de 4 GB o más; el repo del adaptador ocupa 0,3 GB, aunque hay que descargar el backbone Whisper-medium de OpenAI.
- Opciones de despliegue: `transformers` + `peft` (probado con `transformers 4.57.6`), pipeline de `automatic-speech-recognition` con `chunk_length_s=30` y `WhisperFeatureExtractor`. No se listan configuraciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.
- Nota de compatibilidad: en `transformers 4.57.6` (probado el 2026-09-17) `WhisperProcessor.from_pretrained` y, por tanto, `pipeline(...)`, lanzan `AttributeError: 'list' object has no attribute 'keys'` porque `tokenizer_config.json` almacena `extra_special_tokens` como lista en lugar de diccionario. El extractor de características y los pesos del adaptador no se ven afectados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EL-ANKA (este modelo) | 833,1 M (763,9 M backbone + 69,2 M LoRA) | 30 s por chunk | 0,68 % / 0,34 % / 0,95 % WER (pódcasts / narración / folclore) | algerian-nlp-community-model-1.0 | Hugging Face, 1532 descargas, 4 likes |
| EL-ANKA-Lite | no disponible | 30 s por chunk | 34,85 % / 14,87 % / 27,54 % WER | no disponible | Hugging Face (enlace en la model card) |
| openai/whisper-medium (modelo base) | 763,9 M | 30 s por chunk | no disponible en la información | términos upstream de Whisper | Hugging Face / OpenAI |
| Otros ASR específicos de dariya argelina | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los tres valores de WER declarados provienen de una única ejecución, sin semilla registrada y sin verificación independiente; la model card indica explícitamente que la reproducción multi-semilla sobre particiones de test documentadas está pendiente.
- Los recuentos de filas de los conjuntos de test no están documentados (solo se conocen los recuentos de entrenamiento: 23.264 / 48.590 / 5.296), y tampoco se documentan los ajustes de decodificación empleados.
- Las cifras solo son comparables si se aplica exactamente el normalizador `normalize_darja_text` de la model card; otros normalizadores o métricas de caracteres darán valores distintos.
- La licencia del adaptador es `algerian-nlp-community-model-1.0` ("other") y los términos upstream de Whisper siguen aplicándose; es necesario revisar ambos antes de uso comercial.
- No se documenta el comportamiento del modelo fuera de la dariya argelina; los usos declarados fuera de alcance incluyen síntesis de voz, generación de audio y traducción automática.
- Existe un fallo conocido de compatibilidad en `transformers 4.57.6` que rompe `WhisperProcessor.from_pretrained` y el pipeline de ASR debido a cómo se serializa `extra_special_tokens` en `tokenizer_config.json`.
- Riesgo de alucinación: no se han publicado estudios sobre alucinaciones en ASR ni sobre comportamiento con audio ruidoso, solapado o con música de fondo.
- No se detalla la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de dominio (acentos regionales, género de hablantes, calidad de grabación).
- No se han publicado resultados de benchmarks de texto estándar (el propio autor señala que `DZ-Eval`, `DZ-MMLU` y `MADAR` no cubren reconocimiento de voz).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/Hadra-ASR-whisper-medium
- Variante EL-ANKA-Lite: https://huggingface.co/algerian-nlp/EL-ANKA-Lite
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-ANKA/resolve/main/LICENSE-MODEL
- Modelo base: https://huggingface.co/openai/whisper-medium (referenciado como `openai/whisper-medium`)
- Paper citado en los tags de la model card (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
