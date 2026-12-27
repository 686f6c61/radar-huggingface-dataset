# ayugrishanova/chu-whisper

## Resumen

Chu-whisper (Чувиспер) es un adaptador LoRA sobre el modelo Whisper small de OpenAI, afinado específicamente para reconocimiento automático del habla (ASR) en el dialecto de Maloe Karachkino del idioma chuvasio. Lo desarrollan Andrei Pikhtin, Anna Grishanova, Ksenia Voytova y Sofia Khafizova, y parte del checkpoint base `SpeechCollector/whisper-chuvash-small`, ya entrenado para chuvasio estándar.

El problema que resuelve es concreto: el dialecto de Maloe Karachkino difiere del chuvasio estándar en varios rasgos lingüísticos, por lo que los modelos entrenados para la variedad estándar rinden peor sobre este habla. El modelo se entrena con datos del corpus oral de Maloe Karachkino alojado en lingconlab.ru, con transcripciones en IPA convertidas a alfabeto cirílico chuvasio.

Es un proyecto de nicho, de investigación lingüística y preservación de lenguas minoritarias, con un WER declarado de 76,1 y un CER de 34,69 (beam-5), métricas que reflejan la dificultad del dialecto y del dominio. No está pensado para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq basada en Whisper (encoder-decoder transformer), adaptada mediante LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre Whisper small; el checkpoint base tiene del orden de 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; el pipeline usa `chunk_length_s=30` con `stride_length_s=(5, 5)` para audio de mas de 30 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chuvasio (codigo `cv`), en concreto el dialecto de Maloe Karachkino |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre `SpeechCollector/whisper-chuvash-small`, un Whisper small ya ajustado al chuvasio. La arquitectura subyacente es la de Whisper: un encoder-decoder transformer que procesa audio a 16 kHz y genera texto. El adaptador LoRA reduce el número de parámetros entrenables respecto a un fine-tuning completo, lo que permite ajustar el modelo a un dialecto con recursos limitados.

Los datos proceden del corpus oral del dialecto de Maloe Karachkino. El corpus original contiene audios largos de entrevistas con hablantes nativos y ficheros ELAN (.eaf) con transcripción por capas en IPA, tokenización, glosado y traducción. El preprocesado incluyó: transliteración del IPA al alfabeto cirílico chuvasio, normalización de textos (por ejemplo, casos no estándar de armonía vocálica como *aʨazam* → *ачасем*), extracción solo de habla chuvasia (hasta dos instancias de cambio de código consecutivas), segmentación de transcripciones largas en frases, filtrado de segmentos de menos de un segundo y partición 80 % entrenamiento / 10 % test / 10 % validación, con separación por hablante para que los hablantes de test no aparezcan en entrenamiento. Los scripts de conversión están publicados en el repositorio de GitHub del proyecto. No se especifica el número de tokens ni de horas de audio empleadas.

## Capacidades

- Reconocimiento automático del habla (ASR) en el dialecto de Maloe Karachkino del chuvasio.
- Transcripción de audio de cualquier frecuencia de muestreo: el pipeline remuestrea a 16 kHz automáticamente.
- Manejo de audio de más de 30 segundos mediante chunking con solapamiento (`chunk_length_s=30`, `stride_length_s=(5, 5)`).
- Decodificación con búsqueda por haz (beam search), usada en la evaluación con `num_beams=5`.
- Posible generalización al chuvasio estándar: el autor indica que podría funcionar bien, pero no lo ha evaluado.
- No dispone de soporte documentado de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Documentación lingüística de campo: transcripción de entrevistas con hablantes del dialecto de Maloe Karachkino para corpus académicos, aprovechando el pipeline de chunking para audios largos.
- Preservación de lenguas minoritarias: generación de transcripciones de archivo de habla chuvasia dialectal que de otro modo quedarían sin texto asociado.
- Investigación dialectológica comparativa: obtener transcripciones automáticas para comparar rasgos del dialecto frente al chuvasio estándar, con revisión humana posterior.
- Etiquetado asistido de corpus ELAN: pretranscribir segmentos para reducir el trabajo manual de anotación en IPA y cirílico.
- Aplicaciones comunitarias de accesibilidad: subtitulado de grabaciones en el dialecto para hablantes y estudiantes, siempre con validación humana por el WER elevado.
- Prototipado de herramientas ASR para variedades no estándar: servir de punto de partida para nuevos adaptadores LoRA sobre otros dialectos con el mismo pipeline de conversión de datos.
- Evaluación académica de técnicas de adaptación de bajo rango en ASR de bajos recursos, usando el adaptador como caso reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Configuracion | Verificado |
|---|---|---|---|
| WER | 76,1 | beam-5 | No |
| CER | 34,69 | beam-5 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al tratarse de un adaptador LoRA sobre Whisper small, la huella es la del modelo base más el adaptador; el ejemplo oficial usa `torch.float16` en `cuda:0` y `torch.float32` en CPU.
- GPU recomendadas: no disponibles en la documentación. Por el tamaño del modelo base (Whisper small), cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se dan cifras exactas.
- Opciones de despliegue: pipeline de `transformers` (ejemplo oficial con `automatic-speech-recognition`), compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayugrishanova/chu-whisper | Adaptador LoRA sobre Whisper small | Chunks de 30 s con solapamiento | WER 76,1 / CER 34,69 (beam-5, no verificado) | No disponible | Hugging Face, 0 descargas, 1 like |
| SpeechCollector/whisper-chuvash-small | Whisper small | Chunks de 30 s | No disponible en la informacion proporcionada | No disponible | Hugging Face (modelo base) |
| Whisper small (OpenAI) | ~244 M | 30 s por ventana | No evaluado en este dialecto; no disponible en la informacion | MIT (segun el modelo original de OpenAI, no confirmado en esta ficha) | Amplia |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- WER de 76,1 y CER de 34,69 (beam-5, no verificados): el rendimiento es bajo y no es apto para transcripción automática sin revisión humana.
- La transliteración desde transcripción IPA, especialmente en una variedad no estándar, es imperfecta y puede provocar errores ortográficos en la salida.
- El modelo está entrenado para un dialecto concreto (Maloe Karachkino); su comportamiento en chuvasio estándar no está evaluado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Conviene consultar con los autores antes de cualquier despliegue productivo.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 1 like: es un proyecto de investigación reciente, sin validación externa.
- El ejemplo oficial pasa `language="russian"` en `generate_kwargs`, lo que puede condicionar la decodificación de forma no óptima para chuvasio; conviene revisarlo al integrarlo.
- No hay información sobre sesgos, composición demográfica de los hablantes del corpus ni cobertura de acentos o edades.
- No se documentan cuantizaciones ni formatos alternativos de despliegue (GGUF, etc.), lo que limita su uso fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayugrishanova/chu-whisper
- Modelo base: https://huggingface.co/SpeechCollector/whisper-chuvash-small
- Repositorio GitHub del proyecto: https://github.com/ayugrishanova/chu-whisper
- Demo en Google Colab: https://colab.research.google.com/drive/1IKFQNR2AvOvC5MnuYbmIGf3bQxDzEr51?usp=sharing
- Corpus oral del dialecto de Maloe Karachkino: https://lingconlab.ru/chuvash/
