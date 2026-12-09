# mcialhn/whisper-small-be-v1

## Resumen

whisper-small-be-v1 es un ajuste fino del modelo openai/whisper-small para reconocimiento automatico del habla (ASR) en bielorruso. Lo publica el usuario mcialhn en Hugging Face y parte de la arquitectura encoder-decoder transformer de Whisper, con 241,7 millones de parametros en total y pesos en formato safetensors. El modelo base es openai/whisper-small, que se distribuye bajo licencia MIT.

El problema que resuelve es la baja calidad del ASR en bielorruso con los checkpoints genericos de Whisper: el modelo original sin ajustar obtiene un WER del 75,41 % en el subconjunto de test de FLEURS, mientras que este ajuste lo reduce al 16,17 %. Para un modelo de la familia small, el resultado es competitivo y supera a otros ajustes finos de whisper-small publicados para el mismo idioma.

Es relevante ahora porque el bielorruso es un idioma con pocos recursos y la mayoria de los sistemas ASR comerciales no lo cubren bien. Un checkpoint de 242 millones de parametros con licencia MIT y pesos compatibles con la libreria transformers permite desplegar transcripcion en bielorruso en hardware modesto, sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por defecto en Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | bielorruso (be) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura original de Whisper small: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto, con 241,7 millones de parametros totales. El ajuste fino se realizo mediante un adaptador LoRA que posteriormente se fusiono en los pesos base, de modo que el repositorio se carga como un checkpoint Whisper convencional sin necesidad de cargar el adaptador por separado.

Los datos de entrenamiento son Mozilla Common Voice Corpus 27.0 (bielorruso, licencia CC0) y Google FLEURS (particion be_by, licencia CC BY 4.0). No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo sobre un subconjunto de 300 enunciados del split de test de FLEURS en bielorruso.

## Capacidades

- Transcripcion de voz a texto en bielorruso, con salida de texto plano.
- Reconocimiento de habla espontanea y de lectura, al estar entrenado con Common Voice y FLEURS.
- Soporte de la tarea de transcripcion mediante el parametro `task="transcribe"` de la pipeline de transformers.
- Capacidad multilingue limitada al bielorruso; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla de la transcripcion.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Transcripcion de archivos de audio en bielorruso: la pipeline de transformers acepta un archivo WAV y devuelve el texto; adecuado para digitalizar entrevistas, clases o reuniones en este idioma.
- Subtitulado automatico de contenido audiovisual bielorruso: el modelo puede generar transcripciones base que luego se revisan y sincronizan como subtitulos.
- Archivado y busqueda de audio historico: transcribir grabaciones en bielorruso para indexarlas y permitir busqueda por texto.
- Asistentes de voz para aplicaciones locales: al ser un modelo de 242 millones de parametros, puede ejecutarse en infraestructura propia sin depender de servicios externos.
- Investigacion linguistica: generar transcripciones de corpus orales en bielorruso para analisis fonetico, lexico o morfologico.
- Prototipado de sistemas de atencion al cliente en bielorruso: como componente ASR dentro de un pipeline mayor que incluya un LLM para la respuesta.
- Evaluacion comparativa de ASR de bajo recursos: sirve como referencia de calidad para modelos small en bielorruso.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un subconjunto de 300 enunciados del split de test de FLEURS en bielorruso. CER y WER en porcentaje; menor es mejor.

| Modelo | CER | WER |
|---|---:|---:|
| BuzzASR/belarusian (large-v3) | 2,27 | 8,84 |
| openai/whisper-large-v3 | 9,67 | 42,91 |
| openai/whisper-small | 21,69 | 75,41 |
| ales/whisper-small-belarusian | 13,86 | 22,99 |
| dziaineka/whisper-small-belarusian (run 4) | 23,63 | 31,17 |
| dziaineka/whisper-small-belarusian (run 5) | 17,53 | 25,82 |
| **sheptai/whisper-small-belarusian-v1** | **4,39** | **16,17** |

Entre los checkpoints whisper-small de la comparacion, este modelo obtiene el CER y el WER mas bajos. Queda por detras del large-v3 ajustado y por delante del large-v3 sin ajustar en este conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los pesos (242 M de parametros) mas memoria para activaciones y buffers de audio; en la practica cabe en GPUs con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 si se busca alto throughput por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: pipeline de transformers (como en la model card), vLLM no aplica a ASR, llama.cpp no soporta Whisper de forma nativa, Ollama no esta orientado a ASR; alternativas habituales son transformers, faster-whisper y whisper.cpp si se convierte el checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / WER (FLEURS be) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-be-v1 | 241,7 M | audio 30 s | 4,39 / 16,17 | MIT | Hugging Face |
| ales/whisper-small-belarusian | no disponible | audio 30 s | 13,86 / 22,99 | no disponible | Hugging Face |
| dziaineka/whisper-small-belarusian | no disponible | audio 30 s | 17,53 / 25,82 (run 5) | no disponible | Hugging Face |
| BuzzASR/belarusian (large-v3) | no disponible (large) | audio 30 s | 2,27 / 8,84 | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion de la model card; no se dispone de datos de otros sistemas ASR para bielorruso en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente para bielorruso; su uso en otros idiomas no esta documentado y probablemente degrade la calidad.
- Riesgo de alucinacion tipico de Whisper: puede generar texto plausible en segmentos con ruido, silencios o audio de baja calidad.
- No se documentan sesgos especificos, pero al entrenarse con Common Voice y FLEURS hereda los sesgos de hablantes y dominios de esos corpus (principalmente lectura y habla curada).
- La licencia MIT cubre los pesos del modelo, pero las grabaciones y transcripciones de los datasets subyacentes mantienen sus propias licencias (CC0 para Common Voice, CC BY 4.0 para FLEURS).
- El rendimiento se ha medido sobre 300 enunciados de FLEURS; puede no generalizar igual de bien a otros dominios (conversacion telefonica, acentos regionales, audio con ruido).
- Es un modelo small: queda lejos de la calidad de un large-v3 ajustado (CER 2,27 frente a 4,39), por lo que en produccion con requisitos altos de precision conviene valorar modelos mayores.
- No se documentan capacidades de diarizacion, puntuacion avanzada ni marcas de tiempo; la salida es texto plano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcialhn/whisper-small-be-v1
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia de OpenAI Whisper: https://github.com/openai/whisper/blob/main/LICENSE
- BuzzASR/belarusian: https://huggingface.co/BuzzASR/belarusian
- ales/whisper-small-belarusian: https://huggingface.co/ales/whisper-small-belarusian
- dziaineka/whisper-small-belarusian: https://huggingface.co/dziaineka/whisper-small-belarusian
