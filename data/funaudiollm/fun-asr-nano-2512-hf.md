# FunAudioLLM/Fun-ASR-Nano-2512-hf

## Resumen

Fun-ASR-Nano-2512-hf es la versión compatible con Hugging Face Transformers del modelo de reconocimiento automático del habla (ASR) Fun-ASR-Nano-2512, desarrollado por FunAudioLLM. Se trata de un modelo end-to-end de tipo encoder-decoder para transcripción de audio, con 829,8 millones de parámetros totales y pesos en formato safetensors. Su entrenamiento se realizó sobre decenas de millones de horas de habla real, según la model card del autor.

El checkpoint cubre chino, inglés y japonés, e incluye en el chino 7 grupos de dialectos y 26 acentos regionales. Para reconocimiento en 31 idiomas, el autor remite a un checkpoint separado (Fun-ASR-MLT-Nano-2512). La versión `-hf` no requiere clonar repositorios ni usar `trust_remote_code=True`, lo que simplifica su integración en pipelines de Transformers 5.17 o superior.

Es relevante ahora porque ofrece un modelo ASR multilingüe con licencia Apache 2.0, pesos abiertos y soporte nativo en Transformers, además de funcionalidades de prompting contextual y hotwords para transcripción de dominio específico. El repositorio acumula más de 36.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para speech-to-text (clase `AutoModelForSpeechSeq2Seq`, tipo `fun_asr_nano`) |
| Parametros totales | 829.791.840 (aproximadamente 830 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el autor menciona checkpoints GGUF y vLLM con formatos distintos, sin detallar tipos) |
| Idiomas soportados | Chino (7 grupos de dialectos, 26 acentos regionales), ingles, japones y cantonés (tag `yue`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder para reconocimiento de voz end-to-end, implementada en la clase `AutoModelForSpeechSeq2Seq` de Transformers. El extractor de características utiliza `torchaudio.compliance.kaldi.fbank` con frecuencia de muestreo de entrada de 16 kHz. La model card no detalla el número de capas, dimensiones ocultas ni el mecanismo de atención concreto.

El entrenamiento se realizó sobre decenas de millones de horas de habla real, según indica el autor. No se especifica en la información disponible la composición exacta del dataset, el número de tokens de audio ni si se aplicaron técnicas de RLHF o DPO. Como innovación práctica, el checkpoint incorpora una plantilla de chat que permite pasar instrucciones de transcripción, contexto (`prompt`) y hotwords (`keywords`) al procesador mediante `apply_transcription_request`. El autor advierte que las hotwords son sugerencias y no un vocabulario forzado: en una prueba con muestra china emparejada, la keyword candidata no forzó la ortografía solicitada en la salida.

## Capacidades

- Transcripción de voz a texto end-to-end en chino, inglés, japonés y cantonés.
- Cobertura del chino con 7 grupos de dialectos y 26 acentos regionales.
- Selección de idioma mediante códigos ISO, nombres completos en inglés o nombres en chino (`中文`, `英文`, `日文`).
- Prompting contextual: el campo `prompt` permite aportar información de dominio para orientar la transcripción.
- Hotwords mediante el campo `keywords` para sesgar la transcripción hacia términos específicos (con la advertencia de que son sugerencias, no vocabulario impuesto).
- Procesamiento por lotes de audios de distinta duración mediante `padding` en `text_kwargs`.
- Carga de audio desde URL con remuestreo automático a 16 kHz.
- Ejecución en CPU y GPU sin `trust_remote_code=True`.
- No se mencionan capacidades de visión, audio generativo, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo acepta audio de hasta 60 segundos por lote (1-4 archivos) según la guía del autor, y permite pasar contexto de dominio con `prompt` para mejorar la precisión en jerga corporativa. Es adecuado por su soporte nativo de chino, inglés y japonés en un único checkpoint.
- Subtitulado de contenido audiovisual: la transcripción end-to-end con selección de idioma por código ISO facilita generar subtítulos para vídeos en inglés, chino o japonés, y el modo por lotes permite procesar varias pistas cortas en una sola pasada.
- Atención al cliente con grabaciones telefónicas: el modelo puede transcribir llamadas con acentos regionales chinos (26 acentos cubiertos) y usar hotwords para nombres de productos o términos internos, aunque el autor recomienda evaluar los términos de dominio sobre grabaciones representativas antes de asumir mejoras.
- Dictado y notas de voz en aplicaciones: con aproximadamente 830 M de parámetros y ejecución en CPU verificada con Transformers 5.17, el modelo es viable para transcripción local en dispositivos sin GPU dedicada, usando `torch.set_num_threads(4)` en el ejemplo oficial.
- Análisis de contenido en centros de datos de habla china: la cobertura de 7 grupos de dialectos y 26 acentos regionales lo hace adecuado para transcribir audios de distintas regiones sin necesidad de modelos separados por dialecto.
- Pipelines de investigación en ASR: al ser compatible con `AutoProcessor` y `AutoModelForSpeechSeq2Seq` sin código remoto, se integra directamente en flujos de evaluación con Hugging Face `pipeline()` (el autor recomienda el ejemplo `any-to-any` con mensajes estructurados de audio e idioma en lugar del snippet genérico `automatic-speech-recognition`).
- Transcripción de dominio específico con contexto: el campo `prompt` permite describir el tema del audio (por ejemplo, una historia tribal con un jefe y un chico, en el ejemplo oficial) para orientar la decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 829,8 M de parámetros, en fp32 los pesos ocupan aproximadamente 3,3 GB; en fp16/bf16 aproximadamente 1,7 GB, pero estos cálculos no aparecen en la model card.
- GPU recomendadas: no disponibles en la información proporcionada.
- Ejecución en CPU: verificada oficialmente con Transformers 5.17.0 y 5.27.1 en Linux x86-64, con PyTorch y TorchAudio en build CPU y `torch.set_num_threads(4)` en el ejemplo.
- Opciones de despliegue: Transformers nativo (`AutoProcessor` + `AutoModelForSpeechSeq2Seq`), `pipeline()` con el ejemplo `any-to-any`, y el autor menciona que existen checkpoints para vLLM y GGUF en formatos distintos al `-hf`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El único modelo relacionado mencionado por el autor es Fun-ASR-MLT-Nano-2512, checkpoint separado para reconocimiento en 31 idiomas (frente a los 4 idiomas de este checkpoint).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-hf | 829,8 M | No disponible | No disponible | Apache 2.0 | Hugging Face (Transformers) |
| Fun-ASR-MLT-Nano-2512 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Fun-ASR-Nano-2512 (original) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La model card advierte que el snippet genérico `automatic-speech-recognition` de `pipeline()` puede fallar durante la transcripción; el autor recomienda usar el ejemplo `any-to-any` con mensajes estructurados de audio e idioma.
- El límite de `max_new_tokens=128` del ejemplo oficial puede truncar transcripciones largas.
- Las hotwords (`keywords`) son sugerencias y no un vocabulario impuesto: en una prueba con muestra china emparejada, la keyword candidata no forzó la ortografía solicitada en la salida. El autor recomienda evaluar nombres y términos de dominio sobre grabaciones representativas en lugar de asumir que los campos de prompt mejoran la precisión.
- Para audio local en arrays, es necesario remuestrear explícitamente y elegir una política de canal mono antes de etiquetar la frecuencia de muestreo.
- Se observó un `IndexError` upstream con `audio=[]` en el entorno histórico `fc501`; el autor indica rechazar lotes vacíos antes de llamar al procesador.
- El modelo no cubre 31 idiomas: para eso existe un checkpoint separado (Fun-ASR-MLT-Nano-2512).
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni latencia en producción.
- Los checkpoints de toolkit, vLLM y GGUF usan formatos distintos al checkpoint `-hf`.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-hf
- Modelo original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Checkpoint multilingüe (31 idiomas): https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Repositorio GitHub: https://github.com/QwenAudio/Fun-ASR
- Guía CPU (inglés): https://www.funasr.com/en/docs/native-transformers.html
- Guía de inicio (chino): https://www.funasr.com/docs/native-transformers.html
- Ejemplo `any-to-any` para `pipeline()`: https://github.com/QwenAudio/Fun-ASR/tree/927dfe04b2afe1f8ae22a966e4d94cbeb645395f/examples/transformers#use-the-transformers-pipeline-api
- Ejemplos con grabaciones locales y lotes: https://github.com/QwenAudio/Fun-ASR/tree/927dfe04b2afe1f8ae22a966e4d94cbeb645395f/examples/transformers#your-recordings-and-batches
- Organización FunAudioLLM: https://github.com/FunAudioLLM
- Paper (arXiv): https://arxiv.org/abs/2509.12508
