# gabrione/omniasr-ctc-v2-safetensors

## Resumen

Omnilingual ASR CTC v2 es una familia de modelos de reconocimiento automático del habla (ASR) desarrollada por Meta FAIR, publicada en diciembre de 2025 como evolución de la versión v1. Esta ficha concreta corresponde a la conversión a formato safetensors realizada por el usuario gabrione, que adapta los checkpoints oficiales en `.pt` para su uso con la implementación en PyTorch puro del proyecto mynah-s2s, sin dependencias de fairseq2 ni ONNX. La familia cubre tres tamanos (300M, 1B y 3B parametros) y esta disenada para transcripcion multilingue a gran escala, con cobertura declarada de mas de 1600 idiomas.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) sobre un encoder tipo transformer, con un tokenizer nuevo de 10288 piezas que sustituye al de 9812 tokens de la v1. La innovacion principal de la v2 es la mejora del error de caracteres (CER) respecto a la version anterior y la ampliacion del vocabulario de salida, lo que permite representar mejor lenguas con ortografias complejas o poco representadas. La publicacion de los pesos en safetensors, ademas de en bf16, incluye variantes cuantizadas int8 e int4, lo que reduce drasticamente los requisitos de memoria para despliegue.

La relevancia actual del modelo radica en su enfoque "omnilingue": frente a sistemas ASR centrados en unas pocas lenguas mayoritarias, esta familia apunta a idiomas africanos, asiaticos y europeos de bajos recursos, un nicho historicamente desatendido. La licencia Apache-2.0 facilita su adopcion comercial. No obstante, conviene senalar que el repositorio de esta ficha no es el oficial de Meta, sino una conversion de terceros, y que las mediciones de WER publicadas proceden de muestras pequenas del propio autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeza CTC |
| Parametros totales | 300M, 1B y 3B (tres variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 (per-output-channel), int4 (grupos de 128, asimetrica, weight-only) |
| Idiomas soportados | mas de 1600 idiomas (declarado por el autor original) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, int8, int4); originales en `.pt` |

## Arquitectura y entrenamiento

La familia Omnilingual ASR CTC v2 sigue un diseno encoder CTC: un codificador transformer procesa la senal de audio y una cabeza de clasificacion CTC emite directamente la secuencia de tokens sin decodificador autorregresivo ni modelo de lenguaje externo. El tokenizer v2 cuenta con 10288 piezas, frente a las 9812 de la v1, y su tabla de tokens (`omni_v2_tokens.txt`) debe coincidir obligatoriamente con los pesos, ya que mezclar tablas de distintas versiones produce salidas corruptas. La entrada esperada es audio mono a 16 kHz, normalizado a media cero y varianza unitaria sobre la forma de onda antes de la inferencia, tal como hace el pipeline oficial de Meta; omitir esta normalizacion degrada gravemente el rendimiento en grabaciones de bajo volumen.

En cuanto a la cuantizacion, solo se cuantizan las capas lineales; las convoluciones y las capas de normalizacion permanecen en bf16. La variante int8 es per-output-channel y la int4 agrupa por bloques de 128 con esquema asimetrico. Los metadatos de los ficheros safetensors incluyen la configuracion del modelo. No se dispone de informacion detallada sobre el volumen de datos de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado, mas alla de la referencia a los checkpoints oficiales de Meta FAIR.

## Capacidades

- Reconocimiento automatico del habla multilingue con cobertura declarada de mas de 1600 idiomas.
- Transcripcion con decodificacion CTC greedy, sin necesidad de modelo de lenguaje externo.
- Soporte de tres tamanos para equilibrar precision y coste computacional.
- Variantes cuantizadas int8 e int4 para despliegue con memoria reducida.
- Manejo de lenguas de bajos recursos, incluyendo idiomas africanos (swahili, shona, luganda, zulu, xhosa, hausa, igbo, yoruba, amharic) y asiaticos (japones, coreano, hindi).
- Capacidad de evaluacion con WER y CER segun la escritura del idioma.
- No soporta tool calling, function calling, agentes ni vision; es un modelo exclusivamente de ASR.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y actas multilingues: el modelo puede procesar audio de participantes en distintas lenguas dentro de una misma organizacion, usando la variante 1B o 3B para maximizar precision en idiomas con WER mas alto.
- Subtitulado automatico de contenido audiovisual: la variante 300M en int8 permite generar subtitulos en tiempo casi real con un coste de memoria de 0,34 GB, adecuada para pipelines de streaming.
- Investigacion linguistica de lenguas de bajos recursos: la cobertura de idiomas africanos y asiaticos permite construir corpus transcritos donde no existen sistemas comerciales, con la variante 3B para obtener el menor WER posible.
- Atencion al cliente por voz en mercados emergentes: el despliegue de la variante 1B int4 (0,55 GB) facilita servir muchas sesiones concurrentes en hardware modesto, transcribiendo consultas en swahili, hausa o amharico.
- Archivado y busqueda de grabaciones historicas: la transcripcion por lotes con la variante 3B bf16 (6,16 GB) permite indexar grandes volumenes de audio en multiples lenguas para busqueda textual posterior.
- Accesibilidad para personas con discapacidad auditiva: la generacion de transcripciones en directo en lenguas europeas como espanol, italiano o frances, donde el modelo alcanza WER muy bajo (0,000 en espanol con 3B), resulta adecuada para aplicaciones de asistencia.
- Analisis de llamadas en centros de contacto: la cuantizacion int8 mantiene la precision de bf16 a la mitad de memoria, lo que permite procesar lotes de grabaciones en servidores con GPUs de gama media.

## Benchmarks y rendimiento

