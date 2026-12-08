# ai4kazakh/whisper-large-v3-turbo-kk-ru-en

## Resumen

whisper-large-v3-turbo-kk-ru-en es un ajuste fino completo (encoder y decoder) del modelo openai/whisper-large-v3-turbo, desarrollado por ai4kazakh para reconocimiento automatico del habla en kazajo, ruso e ingles. El problema que resuelve es concreto: el modelo base tiene un rendimiento muy pobre en kazajo (49,36 % de WER en el conjunto de test ISSAI KSC2 en modo zero-shot), y este ajuste lo reduce hasta el 13,48 %. Ademas, mejora tambien el ruso (de 22,13 % a 5,13 % de WER en Golos crowd) y el ingles (de 3,16 % a 2,47 % en LibriSpeech clean).

Arquitectonicamente es un transformer encoder-decoder de tipo Whisper, con 808.878.080 parametros (unos 809 millones) y pesos en formato safetensors. Mantiene la ventana de contexto de audio nativa de Whisper de 30 segundos por segmento, ampliable mediante pipeline con chunking. La licencia es MIT, lo que permite uso comercial sin restricciones practicas, y el repo ocupa 1,6 GB.

Es relevante ahora porque cubre una combinacion linguistica poco atendida (kazajo, una lengua turquica con recursos limitados) manteniendo el rendimiento fuerte del modelo base en ingles, y porque lo hace sobre la variante turbo de Whisper, mas rapida que large-v3. El modelo se publico en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ampliable con chunking) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor usa float16/bfloat16) |
| Idiomas soportados | kazajo (kk), ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con atencion estandar (no lineal ni SSM) disenado para transcripcion de audio. El ajuste fino es completo: se actualizan tanto el encoder como el decoder. El entrenamiento se hizo en bfloat16, con 3 epocas, optimizador AdamW con learning rate 1e-5, schedule coseno con 5 % de warmup y gradient checkpointing. Los lotes se agruparon en torno a 320 segundos de audio y 48 utterances.

Los datos de entrenamiento suman 2.696 horas por epoca, con una composicion deliberadamente desequilibrada hacia el kazajo: 1.896 horas de kazajo (ISSAI KSC2, Farabi Lab Kazakh STT, NCSpeech YO-CPT-kk y corpus sinteticos de habla kazaja), 400 horas de ruso (Golos crowd y farfield mas NCSpeech YO-CPT-ru, aproximadamente un 10 %) y 400 horas de ingles (muestreadas de LibriSpeech, subconjunto de 960 horas, y GigaSpeech L). La normalizacion de texto elimina mayusculas y puntuacion tanto en referencias como en hipotesis.

Una decision tecnica destacable es el condicionamiento por idioma: se fuerzan tokens de idioma por utterance (`<|ru|>`, `<|kk|>`, `<|en|>`) y en inferencia se pasa el argumento `language=` correspondiente. El ingles se mantuvo deliberadamente en un 15 % de los pasos de entrenamiento para proteger la capacidad original del modelo base en esa lengua, lo que explica que el ajuste no solo no degrade el ingles sino que lo mejore ligeramente.

## Capacidades

- Transcripcion de voz a texto en kazajo, ruso e ingles con un unico modelo.
- Condicionamiento explicito de idioma por utterance mediante tokens especiales.
- Generacion de timestamps por segmento (`return_timestamps=True` en el pipeline).
- Procesamiento de audio largo mediante chunking (chunks de 30 s con `chunk_length_s=30` y `batch_size` configurable).
- Inferencia en precision reducida (float16) con `device_map="auto"`.
- Compatibilidad con la API de `transformers` (`WhisperForConditionalGeneration`, `WhisperProcessor`, `pipeline`).
- No dispone de deteccion automatica de idioma evaluada por el autor; se recomienda forzar el idioma.
- No soporta vision, audio generativo, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en ruso y kazajo: el modelo reduce el WER en Golos crowd del 22,13 % al 5,13 %, lo que lo hace viable para actas automaticas en entornos corporativos de Asia Central. Con chunking se pueden procesar grabaciones de horas.
- Subtitulado de contenido audiovisual en ingles: el WER de 2,47 % en LibriSpeech clean y 4,59 % en LibriSpeech other lo situan al nivel de los mejores sistemas para subtitulado de calidad en ingles, con timestamps por segmento.
- Atencion al cliente en centros de contacto bilingues ruso-kazajo: la mejora en Golos farfield (de 19,03 % a 7,92 % de WER) indica robustez ante audio de microfono lejano, tipico de call centers.
- Archivado y busqueda de audio historico en kazajo: con 1.896 horas de entrenamiento especifico en kazajo, es una de las pocas opciones open source con WER por debajo del 15 % en ISSAI KSC2, adecuado para digitalizar fondos de radio y television.
- Investigacion linguistica y corpus ASR: al ser MIT y estar en safetensors, se puede usar como base para ajustes posteriores en otras lenguas turquicas o para generar transcripciones de corpus de investigacion sin restricciones de licencia.
- Despliegue en produccion con `transformers` y aceleracion por GPU: el modelo es pequeno (809 M de parametros, 1,6 GB en el repo) y cabe en GPUs de consumo, lo que permite servir transcripcion en tiempo real o casi real en infraestructura modesta.
- Preprocesamiento de pipelines de voz para LLM: transcripcion previa de audio a texto que luego se envia a un modelo de lenguaje, aprovechando la precision en ruso e ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER en %, con transcripciones en minusculas y sin puntuacion en referencia e hipotesis):

