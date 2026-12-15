# abdullah090809/whisper-small-urdu-fyp-v5

## Resumen

`whisper-small-urdu-fyp-v5` es un ajuste fino de `openai/whisper-small` orientado a reconocimiento automatico del habla (ASR) en urdu, con enfasis en el fenomeno de code-switching entre urdu y prestamos lexicos del ingles hablado. Lo desarrolla el usuario `abdullah090809` como proyecto de fin de carrera (FYP) y se distribuye bajo licencia Apache 2.0. El modelo parte de la version `whisper-small-urdu-fyp-v4` (warm start) y aplica destilacion de logits por divergencia KL con conciencia de fuente desde un modelo profesor de mayor tamano, `whisper-medium-urdu-fyp-v4`, sobre datos estandar de urdu combinados con el conjunto US-CS de `ASLP-lab/UrduSpeech`.

El modelo cuenta con 241.734.912 parametros (aproximadamente 242 millones), hereda la arquitectura encoder-decoder de Whisper y una ventana de contexto de audio de 30 segundos, y se publica en formato safetensors con un tamano de repositorio de 1,0 GB. Su relevancia radica en que aborda un problema poco cubierto por los modelos ASR multilingues genericos: la transcripcion fiable de habla urdu que incorpora palabras en ingles, un patron habitual en contextos urbanos y profesionales de Pakistan. Frente a las versiones previas del mismo autor, reduce el error en el banco especifico de code-switching de 34,48 % a 21,61 % de WER normalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana estandar de Whisper; no disponible el numero de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper en su variante small: un encoder de audio que procesa espectrogramas log-Mel de 30 segundos y un decoder autorregresivo de texto, con 241,7 millones de parametros en total. El ajuste fino se realizo mediante destilacion de logits con divergencia KL y conciencia de fuente, tomando como profesor el modelo `abdullah090809/whisper-medium-urdu-fyp-v4` y como inicializacion los pesos de `abdullah090809/whisper-small-urdu-fyp-v4`. El conjunto de entrenamiento combina urdu estandar con el subconjunto US-CS de `ASLP-lab/UrduSpeech`, centrado en prestamos lexicos del ingles escritos en alfabeto urdu (code-switching).

La ejecucion seleccionada se denomina `V5_small_distill_s2_polish` y se eligio por su rendimiento en validacion. La decodificacion recomendada por el autor es `beam5_lp085_nr6`, es decir, busqueda por haz con 5 hipotesis, `length_penalty=0,85` y `no_repeat_ngram_size=6`, fijando `language=ur` y `task=transcribe`. No se documentan en la informacion disponible el numero total de tokens de audio de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en urdu a partir de audio de hasta 30 segundos por ventana.
- Transcripcion de habla con code-switching urdu-ingles, manteniendo los prestamos lexicos en alfabeto urdu (el modelo no emite tokens en alfabeto latino: `Latin_Pred_pct` es 0,0 % en todos los modelos comparados).
- Decodificacion configurable por haz (`beam5_lp085_nr6`) con control de repeticiones mediante `no_repeat_ngram_size`.
- Destilacion de conocimiento desde un modelo profesor de mayor tamano para mejorar la precision en dominios con code-switching.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y llamadas en urdu con terminologia tecnica en ingles: el modelo esta ajustado especificamente sobre prestamos lexicos del ingles, por lo que reduce los errores en palabras como nombres de herramientas o conceptos profesionales que un Whisper generico tenderia a omitir o deformar.
- Subtitulado de contenido audiovisual pakistani: con ventanas de 30 segundos y decodificacion por haz, encaja en pipelines de generacion de subtitulos para videos en urdu con mezcla de ingles.
- Atencion al cliente en centros de contacto: transcripcion de grabaciones de soporte donde el cliente alterna urdu e ingles, con un WER normalizado de 21,61 % en el banco especifico de code-switching.
- Documentacion clinica o legal dictada: transcripcion de notas de voz en urdu con terminos medicos o juridicos en ingles, aprovechando la mejora del 27,84 % de error en prestamos lexicos frente al 67,85 % de la version v3d.
- Investigacion en ASR multilingue: el modelo sirve como linea base reproducible (con benchmarks publicados en la model card) para estudiar destilacion de logits en tareas de code-switching.
- Sistemas de accesibilidad y voz a texto en dispositivos: al ser un modelo small de 242 millones de parametros, es viable en entornos con recursos limitados para dictado en urdu.
- Evaluacion comparativa de tecnicas de destilacion: la serie v3d, v4 y v5 del mismo autor permite medir el impacto de la destilacion desde un modelo medium sobre un small.

## Benchmarks y rendimiento

Resultados de WER normalizado (%) publicados en la model card:

