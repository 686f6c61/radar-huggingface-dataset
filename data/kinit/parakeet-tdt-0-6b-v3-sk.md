# kinit/parakeet-tdt-0.6b-v3-sk

## Resumen

kinit/parakeet-tdt-0.6b-v3-sk es un ajuste fino (full fine-tuning) del modelo de reconocimiento automático del habla nvidia/parakeet-tdt-0.6b-v3, desarrollado por el equipo KInIT para eslovaco. Emplea una arquitectura FastConformer como codificador y un decodificador TDT (Token-and-Duration Transducer), con aproximadamente 600 millones de parámetros. El objetivo es mejorar la transcripción de eslovaco en condiciones de grabación reales, incluyendo ruido de fondo, manteniendo al mismo tiempo un rendimiento razonable en checo, inglés, polaco, ucraniano, húngaro y alemán gracias al entrenamiento con datos de replay.

El modelo transcribe con puntuación y mayúsculas, detecta el idioma automáticamente y está disponible bajo licencia CC-BY-4.0. Es relevante porque reduce el WER en eslovaco de un 24,32% (modelo base) a un 6,52% en el conjunto de evaluación interno de KInIT, una mejora del 73%, mientras que en Common Voice 24.0 la mejora es más modesta (de 9,07% a 8,66%). Está catalogado en SLAIH, el catálogo de recursos de PLN eslovacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + TDT (Token-and-Duration Transducer) decoder |
| Parametros totales | ~600M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslovaco (principal); checo, inglés, polaco, ucraniano, húngaro y alemán (secundarios, con rendimiento cercano al base) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (librería nemo); tamaño del repo 7,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT: un codificador FastConformer (variante eficiente de Conformer con atención por bloques) seguido de un decodificador Token-and-Duration Transducer, que predice conjuntamente tokens y duraciones, lo que permite decodificación no autorregresiva más rápida que un transducer clásico. Se partió de nvidia/parakeet-tdt-0.6b-v3 y se realizó un ajuste fino completo de todos los parámetros sobre un corpus interno curado de habla eslovaca compilado en KInIT.

El corpus combina datos públicos (SloPalSpeech, grabaciones de sesiones de consejos municipales, lectura de literatura, Mozilla Common Voice 24.0, TEDxSK y JumpSK Lecture Speech Corpus, FLEURS eslovaco) con grabaciones internas de KInIT. Las grabaciones con datos personales se anonimizaron antes de su uso y las muestras se filtraron por calidad mediante un umbral basado en CER validado con varios modelos ASR. Un 75% de las muestras de entrenamiento se aumentaron con ruido de fondo sintético para mejorar la robustez en condiciones reales. Además, se mezclaron datos de replay en checo, inglés, polaco, ucraniano, húngaro y alemán (ParCzech4Speech, VoxPopuli, Common Voice 27.0, Vystadial 2013, entre otros) para preservar el rendimiento multilingüe del modelo base. No se especifica el número total de horas de entrenamiento ni si se empleó RLHF o DPO (no aplica en un modelo ASR).

## Capacidades

- Reconocimiento automático del habla (ASR) en eslovaco con puntuación y mayúsculas.
- Detección automática del idioma.
- Transcripción funcional en checo, inglés, polaco, ucraniano, húngaro y alemán, con degradación limitada respecto al modelo base (dentro de 3,5 puntos de WER).
- Robustez ante ruido de fondo gracias al aumento de datos con ruido sintético en el 75% de las muestras.
- Adecuado para audio de dominios variados: habla leída, sesiones municipales, conferencias TEDx, lectura de literatura y grabaciones internas.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- No se ha documentado modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de actas de consejos municipales: el modelo se entrenó con grabaciones de sesiones de consejos municipales eslovacos, por lo que es adecuado para transcribir reuniones largas con múltiples hablantes y ruido ambiental, generando texto con puntuación listo para revisión humana.
- Subtitulado y accesibilidad de contenido audiovisual en eslovaco: puede procesar conferencias TEDx y charlas grabadas, un dominio presente en el corpus de entrenamiento, para generar subtítulos automáticos con buena precisión.
- Digitalización de literatura leída en voz alta: el corpus incluye lectura de literatura, lo que lo hace apto para convertir audiolibros o lecturas grabadas en texto indexable.
- Atención al cliente y call centers en eslovaco: la robustez ante ruido de fondo (75% de muestras aumentadas) permite transcribir llamadas con calidad variable para análisis de calidad o generación de resúmenes posteriores.
- Pipelines de transcripción multilingüe en Europa central: al mantener el rendimiento en checo, polaco, húngaro, ucraniano y alemán, puede usarse en entornos con mezcla de idiomas sin cambiar de modelo, con detección automática de idioma.
- Investigación en PLN eslovaco: forma parte del catálogo SLAIH y de la colección KInIT ASR, útil como línea base o componente en estudios comparativos con los ajustes de Whisper y Canary del mismo equipo.
- Evaluación y benchmarking de ASR: al publicar métricas en Common Voice 24.0 y en un conjunto interno estratificado, sirve como referencia reproducible para comparar sistemas ASR en eslovaco.

## Benchmarks y rendimiento

