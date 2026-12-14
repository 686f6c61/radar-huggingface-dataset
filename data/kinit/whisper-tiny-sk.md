# kinit/whisper-tiny-sk

## Resumen

`kinit/whisper-tiny-sk` es un ajuste fino completo de `openai/whisper-tiny` desarrollado por el equipo KInIT para reconocimiento automático del habla (ASR) en eslovaco. Parte de la arquitectura encoder-decoder de Whisper con aproximadamente 37,8 millones de parámetros y se distribuye bajo licencia Apache 2.0 en formato safetensors para la librería `transformers`.

El modelo aborda un problema concreto: el Whisper Tiny original obtiene un WER del 105,14 % en eslovaco sobre Common Voice 24.0, lo que lo hace inutilizable en la práctica. Tras el ajuste fino con un corpus eslovaco curado y aumentación de ruido, el WER baja al 33,63 % en ese mismo conjunto y al 18,97 % en la evaluación interna de KInIT. Es relevante ahora porque demuestra que incluso el tamaño más pequeño de la familia Whisper puede volverse funcional para un idioma de recursos medios cuando se entrena con datos específicos y aumentación de ruido.

El modelo está pensado para transcripción en eslovaco en condiciones de grabación reales, con soporte degradado pero controlado para checo, inglés, polaco, ucraniano, húngaro y alemán. Está catalogado en SLAIH, el catálogo de recursos de PLN eslovacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder |
| Parametros totales | ~37,76 millones (37.760.640 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslovaco (principal); checo, inglés, polaco, ucraniano, húngaro y alemán con precisión cercana al modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura encoder-decoder de Whisper Tiny, con aproximadamente 38 millones de parámetros. El ajuste fue completo (full fine-tuning), no mediante adaptadores, sobre un corpus interno de habla eslovaca compilado en KInIT que combina datos públicos e internos. Las fuentes incluyen SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leída, Mozilla Common Voice 24.0, los corpus TEDxSK y JumpSK, FLEURS (solo eslovaco) e grabaciones internas de KInIT. Las grabaciones con datos personales se anonimizaron y las muestras se filtraron por calidad mediante un umbral basado en CER validado con varios modelos ASR.

Durante el entrenamiento, el 75 % de los lotes se aumentó en línea con ruido sintético de fondo para mejorar la robustez ante condiciones de grabación reales. Además, se mezcló una pequeña proporción de habla con transcripciones humanas en checo, inglés, polaco, ucraniano, húngaro y alemán (datos de replay) para preservar el rendimiento multilingüe del modelo base. No se menciona el uso de RLHF, DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en eslovaco con robustez ante ruido de fondo gracias a la aumentación durante el entrenamiento.
- Transcripción de habla leída y espontánea en diversos dominios (conversacional, institucional, literario, conferencias).
- Soporte degradado pero controlado para checo, inglés, polaco, ucraniano, húngaro y alemán, con precisión cercana a la del modelo base en cinco de esos seis idiomas.
- No dispone de soporte de tool calling ni function calling: es un modelo específico de ASR, no un modelo generativo de propósito general.
- No dispone de capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- No es multimodal más allá del audio: no procesa visión ni genera audio.
- No se ha entrenado para traducción de voz a texto entre idiomas; la tarea es transcripción en el idioma hablado.

## Casos de uso

- Transcripción de sesiones de consejos municipales: el modelo se entrenó con grabaciones de este tipo, por lo que puede transcribir actas institucionales en eslovaco con un WER interno del 18,97 %, adecuado para generar borradores que luego revise un humano.
- Subtitulado y accesibilidad de contenido audiovisual en eslovaco: transcripción de conferencias y charlas (TEDxSK, JumpSK) para generar subtítulos en plataformas educativas o de vídeo.
- Atención al cliente en eslovaco: transcripción de llamadas o mensajes de voz para su posterior análisis o indexación, aprovechando la robustez ante ruido ambiental en grabaciones telefónicas.
- Archivado y búsqueda de literatura hablada: digitalización de audiolibros o lecturas de literatura eslovaca para crear índices de búsqueda textual.
- Investigación lingüística y de PLN: generación de transcripciones para estudios de corpus eslovacos, dado que el modelo está catalogado en SLAIH y disponible bajo Apache 2.0.
- Prototipado en entornos con recursos limitados: al tener solo ~38 millones de parámetros, puede ejecutarse en CPU o GPU de gama baja para validar pipelines de ASR antes de escalar a modelos mayores.
- Evaluación de calidad de grabaciones: uso del CER/WER como señal para detectar segmentos problemáticos en corpus de audio antes de entrenar modelos más grandes.

## Benchmarks y rendimiento

WER y CER (menor es mejor). Eslovaco evaluado en Common Voice 24.0 (5.239 muestras) y en el conjunto interno de KInIT (9.317 muestras, un tercio limpio y dos tercios con ruido aumentado).

| Modelo | CV24 WER ↓ | CV24 CER ↓ | Interno WER ↓ | Interno CER ↓ |
|---|---:|---:|---:|---:|
| kinit/whisper-tiny-sk | 33,63 % | 10,04 % | 18,97 % | 7,98 % |
| openai/whisper-tiny | 105,14 % | 38,31 % | 99,47 % | 47,34 % |

Otros idiomas, WER en FLEURS test (sin datos de entrenamiento de esos idiomas):

| Idioma | Base: WER ↓ | Fine-tuned: WER ↓ |
|---|---:|---:|
| Checo | 91,0 % | 55,4 % |
| Inglés | 14,6 % | 25,1 % |
| Polaco | 55,1 % | 53,0 % |
| Ucraniano | 61,7 % | 61,0 % |
| Húngaro | 97,3 % | 67,1 % |
| Alemán | 31,3 % | 34,5 % |

Comparativa entre tamaños de Whisper en el conjunto interno de eslovaco (antes y después del ajuste):

| Modelo | Base: WER ↓ | Fine-tuned: WER ↓ |
|---|---:|---:|
| Whisper Large v3 | 16,22 % | 4,98 % |
| Whisper Large v3 Turbo | 18,35 % | 5,46 % |
| Whisper Medium | 29,19 % | 6,02 % |
| Whisper Small | 47,90 % | 7,90 % |
| Whisper Base | 76,38 % | 13,64 % |
| Whisper Tiny | 99,47 % | 18,97 % |

En los otros 31 idiomas de FLEURS, el WER medio empeora de 97,7 % (base) a 141,1 % (ajustado).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para un modelo de ~38 millones de parámetros; en fp16 aproximadamente 80 MB de pesos. El tamaño del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada; también funciona en GPU integradas y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en hardware embebido.
- Opciones de despliegue: `transformers` (librería nativa), y en general cualquier runtime compatible con Whisper (llama.cpp, whisper.cpp, faster-whisper) si se convierte el formato; no se especifican en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER eslovaco (interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kinit/whisper-tiny-sk | ~38 M | ventana de audio de 30 s | 18,97 % | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | ~38 M | ventana de audio de 30 s | 99,47 % | Apache 2.0 | Hugging Face |
| kinit/whisper-base-sk (tamaño Base ajustado) | ~74 M | ventana de audio de 30 s | 13,64 % | Apache 2.0 | colección KInIT |
| kinit/whisper-large-v3-turbo-sk-lora | ~809 M (base Turbo) | ventana de audio de 30 s | 6,62 % | Apache 2.0 | Hugging Face |

La colección KInIT ASR incluye los seis tamaños de Whisper ajustados y los fine-tunes de NVIDIA NeMo (Canary, Parakeet). Si se necesita multilingüismo amplio, el adaptador LoRA `kinit/whisper-large-v3-turbo-sk-lora` mantiene los 31 idiomas adicionales de FLEURS dentro de 5 puntos del base.

## Limitaciones y advertencias

- El WER en eslovaco (33,63 % en Common Voice 24.0) sigue siendo alto para transcripción de precisión; no es adecuado para usos sensibles sin revisión humana.
- En inglés el rendimiento empeora 10,5 puntos respecto al base (25,1 % frente a 14,6 %); en los otros 31 idiomas de FLEURS el WER medio pasa de 97,7 % a 141,1 %, por lo que no debe usarse fuera de los siete idiomas previstos.
- El modelo base Tiny ya es débil en varios de los seis idiomas de replay; para esos idiomas se recomienda un tamaño mayor.
- Riesgo de alucinación en segmentos de audio ruidosos o con habla no eslovaca, comportamiento típico de los modelos Whisper pequeños.
- No apto para transcripción en tiempo real sin un troceado (chunking) adecuado, ni para transcripción crítica para la seguridad sin revisión humana.
- Sesgos: no se documentan sesgos específicos en la información disponible; el corpus incluye grabaciones institucionales y de conferencias, lo que puede sesgar hacia registro formal.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- El conjunto de evaluación interno no es público, por lo que sus cifras no son reproducibles de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/whisper-tiny-sk
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Equipo KInIT en Hugging Face: https://huggingface.co/kinit
- Adaptador LoRA multilingüe: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Colección KInIT ASR: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Ficha en SLAIH: https://slaih.sk/en/catalog/whisper-tiny-sk
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Corpus TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice 24.0 changelog: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