| Modelo | common_voice | fleurs | urduspeech | csalt_voice | urduspeech_cs_bench | Std-3 Mean | CS-2 Mean | All-5 Mean |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Small v3d | 19,87 | 19,48 | 19,12 | 16,60 | 34,48 | 19,49 | 25,54 | 21,91 |
| Small v4 CS | 19,47 | 19,91 | 18,03 | 16,06 | 23,28 | 19,13 | 19,67 | 19,35 |
| Small v5 Distill CS (greedy_nr6) | 19,50 | 19,20 | 17,98 | 16,12 | 22,64 | 18,89 | 19,38 | 19,09 |
| Small v5 Distill CS (beam5_lp085_nr6) | 18,53 | 18,62 | 17,11 | 15,36 | 21,61 | 18,09 | 18,48 | 18,25 |

Rendimiento en prestamos lexicos del ingles hablado (`urduspeech_cs_bench_test`):

| Modelo | WER_norm_pct | CER_norm_pct | English_Tokens | Missed | Loanword_Err_pct | Latin_Pred_pct |
|---|---:|---:|---:|---:|---:|---:|
| Small v3d | 34,48 | 18,9 | 15068 | 10224 | 67,85 | 0,0 |
| Small v4 CS | 23,28 | 12,35 | 15068 | 4727 | 31,37 | 0,0 |
| Small v5 Distill CS (greedy_nr6) | 22,64 | 12,08 | 15068 | 4363 | 28,96 | 0,0 |
| Small v5 Distill CS (beam5_lp085_nr6) | 21,61 | 11,5 | 15068 | 4195 | 27,84 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos, mas el overhead de activaciones y del espectrograma de 30 segundos; en la practica, entre 2 y 3 GB.
- En fp16/bf16, los pesos ocupan unos 0,5 GB; el consumo total de VRAM suele situarse por debajo de 2 GB.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers de Hugging Face, faster-whisper, whisper.cpp, vLLM (soporte ASR segun version) y servidores compatibles con la API de OpenAI para Whisper. No se documentan en la informacion disponible despliegues especificos con Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en code-switching (urduspeech_cs_bench) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| whisper-small-urdu-fyp-v5 | 241,7 M | 30 s | 21,61 % | apache-2.0 | Hugging Face |
| whisper-small-urdu-fyp-v4 | no disponible (misma base small) | 30 s | 23,28 % | apache-2.0 | Hugging Face |
| whisper-small-urdu-fyp-v3d | no disponible (misma base small) | 30 s | 34,48 % | apache-2.0 | Hugging Face |
| openai/whisper-small (base) | 244 M | 30 s | no disponible en la informacion | apache-2.0 (MIT en el repositorio original) | Hugging Face |

La comparativa se limita a la serie del mismo autor, ya que la informacion proporcionada no incluye resultados de modelos alternativos de terceros sobre los mismos bancos. El modelo v5 mejora a v4 y v3d en todos los bancos evaluados, con una reduccion de 1,67 puntos porcentuales de WER en `urduspeech_cs_bench` respecto a v4 y de 12,87 puntos respecto a v3d.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado para urdu; no se garantiza su comportamiento en otros idiomas ni en mezclas distintas de urdu-ingles.
- No emite tokens en alfabeto latino (`Latin_Pred_pct` = 0,0 %), por lo que los prestamos del ingles se transcriben en alfabeto urdu; esto puede no ser deseable si el consumidor espera texto en latin.
- El error en prestamos lexicos del ingles sigue siendo alto: 27,84 % de `Loanword_Err_pct` y 4.195 de 15.068 tokens ingleses omitidos en el banco de prueba.
- El WER global en `urduspeech_cs_bench` es de 21,61 %, y en los bancos estandar de urdu oscila entre 15,36 % y 18,62 %, lo que implica una tasa de error no despreciable para produccion sin revision humana.
- El modelo tiene solo 20 descargas y 0 likes en el momento de la consulta, y procede de un proyecto de fin de carrera sin validacion independiente conocida.
- No se documentan sesgos especificos, pero al entrenarse sobre datasets de urdu de origen academico y de Common Voice, puede reflejar los sesgos de acento, genero y registro de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/whisper-small` tiene su propia licencia (MIT en el repositorio original de OpenAI); conviene verificar la compatibilidad en el despliegue.
- La decodificacion recomendada (`beam5_lp085_nr6`) es especifica del autor; usar configuraciones por defecto puede degradar el rendimiento respecto a los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v5
- Modelo base: https://huggingface.co/openai/whisper-small
- Version previa v4: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v4
- Modelo profesor: https://huggingface.co/abdullah090809/whisper-medium-urdu-fyp-v4
- Dataset citado: `ASLP-lab/UrduSpeech` (no se proporciona URL en la informacion disponible)
