# kinit/whisper-large-v3-turbo-sk

## Resumen

kinit/whisper-large-v3-turbo-sk es un ajuste fino (fine-tuning completo) del modelo openai/whisper-large-v3-turbo para reconocimiento automatico del habla (ASR) en eslovaco. Lo desarrolla el equipo KInIT (Kempelen Institute of Intelligent Technologies), un centro de investigacion eslovaco especializado en IA y procesamiento del lenguaje. El modelo parte de la arquitectura encoder-decoder de Whisper con 4 capas de decoder y aproximadamente 809 millones de parametros, y se ha entrenado sobre un corpus interno curado de habla eslovaca que combina datasets publicos con grabaciones propias.

El problema que resuelve es la baja precision del Whisper original en eslovaco: el modelo base obtiene un WER del 29,23% en Common Voice 24.0, mientras que este ajuste lo reduce al 9,21%, una mejora del 68%. En el conjunto interno de evaluacion de KInIT, el WER pasa del 18,35% al 5,46% (70% de reduccion). Ademas, se ha entrenado deliberadamente con una pequena proporcion de checo, ingles, polaco, ucraniano, hungaro y aleman para mantener la precision en esos idiomas cerca de la del modelo base.

El modelo es relevante para la comunidad porque demuestra que un ajuste fino completo sobre un modelo turbo de ~809M parametros puede alcanzar precision casi equivalente al Whisper Large v3 completo (5,46% vs 4,98% de WER en el conjunto interno) con un coste computacional mucho menor, y porque se distribuye con licencia MIT, lo que permite uso comercial sin restricciones. Esta incluido en el catalogo SLAIH de recursos NLP eslovacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), 4 capas de decoder |
| Parametros totales | ~809 millones (808.878.080 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por defecto en Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Eslovaco (principal); checo, ingles, polaco, ucraniano, hungaro y aleman (secundarios, con precision cercana al base) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Whisper: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto. La variante "turbo" de Whisper Large v3 reduce el numero de capas del decoder a 4 (frente a las 32 del Large v3 completo), lo que disminuye drasticamente el coste de inferencia manteniendo una calidad cercana. El ajuste fino fue completo (no LoRA), sobre todos los parametros del modelo.

El entrenamiento se realizo sobre un corpus interno curado de habla eslovaca compilado en KInIT, que combina SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leida, Mozilla Common Voice 24.0, el corpus TEDxSK y JumpSK, FLEURS (solo eslovaco) y grabaciones internas de KInIT. Las grabaciones con datos personales se anonimizaron antes de su uso y las muestras se filtraron por calidad mediante un umbral basado en CER validado contra varios modelos ASR. Durante el entrenamiento, el 75% de los batches se aumentaron en tiempo real con ruido de fondo sintetico para mejorar la robustez en condiciones de grabacion reales. Ademas, se mezclaron datos de habla publica con transcripciones humanas en checo, ingles, polaco, ucraniano, hungaro y aleman (datos de "replay") para preservar la precision en esos idiomas. No se menciona el uso de RLHF ni DPO; se trata de un ajuste fino supervisado clasico sobre ASR.

## Capacidades

- Reconocimiento automatico del habla (ASR) en eslovaco con alta precision, incluyendo condiciones de ruido gracias al aumento de datos.
- Transcripcion de audio en checo, ingles, polaco, ucraniano, hungaro y aleman con precision cercana a la del modelo base (dentro de 3 puntos de WER).
- Deteccion automatica de idioma (los resultados con deteccion automatica son practicamente identicos, dentro de 0,2 puntos).
- Generacion de transcripciones con puntuacion y mayusculas (capacidad heredada de Whisper).
- No se menciona soporte de tool calling ni function calling (no es un modelo de lenguaje general, sino un modelo ASR).
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se mencionan capacidades de vision ni audio mas alla del propio ASR.
- No se menciona modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y sesiones de consejos municipales: el modelo se ha entrenado especificamente con grabaciones de sesiones de consejos municipales, por lo que es adecuado para transcribir actas y debates con vocabulario administrativo y condiciones acusticas variables.
- Subtitulado automatico de contenido audiovisual en eslovaco: la baja tasa de error (9,21% WER en Common Voice) permite generar subtitulos utilizables con revision humana minima en plataformas de video, television o cursos online.
- Atencion al cliente y centros de llamadas: la robustez frente a ruido (75% de batches con ruido sintetico) y el WER del 5,46% en el conjunto interno lo hacen apto para transcribir llamadas y alimentar sistemas de analitica de voz o busqueda de texto completo.
- Documentacion clinica y legal dictada: para dictado de informes en eslovaco, el modelo ofrece una precision que reduce el esfuerzo de correccion posterior, aunque requiere revision humana por ser un dominio sensible.
- Investigacion en NLP eslovaco: sirve como componente ASR en pipelines de investigacion, generacion de corpus y evaluacion de sistemas de comprension del habla, con licencia MIT que facilita su uso academico y comercial.
- Accesibilidad: generacion de transcripciones en tiempo casi real (con chunking adecuado) para personas con discapacidad auditiva en eventos, clases o retransmisiones en eslovaco.
- Procesamiento de audio multilingue en Europa Central: al mantener precision en checo, polaco, ucraniano, hungaro y aleman, puede usarse en entornos con mezcla de estos idiomas sin cambiar de modelo, aunque con degradacion controlada.

## Benchmarks y rendimiento

Resultados de WER y CER (menor es mejor) en eslovaco, antes y despues del ajuste fino:

| Modelo | CV24 WER | CV24 CER | Interno WER | Interno CER |
|---|---:|---:|---:|---:|
| kinit/whisper-large-v3-turbo-sk | 9,21% | 2,37% | 5,46% | 2,66% |
| openai/whisper-large-v3-turbo | 29,23% | 9,41% | 18,35% | 9,11% |

WER en FLEURS test para otros idiomas (sin datos de entrenamiento de FLEURS en esos idiomas):

| Idioma | Base WER | Ajustado WER |
|---|---:|---:|
| Checo | 11,9% | 12,2% |
| Ingles | 5,3% | 6,4% |
| Polaco | 6,4% | 9,2% |
| Ucraniano | 7,6% | 10,2% |
| Hungaro | 16,8% | 16,9% |
| Aleman | 5,0% | 6,5% |

Comparativa de tamanos Whisper en el conjunto interno eslovaco (WER):

| Modelo | Base WER | Ajustado WER |
|---|---:|---:|
| Whisper Large v3 | 16,22% | 4,98% |
| Whisper Large v3 Turbo | 18,35% | 5,46% |
| Whisper Medium | 29,19% | 6,02% |
| Whisper Small | 47,90% | 7,90% |
| Whisper Base | 76,38% | 13,64% |
| Whisper Tiny | 99,47% | 18,97% |

En los 31 idiomas FLEURS restantes, el WER medio empeora del 17,5% (base) al 79,5% (ajustado), por lo que para esos idiomas se recomienda el modelo base o el adaptador LoRA kinit/whisper-large-v3-turbo-sk-lora.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~809M parametros, en precision fp16 requiere aproximadamente 1,6 GB de VRAM para los pesos, mas memoria para activaciones y buffers de audio; en cuantizacion de 8 bits o 4 bits el consumo se reduce a menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 (12 GB), RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria pueden ejecutarlo. Para produccion con alto throughput se recomiendan A100, H100 o L4.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM, y en CPU con cuantizacion adecuada.
- Opciones de despliegue: transformers (libreria nativa), vLLM (soporte ASR limitado, verificar), llama.cpp (soporte Whisper), Ollama (soporte Whisper), TGI (soporte ASR segun version), faster-whisper (compatible con pesos convertidos), endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura turbo (4 capas de decoder) reduce la latencia frente al Large v3 completo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER eslovaco (interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kinit/whisper-large-v3-turbo-sk | ~809M | 30 s por ventana | 5,46% | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | ~809M | 30 s por ventana | 18,35% | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1.550M | 30 s por ventana | 16,22% (base) / 4,98% (ajustado KInIT) | MIT | Hugging Face |
| kinit/whisper-large-v3-turbo-sk-lora | ~809M + LoRA | 30 s por ventana | 6,62% | MIT | Hugging Face |

La comparativa con otros modelos ASR eslovacos (por ejemplo, los ajustes de NVIDIA NeMo Canary o Parakeet de la coleccion KInIT) no se detalla en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado para eslovaco; en los 31 idiomas FLEURS restantes el WER medio se degrada del 17,5% al 79,5%, por lo que no debe usarse para esos idiomas sin el adaptador LoRA o el modelo base.
- En los seis idiomas secundarios (checo, ingles, polaco, ucraniano, hungaro, aleman) la precision es cercana pero no igual al base: el polaco y el ucraniano empeoran 2,8 y 2,6 puntos de WER respectivamente.
- Riesgo de alucinacion en transcripciones: como todo modelo Whisper, puede generar texto no presente en el audio en segmentos con silencio, ruido extremo o audio musical; se recomienda validacion y umbrales de confianza.
- No apto para streaming en tiempo real sin chunking adecuado, segun la propia model card.
- No debe usarse para transcripcion en entornos de seguridad critica sin revision humana.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; el corpus incluye grabaciones anonimizadas, pero pueden persistir sesgos de dominio, acento o genero no cuantificados.
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda citar el modelo y revisar las licencias de los datasets de entrenamiento subyacentes (algunos como Common Voice o FLEURS tienen condiciones propias).
- El conjunto de evaluacion interno no es publico, lo que limita la reproducibilidad externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Adaptador LoRA: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Coleccion ASR de KInIT: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Catalogo SLAIH: https://slaih.sk/en/catalog/whisper-large-v3-turbo-sk
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Mozilla Common Voice 24.0: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- Corpus TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- FLEURS: https://huggingface.co/datasets/google/fleurs
- ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Common Voice 27.0: https://mozilladatacollective.com/datasets/cmu5wz04e00eenq07xy4d6rhz
- Vystadial 2013: https://www.openslr.org/6/
- Equipo KInIT en Hugging Face: https://huggingface.co/kinit