WER y CER (menor es mejor). Eslovaco evaluado en dos conjuntos: CV24 (Common Voice 24.0 test, 5.239 muestras, público) e Internal (conjunto reservado de KInIT, 9.317 muestras, estratificado por dominio y género del hablante, un tercio limpio y dos tercios con ruido aumentado; no público).

| Modelo | CV24 WER ↓ | CV24 CER ↓ | Internal WER ↓ | Internal CER ↓ |
|---|---:|---:|---:|---:|
| kinit/parakeet-tdt-0.6b-v3-sk | 8,66% | 2,61% | 6,52% | 3,07% |
| nvidia/parakeet-tdt-0.6b-v3 | 9,07% | 2,54% | 24,32% | 10,75% |

WER en FLEURS test para los seis idiomas secundarios (sin datos FLEURS de estos idiomas en entrenamiento):

| Idioma | Base: WER ↓ | Fine-tuned: WER ↓ |
|---|---:|---:|
| Checo | 12,4% | 13,9% |
| Inglés | 5,9% | 6,9% |
| Polaco | 7,7% | 11,2% |
| Ucraniano | 7,8% | 9,3% |
| Húngaro | 17,5% | 19,0% |
| Alemán | 5,5% | 6,8% |

Comparativa Parakeet frente a Canary (mismo corpus eslovaco, misma receta de aumento de ruido, mismo pipeline; WER en el conjunto interno eslovaco):

| Modelo | Base: WER ↓ | Fine-tuned: WER ↓ |
|---|---:|---:|
| Parakeet TDT 0.6B v3 | 24,32% | 6,52% |
| Canary 1B v2 | 14,39% | 6,37% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~600M parámetros, en FP16 se sitúa en torno a 1,2-1,5 GB de pesos más overhead de activaciones y buffers de audio.
- GPU recomendadas: no se especifican; el modelo usa NeMo y puede ejecutarse en GPU NVIDIA (A100, H100, RTX 4090, RTX 3090, etc.) y presumiblemente en CPU con latencia mayor.
- Cabe en GPU de consumo: sí, por tamaño (600M parámetros) es viable en tarjetas de 8 GB o menos en FP16.
- Opciones de despliegue: NVIDIA NeMo (librería nativa); no se mencionan vLLM, llama.cpp, Ollama ni TGI (son para LLM, no para este ASR).
- Latencia y throughput: el autor indica que Parakeet es más rápido que Canary 1B v2, pero no se publican cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Eslovaco WER (Internal) | Idiomas | Licencia |
|---|---|---|---|---|---|
| kinit/parakeet-tdt-0.6b-v3-sk | ~600M | FastConformer + TDT | 6,52% | eslovaco + 6 secundarios | CC-BY-4.0 |
| kinit/canary-1b-v2-sk | ~1B | Canary (encoder-decoder) | 6,37% | solo eslovaco | no disponible en la información |
| nvidia/parakeet-tdt-0.6b-v3 | ~600M | FastConformer + TDT | 24,32% | multilingüe (24 idiomas) | no disponible en la información |

Parakeet fine-tuned es más rápido que Canary y conserva seis idiomas secundarios; Canary fine-tuned obtiene un WER ligeramente mejor en eslovaco pero solo cubre eslovaco. El modelo base de NVIDIA es multilingüe amplio pero mucho peor en eslovaco (24,32% frente a 6,52%). El equipo KInIT también publica seis ajustes de Whisper (de tiny a large) en su colección ASR, aunque no se incluyen métricas comparativas en la información disponible.

## Limitaciones y advertencias

- En los 18 idiomas adicionales que soporta el modelo base, el rendimiento se degrada gravemente: el WER medio pasa de 14,9% (base) a 57,3%. Para esos idiomas debe usarse el modelo base.
- En los seis idiomas secundarios el WER empeora entre 1 y 3,5 puntos respecto al base (por ejemplo, polaco de 7,7% a 11,2%).
- En habla leída limpia (Common Voice) la mejora sobre el base es pequeña (5%); el beneficio principal aparece en condiciones ruidosas o de dominio real.
- El conjunto de evaluación interno no es público, por lo que sus métricas no son verificables de forma independiente.
- Uso fuera de alcance: idiomas distintos del eslovaco y los seis secundarios; transcripción en entornos críticos de seguridad sin revisión humana.
- Riesgo de alucinación en ASR: no se documenta explícitamente, pero todo modelo ASR puede producir transcripciones erróneas en audio de baja calidad o con solapamiento de hablantes.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y la licencia.
- El tamaño del repositorio (7,5 GB) sugiere pesos en precisión alta o múltiples ficheros; verificar el formato exacto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Organización KInIT: https://huggingface.co/kinit
- Colección KInIT ASR: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Ajuste Canary 1B v2 SK: https://huggingface.co/kinit/canary-1b-v2-sk
- Catálogo SLAIH: https://slaih.sk/en/catalog/parakeet-tdt-0-6b-v3-sk
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Mozilla Common Voice 24.0: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- TEDxSK and JumpSK Lecture Speech Corpus: https://nlp.kemt.fei.tuke.sk/speech/tedx
- FLEURS: https://huggingface.co/datasets/google/fleurs
- ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Common Voice 27.0: https://mozilladatacollective.com/datasets/cmu5wz04e00eenq07xy4d6rhz
- Vystadial 2013: https://www.openslr.org/6/
