# algerian-nlp/EL-ANKA

## Resumen

EL-ANKA (العنقاء) es un adaptador LoRA de reconocimiento automático del habla (ASR) para dariya argelina (`arq`), desarrollado por Kamel Touati y el Algerian NLP Collective. Se construye sobre el backbone encoder-decoder Whisper-medium (763,9 M de parámetros congelados) y añade 69,2 M de parámetros entrenables con rango 64, lo que da un total de 833,1 M de parámetros (el 8,31 % entrenable).

El modelo resuelve la transcripción de audio en dariya argelina, una variedad árabe magrebí con poca cobertura en los sistemas ASR multilingües habituales. Se entrenó con un currículo de tres fases sobre 77.150 enunciados de habla argelina y 31.661 pasos acumulados, e incluye un normalizador de texto específico para dariya que se aplica antes de calcular el WER.

Es relevante porque publica resultados muy bajos en tres dominios de prueba (podcasts conversacionales, narración expresiva y folclore oral), aunque el propio autor advierte de que son mediciones de una sola ejecución, con semilla no registrada y particiones de test sin documentar. El repositorio ocupa 0,3 GB y se distribuye como adaptador PEFT en safetensors bajo la licencia comunitaria Algerian NLP Community Model License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-medium encoder-decoder + adaptador LoRA (`r=64`, `alpha=128`) |
| Parametros totales | 833,1 M (763,9 M de backbone congelado + 69,2 M entrenables, 8,31 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por fragmento (Whisper); longitud de contexto de texto no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se carga en float16 o float32; el repo solo contiene pesos PEFT, no versiones cuantizadas) |
| Idiomas soportados | Dariya argelina (`arq`); la transcripción se fuerza con `language="arabic"` |
| Licencia | Algerian NLP Community Model License 1.0 (aplican además los términos del modelo base Whisper) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Entrada | Audio mono a 16 kHz (fragmentos de 30 s) |
| Tarea | Automatic speech recognition (`automatic-speech-recognition`) |
| Autor | Kamel Touati, Algerian NLP Collective |
| Libreria | peft (compatible con transformers) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

EL-ANKA no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado a Whisper-medium. El backbone mantiene los 763,9 M de parámetros congelados y el adaptador añade 69,2 M con rango 64 y alpha 128, lo que representa un 8,31 % de parámetros entrenables. El modelo consume audio mono a 16 kHz y lo procesa en ventanas de 30 segundos, la configuración estándar de Whisper; la extracción de características usa `WhisperFeatureExtractor`, que produce tensores de forma `[1, 80, 3000]` para un segundo de audio a 16 kHz.

El autor documenta un entrenamiento en tres fases (currículo de tres etapas) sobre 77.150 enunciados de habla argelina, con 31.661 pasos acumulados. Los conjuntos de entrenamiento asociados a los tres dominios evaluados contienen 23.264, 48.590 y 5.296 filas respectivamente. No se detallan en la información disponible la composición exacta del dataset, el número de tokens de audio procesados, ni si hubo etapas de RLHF o DPO (en un modelo ASR no serían el mecanismo habitual). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

Un elemento técnico destacable es el normalizador de texto para dariya (`normalize_darja_text`), que elimina diacríticos árabes y tatweel, unifica las formas de alif (إ, أ, آ a ا), convierte alif maqsura (ى) en ya (ي), elimina puntuación ASCII y árabe (،؛؟«») y colapsa espacios. Todas las cifras de WER publicadas se calcularon tras aplicar este normalizador, por lo que cualquier comparación con otros sistemas debe replicarlo.

## Capacidades

- Transcripción de voz a texto en dariya argelina (`arq`) a partir de audio mono de 16 kHz.
- Procesamiento de audio largo mediante fragmentación en ventanas de 30 s (`chunk_length_s=30` en el pipeline).
- Transcripción forzada en árabe (`language="arabic"`, `task="transcribe"`), que es la configuración con la que se obtuvieron los resultados publicados.
- Adaptación de dominio o regional: el adaptador sirve como punto de partida para ajuste fino adicional sobre otras variantes del dariya argelino.
- Compatibilidad con el ecosistema Hugging Face: `transformers` (feature extractor y pipeline), `peft` y `librosa`/`soundfile` para carga de audio.
- No soporta síntesis de voz, generación de audio, traducción automática ni otras tareas fuera del ASR (uso declarado fuera de alcance por el autor).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modo de razonamiento extendido: es un modelo puramente ASR.

## Casos de uso

- Transcripción de podcasts argelinos: el modelo procesa audio conversacional en fragmentos de 30 s y obtuvo 0,68 % de WER en el dominio de podcasts conversacionales, lo que lo hace adecuado para indexar y buscar contenido de programas en dariya.
- Subtitulado de contenido de YouTube en dariya: la salida de texto normalizada (sin diacríticos ni puntuación) se puede segmentar por fragmentos de 30 s para generar subtítulos con marcas temporales aproximadas.
- Entrevistas y periodismo: transcripción de grabaciones de entrevistas en dariya argelina con un backbone Whisper-medium de 833 M de parámetros, desplegable en una GPU de consumo.
- Digitalización de patrimonio oral: el dominio de folclore oral registra 0,95 % de WER, por lo que el modelo es aplicable a la transcripción de cuentos, refranes y narraciones tradicionales argelinas para su archivo.
- Entrada de voz en aplicaciones: integración como componente ASR en interfaces de voz para usuarios que hablan dariya, con el pipeline de `transformers` y audio remuestreado a 16 kHz.
- Punto de partida para adaptación regional: al ser un adaptador LoRA desacoplado del backbone, un equipo puede continuar el ajuste fino con datos propios de un subdialecto sin reentrenar los 763,9 M de parámetros congelados.
- Análisis de storytelling y narración expresiva: el dominio de narración expresiva obtiene 0,34 % de WER, lo que permite transcribir audiolibros y relatos interpretados en dariya.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (WER medido tras aplicar el normalizador de dariya; ejecución única, semilla no registrada, `verified: false`):

