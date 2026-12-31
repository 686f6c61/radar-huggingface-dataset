# folabs/cohere-transcribe-2.0-meetings

## Resumen

folabs/cohere-transcribe-2.0-meetings es un ajuste fino (fine-tune) de CohereLabs/cohere-transcribe-2.0, un modelo de reconocimiento automatico del habla (ASR) de arquitectura Cohere ASR v2, desarrollado por el usuario folabs. Su proposito es la transcripcion de reuniones con locucion solapada: a diferencia de un ASR convencional, que cuando dos personas hablan a la vez solo transcribe una voz, este modelo recibe una senal de diarizacion (cuatro marcas por cada 80 ms de audio: nadie habla, solo esa persona, solo los demas, esa persona y los demas a la vez) y escribe unicamente las palabras de la persona indicada, incluso mientras otros hablan.

El modelo cuenta con 2.147.384.199 parametros (aproximadamente 2,15 mil millones), un repositorio de 4,3 GB en precisión bf16 y soporte para 14 idiomas. La senal de marcas se inyecta mediante dos tensores nuevos (`follower.scale` y `follower.shift`, de forma 8 x 4 x 1.280) que modulan los estados ocultos antes de los ocho primeros bloques del codificador.

Es relevante ahora porque aborda un problema abierto en ASR de reunion: la perdida de palabras cuando varios participantes hablan simultaneamente. Segun la model card, frente al modelo base con reparto posterior de palabras reduce la tasa de error de 18,4 a 10,5 en 16 reuniones de equipo y de 27,8 a 12,0 en 40 reuniones de oficina. **Advertencia importante: los pesos no estan publicados** (licencia "not-released", pendiente de revision legal de las grabaciones de entrenamiento) y las descargas registradas en el Hub son 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer de codificador-decodificador para reconocimiento del habla) con condicionamiento de diarizacion inyectado en los ocho primeros bloques del codificador |
| Parametros totales | 2.147.384.199 (aproximadamente 2,15 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en el repositorio; la model card menciona evaluaciones del motor en INT8 sobre NVIDIA L4, sin detallar el conjunto de cuantizaciones soportadas |
| Idiomas soportados | 14: aleman, arabe, chino, coreano, espanol, frances, griego, ingles, italiano, japones, neerlandes, polaco, portugues y vietnamita |
| Licencia | "other" / not-released en el ajuste fino; modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (4,3 GB, bf16) junto con config.json, processor_config.json, generation_config.json y tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0 (Apache 2.0) y mantiene practicamente intacta su arquitectura: la model card indica que todos los tensores conservan los nombres y formas del original salvo dos nuevos, `follower.scale` y `follower.shift`, con forma 8 x 4 x 1.280. Antes de cada uno de los ocho primeros bloques del codificador, los estados `h` se transforman segun `h * (1 + marks @ scale) + marks @ shift`, donde `marks` son las cuatro marcas por cada 80 ms de audio que llegan desde un segundo modelo de diarizacion (en la orden de ejemplo se usa nvidia/Nemotron-3-Diarization). No se requiere ninguna muestra de voz del hablante.

El ajuste se realizo sobre grabaciones humanas (la model card no publica el numero de horas ni la composicion exacta del dataset) y fue entrenado principalmente en ingles. El proceso de inferencia transcribe la grabacion una vez por cada persona y compone las salidas en el orden cronologico. No se documenta en la informacion disponible el uso de RLHF, DPO ni una longitud de contexto concreta.

## Capacidades

- Reconocimiento automatico del habla con transcripcion condicionada por hablante: transcribe solo la voz seleccionada e ignora a los demas.
- Manejo de locucion solapada: estado explicitado por las cuatro marcas por cada 80 ms (nadie habla, solo esa persona, solo los demas, ambos a la vez).
- Integracion con diarizacion externa (nvidia/Nemotron-3-Diarization en el ejemplo de uso) sin necesidad de enrolamiento de voz.
- Transcripcion multilingue: entrenado en ingles y con mejora reportada en los 14 idiomas soportados.
- Generacion de texto transcrito en orden cronologico al combinar las transcripciones por hablante.
- No hay informacion disponible sobre tool calling, function calling, modo thinking, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones de equipo con hablantes que se solapan: en grabaciones con un microfono por participante reduce la tasa de error de 18,4 a 10,5 frente al modelo base con reparto a posteriori, segun la model card.
- Actas de reuniones de oficina: en 40 reuniones de oficina con auricular pasa de 27,8 a 12,0, y con un unico microfono sobre la mesa de 31,1 a 16,0; permite generar actas atribuidas por participante sin diarizacion manual.
- Analisis de entrevistas y grupos focales: al dirigir la transcripcion a un hablante concreto mediante las marcas de diarizacion, se pueden extraer por separado las intervenciones de entrevistador y entrevistado incluso cuando se interrumpen.
- Generacion de subtitulos fuera de linea con identificacion de hablante: el modelo no esta pensado para subtitulado en directo, pero es adecuado para procesar grabaciones subidas y anotar quien dice cada fragmento.
- Documentacion de reuniones tecnicas o de soporte: en reuniones de oficina con bastante solapamiento, la reduccion de palabras perdidas (de 18,8 a 4,1 en 100 palabras en los 96 ficheros medidos) es util cuando perder intervenciones es costoso.
- Investigacion sobre ASR con locucion solapada: la inyeccion de marcas por bloques del codificador (`follower.scale` y `follower.shift`) sirve como referencia reproducible en el motor sr-stt (version del 27 de diciembre de 2026 o posterior).
- Evaluacion interna de motor ASR multilingue: el ajuste mejora 1,65 palabras erroneas menos por cada 100 en 544 conversaciones sinteticas sobre los 14 idiomas, lo que permite usar un unico checkpoint para reuniones multilingues.

## Benchmarks y rendimiento

La model card reporta tasa de error en porcentaje de palabras erroneas, ausentes o atribuidas a la persona equivocada (menos es mejor), medida en su servidor sobre una NVIDIA L4 en INT8:

| Conjunto de evaluacion | Transcribe 2.0 con reparto posterior | Esta version |
|---|---|---|
| 16 reuniones de equipo, un auricular por persona | 18,4 | 10,5 |
| 40 reuniones de oficina, un auricular por persona | 27,8 | 12,0 |
| Las mismas 40 con un microfono sobre la mesa | 31,1 | 16,0 |
| Palabras ausentes, en los 96 ficheros | 18,8 | 4,1 |

Datos adicionales publicados en la model card:
- Mejor resultado en 185 de 186 grabaciones; en la restante, aproximadamente igual.
- Mejora de 1,65 palabras erroneas menos por cada 100 en 544 conversaciones sinteticas sobre los 14 idiomas.
- Variacion entre dos ejecuciones sobre las mismas reuniones de hasta 0,2 puntos.

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, dado que el modelo es de reconocimiento del habla.

## Requisitos de hardware

- Peso del checkpoint: 4,3 GB en safetensors bf16, equivalente a unos 2,15 mil millones de parametros.
- VRAM estimada: aproximadamente 5-6 GB en bf16 contando pesos y buffers de activacion en inferencia por lotes cortos; en INT8 baja a unos 2,5-3 GB. Es una estimacion, no un dato publicado.
- GPU recomendadas: la model card solo documenta evaluacion sobre NVIDIA L4 en INT8; por tamano del checkpoint tambien cabe en RTX 4090, RTX 3090, A100 y H100.
- GPU de consumo: cabe en cualquier GPU de gama alta con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti 8 GB, RTX 4070, RTX 4090) en bf16, y en tarjetas de 6 GB o mas en INT8.
- Motor de despliegue: requiere el motor sr-stt propio de folabs, version del 27 de diciembre de 2026 o posterior, con la opcion de seguir un modelo de diarizacion externo (`--speakers nvidia/Nemotron-3-Diarization`). No hay informacion de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folabs/cohere-transcribe-2.0-meetings | 2,15 mil millones | no disponible | 10,5-16,0 % de error en reuniones subsanando solapamiento | not-released | No publicado; revision legal pendiente |
| CohereLabs/cohere-transcribe-2.0 | no disponible en la informacion | no disponible | 18,4-31,1 % en las mismas pruebas con reparto posterior | Apache 2.0 | Publico en Hugging Face |
| nvidia/Nemotron-3-Diarization | no disponible | no disponible | Modelo auxiliar de diarizacion; no es un ASR | no disponible | Publico en Hugging Face |
| Otros modelos ASR para reuniones | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos **no estan publicados** por una restriccion legal: su autora requiere una revision de licencias de las grabaciones de entrenamiento. El codigo de ejemplo lo etiqueta como "Private. Not released.".
- Licencia heredada del modelo base: Apache 2.0, pero el ajuste fino usa una licencia "other" que no permite su uso hasta que se publique.
- Solo esta indicado para grabaciones con hablantes que hablan a la vez. Para audio sin solapamiento, la model card reconoce que los pesos originales son iguales o ligeramente mejores y su servidor sigue usando el original.
- En reuniones de equipo inserta una coma antes de algunas frases nuevas (por ejemplo "Right, okay, Um"), aproximadamente 25 veces cada 1.000 palabras.
- No se ha podido evaluar en podcasts porque sus transcripciones de referencia carecen de etiquetas de hablante.
- Disenado para grabaciones subidas; no contempla subtitulado en directo.
- El ajuste fue entrenado principalmente en ingles; la mejora en los otros 13 idiomas se justifica con 1,65 palabras menos de error por cada 100 en conversaciones sinteticas, no en grabaciones reales.
- La variacion entre ejecuciones es de hasta 0,2 puntos, relevante si se comparan resultados muy proximos.
- Depende de un motor propietario (sr-stt) y de un modelo de diarizacion externo; la calidad de la diarizacion afecta directamente a la transcripcion.
- Requiere transcripcion por hablante: el coste de inferencia crece linealmente con el numero de participantes.

## Enlaces

- [Hugging Face: folabs/cohere-transcribe-2.0-meetings](https://huggingface.co/folabs/cohere-transcribe-2.0-meetings)
- [Modelo base: CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Modelo de diarizacion: nvidia/Nemotron-3-Diarization](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- [Condiciones del ajuste fino (licencia not-released)](https://huggingface.co/folabs/cohere-transcribe-2.0-meetings)
- [Licencia Apache 2.0 del modelo base](https://www.apache.org/licenses/LICENSE-2.0)
