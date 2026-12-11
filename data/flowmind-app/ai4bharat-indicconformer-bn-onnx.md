# flowmind-app/ai4bharat-indicconformer-bn-onnx

## Resumen

ai4bharat-indicconformer-bn-onnx es un modelo de reconocimiento automatico del habla (ASR) para bengali, exportado al formato ONNX a partir del modelo original ai4bharat/indicconformer_stt_bn_hybrid_ctc_rnnt_large de AI4Bharat. Está pensado para su uso con la libreria onnx-asr y el plugin de STT de OpenVoiceOS (ovos-stt-plugin-onnx-asr), lo que facilita su integracion en asistentes de voz y sistemas de dictado sin depender de frameworks de deep learning pesados en tiempo de ejecucion.

El repositorio analizado, flowmind-app/ai4bharat-indicconformer-bn-onnx, es una copia sin modificaciones del modelo de OpenVoiceOS en la revision 46053d8f1c1b1ed12eb1b34f3f7ccf8512fb08b1, alojada por FlowMind para que su aplicacion no dependa de repositorios de terceros. La licencia se mantiene como MIT. El modelo se distribuye con pesos en fp32 e int8, con un tamano de repositorio de aproximadamente 0,6 GB.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una aportacion tecnica original, sino de un artefacto de despliegue (una exportacion ONNX) de un modelo ASR ya existente. Su interes practico reside en la posibilidad de ejecutar reconocimiento de voz en bengali en entornos ligeros, con cuantizacion int8 y sin necesidad de GPU dedicada, algo util para asistentes de voz embebidos o aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido CTC + RNNT (segun el nombre del modelo original); exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, procesa audio por ventanas) |
| Tipos de cuantizacion | fp32 e int8 (incluidos en el repositorio) |
| Idiomas soportados | bengali (bn) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,6 GB |
| Pipeline de Hugging Face | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un Conformer hibrido con cabeceras CTC y RNNT, segun indica el nombre del modelo original (indicconformer_stt_bn_hybrid_ctc_rnnt_large). La arquitectura Conformer combina bloques de atencion con convoluciones, un diseno habitual en ASR por su capacidad de modelar dependencias locales y globales en la senal de audio. El prefijo "large" del nombre original sugiere una variante de mayor capacidad dentro de la familia IndicConformer, aunque no se dispone de cifras exactas de parametros ni de composicion del dataset en la informacion proporcionada.

No se dispone de datos sobre el numero de horas de audio de entrenamiento, la composicion del corpus, el uso de tecnicas de aumento de datos ni la existencia de etapas de ajuste fino o regularizacion especificas. La exportacion a ONNX no introduce cambios en los pesos; la model card indica explicitamente que los archivos son identicos a los del repositorio de OpenVoiceOS. La innovacion practica de este artefacto es la disponibilidad de pesos fp32 e int8 listos para inferencia con onnx-asr, lo que reduce la dependencia de PyTorch y facilita el despliegue en entornos con recursos limitados.

## Capacidades

- Reconocimiento automatico del habla en bengali a partir de audio.
- Soporte de decodificacion CTC y RNNT gracias a la arquitectura hibrida del modelo original.
- Inferencia mediante ONNX Runtime a traves de la libreria onnx-asr.
- Integracion con el plugin ovos-stt-plugin-onnx-asr de OpenVoiceOS para asistentes de voz.
- Ejecucion con pesos fp32 o int8, lo que permite ajustar precision y consumo de recursos.
- Interfaz de uso sencilla: carga del modelo y llamada a `recognize("audio.wav")`.
- No se documentan capacidades de traduccion, diarizacion, puntuacion ni deteccion de idioma.

## Casos de uso

- Asistentes de voz en bengali: integracion en OpenVoiceOS mediante ovos-stt-plugin-onnx-asr para transcribir comandos de voz del usuario en tiempo real, aprovechando la ejecucion ONNX sin necesidad de GPU.
- Subtitulado de audio en bengali: transcripcion de grabaciones o emisiones para generar subtitulos, con la opcion int8 para procesar lotes en servidores de CPU.
- Dictado y notas de voz: aplicaciones de escritorio o moviles que convierten audio en texto en bengali sin enviar datos a la nube, al poder ejecutar el modelo localmente.
- Analisis de llamadas y atencion al cliente: transcripcion de conversaciones telefonicas en bengali para su posterior analisis de calidad o extraccion de informacion, usando la variante fp32 si se prioriza la precision.
- Indexacion y busqueda de contenido audiovisual: generacion de transcripciones para motores de busqueda sobre archivos de audio o video en bengali.
- Investigacion en ASR de bajos recursos: uso como linea base o componente de comparacion para experimentos con idiomas indicos, dado que el modelo es abierto y ligero.
- Prototipado rapido: validacion de pipelines de voz en bengali con onnx-asr antes de invertir en infraestructura de mayor coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con un repositorio de ~0,6 GB que incluye fp32 e int8, la huella en memoria de los pesos es del orden de cientos de MB, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponibles; al ser un modelo ONNX, puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se confirma con datos oficiales.
- Opciones de despliegue: onnx-asr, ONNX Runtime, ovos-stt-plugin-onnx-asr.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Contexto / audio |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-bn-onnx (este) | Bengali | Conformer hibrido CTC+RNNT, exportado a ONNX | ONNX (fp32 e int8) | MIT | no disponible |
| ai4bharat/indicconformer_stt_bn_hybrid_ctc_rnnt_large | Bengali | Conformer hibrido CTC+RNNT | Pesos originales (formato no detallado) | no disponible en esta ficha | no disponible |
| OpenVoiceOS/ai4bharat-indicconformer-bn-onnx | Bengali | Conformer hibrido CTC+RNNT, exportado a ONNX | ONNX (fp32 e int8) | MIT | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos ASR en bengali (por ejemplo, variantes de Whisper o Wav2Vec2) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en bengali; no soporta otros idiomas.
- No se han publicado metricas de precision (WER/CER) en la informacion disponible, por lo que el rendimiento real es desconocido.
- Al ser una copia de un artefacto de terceros, la calidad y el mantenimiento dependen del repositorio original de OpenVoiceOS.
- La cuantizacion int8 puede degradar la precision respecto a fp32; conviene validar ambos pesos en el caso de uso concreto.
- Riesgo de errores en audio con ruido, acentos no representados en el entrenamiento o vocabulario tecnico, como en cualquier sistema ASR.
- No se documentan sesgos especificos, pero un modelo entrenado con un corpus concreto puede reflejar las caracteristicas de ese corpus.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo original de AI4Bharat antes de un despliegue en produccion.
- El repositorio no tiene descargas ni likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-bn-onnx
- Repositorio original de OpenVoiceOS: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-bn-onnx
- Modelo original de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_bn_hybrid_ctc_rnnt_large
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin de OpenVoiceOS: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