| Sistema | Podcasts conversacionales | Narracion expresiva | Folclore oral |
|---|---:|---:|---:|
| EL-ANKA (LoRA) | 0,68 % | 0,34 % | 0,95 % |
| EL-ANKA-Lite (LoRA) | 34,85 % | 14,87 % | 27,54 % |

| Conjunto de evaluacion | Filas de entrenamiento documentadas | Filas de test documentadas |
|---|---:|---|
| Algerian Conversational Podcasts | 23.264 | no disponible |
| Algerian Expressive Storytelling | 48.590 | no disponible |
| Algerian Oral Folklore | 5.296 | no disponible |

Notas del autor: los dos sistemas se evaluaron en ejecuciones únicas bajo el mismo normalizador, con ajustes de decodificación y número de filas de test sin documentar. Las cifras deben tratarse como mediciones de una sola ejecución pendientes de reproducción independiente. Los benchmarks `DZ-Eval`, `DZ-MMLU` y `MADAR` son solo de texto y no cubren reconocimiento del habla.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,7 GB en float16 (833,1 M de parámetros) y en torno a 3,3 GB en float32, más el margen de activaciones y del búfer de audio de 30 s.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el modelo se probó con `torch_dtype=torch.float16` cuando CUDA está disponible y `torch.float32` en CPU.
- GPU de consumo: cabe sin problema en RTX 3060, RTX 4070, RTX 4090 y tarjetas similares; también es viable en CPU con float32, con mayor latencia.
- Opciones de despliegue: `transformers` con `pipeline(task="automatic-speech-recognition", chunk_length_s=30)` y `peft` para cargar el adaptador; requiere además `librosa` y `soundfile` para el audio. No se documentan exportaciones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencias verificadas: `transformers 4.57.6` para la extracción de características; ver la advertencia de compatibilidad en limitaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EL-ANKA | 833,1 M (763,9 M congelados + 69,2 M LoRA) | Ventana de 30 s | 0,68 % / 0,34 % / 0,95 % (podcasts / narración / folclore) | Algerian NLP Community Model License 1.0 + términos de Whisper | Hugging Face, adaptador PEFT en safetensors |
| EL-ANKA-Lite | no disponible (mismo currículo v1, menor huella) | Ventana de 30 s | 34,85 % / 14,87 % / 27,54 % | no disponible en la información proporcionada | Hugging Face (`algerian-nlp/EL-ANKA-Lite`) |
| Whisper-medium (base) | 763,9 M | Ventana de 30 s | no disponible en la información proporcionada | Licencia de Whisper (términos del upstream) | Hugging Face / OpenAI |
| Otros ASR para dariya argelina | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa publicada por el autor es frente a EL-ANKA-Lite, del mismo currículo v1 pero con menor huella de despliegue; la diferencia de WER entre ambos es de más de 14 puntos en los tres dominios. No se han publicado comparaciones con Whisper-medium sin adaptar ni con otros sistemas ASR de dariya argelina en la información disponible.

## Limitaciones y advertencias

- Reproducibilidad: los WER publicados provienen de una sola ejecución, con semilla no registrada, ajustes de decodificación sin documentar y recuento de filas de test no documentado; el campo `verified` del model-index es `false`. El autor indica que la reproducción independiente con múltiples semillas está pendiente.
- Normalizador obligatorio: las cifras de WER solo son comparables si se aplica el normalizador de dariya del autor; sin él, los errores de puntuación y diacríticos inflarían las métricas.
- Compatibilidad con `transformers`: en la versión 4.57.6 (probada el 2026-09-17), `WhisperProcessor.from_pretrained` y, por tanto, `pipeline(...)` lanzan `AttributeError: 'list' object has no attribute 'keys'` porque el `tokenizer_config.json` incluido guarda `extra_special_tokens` como lista en lugar de como mapeo. El extractor de características y los pesos del adaptador no se ven afectados.
- Dependencia del backbone: el repositorio solo contiene el adaptador LoRA; es necesario descargar y cargar el backbone Whisper-medium y respetar sus términos de licencia además de la licencia comunitaria del adaptador.
- Ámbito lingüístico estrecho: el modelo está entrenado exclusivamente para dariya argelina (`arq`); no se documenta rendimiento en árabe estándar moderno ni en otras variedades magrebíes.
- Sin datos de sesgo: no se documentan sesgos conocidos ni evaluaciones por género, edad o acento dentro de la información disponible.
- Riesgo de alucinación: no se documenta análisis de alucinaciones en ASR (repeticiones o texto inventado en audio silencioso o ruidoso), un riesgo habitual en modelos basados en Whisper.
- Uso fuera de alcance: el autor excluye síntesis de voz, generación de audio y traducción automática; no debe emplearse para esas tareas.
- Restricciones comerciales: la licencia Algerian NLP Community Model License 1.0 no ha sido analizada en detalle en la información disponible; conviene revisar el texto completo en `LICENSE-MODEL` antes de un uso en producción comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/EL-ANKA
- Licencia del adaptador: https://huggingface.co/algerian-nlp/EL-ANKA/blob/main/LICENSE-MODEL
- Modelo EL-ANKA-Lite: https://huggingface.co/algerian-nlp/EL-ANKA-Lite
- Paper de Whisper (referenciado en los tags, arXiv:2212.04356): https://arxiv.org/abs/2212.04356
