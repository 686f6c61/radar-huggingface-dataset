# medbridge-ai/mms-1b-ewe-waxal-bibletts

## Resumen

medbridge-ai/mms-1b-ewe-waxal-bibletts es un adaptador de reconocimiento automatico del habla (ASR) para ewe, una lengua gbe hablada en Ghana y Togo. Parte del modelo base MMS-1B-all de Meta (arquitectura wav2vec2 con aproximadamente 965 millones de parametros) y se ha ajustado de forma especifica sobre datos de ewe: el corpus Nuƒo WAXAL y el conjunto BibleTTS Ewe. Lo publica la organizacion medbridge-ai y su objetivo es cubrir una lengua de bajos recursos que los sistemas ASR multilingues genericos suelen atender con una calidad muy inferior a la de idiomas mayoritarios.

El modelo resuelve el problema de la transcripcion de voz en ewe con un WER reportado del 45,19 % en crudo y del 43,61 % sin puntuacion sobre un conjunto de test fijo de 1443 enunciados, con particion explicita entre hablantes vistos y no vistos. Es relevante porque demuestra un flujo de adaptacion por idioma sobre MMS-1B y porque publica un protocolo de evaluacion reproducible con separacion estricta de hablantes, algo poco habitual en adaptadores de lenguas de bajos recursos.

