# flowmind-app/ai4bharat-indicconformer-hi-onnx

## Resumen

El modelo `ai4bharat-indicconformer-hi-onnx` es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) `ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large`, desarrollado originalmente por AI4Bharat para la transcripción de audio en hindi. La conversión la realizó el proyecto OpenVoiceOS para integrar el modelo en su plugin de STT basado en ONNX, y posteriormente FlowMind ha replicado el repositorio sin cambios para eliminar dependencias de terceros en su aplicación.

El modelo emplea una arquitectura Conformer con cabecera híbrida CTC + RNN-T (transducer), una combinación habitual en sistemas ASR de alta precisión que permite decodificación sin necesidad de modelo de lenguaje externo. Se distribuye con pesos tanto en fp32 como en int8, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia actual radica en que ofrece una vía práctica de integrar un ASR de calidad para hindi dentro de aplicaciones basadas en ONNX Runtime, sin necesidad de frameworks como PyTorch en producción. El repositorio ocupa aproximadamente 0,6 GB e incluye pesos en dos precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (NeMo) con cabecera hibrida CTC + RNN-T |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventana de entrada no especificada) |
| Tipos de cuantizacion | fp32 e int8 (ambos incluidos en el repositorio) |
| Idiomas soportados | Hindi |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo original es un Conformer de gran tamano entrenado por AI4Bharat para reconocimiento de voz en hindi, con una arquitectura hibrida que combina una cabecera CTC (Connectionist Temporal Classification) y una cabecera RNN-T (transducer). Esta configuracion permite elegir entre decodificacion CTC, mas rapida y sencilla, y decodificacion transducer, generalmente mas precisa. La exportacion a ONNX conserva ambas salidas y esta pensada para la libreria `onnx-asr` y el plugin `ovos-stt-plugin-onnx-asr`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico en la informacion proporcionada. El modelo deriva del checkpoint `indicconformer_stt_hi_hybrid_ctc_rnnt_large` de AI4Bharat, cuyo entrenamiento se realizo presumiblemente sobre corpus de habla hindi, pero los detalles no estan disponibles en esta ficha.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi, transcribiendo audio a texto.
- Decodificacion dual: CTC y RNN-T, seleccionable segun el caso de uso.
- Ejecucion en ONNX Runtime, lo que permite despliegue sin PyTorch.
- Cuantizacion int8 incluida para inferencia con menor huella de memoria.
- Integracion con la libreria `onnx-asr` y el plugin de OpenVoiceOS.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni deteccion de idioma.
- No se documenta soporte de tool calling ni de agentes.

## Casos de uso

- Transcripcion de reuniones en hindi: el modelo convierte grabaciones de audio en texto para actas o busquedas posteriores, aprovechando la precision del Conformer en habla continua.
- Subtitulado automatico de video en hindi: integrado en un pipeline de procesado multimedia, genera subtitulos sincronizados a partir de la pista de audio.
- Asistentes de voz para usuarios hindi: combinado con un motor de intenciones, permite comandos por voz en aplicaciones de escritorio o moviles mediante ONNX Runtime.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de archivos para construir indices de texto buscables en archivos de organismos publicos o medios de comunicacion.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real en entornos educativos o de atencion al publico.
- Integracion en sistemas de atencion al cliente: transcripcion de llamadas en hindi para analisis de calidad y cumplimiento normativo.
- Prototipado rapido en entornos sin GPU: la version int8 permite ejecutar el modelo en CPU con requisitos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,6 GB, por lo que la inferencia en fp32 requiere aproximadamente ese orden de memoria y la version int8 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: si, previsiblemente en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU gracias a ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, libreria `onnx-asr`, plugin `ovos-stt-plugin-onnx-asr`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-hi-onnx | Conformer CTC+RNN-T | Hindi | ONNX | MIT | no disponible |
| ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large | Conformer CTC+RNN-T | Hindi | PyTorch | no disponible en esta ficha | no disponible |
| Whisper large-v3 | Transformer encoder-decoder | Multilingue | PyTorch, ONNX, GGML | MIT | 30 s de audio |
| Vosk (modelos hindi) | Kaldi | Hindi | varios | Apache 2.0 | no disponible |

La comparativa con Whisper large-v3 es la mas relevante: Whisper cubre muchos mas idiomas y suele ofrecer buena precision general, mientras que este modelo esta especializado en hindi y su exportacion ONNX facilita el despliegue ligero. No se dispone de datos de WER comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta hindi; no se documenta multilingue.
- No se dispone de datos de WER ni de evaluacion de robustez ante ruido, acentos o audio telefónico.
- El modelo es una copia sin cambios de un repositorio de terceros; la responsabilidad del mantenimiento recae en el proyecto original.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base de AI4Bharat, que podrian diferir.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre un corpus concreto puede presentar sesgos dialectales o de dominio.
- Riesgo de alucinacion en transcripciones de audio de baja calidad o fuera de dominio.
- No se especifica la ventana maxima de audio procesable por llamada.
- El repositorio tiene cero descargas y cero likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-hi-onnx
- Repositorio original de OpenVoiceOS: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-hi-onnx
- Modelo base de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin OpenVoiceOS STT: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
