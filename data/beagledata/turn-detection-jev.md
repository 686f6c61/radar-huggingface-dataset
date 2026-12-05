# Beagledata/Turn-Detection-Jev

## Resumen

Turn-Detection-Jev es un ajuste fino del modelo multimodal Qwen3-Omni-30B-A3B-Instruct orientado a una tarea muy concreta: la deteccion de turno de palabra (turn-taking) en asistentes de voz. En lugar de generar texto libre, el modelo realiza una unica pasada hacia delante sobre el audio de entrada y lee los logits de tokens candidatos para clasificar el estado de la conversacion en una de siete etiquetas semanticas. El resultado es una herramienta de senalizacion para sistemas de dialogo por voz que necesitan decidir cuando el asistente debe responder, esperar o gestionar una interrupcion.

El modelo lo publica el usuario Beagledata bajo licencia Apache-2.0 y esta construido sobre una arquitectura MoE (mezcla de expertos) heredada de Qwen3-Omni, con 31.719.205.488 parametros totales segun los pesos en safetensors y aproximadamente 3.000 millones de parametros activos por token (la designacion A3B del modelo base). El repositorio ocupa 63,5 GB y se distribuye en formato safetensors para la libreria transformers.

Su relevancia practica esta en que aborda un problema clasico de los asistentes de voz: la deteccion fiable del final de turno y de las interrupciones, que suele resolverse con modelos especializados mas pequenos o con heuristicas de silencio. Aqui se aprovecha la comprension acustica de un modelo omni de gran tamano y se condiciona la prediccion al estado de reproduccion del asistente, lo que permite distinguir entre una interrupcion real, un backchannel breve y ruido de fondo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3-Omni-30B-A3B) con ajuste fino LoRA |
| Parametros totales | 31.719.205.488 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card esta en ingles y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un transformer con mezcla de expertos y capacidades multimodales (audio y texto) que actua como extractor de representaciones acusticas. Sobre esa base se aplica un ajuste fino con LoRA, segun indican las etiquetas del repositorio, y el entrenamiento se realizo con la herramienta ms-swift. El modelo resultante no genera explicaciones ni texto: en una unica pasada hacia delante lee los logits de los tokens de respuesta candidatos y los convierte en puntuaciones por etiqueta.

Los conjuntos de datos declarados son ASLP-lab/Easy-Turn-Trainset y pipecat-ai/smart-turn-data-v3.2-train. La evaluacion descrita en la model card emplea audio mono a 16 kHz en PCM16, conservando como maximo los ultimos 8 segundos de la ventana de entrada, y condiciona la prediccion al estado de reproduccion del asistente (`assistant_speaking` activado o desactivado). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Deteccion de final de turno: distingue entre habla completada, habla incompleta y ruido de fondo cuando el asistente esta en silencio.
- Deteccion de interrupciones y backchannels: diferencia interrupciones completadas, feedback breve, habla sin terminar y ruido de fondo durante la reproduccion del asistente.
- Puntuacion condicionada por estado: emplea tres etiquetas de escucha o cuatro de habla segun el estado de reproduccion que proporcione la aplicacion.
- Prediccion en una sola pasada: no genera texto ni razonamiento explicito, solo puntuaciones de etiquetas.
- Integracion de aplicacion: el runtime en `eval/` ofrece inferencia por linea de comandos y una API HTTP que devuelve etiquetas y probabilidades.
- Capacidades multimodales heredadas del modelo base (comprension de audio), aunque el ajuste fino las restringe a la tarea de clasificacion de turno.

## Casos de uso

- Asistentes de voz en atencion al cliente: el modelo permite decidir si el usuario ha terminado de hablar antes de que el asistente responda, reduciendo respuestas prematuras en conversaciones multi-turno.
- Gestion de interrupciones en agentes telefonicos: durante la reproduccion del asistente, clasifica si el usuario pide la palabra de forma completa, emite un backchannel o simplemente hay ruido de fondo, lo que permite pausar o continuar la locucion.
- Integracion en pipelines de voz en tiempo real: la API HTTP del runtime devuelve etiquetas y probabilidades, lo que facilita conectarlo a frameworks de orquestacion de dialogos por voz.
- Deteccion de ruido ambiental: la etiqueta de fondo permite filtrar audio irrelevante (ruido ambiente, transeuntes, eco de reproduccion) antes de activar el reconocimiento de voz.
- Sistemas de subtitulado o transcripcion con segmentacion: la distincion entre habla completa e incompleta ayuda a cortar segmentos de transcripcion en puntos naturales.
- Investigacion en interaccion humano-maquina: sirve como componente de senalizacion para estudiar turn-taking, solapamientos y backchannels en corpus de dialogo oral.
- Evaluacion de calidad de asistentes conversacionales: las etiquetas permiten medir la tasa de interrupciones mal gestionadas en pruebas automatizadas de sistemas de voz.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion propios. La tabla siguiente recoge la comparacion en muestras compartidas descrita en la model card:

| Dataset | Modelo | N | Precision (accuracy) | Macro-F1 |
|---|---|---:|---:|---:|
| easyturn | TurnSense 1.1 GPU | 600 | 96,17% | 96,17% |
| easyturn | Smart-Turn 3.2 CPU | 600 | 76,00% | 75,52% |
| easyturn | Smart-Turn 3.2 GPU | 600 | 77,17% | 76,94% |
| easyturn | Qwen3-Omni-30B-A3B-Instruct | 600 | 92,33% | 92,53% |
| easyturn | Turn-Detection-S1 | 600 | 98,17% | 98,25% |
| smart-test | TurnSense 1.1 GPU | 4000 | 26,28% | 38,86% |
| smart-test | Smart-Turn 3.2 CPU | 4000 | 92,50% | 92,50% |
| smart-test | Smart-Turn 3.2 GPU | 4000 | 93,88% | 93,87% |
| smart-test | Qwen3-Omni-30B-A3B-Instruct | 4000 | 69,40% | 66,35% |
| smart-test | Turn-Detection-S1 | 4000 | 96,78% | 96,81% |

Ademas, la model card reporta resultados sobre los conjuntos publicos completos: Easy-Turn con 800 muestras (98,625% de precision y 99,00% de Macro-F1 semantico) y Smart-Test-4000 con 4.000 muestras (96,775% de precision y 96,81% de Macro-F1 semantico). Estas cifras corresponden a evaluacion condicionada por estado, con ventana unica y temperatura T=1 sin calibracion. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 31.719 millones de parametros en safetensors, la inferencia en precision completa requiere del orden de 60 GB o mas, y el repositorio ocupa 63,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo encaja en GPUs de centro de datos como A100 o H100 de 80 GB.
- Cabe en GPU de consumo: no disponible; el tamano del modelo hace improbable su ejecucion en GPUs de consumo sin cuantizacion, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: transformers como libreria principal, con un runtime propio en `eval/` que ofrece CLI y API HTTP; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card menciona una seccion de latencia de peticion del cliente, pero no se incluyen cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turn-Detection-Jev | 31.719 millones (MoE, ~3B activos) | no disponible | Clasificacion de turno sobre Qwen3-Omni | Apache-2.0 | Hugging Face |
| TurnSense 1.1 GPU | no disponible | no disponible | Deteccion de turno especializada | no disponible | Referenciado en benchmarks |
| Smart-Turn 3.2 CPU/GPU | no disponible | no disponible | Deteccion de turno especializada | no disponible | Referenciado en benchmarks |
| Qwen3-Omni-30B-A3B-Instruct | 30B (MoE, ~3B activos) | no disponible | Modelo omni generalista | no disponible | Hugging Face |

En las muestras compartidas, Turn-Detection-Jev supera a TurnSense 1.1 y a Smart-Turn 3.2 en el conjunto easyturn y a Smart-Turn 3.2 en smart-test, y mejora de forma clara al modelo base Qwen3-Omni en la tarea especifica de deteccion de turno.

## Limitaciones y advertencias

- La aplicacion debe proporcionar el estado real de reproduccion del asistente (`assistant_speaking`); una senal incorrecta degrada la prediccion.
- El modelo esta disenado para una unica ventana de audio de como maximo 8 segundos; no se documenta comportamiento con ventanas mas largas.
- La evaluacion condiciona el estado de reproduccion mediante reglas de etiquetas y hashes de identificadores de muestra, lo que puede no reflejar condiciones reales de produccion.
- Los conjuntos de evaluacion no incluyen verdad de referencia para la etiqueta de fondo, por lo que el rendimiento en esa clase no esta medido.
- No se detallan sesgos conocidos, riesgos de alucinacion ni limitaciones idiomaticas en la informacion disponible.
- Aunque la licencia es Apache-2.0, se debe mantener la atribucion al modelo base Qwen3-Omni-30B-A3B-Instruct.
- El modelo no genera explicaciones; solo devuelve etiquetas y probabilidades, lo que limita su auditabilidad directa.
- No se documentan opciones de cuantizacion ni requisitos de hardware concretos, lo que complica la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beagledata/Turn-Detection-Jev
- Pesos del modelo (referenciados en la model card): https://huggingface.co/Beagledata/Turn-Detection-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Dataset ASLP-lab/Easy-Turn-Trainset: https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Trainset
- Dataset pipecat-ai/smart-turn-data-v3.2-train: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