Se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con una unica fecha de publicacion reciente. No es un modelo de proposito general: es un adaptador ASR monoidioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (adaptador de idioma sobre MMS-1B-all) |
| Parametros totales | 964.719.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ewe (codigo `ee`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Pipeline | automatic-speech-recognition |
| Dataset de ajuste | medbridge-ai/Nufo (WAXAL) + BibleTTS Ewe |
| Metricas declaradas | WER, CER |

## Arquitectura y entrenamiento

El modelo es un adaptador de idioma sobre MMS-1B-all, el sistema masivo de ASR multilingue de Meta basado en wav2vec2. En esta familia, el codificador convolucional y el transformer comparten pesos entre idiomas y cada lengua dispone de parametros de adaptacion propios (adaptadores y capa de salida especifica), de modo que el ajuste se concentra en un subconjunto reducido de pesos en lugar de reentrenar el modelo completo. El total de parametros del checkpoint es de 964.719.031, coherente con el tamano del modelo base MMS-1B.

El ajuste se realizo sobre dos fuentes: el corpus Nuƒo WAXAL, que da nombre al benchmark, y BibleTTS Ewe, un corpus de audio de lectura biblica. La model card no detalla el numero de horas de audio, la composicion exacta del dataset, la funcion de perdida, la tasa de aprendizaje ni si hubo aumento de datos o especificacion temporal (specaugment). Tampoco se documenta si se aplicaron tecnicas de decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia. La evaluacion se hizo sobre un conjunto de test fijo de 1443 enunciados del split `test_full` de WAXAL, dividido en `test_seen` (37 hablantes vistos) y `test_unseen` (18 hablantes estrictamente disjuntos).

## Capacidades

- Transcripcion de voz a texto en ewe a partir de audio en formato waveform.
- Reconocimiento de habla continua con salida de texto sin puntuacion (el WER sin puntuacion es la metrica principal reportada).
- Evaluacion con separacion de hablantes vistos y no vistos, lo que permite medir generalizacion a voces nuevas.
- Calculo de metricas WER y CER declaradas por el autor.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento, vision, audio de entrada mas alla del propio ASR ni capacidades multimodales adicionales.
- Capacidad multilingue limitada al ewe; el modelo base MMS-1B-all es multilingue, pero este checkpoint esta adaptado a un unico idioma.

## Casos de uso

- Transcripcion de reuniones y entrevistas en ewe: el modelo convierte audio de conversaciones en texto plano utilizable para actas o busqueda posterior, al estar especializado en la lengua y no depender de un ASR multilingue generico.
- Subtitulado de contenido audiovisual en ewe: integrado en un pipeline que segmenta el audio en fragmentos y aplica el modelo a cada uno, permite generar subtitulos para videos divulgativos o educativos en esta lengua.
- Digitalizacion de archivos de audio de radiodifusion en ewe: el modelo puede procesar grabaciones historicas o de archivo para hacerlas buscables, con la advertencia de que el WER del 45 % exige revision humana.
- Investigacion linguistica y corpus orales: la salida alineada con audio facilita la anotacion de corpus de ewe para estudios foneticos o lexicograficos, especialmente por la particion de evaluacion por hablantes que permite medir variabilidad entre voces.
- Evaluacion comparativa de ASR para lenguas de bajos recursos: sirve como linea base reproducible sobre el split `test_full` de WAXAL con separacion seen/unseen, util para comparar futuros adaptadores de ewe.
- Accesibilidad para hablantes de ewe: transcripcion de voz a texto para personas con dificultades auditivas o para generar notas a partir de dictado, siempre con supervision por la tasa de error.
- Prototipado de asistentes de voz en ewe: el modelo puede actuar como modulo ASR dentro de un sistema de dialogo, aunque la calidad actual limita su uso a entornos controlados o con postprocesado.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la informacion disponible son los siguientes:

| Metrica | Valor |
|---|---|
| WER en crudo (`test_full`, 1443 enunciados) | 45,19 % |
| WER sin puntuacion | 43,61 % |
| Particion de evaluacion | `test_seen` (37 hablantes) y `test_unseen` (18 hablantes) |

No se han publicado resultados desglosados por particion (seen frente a unseen), ni CER, ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 3,9 GB solo para pesos, mas memoria de activaciones y buffers de audio; en la practica conviene reservar al menos 6-8 GB.
- En fp16/bf16: aproximadamente 2 GB para pesos, con margen adicional para el procesamiento de audio.
- GPU recomendadas: A100, H100 o L4 para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; en GPUs con 4-6 GB puede requerir cuantizacion o procesamiento por lotes pequeno.
- Opciones de despliegue: al ser un modelo wav2vec2, es compatible con Hugging Face Transformers y con servidores de inferencia como TGI o vLLM (soporte de wav2vec2 variable segun version); no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medbridge-ai/mms-1b-ewe-waxal-bibletts | 964,7 M | audio, ventana no especificada | ewe | no disponible | Hugging Face |
| MMS-1B-all (Meta) | ~1 B | audio, ventana no especificada | multilingue (incluye ewe) | CC-BY-NC 4.0 (segun publicacion original) | Hugging Face |
| Whisper large-v3 (OpenAI) | 1,55 B | audio de 30 s | multilingue (ewe con cobertura limitada) | MIT (pesos) | Hugging Face, OpenAI |

La comparacion con MMS-1B-all es directa porque este checkpoint deriva de el; el ajuste especifico deberia mejorar el rendimiento en ewe frente al modelo base, aunque no se aportan cifras comparativas. Frente a Whisper large-v3, la diferencia principal es el enfoque monoidioma y el protocolo de evaluacion por hablantes; no hay datos publicados que permitan comparar WER entre ambos en la informacion disponible.

## Limitaciones y advertencias

- WER elevado (45,19 % en crudo): la transcripcion requiere revision humana para cualquier uso sensible.
- El modelo solo cubre ewe; no es utilizable para otras lenguas sin un adaptador adicional.
- No se documenta la licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de desplegarlo en produccion.
- El ajuste combina WAXAL y BibleTTS Ewe, un corpus de lectura biblica; el dominio y el estilo pueden sesgar el rendimiento hacia habla leida o formal y degradarse en habla espontanea o con ruido.
- Riesgo de alucinacion en ASR: en segmentos de silencio, ruido o audio de baja calidad el modelo puede generar texto inexistente; se recomienda umbral de confianza y deteccion de actividad vocal.
- No se publican resultados desglosados seen/unseen ni CER, lo que limita la evaluacion de la generalizacion real a hablantes nuevos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validacion externa conocida.
- No se documentan pesos cuantizados ni formatos alternativos, lo que restringe las opciones de despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/mms-1b-ewe-waxal-bibletts
- Dataset de benchmark: https://huggingface.co/datasets/medbridge-ai/Nufo
- Modelo base MMS-1B-all: no disponible en la informacion proporcionada
- Paper de MMS (Massively Multilingual Speech): no disponible en la informacion proporcionada
- Repositorio de BibleTTS: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
