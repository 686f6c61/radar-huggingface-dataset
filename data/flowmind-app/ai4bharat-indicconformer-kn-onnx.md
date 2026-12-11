# flowmind-app/ai4bharat-indicconformer-kn-onnx

## Resumen

El modelo `ai4bharat-indicconformer-kn-onnx` es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) IndicConformer de AI4Bharat, especializado en el idioma kannada (kn). Lo publica el usuario `flowmind-app` como copia de un repositorio previo de OpenVoiceOS, con el objetivo de que la aplicación FlowMind no dependa de repositorios de terceros. Los pesos son idénticos al original; solo cambia el alojamiento.

El modelo está pensado para su uso con la librería `onnx-asr` y el plugin de STT `ovos-stt-plugin-onnx-asr` de OpenVoiceOS, lo que lo convierte en un componente listo para integrarse en asistentes de voz y sistemas de transcripción basados en ONNX Runtime. Se distribuye en dos variantes de precisión, fp32 e int8, lo que permite equilibrar calidad y coste computacional según el despliegue.

La relevancia actual del modelo radica en su naturaleza ligera (repo de 0,6 GB) y en su enfoque hacia un idioma de bajos recursos como el kannada, dentro del ecosistema IndicConformer de AI4Bharat. No obstante, la información pública disponible es muy limitada: no se detallan parámetros, contexto ni métricas de rendimiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (NeMo Conformer CTC/híbrido, según tag `nemo-conformer-ctc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | fp32 e int8 (pesos incluidos en el repo) |
| Idiomas soportados | Kannada (kn) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo original es IndicConformer de AI4Bharat, una arquitectura Conformer (combinación de convoluciones y self-attention) empleada para reconocimiento del habla. El nombre del modelo fuente, `indicconformer_stt_kn_hybrid_ctc_rnnt_large`, indica que se trata de una variante híbrida que combina CTC y RNNT (transducer) y de tamaño "large". La exportación a ONNX conserva la topología del modelo original y añade los pesos en fp32 e int8 para su ejecución con ONNX Runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, ya que la model card no los detalla. La innovación técnica destacable es la conversión a ONNX con cuantización int8, que facilita el despliegue en entornos sin GPU dedicada y en plugins de OpenVoiceOS.

## Capacidades

- Reconocimiento automático del habla (ASR) en kannada.
- Transcripción de audio a texto mediante la API `onnx_asr.load_model(...).recognize("audio.wav")`.
- Ejecución con ONNX Runtime, tanto en CPU como en GPU según el proveedor configurado.
- Dos niveles de precisión (fp32 e int8) para ajustar calidad frente a latencia y memoria.
- Integración con el plugin de STT de OpenVoiceOS (`ovos-stt-plugin-onnx-asr`).
- No se documentan capacidades de traducción, diarización, puntuación automática ni marcas de tiempo.

## Casos de uso

- Transcripción de audio en kannada para asistentes de voz: el modelo se integra mediante `onnx-asr` y el plugin de OpenVoiceOS, permitiendo convertir comandos o dictado en texto dentro de un asistente doméstico.
- Subtitulado de vídeos y reuniones en kannada: al ser un modelo ASR ligero (0,6 GB), puede ejecutarse en servidores modestos para generar transcripciones de contenido audiovisual.
- Indexación y búsqueda de archivos de audio: la transcripción resultante se puede almacenar y consultar en sistemas de búsqueda textual.
- Automatización de atención al cliente en kannada: transcripción de llamadas o mensajes de voz para su enrutamiento y análisis posterior.
- Investigación lingüística y creación de corpus: útil para proyectos que necesiten transcribir grandes volúmenes de audio en kannada con un modelo de código abierto.
- Despliegue en dispositivos de borde: la variante int8 permite ejecutar la inferencia en CPU o en hardware con recursos limitados, sin depender de GPUs de altas prestaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa 0,6 GB e incluye pesos fp32 e int8, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no especificadas por el autor; al ser un modelo ONNX, puede ejecutarse en GPU con los proveedores de ONNX Runtime (CUDA, TensorRT) si están disponibles.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de memoria, aunque no se documenta el mínimo exacto.
- Opciones de despliegue: ONNX Runtime, `onnx-asr`, `ovos-stt-plugin-onnx-asr`; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-kn-onnx (este) | Kannada | Conformer CTC/RNNT híbrido | ONNX (fp32/int8) | MIT | Hugging Face |
| OpenVoiceOS/ai4bharat-indicconformer-kn-onnx | Kannada | Conformer CTC/RNNT híbrido | ONNX | MIT | Hugging Face |
| ai4bharat/indicconformer_stt_kn_hybrid_ctc_rnnt_large | Kannada | Conformer CTC/RNNT híbrido | pesos originales (no ONNX) | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre el idioma kannada; no es multilingüe.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de un idioma concreto puede presentar sesgos dialectales o de dominio.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados.
- La model card no detalla el dataset de entrenamiento ni las condiciones de evaluación, lo que dificulta estimar su robustez.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo original de AI4Bharat antes de un uso comercial a gran escala.
- El repositorio es una copia de un tercero (OpenVoiceOS) y no incluye documentación adicional sobre el proceso de exportación o validación.
- No se especifican requisitos mínimos de hardware ni latencias, lo que obliga a realizar pruebas propias antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-kn-onnx
- Repositorio fuente: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-kn-onnx
- Modelo original: https://huggingface.co/ai4bharat/indicconformer_stt_kn_hybrid_ctc_rnnt_large
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin OpenVoiceOS: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
