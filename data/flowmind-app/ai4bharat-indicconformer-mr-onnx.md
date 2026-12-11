# flowmind-app/ai4bharat-indicconformer-mr-onnx

## Resumen

El modelo `ai4bharat-indicconformer-mr-onnx` es una exportación a formato ONNX del sistema de reconocimiento automático del habla (ASR) IndicConformer de AI4Bharat, especializado en el idioma maratí. Lo publica el usuario `flowmind-app` como copia espejo del repositorio original de OpenVoiceOS, con el objetivo de que la aplicación FlowMind no dependa de repositorios de terceros. Los pesos son idénticos a los del repositorio fuente y la licencia se mantiene (MIT).

Se trata de un modelo NeMo Conformer con cabecera CTC, exportado en dos variantes de precisión (fp32 e int8) para su uso con la librería `onnx-asr` y el plugin `ovos-stt-plugin-onnx-asr` de OpenVoiceOS. El repositorio ocupa aproximadamente 0,6 GB y está pensado para transcripción de audio en maratí dentro de pipelines ligeros de voz.

Su relevancia radica en que ofrece un modelo ASR de una de las lenguas indias con mayor número de hablantes en un formato portable (ONNX) y con cuantización int8 incluida, lo que permite desplegarlo en entornos sin GPU o con recursos limitados. No se dispone de información sobre arquitectura detallada, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con cabecera CTC (según tags: `nemo-conformer-ctc`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 e int8 (ambos incluidos en el repositorio) |
| Idiomas soportados | maratí (mr) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del modelo original `ai4bharat/indicconformer_stt_mr_hybrid_ctc_rnnt_large`, que según su nombre corresponde a una variante híbrida CTC + RNN-T de la familia IndicConformer de AI4Bharat, de tamaño "large". La exportación a ONNX se ha realizado para su uso con `onnx-asr` y el plugin de OpenVoiceOS, y se distribuyen pesos en fp32 e int8.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino supervisado o RLHF, ni de innovaciones técnicas específicas más allá de la propia arquitectura Conformer y la doble cabecera CTC/RNN-T del modelo fuente.

## Capacidades

- Reconocimiento automático del habla (ASR) en maratí.
- Transcripción de audio a texto mediante la API de `onnx_asr` (`model.recognize("audio.wav")`).
- Ejecución en formato ONNX con pesos fp32 e int8, lo que permite inferencia en CPU.
- Integración con el plugin de OpenVoiceOS `ovos-stt-plugin-onnx-asr` para asistentes de voz.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de audio en maratí en aplicaciones de voz: el modelo convierte grabaciones de voz a texto mediante `onnx_asr.load_model` y `recognize`, siendo adecuado por su formato ONNX y su soporte int8 para entornos con recursos limitados.
- Asistentes de voz de OpenVoiceOS: se integra directamente como plugin STT (`ovos-stt-plugin-onnx-asr`), lo que permite añadir reconocimiento en maratí a un asistente doméstico sin depender de servicios en la nube.
- Subtitulado y transcripción de reuniones en maratí: al ejecutarse en CPU con pesos int8, puede desplegarse en servidores modestos para procesar grabaciones por lotes.
- Digitalización de contenido audiovisual en maratí: útil para archivos, medios de comunicación o instituciones que necesiten indexar audio en esta lengua.
- Aplicaciones móviles o de borde con ONNX Runtime: el formato ONNX y la variante int8 facilitan el despliegue en dispositivos sin GPU.
- Pipelines de procesamiento de voz en producción sin dependencia de terceros: al ser una copia espejo alojada por FlowMind, permite fijar la revisión y evitar dependencias externas en el flujo de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un modelo ASR de tamaño "large" exportado a ONNX con variante int8, puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles en la información proporcionada; el formato ONNX permite inferencia tanto en CPU como en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí en su variante int8, aunque no se dispone de cifras de memoria confirmadas.
- Opciones de despliegue: `onnx-asr` (librería de inferencia), `ovos-stt-plugin-onnx-asr` (plugin de OpenVoiceOS) y ONNX Runtime en general.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-mr-onnx (este) | Maratí | ONNX | fp32, int8 | MIT | Hugging Face (FlowMind) |
| ai4bharat/indicconformer_stt_mr_hybrid_ctc_rnnt_large | Maratí | NeMo (formato original) | no disponible | no disponible en la información | Hugging Face (AI4Bharat) |
| OpenVoiceOS/ai4bharat-indicconformer-mr-onnx | Maratí | ONNX | fp32, int8 | MIT | Hugging Face (OpenVoiceOS) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre el idioma maratí; no es multilingüe.
- No se dispone de información sobre sesgos, tasas de alucinación ni robustez ante ruido o acentos.
- Es una copia espejo sin modificaciones; cualquier problema del modelo fuente se hereda.
- No se han publicado benchmarks ni métricas de precisión (WER) en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo fuente de AI4Bharat antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Al ser una exportación ONNX, las capacidades quedan limitadas a la inferencia ASR; no soporta otras tareas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-mr-onnx
- Repositorio fuente en OpenVoiceOS: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-mr-onnx
- Modelo original de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_mr_hybrid_ctc_rnnt_large
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin OpenVoiceOS STT: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
