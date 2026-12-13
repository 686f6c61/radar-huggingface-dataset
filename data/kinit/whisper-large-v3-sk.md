# kinit/whisper-large-v3-sk

## Resumen

kinit/whisper-large-v3-sk es un ajuste fino completo (full fine-tuning) del modelo openai/whisper-large-v3 para reconocimiento automatico del habla (ASR) en eslovaco. Lo desarrolla el equipo KInIT (Kempelen Institute of Intelligent Technologies), un centro de investigacion eslovaco, y esta publicado bajo licencia Apache 2.0. El objetivo es resolver el bajo rendimiento del Whisper original en eslovaco: el modelo base obtiene un WER del 19,70% en Common Voice 24.0, mientras que este ajuste lo reduce hasta el 7,10%, una mejora del 64%.

Arquitectonicamente es un transformer encoder-decoder con aproximadamente 1.550 millones de parametros (1.543.490.560 segun los metadatos del Hub), heredado integramente de Whisper Large v3. No hay cambios estructurales: el ajuste es de pesos completos sobre el corpus eslovaco curado por KInIT, con aumento de ruido sintetico para mejorar la robustez en condiciones de grabacion reales.

Su relevancia practica esta en que cubre un hueco real: el eslovaco es un idioma de bajos recursos con pocos modelos ASR de calidad. Ademas, el ajuste se ha disenado de forma deliberada para no degradar en exceso seis idiomas vecinos (checo, ingles, polaco, ucraniano, hungaro y aleman), lo que lo hace util en entornos multilingues centroeuropeos. El modelo esta catalogado en SLAIH, el catalogo de recursos de PLN eslovacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer) |
| Parametros totales | ~1.550 millones (1.543.490.560) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors; admite cuantizacion via herramientas externas) |
| Idiomas soportados | Eslovaco (principal); checo, ingles, polaco, ucraniano, hungaro y aleman (mantenidos cercanos al base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura original de Whisper Large v3: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de transcripcion, con atencion multitarea (transcripcion, traduccion, deteccion de idioma y marcas de tiempo). El ajuste es completo sobre todos los parametros, no un adaptador LoRA.

El corpus de entrenamiento es un conjunto eslovaco curado internamente por KInIT que combina datos publicos (SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leida, Mozilla Common Voice 24.0, el corpus de conferencias TEDxSK y JumpSK, y FLEURS en eslovaco) con grabaciones internas del instituto. Las muestras con datos personales se anonimizaron y se filtraron por calidad mediante un umbral de CER validado contra varios modelos ASR. Durante el entrenamiento, el 75% de los lotes se aumento en tiempo real con ruido de fondo sintetico para mejorar la robustez. Para preservar los seis idiomas adicionales se mezclaron datos de habla con transcripciones humanas en checo (ParCzech4Speech, VoxPopuli, Common Voice 27.0, Vystadial 2013), ingles, polaco, ucraniano, hungaro y aleman. No se menciona uso de RLHF ni DPO; es un ajuste supervisado clasico de ASR.

## Capacidades

- Transcripcion de voz a texto en eslovaco con alta precision (WER del 7,10% en Common Voice 24.0 y 4,98% en el conjunto interno de KInIT).
- Reconocimiento robusto en condiciones de ruido reales gracias al aumento de ruido sintetico durante el entrenamiento.
- Transcripcion funcional en checo, ingles, polaco, ucraniano, hungaro y aleman, con degradacion acotada respecto al modelo base.
- Generacion de marcas de tiempo a nivel de segmento, heredada de Whisper.
- Deteccion de idioma y tarea multilingue propias de la arquitectura Whisper.
- No soporta tool calling ni function calling (es un modelo ASR puro).
- No soporta razonamiento multi-paso ni modo thinking.
- No procesa vision ni audio mas alla de la transcripcion de habla.

## Casos de uso

- Transcripcion de reuniones y actas municipales: el modelo se entreno con grabaciones de sesiones de consejos municipales, por lo que es especialmente adecuado para transcribir plenos y reuniones administrativas en eslovaco con vocabulario institucional.
- Subtitulado de contenido audiovisual: la generacion de marcas de tiempo permite producir subtitulos sincronizados para videos, cursos y conferencias (TEDxSK y JumpSK formaron parte del entrenamiento).
- Atencion al cliente por voz: transcripcion de llamadas y conversaciones de soporte en eslovaco para su posterior analisis, con robustez ante ruido de fondo de call center.
- Documentacion clinica y legal dictada: transcripcion de dictados en entornos profesionales eslovacos, siempre con revision humana dado que el modelo no es apto para uso critico sin supervision.
- Investigacion en PLN eslovaco: base para estudios de ASR, evaluacion de WER/CER y comparativas con otros modelos del catalogo SLAIH.
- Sistemas multilingues centroeuropeos: al mantener precision cercana al base en checo, polaco, ucraniano, hungaro y aleman, sirve para pipelines que procesan audio de varios paises de la region sin cambiar de modelo.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio historicos o internos para hacerlos buscables por texto.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. WER y CER, menor es mejor.

| Modelo | CV24 WER | CV24 CER | Interno WER | Interno CER |
|---|---:|---:|---:|---:|
| kinit/whisper-large-v3-sk | 7,10% | 1,96% | 4,98% | 2,40% |
| openai/whisper-large-v3 | 19,70% | 5,55% | 16,22% | 7,89% |

Rendimiento en otros idiomas sobre FLEURS test (sin datos de entrenamiento de estos idiomas):

| Idioma | Base WER | Ajustado WER |
|---|---:|---:|
| Checo | 10,6% | 10,8% |
| Ingles | 5,0% | 5,6% |
| Polaco | 4,8% | 7,1% |
| Ucraniano | 6,5% | 7,5% |
| Hungaro | 14,9% | 14,7% |
| Aleman | 4,7% | 5,4% |

En los otros 31 idiomas de FLEURS el WER medio sube del 24,8% (base) al 64,9% (ajustado), por lo que para esos idiomas el autor recomienda el modelo base o el adaptador LoRA kinit/whisper-large-v3-turbo-sk-lora.

Comparativa de tamanos Whisper tras el ajuste (WER en el conjunto interno eslovaco):

| Modelo | Base WER | Ajustado WER |
|---|---:|---:|
| Whisper Large v3 | 16,22% | 4,98% |
| Whisper Large v3 Turbo | 18,35% | 5,46% |
| Whisper Medium | 29,19% | 6,02% |
| Whisper Small | 47,90% | 7,90% |
| Whisper Base | 76,38% | 13,64% |
| Whisper Tiny | 99,47% | 18,97% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3-4 GB para los pesos (1.550 millones de parametros a 2 bytes por parametro), mas memoria para activaciones y buffers de audio; en la practica unos 6-8 GB.
- En cuantizacion de 8 bits cabe en GPUs consumer de gama media (RTX 3060, RTX 4060); en fp16 es comodo en RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria nativa del modelo), vLLM con soporte de audio, Text Generation Inference (TGI), llama.cpp y whisper.cpp para CPU, y Ollama si se dispone de una conversion compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la duracion del audio (Whisper procesa segmentos de 30 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER eslovaco (interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kinit/whisper-large-v3-sk | ~1,55B | 30 s por segmento | 4,98% | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1,55B | 30 s por segmento | 16,22% | Apache 2.0 | Hugging Face |
| kinit/whisper-large-v3-turbo-sk-lora | ~0,8B (Turbo + LoRA) | 30 s por segmento | 6,62% | Apache 2.0 | Hugging Face |
| Whisper Medium ajustado (KInIT) | ~0,77B | 30 s por segmento | 6,02% | Apache 2.0 | Hugging Face (coleccion KInIT) |

El modelo es la opcion de mayor precision en eslovaco de la familia Whisper ajustada por KInIT, a costa de un mayor coste computacional que las variantes Medium o Turbo. Para uso multilingue amplio, el LoRA sobre Turbo es la alternativa recomendada por el propio autor.

## Limitaciones y advertencias

- Fuera de alcance los idiomas distintos del eslovaco y los seis mantenidos; en los otros 31 idiomas de FLEURS el WER medio se degrada hasta el 64,9%.
- No apto para transcripcion en tiempo real sin un troceado (chunking) adecuado del audio.
- No debe usarse en entornos criticos de seguridad sin revision humana.
- Riesgo de alucinacion inherente a Whisper en segmentos de silencio, ruido extremo o audio musical.
- Sesgos potenciales derivados del corpus de entrenamiento (predominio de habla leida, institucional y de conferencias); puede rendir peor en registros coloquiales o dialectos.
- El conjunto de evaluacion interno no es publico, lo que limita la reproducibilidad exacta de las cifras.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no representados en el entrenamiento.
- El repositorio ocupa 18,5 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/whisper-large-v3-sk
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Adaptador LoRA recomendado para multilingue: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Coleccion ASR de KInIT: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Ficha en SLAIH: https://slaih.sk/en/catalog/whisper-large-v3-sk
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Mozilla Common Voice 24.0: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- Corpus TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- FLEURS: https://huggingface.co/datasets/google/fleurs
- ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Vystadial 2013: https://www.openslr.org/6/
