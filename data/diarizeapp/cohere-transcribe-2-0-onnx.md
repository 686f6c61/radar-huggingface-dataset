# diarizeapp/cohere-transcribe-2.0-onnx

## Resumen

Cohere Transcribe 2.0 (2B) ONNX es la exportacion a formato ONNX del modelo de reconocimiento automatico del habla (ASR) Cohere Transcribe 2.0, desarrollado originalmente por CohereLabs y adaptado por el usuario diarizeapp para su uso en el ecosistema de la herramienta `diarize`. El modelo base es un sistema ASR multilingue de 2.000 millones de parametros con arquitectura Conformer y entrada de 128 mel, disenado para transcripcion de alta precision en catorce idiomas. Esta version concreta resuelve el problema de despliegue: convierte los pesos originales en artefactos ONNX ejecutables en CUDA, DirectML y CPU, e incluye variantes cuantizadas W8A16 mediante `MatMulNBits`.

La relevancia de esta ficha radica en que el modelo original no se distribuye de forma nativa para ONNX Runtime, y esta exportacion permite integrar transcripcion multilingue en pipelines locales o en produccion sin depender de frameworks de Python propietarios. El repositorio pesa 11,8 GB e incluye el encoder y el decoder fusionado con cache KV, ademas de sus variantes int8. La licencia es CC-BY-4.0, lo que facilita su uso comercial con atribucion.

