# flowmind-app/ai4bharat-indicconformer-ta-onnx

## Resumen

ai4bharat-indicconformer-ta-onnx es una exportacion a ONNX del modelo de reconocimiento automatico del habla (ASR) IndicConformer de AI4Bharat, especializado en tamil. Lo desarrolla originalmente AI4Bharat (IIT Madras) y esta version concreta la mantiene el proyecto OpenVoiceOS, con un espejo alojado por flowmind-app para evitar dependencias de repositorios de terceros. El modelo parte de `ai4bharat/indicconformer_stt_ta_hybrid_ctc_rnnt_large` y se ha convertido al formato ONNX para su uso con la libreria `onnx-asr` y el plugin de STT `ovos-stt-plugin-onnx-asr`.

La relevancia practica esta en que permite ejecutar ASR en tamil con un runtime ONNX ligero, sin necesidad de NeMo ni de PyTorch en produccion, y con pesos tanto en fp32 como en int8. El repositorio ocupa 0,6 GB, lo que sugiere un modelo de tamano medio (arquitectura Conformer "large" con cabeceras hibridas CTC y RNNT en el original). Es una pieza de infraestructura mas que un modelo de proposito general: resuelve transcripcion de voz en tamil para asistentes y pipelines de audio.

No se dispone de informacion sobre el numero exacto de parametros, la longitud de contexto de audio ni los datos de entrenamiento en la informacion proporcionada; la model card es minima y se limita a describir la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (NeMo Conformer CTC/RNNT hibrido en el original), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | fp32 e int8 (ambos incluidos en el repo) |
| Idiomas soportados | tamil (ta) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo original es un Conformer de AI4Bharat, una arquitectura que combina capas convolucionales con auto-atencion para capturar dependencias locales y globales en secuencias de audio. La variante de origen, `indicconformer_stt_ta_hybrid_ctc_rnnt_large`, emplea un esquema hibrido con dos cabeceras de decodificacion: CTC (Connectionist Temporal Classification) y RNNT (Recurrent Neural Network Transducer). Esta exportacion a ONNX conserva la funcionalidad del modelo para inferencia mediante `onnx-asr`.

No se dispone de informacion sobre el numero de tokens de audio usados en el entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino con RLHF/DPO (poco habitual en ASR). La model card no detalla innovaciones tecnicas adicionales mas alla de la conversion a ONNX con soporte de pesos int8 para reducir requisitos de computo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en tamil: transcripcion de audio a texto.
- Inferencia via ONNX Runtime, sin dependencia de PyTorch ni NeMo en tiempo de ejecucion.
- Soporte de pesos fp32 e int8 para balancear precision y velocidad.
- Integracion con la libreria `onnx-asr` y el plugin de OpenVoiceOS `ovos-stt-plugin-onnx-asr`.
- Uso como componente de STT en asistentes de voz (OpenVoiceOS).
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni reconocimiento multilingue.

## Casos de uso

- Transcripcion de audio en tamil para asistentes de voz: el modelo se integra como backend de STT en OpenVoiceOS mediante `ovos-stt-plugin-onnx-asr`, permitiendo dictado y comandos por voz en tamil.
- Subtitulado automatico de contenido en tamil: se puede procesar audio de video y generar transcripciones con un runtime ONNX ligero, sin infraestructura de GPU pesada.
- Pipelines de analitica de voz: transcripcion de llamadas o grabaciones para busqueda y mineria de texto, aprovechando la cuantizacion int8 para reducir coste por hora de audio.
- Despliegue en dispositivos de borde: al ser ONNX con pesos int8, puede ejecutarse en CPUs o hardware modesto donde PyTorch/NeMo no serian viables.
- Prototipado rapido de aplicaciones de voz en tamil: la API de `onnx-asr` permite cargar el modelo y transcribir con pocas lineas de codigo.
- Investigacion en ASR de lenguas indias: sirve como baseline reproducible en formato ONNX para comparar con otros sistemas de reconocimiento en tamil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 0,6 GB, por lo que la huella en memoria es moderada y compatible con CPU.
- GPU recomendadas: no se especifican; al ser ONNX, puede ejecutarse en CPU o GPU con ONNX Runtime (CUDA/TensorRT si se configura).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repo y la opcion int8, aunque no hay cifras confirmadas.
- Opciones de despliegue: ONNX Runtime (via `onnx-asr`), plugin `ovos-stt-plugin-onnx-asr`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-ta-onnx (este) | tamil | ONNX (fp32/int8) | MIT | no disponible | Exportacion ONNX de IndicConformer |
| ai4bharat/indicconformer_stt_ta_hybrid_ctc_rnnt_large | tamil | NeMo/PyTorch | no disponible en la informacion | no disponible | Modelo original, requiere NeMo |
| Otros ASR multilingues (p. ej. Whisper) | multilingue | varios | MIT | no disponible | No comparable directamente por cobertura de idiomas y arquitectura |

No se dispone de datos de rendimiento para una comparacion cuantitativa.

## Limitaciones y advertencias

- Cobertura limitada a tamil: no soporta otros idiomas.
- Model card minima: faltan detalles sobre datos de entrenamiento, sesgos y metricas, lo que dificulta evaluar su calidad de forma independiente.
- Riesgo de errores de transcripcion en audio con ruido, acentos o vocabulario tecnico, habitual en sistemas ASR.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo original de AI4Bharat antes de desplegar en produccion.
- Es un espejo de terceros: la version alojada por flowmind-app replica el repositorio de OpenVoiceOS sin cambios; la trazabilidad depende de esos repositorios.
- No se documentan garantias de mantenimiento ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-ta-onnx
- Repositorio de origen (espejo): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ta-onnx
- Modelo original: https://huggingface.co/ai4bharat/indicconformer_stt_ta_hybrid_ctc_rnnt_large
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin OpenVoiceOS: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
