# GreenIO-On-Device/thai-dialect-isan-adapter-qnn

## Resumen

El modelo `thai-dialect-isan-adapter-qnn` es un adaptador LoRA publicado por GreenIO-On-Device que se monta sobre el modelo base `typhoon-ai/typhoon-asr-streaming-115m`, un sistema de reconocimiento automático del habla (ASR) en streaming. Su objetivo es especializar dicho modelo base en el dialecto isan (tambien llamado thai nororiental), una variante linguistica del tailandes hablada en la region de Isan que presenta diferencias foneticas, lexicas y tonalicas significativas respecto al tailandes central estandar. El adaptador forma parte de un pipeline orientado a dispositivos empotrados, con pesos ya convertidos al formato Qualcomm QNN para el SoC QCS8275 en cuantizacion IQ8.

La relevancia del modelo reside en su enfoque de despliegue en el borde (on-device): no es un modelo de gran tamano pensado para servidores, sino un adaptador ligero que se integra en el modelo base de 115 millones de parametros para ejecutarse en hardware de bajo consumo. Esto lo hace adecuado para aplicaciones de transcripcion en tiempo real en moviles, wearables o dispositivos IoT sin depender de la nube, un escenario especialmente util en contextos donde la conectividad es limitada o la privacidad es critica.

El repositorio ocupa aproximadamente 0,7 GB e incluye los pesos del adaptador en formato QNN. La model card es muy escueta y no detalla el proceso de entrenamiento, los hiperparametros ni los resultados de evaluacion, por lo que buena parte de las especificaciones tecnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre FastConformer + RNNT (modelo base typhoon-asr-streaming-115m) |
| Parametros totales | No disponible (el modelo base tiene 115M; el adaptador LoRA no especifica su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR en streaming, sin ventana de contexto de texto definida) |
| Tipos de cuantizacion | IQ8 (formato QNN para Qualcomm) |
| Idiomas soportados | Tailandes (th) y dialecto isan (etiquetado como tts en los metadatos) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | QNN (Qualcomm Neural Network), adaptador LoRA |
| Tamano del repositorio | 0,7 GB |
| Hardware objetivo | Qualcomm QCS8275 |
| Modelo base | typhoon-ai/typhoon-asr-streaming-115m |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base `typhoon-asr-streaming-115m`, que emplea una arquitectura FastConformer combinada con un decodificador RNNT (Recurrent Neural Network Transducer) para reconocimiento del habla en streaming. FastConformer es una variante de Conformer con atencion por bloques que reduce el coste computacional y permite procesar audio de forma incremental, lo que encaja con el despliegue en dispositivos con recursos limitados. El adaptador en si es un LoRA (Low-Rank Adaptation) que modula los pesos del modelo base para especializarlo en el dialecto isan sin reentrenar el modelo completo.

La informacion proporcionada no detalla el numero de tokens de audio empleados en el entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino supervisado. Los datasets citados en los metadatos son `typhoon-ai/thai-dialect-isan-dataset`, `google/fleurs` y `CMKL/Porjai-Thai-voice-dataset-central`, lo que sugiere una combinacion de corpus especifico de isan con datos de referencia de tailandes y un corpus de voz tailandes central. No se especifica si hubo destilacion, RLHF ni ninguna innovacion adicional mas alla del propio adaptador LoRA y la conversion a QNN para inferencia en el SoC QCS8275.

## Capacidades

