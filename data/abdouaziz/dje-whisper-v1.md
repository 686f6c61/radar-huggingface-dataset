# abdouaziz/dje-whisper-v1

## Resumen

dje-whisper-v1 es un modelo de reconocimiento automatico del habla (ASR) obtenido mediante fine-tuning de openai/whisper-small, publicado por el usuario abdouaziz en Hugging Face. Emplea la arquitectura encoder-decoder transformer propia de la familia Whisper de OpenAI, con 241.734.912 parametros totales, y se distribuye bajo licencia Apache 2.0 en formato safetensors para su uso con la libreria transformers.

El modelo resuelve la tarea de transcripcion de audio a texto y esta orientado, por el nombre del identificador ("dje"), a un dominio linguistico concreto, presumiblemente alguna variedad del dialecto zarma-djerma o una lengua asociada, aunque el autor no documenta explicitamente los idiomas soportados. El unico dato de rendimiento declarado es un WER de 0,1259 y una perdida de validacion de 0,1908 sobre un conjunto de evaluacion no especificado.

Su relevancia es limitada y de nicho: se trata de un fine-tuning ligero (2000 pasos, 2 epocas) de un modelo base pequeno, con solo 59 descargas y sin likes en el momento de la consulta. Resulta util como referencia para experimentos de adaptacion de Whisper a lenguas de bajos recursos, pero no constituye un modelo de proposito general ni cuenta con documentacion suficiente para evaluar su calidad de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para ASR que procesa espectrogramas Mel de audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. El fine-tuning se realizo con el Trainer de transformers (version 4.46.3, PyTorch 2.4.0+cu121, Datasets 3.6.0), con learning rate de 5e-6, batch size de 32, optimizador AdamW, scheduler lineal con 200 pasos de warmup, 2000 pasos de entrenamiento (aproximadamente 2 epocas) y precision mixta nativa (AMP). La semilla fue 42.

El dataset de entrenamiento no se especifica en la model card (aparece como "None dataset"), por lo que no es posible conocer su composicion, numero de horas de audio ni dominio. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional; se trata de un fine-tuning supervisado convencional con perdida CTC/CE propia de la tarea ASR. La curva de entrenamiento muestra una mejora monotona del WER desde 0,2799 en el paso 250 hasta 0,1259 en los pasos 1750 y 2000, con la perdida de validacion estabilizandose en torno a 0,19.

## Capacidades

- Transcripcion de audio a texto (ASR) en el dominio de entrenamiento del modelo.
- Generacion de transcripciones con marcas de tiempo, heredadas de la arquitectura Whisper (no confirmado en la model card).
- Deteccion de idioma y traduccion de voz a texto, capacidades nativas de Whisper-small que podrian conservarse parcialmente tras el fine-tuning (no verificado).
- Procesamiento de audio en ventanas de 30 segundos, con posibilidad de segmentacion para audios mas largos mediante pipelines de transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el autor no especifica idiomas).

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede integrarse en un pipeline de transformers para convertir grabaciones cortas en texto, aprovechando la ventana de 30 segundos de Whisper y la segmentacion automatica del pipeline de ASR.
- Subtitulado de contenido audiovisual de dominio especifico: si el fine-tuning se realizo sobre una lengua o acento concreto, el modelo puede emplearse para generar subtitulos en ese dominio con mayor fidelidad que el modelo base.
- Investigacion en lenguas de bajos recursos: sirve como punto de partida reproducible (hiperparametros documentados) para experimentos de adaptacion de Whisper a nuevas variedades linguisticas.
- Prototipado de asistentes de voz: al ser un modelo pequeno (241 M de parametros), puede desplegarse en entornos con recursos limitados para validar flujos de voz a texto antes de escalar a modelos mayores.
- Archivado y busqueda de audio: transcripcion por lotes de archivos de audio para indexacion y busqueda textual en repositorios documentales.
- Evaluacion comparativa de fine-tunings de Whisper: util como referencia en estudios que comparen estrategias de adaptacion (learning rate, numero de epocas, tamano de dataset) sobre whisper-small.

## Benchmarks y rendimiento

El autor declara los siguientes resultados sobre un conjunto de evaluacion no especificado. No se han publicado resultados en la informacion disponible para benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a ASR; no hay datos de LibriSpeech, Common Voice ni Fleurs).

| Metrica | Valor |
|---|---|
| WER (evaluacion del autor) | 0,1259 |
| Perdida de validacion | 0,1908 |

Evolucion del WER durante el entrenamiento:

| Paso | Epoca | Perdida de validacion | WER |
|---|---|---|---|
| 250 | 0,2518 | 0,4145 | 0,2799 |
| 500 | 0,5035 | 0,2748 | 0,1874 |
| 750 | 0,7553 | 0,2302 | 0,1564 |
| 1000 | 1,0070 | 0,2097 | 0,1439 |
| 1250 | 1,2588 | 0,2022 | 0,1346 |
| 1500 | 1,5106 | 0,1986 | 0,1320 |
| 1750 | 1,7623 | 0,1928 | 0,1259 |
| 2000 | 2,0141 | 0,1908 | 0,1259 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241 M de parametros) mas overhead de activaciones y buffers de audio; en la practica, 2-3 GB son suficientes.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para pesos, con un total practico de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para audios cortos.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o superiores con 4 GB de VRAM.
- Opciones de despliegue: pipeline de transformers (ASR), vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper; alternativas: faster-whisper (formato CTranslate2, requiere conversion), WhisperX, o el propio pipeline de transformers con backend PyTorch.
- Latencia y throughput: no disponibles; para un modelo de 241 M de parametros se espera un throughput alto en GPU (del orden de decenas de veces tiempo real), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abdouaziz/dje-whisper-v1 | 241,7 M | 30 s por ventana | 0,1259 (dataset no especificado) | Apache 2.0 | Hugging Face, 59 descargas |
| openai/whisper-small | 244 M | 30 s por ventana | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado |
| openai/whisper-base | 74 M | 30 s por ventana | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por ventana | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion directa de WER no es posible porque el conjunto de evaluacion del modelo no se documenta y los WER de los modelos base no se han incluido en la informacion disponible. El modelo se posiciona como una variante afinada de whisper-small con el mismo tamano y licencia, pero con menor validacion externa y menor adopcion.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"), incluida la descripcion del modelo, los usos previstos y los datos de entrenamiento.
- El dataset de entrenamiento y evaluacion no se especifica, por lo que el WER de 0,1259 no es comparable con resultados publicados en benchmarks estandar.
- Los idiomas soportados no estan documentados; no es posible garantizar el rendimiento en castellano ni en otras lenguas sin evaluacion propia.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos no representados en el entrenamiento o dominios distintos al del fine-tuning, comportamiento comun en modelos Whisper.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos demograficos, dialectales o de dominio.
- El fine-tuning de solo 2 epocas sobre whisper-small puede haber degradado capacidades multilingues o de traduccion del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad sobre el rendimiento recae en el usuario.
- Adopcion muy baja (59 descargas, 0 likes) y sin validacion por parte de la comunidad; no se recomienda para produccion sin una evaluacion previa sobre el dominio objetivo.
- El repositorio ocupa 10,6 GB, lo que sugiere la presencia de checkpoints intermedios ademas de los pesos finales; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdouaziz/dje-whisper-v1
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de transformers: https://github.com/huggingface/transformers
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- faster-whisper (implementacion CTranslate2): https://github.com/SYSTRAN/faster-whisper
- WhisperX: https://github.com/m-bain/whisperX
