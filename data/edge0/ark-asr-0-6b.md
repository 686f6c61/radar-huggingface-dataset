# Edge0/ARK-ASR-0.6B

## Resumen

ARK-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por Edge0, pensado para transcripcion de audio en 19 idiomas con una huella computacional reducida. Combina un codificador de audio de estilo Whisper con RoPE, un adaptador MLP y un decodificador LLM de escala 0,6B basado en Qwen2, todo bajo codigo remoto propio (`arkasr`) y pesos en safetensors.

Su principal aportacion metodologica es el entrenamiento mediante adaptacion de datos del profesor y destilacion on-policy (TD + OPD), descrito en el paper arXiv:2605.28139 y en el repositorio AutoArk/open-audio-opd (proyecto `open-audio-opd`). En lugar de depender unicamente de transcripciones supervisadas estaticas, el estudiante genera transcripciones en linea y se entrena frente a puntuaciones a nivel de token del profesor sobre su propio comportamiento generado.

Es relevante ahora porque ofrece una alternativa de 0,6B que iguala o supera ligeramente a Qwen3-ASR-0.6B en WER medio en ingles (6,55% frente a 6,93%) y en CER medio en chino (4,30% frente a 4,36%), con licencia Apache 2.0 y soporte para 19 idiomas, incluido el espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con capacidad de audio: codificador de estilo Whisper con RoPE + adaptador MLP + decodificador LLM Qwen2 (codigo remoto `arkasr`) |
| Parametros totales | 1.299.463.168 segun metadatos del Hub (0,6B en decodificador y ~0,6B en codificador de audio, mas adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio_max_length de 30 s = 480.000 muestras a 16 kHz en el ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo usa float16 en GPU y float32 en CPU) |
| Idiomas soportados | 19: chino, ingles, aleman, japones, frances, coreano, espanol, polaco, italiano, rumano, hungaro, checo, neerlandes, finlandes, croata, eslovaco, esloveno, estonio y lituano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder basado en Transformer. El audio, muestreado a 16 kHz, se codifica con un encoder de estilo Whisper que incorpora RoPE (embeddings posicionales rotatorios). La representacion resultante se fusiona mediante un adaptador MLP y se inyecta en un decodificador Qwen2 sustituyendo los embeddings de los tokens de placeholder de audio antes de generar la transcripcion. El checkpoint se carga con `trust_remote_code=True` y la libreria `transformers`, usando el pipeline `automatic-speech-recognition`.

El entrenamiento emplea la receta TD + OPD (teacher-data adaptation + online policy distillation) del repositorio `open-audio-opd`. Se parte de datos del profesor adaptados y se aplica destilacion on-policy: el estudiante genera transcripciones en linea y se optimiza frente a las puntuaciones por token del profesor sobre ese comportamiento generado, en lugar de limitarse a transcripciones supervisadas estaticas. El checkpoint corresponde al modelo `Ark-Base+TD+OPD` reportado en los resultados de `open-audio-opd`. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 19 idiomas, incluido espanol, ingles, chino, aleman, japones, frances, coreano, italiano, polaco, rumano, hungaro, checo, neerlandes, finlandes, croata, eslovaco, esloveno, estonio y lituano.
- Entrada de audio a 16 kHz; el ejemplo de inferencia admite audios de hasta 30 segundos (`audio_max_length=30 * 16000`).
- Integracion con el chat template del procesador (mensajes con tipo `audio` y `text`).
- Generacion autoregresiva con limpieza de salida y filtrado de tokens ASR especiales mediante `bad_words_ids` (la etiqueta de fin de secuencia se conserva; se excluyen el resto de tokens especiales y los tokens de vocabulario anadido tipo `<...>`).
- No se documentan en la informacion disponible capacidades de vision, tool calling, function calling o agentes.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo convierte audio de 16 kHz en texto en 19 idiomas y, segun los benchmarks, obtiene 5,92% de CER en Wenet-meeting y 4,96% en Wenet-net en chino, por lo que es adecuado para diarizacion y actas automaticas en entornos corporativos.
- Subtitulado y transcripcion de contenido audiovisual: con 1,87% de WER en LibriSpeech Clean y 3,89% en LibriSpeech Other, sirve para generar subtitulos en ingles y otros idiomas europeos y asiaticos en pipelines de postproduccion.
- Atencion al cliente por voz: un modelo de 0,6B puede desplegarse en infraestructura modesta para transcribir llamadas multilingues y alimentar un modulo de analitica o enrutamiento, con latencia baja en GPU consumer.
- Servicios de transcripcion europeos y multilingues: al cubrir 19 idiomas (incluidos polaco, checo, eslovaco, esloveno, croata, estonio, lituano, hungaro, rumano y neerlandes), es util para organismos publicos o empresas con operacion en Europa del Este y del Norte.
- Asistencia para accesibilidad: transcripcion en tiempo real de clases, conferencias o videos para personas con discapacidad auditiva, usando el script oficial de inferencia con `sdpa` en GPU.
- Procesamiento de audio en dispositivos edge: el tamano de 0,6B del decodificador y 1,3B totales permite ejecutar inferencia en GPU consumer con float16, adecuado para prototipos locales o entornos con restricciones de privacidad.
- Generacion de datos etiquetados para entrenar modelos downstream: la salida ASR en 19 idiomas puede usarse para construir corpus transcritos o como entrada de modelos de comprension del lenguaje.

