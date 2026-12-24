# Edge0/ARK-ASR-3B

## Resumen

ARK-ASR-3B es un modelo de reconocimiento automático del habla (ASR) multilingüe de codigo abierto desarrollado por Edge0 bajo el proyecto AutoArk. Combina un codificador de audio de estilo Whisper con un adaptador MLP y un decodificador autoregresivo basado en Qwen, sumando un total de 4.063.438.848 parametros en pesos (denominacion comercial de "3B"). Su objetivo es transcribir audio en 19 idiomas con precision de estado del arte en el benchmark english short-form de Hugging Face Open ASR Leaderboard, donde obtiene un WER medio de 5,04% y un RTFx de 490,98.

El modelo es relevante porque, a diferencia de enfoques encoder-only clasicos, emplea un decodificador LLM que permite integrar el reconocimiento de voz en el ecosistema Transformers con soporte de vLLM y servicio de alto rendimiento. Su licencia Apache 2.0 y la disponibilidad del codigo de entrenamiento, inferencia y evaluacion en GitHub lo hacen viable tanto para investigacion como para despliegues comerciales.

El modelo funciona a una frecuencia de muestreo de 16 kHz y se carga mediante `trust_remote_code=True` con codigo remoto personalizado `arkasr`. El repositorio en el Hub ocupa 8,1 GB y acumula 716 descargas y 119 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers autoregresivo audio-capaz: codificador de audio estilo Whisper con RoPE, adaptador MLP y decodificador Qwen con codigo remoto `arkasr` |
| Parametros totales | 4.063.438.848 (en metadatos del Hub; "3B" en la denominacion comercial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio truncado a 30 s en el script de ejemplo) |
| Tipos de cuantizacion | No disponible (normalmente bfloat16/float32 en inferencia) |
| Idiomas soportados | 19: zh, en, de, ja, fr, ko, es, pl, it, ro, hu, cs, nl, fi, hr, sk, sl, et, lt |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un Transformers autoregresivo "audio-capaz". El audio se codifica con un encoder de estilo Whisper equipado con RoPE, se fusiona mediante un adaptador MLP y se inyecta en un decodificador Qwen sustituyendo los embeddings de los tokens placeholder de audio antes de generar la transcripcion. El modelo usa una frecuencia de muestreo de 16 kHz y el script oficial de ejemplo configura `audio_max_length=30 * 16000`, es decir, ventanas de audio de 30 segundos.

El codigo de entrenamiento, inferencia y evaluacion se publica en el repositorio `AutoArk/open-audio-opd` y existe un paper asociado (arXiv 2605.28139). No se dispone de datos concretos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Destaca como innovacion tecnica el uso de codigo remoto `arkasr` con soporte nativo para vLLM, lo que habilita servir el modelo con alto throughput en entornos de produccion.

## Capacidades

- Reconocimiento automatico del habla en 19 idiomas: chino, ingles, aleman, japones, frances, coreano, espanol, polaco, italiano, rumano, hungaro, checo, neerlandes, finlandes, croata, eslovaco, esloveno, estonio y lituano.
- Transcripcion de audio de formato breve (el script de ejemplo limita el audio a 30 segundos por llamada).
- Soporte de inferencia con Hugging Face Transformers, usando `AutoProcessor`, `AutoTokenizer` y `AutoModelForCausalLM` con `trust_remote_code=True`.
- Compilacion de prompt conversacional via `apply_chat_template` con contenido multimodal de tipo audio y text.
- Servicio via vLLM mediante el directorio `scripts/vllm/ark_asr_vllm`.
- Auto-regresividad con decodificacion greedy (`do_sample=False`) y control de tokens especiales no deseados (`bad_words_ids`) para limpiar la salida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, vision ni generacion de texto general fuera del contexto ASR.

## Casos de uso

- Transcripcion de reuniones en tiempo real: el modelo puede procesar segmentos de audio de hasta 30 s y concatenar transcripciones en 19 idiomas, lo que lo hace apto para actas de reunion multilingues; su RTFx de 490,98 permite el procesamiento en stream.
- Subtitulacion de video a gran escala: con soporte vLLM y licencia Apache 2.0, se puede desplegar como servicio de transcripcion por lotes en pipelines de produccion audiovisual.
- Servicios de atencion al cliente por voz: integrado en backend via vLLM, transcribe llamadas en espanol, ingles, aleman o frances y alimenta sistemas de analitica y resumen.
- Normalizacion de datasets de audio para entrenamiento: como ASR abierto con codigo y pesos publicos, se puede usar para transcribir corpus crudos y enriquecer datasets de investigacion.
- Accesibilidad: generacion de subtitulos y transcripciones automaticas para aplicaciones de accesibilidad en portales de contenido.
- Procesos de documentacion clinica o legal (dictado): la baja tasa de error en ingles (WER 5,04% medios; 1,03% en LibriSpeech Clean) lo hace adecuado para dictado en entornos controlados con revision humana.
- Analisis de grabaciones de contacto en centros de llamadas: transcripcion masiva para extraer intenciones, temas y KPIs.