| Conjunto de test | Idioma | Whisper large-v3-turbo zero-shot | Este modelo |
|---|---|---:|---:|
| Golos crowd | ru | 22,13 | 5,13 |
| Golos farfield | ru | 19,03 | 7,92 |
| ISSAI KSC2 test | kk | 49,36 | 13,48 |
| LibriSpeech clean | en | 3,16 | 2,47 |
| LibriSpeech other | en | 5,35 | 4,59 |
| GigaSpeech test | en | 12,61 | 10,72 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo es exclusivamente de reconocimiento de voz.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 1,6-2 GB para los pesos, mas overhead de activaciones y del procesador; en la practica, unos 3-4 GB con `batch_size=1`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en float16. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para lotes grandes y chunking con `batch_size=4` o superior, se recomienda 8 GB o mas.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas de consumo con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con `pipeline` (metodo documentado por el autor), `device_map="auto"`, y en general cualquier runtime compatible con safetensors. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser la variante turbo de Whisper, se espera una latencia menor que large-v3, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER kazajo (ISSAI KSC2) | WER ruso (Golos crowd) | WER ingles (LibriSpeech clean) |
|---|---|---:|---|---|---:|---:|---:|
| whisper-large-v3-turbo-kk-ru-en | 809 M | 30 s/segmento | kk, ru, en | MIT | 13,48 | 5,13 | 2,47 |
| openai/whisper-large-v3-turbo (base) | ~809 M | 30 s/segmento | multilingue (~99) | MIT | 49,36 | 22,13 | 3,16 |
| openai/whisper-large-v3 | ~1.550 M | 30 s/segmento | multilingue (~99) | MIT | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el modelo base, ya que el autor no publica comparaciones con otros sistemas ASR especializados en kazajo (por ejemplo, modelos de ISSAI o de NCSpeech). El modelo base large-v3-turbo cubre muchas mas lenguas, pero su rendimiento en kazajo es muy inferior, y este ajuste mejora tambien ruso e ingles a costa de perder cobertura multilingue amplia.

## Limitaciones y advertencias

- Cobertura linguistica reducida: solo kazajo, ruso e ingles. El resto de lenguas del modelo base no estan garantizadas y probablemente se hayan degradado con el ajuste fino.
- La deteccion automatica de idioma no fue evaluada; el autor recomienda forzar el idioma con `language=`. Un idioma mal forzado puede producir transcripciones incorrectas.
- Ventana de 30 segundos por segmento: para audio largo es obligatorio usar chunking, lo que puede introducir errores en las fronteras de los chunks.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o musica; no hay evaluacion especifica de este fenomeno en la model card.
- Sesgos no documentados: la model card no incluye analisis de sesgos por acento, genero o variedad dialectal. El kazajo entrenado proviene de corpus concretos (ISSAI, Farabi Lab, NCSpeech y datos sinteticos), lo que puede limitar la generalizacion a otros acentos o registros.
- Datos sinteticos en el entrenamiento: parte de las 1.896 horas de kazajo son corpus sinteticos, lo que puede introducir artefactos en la distribucion de habla real.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las licencias de los corpus de entrenamiento (Golos, LibriSpeech, GigaSpeech) si se redistribuye el modelo o se usa en productos regulados.
- Sin descargas ni validacion de la comunidad en el momento de la ficha: el modelo es muy reciente y no cuenta con retroalimentacion externa.
- No hay cifras de latencia, throughput ni consumo de VRAM publicadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai4kazakh/whisper-large-v3-turbo-kk-ru-en
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion de Whisper en transformers: https://huggingface.co/docs/transformers/model_doc/whisper
- Corpus Golos (ruso): https://www.openslr.org/114/
- Corpus LibriSpeech (ingles): https://www.openslr.org/12/
- Corpus GigaSpeech (ingles): https://github.com/SpeechColab/GigaSpeech
- ISSAI (Instituto de Sistemas Inteligentes y IA, Kazajistan): https://issai.nu.edu.kz/