Los datos disponibles proceden de mediciones del autor de la conversion en mynah-s2s, con decodificacion CTC greedy, sin modelo de lenguaje y con puntuacion y mayusculas ignoradas. Son muestras pequenas (10 enunciados por idioma en FLEURS, 3 clips por idioma en Waxal), por lo que deben interpretarse como comparacion entre tamanos y precisiones, no como puntuaciones de benchmark formales.

FLEURS (test, WER; \* indica CER para japones y coreano):

| Idioma | 300M bf16 | 1B bf16 | 3B bf16 | 3B int4 |
|---|---|---|---|---|
| Espanol | 0,051 | 0,003 | 0,000 | 0,000 |
| Italiano | 0,075 | 0,039 | 0,013 | 0,018 |
| Ingles | 0,157 | 0,116 | 0,097 | 0,090 |
| Frances | 0,241 | 0,087 | 0,065 | 0,065 |
| Aleman | 0,239 | 0,081 | 0,097 | 0,097 |
| Portugues | 0,199 | 0,085 | 0,040 | 0,029 |
| Coreano* | 0,099 | 0,071 | 0,056 | 0,058 |
| Japones* | 0,217 | 0,151 | 0,073 | 0,069 |
| Hindi | 0,278 | 0,161 | 0,178 | 0,197 |
| Swahili | 0,249 | 0,134 | 0,116 | 0,122 |
| Yoruba | 0,504 | 0,470 | 0,459 | 0,485 |
| Luganda | 0,523 | 0,416 | 0,444 | 0,433 |

Waxal (test, WER):

| Idioma | 300M bf16 | 1B bf16 | 3B bf16 |
|---|---|---|---|
| Swahili | 0,178 | 0,144 | 0,104 |
| Shona | 0,166 | 0,104 | 0,063 |
| Luganda | 0,711 | 0,642 | 0,499 |

La cuantizacion int8 iguala a bf16 dentro del ruido estadistico a la mitad de memoria; int4 pierde algo de precision, especialmente en la variante 300M. La variante 3B es la mas precisa en la mayoria de idiomas, mientras que la 1B es la opcion ligera para muchas sesiones concurrentes.

## Requisitos de hardware

- VRAM estimada para inferencia: 300M en int4 0,19 GB, int8 0,34 GB, bf16 0,65 GB; 1B en int4 0,55 GB, int8 0,99 GB, bf16 1,95 GB; 3B en int4 1,70 GB, int8 3,12 GB, bf16 6,16 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutar la variante 300M e incluso la 1B en bf16; la 3B en bf16 requiere al menos 8 GB de VRAM, por lo que encaja en RTX 4060 Ti, RTX 4070 o superiores; para despliegue a escala se recomiendan A100 o H100.
- Cabe en GPU consumer: si, todas las variantes cuantizadas y la 3B en bf16 caben en GPUs consumer con 8 GB o mas.
- Opciones de despliegue: implementacion en PyTorch puro del proyecto mynah-s2s (`hybrid/asr/omni/`), con soporte de safetensors; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo ASR y no un LLM generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omnilingual ASR CTC v2 (esta ficha) | 300M / 1B / 3B | mas de 1600 | Apache-2.0 | safetensors, `.pt` | Conversion de terceros; cuantizaciones int8/int4 |
| Omnilingual ASR CTC v1 | 300M / 1B | no disponible | Apache-2.0 | `.pt` | Tokenizer de 9812 tokens; CER peor que v2 |
| Whisper (familia de OpenAI) | 39M a 1,55B | ~99 | MIT | varios | Referencia ASR multilingue, cobertura de idiomas mucho menor |
| MMS (Meta) | no disponible | mas de 1000 | CC-BY-NC | varios | Predecesor del enfoque omnilingue; licencia no comercial |

La comparacion con Whisper y MMS se ofrece como contexto de categoria, ya que no se han publicado resultados de benchmarks cruzados en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es una conversion de terceros (usuario gabrione), no el oficial de Meta FAIR; la responsabilidad sobre la fidelidad de los pesos recae en el autor de la conversion.
- Las mediciones de WER proceden de muestras muy pequenas (10 enunciados o 3 clips por idioma) y no constituyen benchmarks formales.
- El modelo requiere normalizacion previa de la forma de onda (media cero, varianza unitaria); omitirla degrada gravemente el rendimiento en grabaciones de bajo volumen.
- La tabla de tokens v2 (10288 piezas) debe coincidir con los pesos; mezclar con la v1 (9812) corrompe la salida.
- Riesgo de alucinacion y errores en lenguas de bajos recursos: WER superiores a 0,4 en luganda, yoruba, zulu o xhosa incluso con la variante 3B.
- No es un modelo generativo ni soporta instrucciones, tool calling ni agentes; su unico uso es la transcripcion.
- La cuantizacion int4 penaliza la precision, especialmente en la variante 300M.
- Aunque la licencia es Apache-2.0, conviene verificar los terminos de los checkpoints originales de Meta antes de un despliegue comercial a gran escala.
- No se dispone de informacion sobre sesgos demograficos o acentuales especificos del modelo.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/gabrione/omniasr-ctc-v2-safetensors
- Checkpoints oficiales v2: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-300M-v2.pt, https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt, https://dl.fbaipublicfiles.com/mms/omniASR-CTC-3B-v2.pt
- Tokenizer oficial v2: https://dl.fbaipublicfiles.com/mms/omniASR_tokenizer_written_v2.model
- Repositorio oficial de Meta FAIR: https://github.com/facebookresearch/omnilingual-asr
- Implementacion mynah-s2s: https://github.com/mynah-org/mynah-s2s
- Checkpoints v1 en Hugging Face: https://huggingface.co/facebook/omniASR-CTC-300M, https://huggingface.co/facebook/omniASR-CTC-1B
