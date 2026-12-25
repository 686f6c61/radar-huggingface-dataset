# Audio8/ARK-ASR-3B

## Resumen

ARK-ASR-3B es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por Audio8 (AutoArk / Edge0). Combina un encoder de audio de estilo Whisper con RoPE, un adaptador MLP y un decoder autoregresivo basado en Qwen de escala 3B, lo que da un total de 4.063.438.848 parámetros. El modelo resuelve transcripción de voz a texto en 20 idiomas y se distribuye bajo licencia Apache 2.0 con pesos en safetensors.

Su relevancia actual radica en que alcanza el estado del arte en el benchmark English short-form de la Hugging Face Open ASR Leaderboard, con un WER medio de 5,04 % y un RTFx de 490,98 sobre AMI, Earnings22, GigaSpeech, LibriSpeech, SPGISpeech y VoxPopuli. Además, el código de entrenamiento, inferencia y evaluación está publicado en abierto en el repositorio AutoArk/open-audio-opd, y el modelo dispone de soporte para servir con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con encoder de audio estilo Whisper (RoPE), adaptador MLP y decoder Qwen; código remoto `arkasr` |
| Parámetros totales | 4.063.438.848 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada hasta 30 s por ventana en el ejemplo oficial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | zh, en, de, ja, fr, ko, es, pl, it, ro, hu, cs, nl, fi, hr, sk, sl, et, lt (20 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 16 kHz |
| Pipeline | automatic-speech-recognition |
| Librería | transformers (requiere `trust_remote_code=True`) |
| Tamaño del repo | 8,1 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder modular: el audio se procesa con un encoder de estilo Whisper que incorpora RoPE, se fusiona mediante un adaptador MLP y se inyecta en un decoder Qwen sustituyendo los embeddings de los tokens placeholder de audio antes de generar la transcripción. El decoder es un LLM autoregresivo de escala 3B, lo que permite aprovechar infraestructura y técnicas de serving propias de modelos de lenguaje (incluido vLLM).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí se indica que el código de entrenamiento está disponible en el repositorio AutoArk/open-audio-opd y que existe un paper asociado (arXiv:2605.28139). El modelo se carga con código remoto personalizado (`arkasr`), y el script oficial de inferencia se encarga del procesador, el tokenizador, el formato del prompt de audio, la limpieza de la generación y el filtrado de tokens ASR.

## Capacidades

- Transcripción de voz a texto (ASR) en 20 idiomas: chino, inglés, alemán, japonés, francés, coreano, español, polaco, italiano, rumano, húngaro, checo, neerlandés, finés, croata, eslovaco, esloveno, estonio y lituano.
- Procesamiento de audio a 16 kHz con ventanas de hasta 30 segundos en el ejemplo oficial de inferencia.
- Generación autoregresiva con decodificación greedy (`do_sample=False`) en el script de referencia.
- Integración con el ecosistema transformers mediante `AutoProcessor`, `AutoTokenizer` y `AutoModelForCausalLM`.
- Soporte de serving con vLLM mediante el script `scripts/vllm/ark_asr_vllm`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio de hasta 30 segundos por ventana en texto con WER bajo en inglés (8,79 % en AMI, un corpus de reuniones), lo que lo hace adecuado para actas automáticas y búsqueda sobre grabaciones.
- Subtitulado y accesibilidad: con 1,03 % de WER en LibriSpeech Clean y 2,35 % en LibriSpeech Other, es apto para generar subtítulos de alta fidelidad en contenido hablado limpio y con ruido moderado.
- Atención al cliente y centros de contacto: el buen rendimiento en Earnings22 (8,23 % de WER) y SPGISpeech (2,46 %) indica robustez en audio telefónico y de dominio financiero, útil para transcripción de llamadas y análisis de calidad.
- Dictado multilingüe para productividad: al cubrir 20 idiomas, incluido español, puede integrarse en herramientas de dictado o notas de voz con detección de idioma por prompt.
- Procesamiento de audio en tiempo casi real: el RTFx de 490,98 en la Open ASR Leaderboard implica que el modelo transcribe audio mucho más rápido que en tiempo real en hardware adecuado, lo que permite pipelines de ingesta masiva.
- Transcripción de contenido en chino: con CER de 1,80 % en AISHELL-1 y 4,58-4,97 % en WenetSpeech, es adecuado para aplicaciones en mandarín como transcripción de podcasts o archivos de reuniones.
- Servicio de ASR como API: el soporte de vLLM y el formato safetensors permiten desplegar el modelo como servicio HTTP con batching para múltiples clientes.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la Hugging Face Open ASR Leaderboard (WER en inglés, menor es mejor):

| Modelo | AMI | Earnings22 | GigaSpeech | LS Clean | LS Other | SPGISpeech | VoxPopuli | Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ARK-ASR-3B | 8,79 % | 8,23 % | 6,98 % | 1,03 % | 2,35 % | 2,46 % | 5,47 % | 5,04 % |
| ARK-ASR-0.6B | 10,02 % | 9,77 % | 8,00 % | 1,53 % | 3,51 % | 2,63 % | 6,31 % | 5,97 % |

CER en chino:

| Modelo | AISHELL-1 | WenetSpeech test meeting | WenetSpeech test-net |
|---|---:|---:|---:|
| ARK-ASR-3B | 1,80 % | 4,97 % | 4,58 % |
| ARK-ASR-0.6B | 2,02 % | 5,92 % | 4,96 % |

RTFx reportado para ARK-ASR-3B en el benchmark English short-form: 490,98. No se han publicado en la información disponible resultados de benchmarks para el resto de los 18 idiomas soportados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 8,1 GB en safetensors, lo que corresponde a pesos en precisión de 16 bits (4.063 millones de parámetros). En bfloat16 se necesitan aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y del encoder de audio; en cuantización de 8 bits bajaría a unos 4-5 GB y en 4 bits a unos 2,5-3 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que funcione en GPUs de 16-24 GB en bfloat16 y en GPUs consumer de gama alta; el ejemplo oficial usa CUDA con bfloat16 y `attn_implementation="sdpa"`.
- Cabe en GPU consumer: previsiblemente sí en tarjetas de 16 GB o más en bfloat16, y en tarjetas de 8-12 GB con cuantización, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers con `trust_remote_code=True` (script oficial `scripts/infer/ark_asr_transformers.py`) y vLLM (`scripts/vllm/ark_asr_vllm`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: el RTFx de 490,98 en la Open ASR Leaderboard indica un throughput muy superior al tiempo real, aunque no se especifica el hardware utilizado para medirlo.

## Comparativa con modelos similares

La información disponible solo incluye la comparación con el modelo hermano ARK-ASR-0.6B del mismo autor. No se proporcionan datos de otros modelos ASR comparables (por ejemplo, Whisper o Parakeet) en la información disponible.

| Modelo | Parámetros | Idiomas | WER medio (EN) | CER AISHELL-1 | Licencia |
|---|---|---|---|---|---|
| ARK-ASR-3B | 4.063 M | 20 | 5,04 % | 1,80 % | Apache 2.0 |
| ARK-ASR-0.6B | no disponible | no disponible | 5,97 % | 2,02 % | no disponible |

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` y código remoto personalizado (`arkasr`), lo que implica ejecutar código del autor del modelo; conviene auditar el repositorio antes de usarlo en producción.
- La model card no documenta sesgos conocidos, tasas de alucinación ni comportamiento en audio fuera de dominio (música, ruido extremo, múltiples hablantes solapados).
- Los benchmarks publicados se centran en inglés y chino; no hay resultados para los otros 18 idiomas, por lo que el rendimiento en ellos es incierto.
- El ejemplo oficial procesa audio en ventanas de hasta 30 segundos (`audio_max_length=30 * 16000`); no se documenta el comportamiento con audios más largos ni la estrategia de segmentación.
- No se documentan cuantizaciones oficiales ni compatibilidad con motores distintos de transformers y vLLM.
- La licencia Apache 2.0 permite uso comercial, pero el código remoto personalizado y las dependencias del repositorio deben revisarse por separado.
- El modelo está etiquetado como `text-generation` y `automatic-speech-recognition`; su uso fuera de la tarea ASR (por ejemplo, como LLM de propósito general) no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Audio8/ARK-ASR-3B
- Repositorio GitHub (código de entrenamiento, inferencia y evaluación): https://github.com/AutoArk/open-audio-opd
- Script de inferencia con transformers: https://github.com/AutoArk/open-audio-opd/blob/main/scripts/infer/ark_asr_transformers.py
- Script de serving con vLLM: https://github.com/AutoArk/open-audio-opd/tree/master/scripts/vllm/ark_asr_vllm
- Paper: https://arxiv.org/abs/2605.28139
- Web del desarrollador (Edge0): https://edge0.ai/
- Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