## Benchmarks y rendimiento

Resultados del paper `open-audio-opd`; para WER y CER, menor es mejor.

WER en ingles:

| Modelo | AMI | Earnings22 | GigaSpeech | LS Clean | LS Other | SPGISpeech | VoxPopuli | Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ark-ASR | 11,54% | 10,07% | 8,95% | 1,87% | 3,89% | 2,89% | 6,63% | 6,55% |
| Qwen3-ASR-0.6B | 11,66% | 11,06% | 9,14% | 2,13% | 4,45% | 3,03% | 7,07% | 6,93% |
| Qwen3-ASR-1.7B | 10,56% | 10,25% | 8,74% | 1,63% | 3,40% | 2,84% | 6,35% | 6,25% |

CER en chino:

| Modelo | AISHELL-1 | Wenet-meeting | Wenet-net | Avg |
|---|---:|---:|---:|---:|
| Ark-ASR | 2,02% | 5,92% | 4,96% | 4,30% |
| Qwen3-ASR-0.6B | 2,07% | 5,57% | 5,45% | 4,36% |
| Qwen3-ASR-1.7B | 1,50% | 4,69% | 4,55% | 3,58% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 1.299.463.168 parametros totales (~1,3B). En float16 son aproximadamente 2,6 GB de pesos; el repositorio completo ocupa 5,2 GB, por lo que conviene contar con unos 4-6 GB de VRAM en float16 incluyendo activaciones y overhead del codificador de audio. En float32 serian aproximadamente 5,2 GB solo de pesos.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas, como RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, con cuantizacion no documentada; en safetensors con float16 cabe en tarjetas de 8 GB o superiores. No se especifican cuantizaciones GGUF, AWQ o GPTQ en la informacion disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `attn_implementation="sdpa"` (metodo oficial del que existe script en `scripts/infer/ark_asr_transformers.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el ejemplo recomienda `torch.float16` en CUDA y `torch.float32` en CPU, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER medio EN | CER medio ZH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ARK-ASR-0.6B (Edge0) | 0,6B decodificador (+0,6B encoder, 1,3B totales segun Hub) | no disponible; ejemplo con audio de 30 s | 6,55% | 4,30% | Apache 2.0 | Hugging Face Edge0/ARK-ASR-0.6B |
| Qwen3-ASR-0.6B | 0,6B (escala) | no disponible | 6,93% | 4,36% | no disponible | referencia en `open-audio-opd` |
| Qwen3-ASR-1.7B | 1,7B (escala) | no disponible | 6,25% | 3,58% | no disponible | referencia en `open-audio-opd` |

ARK-ASR-0.6B supera a Qwen3-ASR-0.6B en WER medio en ingles y en CER medio en chino, y queda por detras de Qwen3-ASR-1.7B, que tambien es mas grande. En chino, Qwen3-ASR-0.6B obtiene mejor CER en Wenet-meeting (5,57% frente a 5,92%), pero peor en Wenet-net (5,45% frente a 4,96%).

## Limitaciones y advertencias

- Riesgo de alucinacion en transcripciones: es un modelo autoregresivo con decodificador LLM, por lo que puede generar texto no presente en el audio, especialmente con ruido o audios largos.
- El ejemplo de inferencia limita el audio a 30 segundos (`audio_max_length=30 * 16000`); para audios mas largos habra que trocear, ya que no se documenta el limite real de contexto.
- Cobertura de idiomas limitada a 19 lenguas; no se incluyen portugues, griego, turco, arabe ni idiomas africanos, entre otros.
- Sesgos no documentados en la informacion disponible; como modelo destilado de un profesor, puede heredar sesgos del profesor.
- Licencia Apache 2.0, que permite uso comercial, pero al requerir `trust_remote_code=True` es necesario revisar el codigo remoto antes de desplegarlo en produccion.
- No hay cuantizaciones GGUF o de otro tipo documentadas, por lo que el despliegue en CPU o en dispositivos de muy baja memoria no esta garantizado.
- Los benchmarks solo cubren ingles y chino; el rendimiento en los otros 17 idiomas, incluido el espanol, no se publica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Edge0/ARK-ASR-0.6B
- Repositorio de codigo y evaluacion: https://github.com/AutoArk/open-audio-opd
- Script oficial de inferencia: https://github.com/AutoArk/open-audio-opd/blob/main/scripts/infer/ark_asr_transformers.py
- Paper: https://arxiv.org/abs/2605.28139
- Web de Edge0: https://edge0.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