- Reconocimiento automatico del habla (ASR) en streaming para tailandes e isan.
- Especializacion en el dialecto isan (thai nororiental), con adaptacion fonetica y lexica respecto al tailandes central.
- Inferencia en dispositivo (on-device) sobre el SoC Qualcomm QCS8275 en cuantizacion IQ8.
- Integracion como adaptador LoRA sobre el modelo base, lo que permite alternar entre el modelo generico y el especializado.
- Procesamiento de audio en tiempo real gracias a la arquitectura FastConformer + RNNT en modo streaming.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion en tiempo real de conversaciones en isan en dispositivos moviles: el adaptador se ejecuta sobre el SoC QCS8275 en cuantizacion IQ8, lo que permite transcribir audio capturado por el microfono sin enviar datos a la nube y con latencia baja gracias al modo streaming del modelo base.
- Subtitulado automatico en retransmisiones o reuniones con hablantes de isan: al estar especializado en el dialecto, reduce los errores que un modelo de tailandes central cometeria con vocabulario y fonetica nororientales.
- Asistentes de voz para atencion al ciudadano en la region de Isan: el modelo puede alimentar un pipeline de reconocimiento previo a un sistema de dialogoo, con la ventaja de ejecutarse en hardware empotrado sin conectividad.
- Digitalizacion de archivos orales y patrimonio linguistico en isan: el adaptador permite transcribir grabaciones historicas o entrevistas en dialecto sobre dispositivos locales, facilitando la conservacion y el etiquetado de corpus.
- Aplicaciones de accesibilidad para hablantes de isan: transcripcion en vivo en gafas o wearables con SoC Qualcomm, donde el bajo consumo del modelo de 115M y la cuantizacion IQ8 son determinantes.
- Investigacion linguistica comparada: el adaptador permite contrastar el rendimiento del modelo base frente al especializado en isan sobre el mismo audio, aislando el efecto de la adaptacion LoRA en tareas de dialectologia computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (Word Error Rate), CER ni comparaciones con otros sistemas, ni tampoco datos de latencia o throughput en el SoC QCS8275.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un modelo de 115M de parametros en cuantizacion IQ8, la huella de memoria es reducida, pero no se especifica el consumo exacto.
- GPU recomendadas: no aplica en el sentido tradicional; el objetivo es el SoC Qualcomm QCS8275 con aceleracion NPU via QNN.
- Cabe en GPU de consumo: el modelo base de 115M es lo suficientemente pequeno para ejecutarse en GPUs de consumo, pero el adaptador esta empaquetado en formato QNN, orientado a hardware Qualcomm, no a CUDA.
- Opciones de despliegue: Qualcomm QNN SDK sobre QCS8275; para el modelo base en otros entornos seria necesario convertir los pesos a otro formato (no documentado en este repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thai-dialect-isan-adapter-qnn | Adaptador sobre 115M | No disponible (streaming) | ASR isan on-device, QNN | CC BY-SA 4.0 | Hugging Face |
| typhoon-asr-streaming-115m | 115M | No disponible (streaming) | ASR tailandes generico | No disponible en la informacion | Hugging Face |
| Whisper (variantes pequenas) | 39M-244M | 30 s de audio | ASR multilingue | MIT | OpenAI / Hugging Face |
| wav2vec2 / XLS-R (variantes base) | 95M-300M | No disponible | ASR auto-supervisado | MIT / CC BY-NC | Hugging Face |

La comparativa es aproximada: no se dispone de metricas de WER para el adaptador ni para el modelo base, por lo que la comparacion se limita a parametros, licencia y enfoque de despliegue. Whisper y wav2vec2 no estan especializados en isan y requeririan ajuste fino adicional.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni el rendimiento diferencial entre hablantes de distintos subdialectos de isan, generos o edades.
- Riesgo de alucinacion en ASR: como todo sistema de reconocimiento, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- Limitacion de idioma: el adaptador esta disenado para tailandes e isan; no se garantiza su funcionamiento en otras lenguas o dialectos tailandeses.
- Restricciones de licencia: CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la integracion en productos propietarios.
- El formato QNN limita el despliegue al ecosistema Qualcomm; no es directamente utilizable en GPUs NVIDIA, CPUs genericas ni en frameworks como vLLM o llama.cpp sin conversion previa.
- No se especifican los hiperparametros del adaptador LoRA (rango, alpha, modulos objetivo), lo que dificulta reproducir el entrenamiento o ajustar el comportamiento.
- El etiquetado del idioma incluye "tts" en los metadatos, lo que resulta ambiguo y podria indicar un error de etiquetado o un uso secundario no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/thai-dialect-isan-adapter-qnn
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-asr-streaming-115m
- Dataset isan: https://huggingface.co/datasets/typhoon-ai/thai-dialect-isan-dataset
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Porjai Thai voice: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