## Benchmarks y rendimiento

Resultados publicados en el modelo, orientados al Hugging Face Open ASR Leaderboard. WER/CER mas bajo es mejor.

### Ingles (WER)

| Modelo | AMI | Earnings22 | GigaSpeech | LS Clean | LS Other | SPGISpeech | VoxPopuli | Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ARK-ASR-3B | **8,79%** | **8,23%** | **6,98%** | **1,03%** | **2,35%** | **2,46%** | **5,47%** | **5,04%** |
| ARK-ASR-0.6B | 10,02% | 9,77% | 8,00% | 1,53% | 3,51% | 2,63% | 6,31% | 5,97% |

### Chino (CER)

| Modelo | AISHELL-1 | WenetSpeech test meeting | WenetSpeech test-net |
|---|---:|---:|---:|
| ARK-ASR-3B | **1,80%** | **4,97%** | **4,58%** |
| ARK-ASR-0.6B | 2,02% | 5,92% | 4,96% |

El modelo reporta un RTFx de 490,98 en el leaderboard. No se han publicado resultados adicionales para los otros 17 idiomas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 8-9 GB solo para los pesos (4.063.438.848 parametros en 2 bytes por parametro) mas overhead de activaciones y codificador de audio, por lo que cabe en GPUs consumer de 12-16 GB como RTX 4090 o RTX 4080.
- GPU recomendadas para produccion: H100 o A100 para alto throughput con vLLM; RTX 4090 o L40S para inferencias de baja latencia.
- Compatible con GPU consumer (RTX 4090 y superiores); en GPUs de 8 GB o menos seria necesario cuantizar, pero el modelo no publica recetas de cuantizacion.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (script oficial `scripts/infer/ark_asr_transformers.py`) y servidor vLLM (`scripts/vllm/ark_asr_vllm`). No se documenta soporte para llama.cpp ni Ollama.
- Latencia y throughput: el RTFx declarado es 490,98 en el benchmark, dato de procesamiento batch, no de latencia por segmento.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Idiomas | Contexto / audio | Rendimiento | Disponibilidad |
|---|---|---|---:|---|---|---|
| ARK-ASR-3B | 4,06B total | Apache-2.0 | 19 | 30 s por llamada en el script de ejemplo | WER medio 5,04% (ingles), CER 1,80% AISHELL-1 | HF Hub, GitHub AutoArk, soporte vLLM |
| ARK-ASR-0.6B | No disponible (0,6B aprox.) | Apache-2.0 | No disponible | No disponible | WER medio 5,97% (ingles) | HF Hub |
| Whisper-large-v3 | No disponible | Apache-2.0 (variante original) | Multilingue | 30 s | No comparable en la informacion disponible | OpenAI / HF Hub |

No se dispone de datos de otros modelos comparables (por ejemplo, modelos encoder-decoder de ASR con licencia Apache) en la informacion proporcionada; la comparativa se limita a las variantes ARK-ASR y a la referencia general a Whisper, sin cifras concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo se evalua principalmente en ingles y chino, por lo que el rendimiento en los otros 17 idiomas no esta verificado.
- Riesgo de alucinacion: como modelo autoregresivo de decodificacion, puede generar texto no presente en el audio, especialmente con audio ruidoso o fuera de dominio.
- Limitacion de contexto: el script de ejemplo limita el audio a 30 segundos (`audio_max_length=30 * 16000`); audios mas largos requieren segmentacion manual externa.
- Dependencia de codigo remoto: la carga exige `trust_remote_code=True` con el paquete `arkasr`, lo que implica ejecutar codigo de terceros y falla en entornos restringidos (por ejemplo, HF Inference API sin custom code).
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con cumplimiento de atribucion y clausulas de patentes; no hay restricciones adicionales documentadas.
- Caveat de produccion: no se publican recetas de cuantizacion, ni datos de latencia por segmento, ni metricas de robustez ante ruido; para entornos de produccion conviene validar con datos propios y revisar la salida en aplicaciones sensibles (legal, clinico).
- El nombre "3B" y el numero real de parametros (4,06B) difieren, algo a tener en cuenta en planificacion de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/ARK-ASR-3B
- Repositorio GitHub: https://github.com/AutoArk/open-audio-opd
- Paper arXiv: https://arxiv.org/abs/2605.28139
- Web del autor (Edge0): https://edge0.ai/
- Script de inferencia Transformers: https://github.com/AutoArk/open-audio-opd/blob/main/scripts/infer/ark_asr_transformers.py
- Directorio de vLLM: https://github.com/AutoArk/open-audio-opd/tree/master/scripts/vllm/ark_asr_vllm
- Hugging Face Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