No obstante, conviene senalar que se trata de una exportacion de terceros con solo 22 descargas y sin resultados de benchmarks publicados en la informacion disponible. La ficha describe por tanto las capacidades heredadas del modelo base y las caracteristicas tecnicas del empaquetado ONNX, sin poder verificar metricas de calidad de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + decoder autorregresivo con cache KV fusionada; entrada de 128 mel |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (ONNX estandar) y W8A16 (`MatMulNBits`, int8 en pesos, activaciones de 16 bits) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`, variantes `.int8_w8a16.onnx` con ficheros `.data`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Conformer, un empalme de capas convolucionales y bloques de atencion que se ha consolidado como estandar en ASR por su capacidad de capturar dependencias locales (convoluciones) y globales (atencion) en la senal de audio. La entrada es un espectrograma de 128 bandas mel. El decoder es autorregresivo y se distribuye fusionado con la cache KV (`decoder_model_merged.onnx`), lo que simplifica el grafo de inferencia en ONNX Runtime al eliminar la necesidad de gestionar dos grafos separados para prefill y decodificacion.

En cuanto a los datos de entrenamiento, la informacion proporcionada no detalla el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste supervisado. Lo unico verificable es la cobertura de catorce idiomas y el respaldo de CohereLabs como desarrollador del modelo base. La innovacion tecnica destacable de esta exportacion es el uso de `MatMulNBits` para cuantizacion W8A16, que reduce el peso de los pesos sin degradar las activaciones, y la inclusion de un repositorio hermano para NPU (`cohere-transcribe-2.0-onnx-qnn`), orientado a aceleradores Qualcomm.

## Capacidades

- Transcripcion automatica del habla multilingue en catorce idiomas: ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, griego, arabe, japones, chino, vietnamita y coreano.
- Reconocimiento de voz de alta precision segun la model card, con encoder Conformer de 128 mel.
- Decodificacion autorregresiva con cache KV, adecuada para transcripciones de audio de duracion variable.
- Ejecucion en CUDA, DirectML y CPU mediante ONNX Runtime, lo que permite despliegue en Windows, Linux y entornos sin GPU dedicada.
- Variantes cuantizadas W8A16 para reducir requisitos de memoria en inferencia.
- Integracion con la herramienta `diarize` para resolucion automatica de hardware (seleccion del artefacto segun el dispositivo disponible).
- No se documentan capacidades de diarizacion nativa, traduccion, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar audio de reuniones multilingues y generar transcripciones en el idioma hablado, aprovechando la cobertura de catorce idiomas para equipos internacionales.
- Subtitulado de video: integrado en un pipeline ONNX Runtime, permite generar subtitulos en tiempo casi real en CPU o GPU, con la ventaja de no requerir Python ni frameworks de deep learning pesados en produccion.
- Atencion al cliente y centros de llamadas: transcripcion de grabaciones de llamadas para analitica posterior, con la variante int8 W8A16 que reduce el coste de memoria por instancia en servidores multiusuario.
- Aplicaciones de escritorio con DirectML: al soportar DirectML, el modelo puede desplegarse en aplicaciones Windows nativas sin depender de CUDA, util para herramientas de dictado o notas de voz locales.
- Investigacion en linguistica computacional: analisis de corpus orales en idiomas como arabe, griego o vietnamita, donde los modelos ASR comerciales suelen tener menor cobertura.
- Despliegue en dispositivos con NPU: el repositorio hermano QNN permite ejecutar el modelo en aceleradores Qualcomm para aplicaciones moviles o embebidas con restricciones termicas y de bateria.
- Pipelines de accesibilidad: transcripcion en vivo para personas con discapacidad auditiva, usando la variante CPU cuando no hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER (word error rate), MMLU ni otras metricas, ni comparaciones con modelos alternativos. Tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repositorio (11,8 GB total entre FP32 e int8), la variante FP32 del encoder y decoder completa puede requerir del orden de 8-10 GB en memoria, mientras que la variante W8A16 reduce aproximadamente a la mitad el peso de los pesos.
- GPU recomendadas: no especificadas en la model card. Por el soporte declarado de CUDA y DirectML, se puede asumir compatibilidad con GPUs NVIDIA y con GPUs integradas o discretas de Windows via DirectML.
- GPU consumer: no confirmado. Dado el tamano de 2B parametros y la existencia de variantes int8, es plausible que quepa en GPUs consumer con 8 GB o mas de VRAM, pero no hay confirmacion oficial.
- Opciones de despliegue: ONNX Runtime (CUDA, DirectML, CPU), con soporte para NPU via el repositorio QNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ONNX (esta ficha) | 2B | no disponible | 14 | CC-BY-4.0 | ONNX (FP32, W8A16) | Hugging Face, 22 descargas |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s de audio por ventana | ~99 | MIT | PyTorch, ONNX, GGML | Ampliamente disponible |
| Whisper large-v3-turbo | 809M | 30 s de audio por ventana | ~99 | MIT | PyTorch, ONNX, GGML | Ampliamente disponible |
| Cohere Transcribe 2.0 original | 2B | no disponible | 14 | no disponible en esta ficha | PyTorch (presumiblemente) | Hugging Face (CohereLabs) |

La comparativa con Whisper es la mas directa por categoria (ASR multilingue). Whisper ofrece mayor cobertura de idiomas y una licencia mas permisiva (MIT), mientras que Cohere Transcribe 2.0 declara alta precision y una arquitectura Conformer especifica. No obstante, sin benchmarks publicados no es posible establecer una comparacion de calidad objetiva.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no se puede verificar la calidad de transcripcion (WER) ni compararla con alternativas.
- Modelo de terceros con muy baja adopcion (22 descargas, 0 likes), lo que implica escaso soporte comunitario y riesgo de errores no detectados en la exportacion.
- La cuantizacion W8A16 puede introducir degradacion en la precision de transcripcion; no se documenta el impacto medido.
- Sesgos conocidos: no documentados. Los modelos ASR suelen presentar peor rendimiento en acentos no estandar, audio con ruido y hablantes no nativos.
- Riesgo de alucinacion en pasajes de silencio o ruido, comun en decoders autorregresivos ASR; no se documenta mitigacion.
- Cobertura limitada a catorce idiomas; no incluye, por ejemplo, hindi, turco ni idiomas africanos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar los terminos del modelo base original de CohereLabs, que podrian imponer condiciones adicionales.
- No se documenta soporte de diarizacion pese al nombre del autor (`diarizeapp`); el nombre del repositorio no implica capacidad de separacion de hablantes.
- El repositorio incluye un modelo base no verificado en esta ficha; cambios en CohereLabs/cohere-transcribe-2.0 no se reflejarian automaticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio NPU QNN: https://huggingface.co/diarizeapp/cohere-transcribe-2.0-onnx-qnn
- Perfil del autor: https://huggingface.co/diarizeapp
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
