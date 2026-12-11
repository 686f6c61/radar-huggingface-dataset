# flowmind-app/ai4bharat-indicconformer-ml-onnx

## Resumen

El modelo `ai4bharat-indicconformer-ml-onnx` es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) `ai4bharat/indicconformer_stt_ml_hybrid_ctc_rnnt_large`, desarrollado originalmente por AI4Bharat para la transcripción de malayalam. La versión aquí descrita es un espejo alojado por la organización flowmind-app, que mantiene una copia sin modificar del repositorio original de OpenVoiceOS para que su aplicación no dependa de repositorios de terceros.

El modelo emplea una arquitectura NeMo Conformer con cabecera CTC (y, en origen, también RNNT en configuración híbrida), orientada específicamente al reconocimiento de voz en malayalam, un idioma de la familia drávida con aproximadamente 38 millones de hablantes. Su relevancia radica en que proporciona una vía de despliegue ligera y portable mediante ONNX Runtime, con pesos tanto en fp32 como en int8, lo que facilita su integración en entornos sin GPU o con recursos limitados.

El repositorio ocupa aproximadamente 0,6 GB y se distribuye bajo licencia MIT. Está pensado para su uso a través de la librería `onnx-asr` y del plugin de reconocimiento de voz `ovos-stt-plugin-onnx-asr` de OpenVoiceOS, lo que lo hace adecuado para asistentes de voz y sistemas de transcripción embebidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer CTC (exportado a ONNX; origen híbrido CTC/RNNT) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, procesa audio por ventanas) |
| Tipos de cuantización | fp32 e int8 |
| Idiomas soportados | malayalam (ml) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo original es un Conformer de NVIDIA NeMo con cabecera CTC, exportado a formato ONNX para su uso con ONNX Runtime. La variante de origen, `indicconformer_stt_ml_hybrid_ctc_rnnt_large`, combina decodificación CTC y RNNT (transducer) en una configuración híbrida; la exportación aquí descrita se etiqueta como `nemo-conformer-ctc`, por lo que la ruta de inferencia disponible en ONNX corresponde a la cabecera CTC. El modelo forma parte de la familia IndicConformer de AI4Bharat, diseñada para lenguas de la India.

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia exportación a ONNX con cuantización int8, que reduce el peso y acelera la inferencia en CPU.

## Capacidades

- Reconocimiento automático del habla (ASR) en malayalam, con transcripción de audio a texto.
- Decodificación CTC sobre representaciones acústicas generadas por el encoder Conformer.
- Dos variantes de pesos (fp32 e int8) para equilibrar precisión y eficiencia.
- Integración con la librería `onnx-asr` mediante una única llamada a `load_model` y `recognize`.
- Compatibilidad con el plugin de STT de OpenVoiceOS (`ovos-stt-plugin-onnx-asr`).
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Asistentes de voz en malayalam: el modelo transcribe las órdenes del usuario para que un asistente (por ejemplo, basado en OpenVoiceOS) las procese, gracias a su integración directa con el plugin de STT.
- Subtitulado y transcripción de reuniones: permite convertir grabaciones de audio en malayalam a texto para actas o subtítulos, ejecutándose en CPU con los pesos int8.
- Atención al cliente en centros de llamadas: transcripción de conversaciones telefónicas en malayalam para análisis de calidad y generación de registros.
- Aplicaciones móviles o embebidas: al exportarse a ONNX y ofrecer cuantización int8, puede desplegarse en dispositivos con recursos limitados sin GPU.
- Archivado y búsqueda de contenido audiovisual: indexación de audio en malayalam para permitir búsquedas por texto en bibliotecas de medios.
- Investigación lingüística: generación de corpus transcritos de malayalam para estudios fonéticos o de procesamiento del lenguaje.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en entornos de habla malayalam.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo (0,6 GB en el repositorio, con pesos fp32 e int8) requiere previsiblemente menos de 2 GB de VRAM, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible; al ser un modelo pequeño exportado a ONNX, puede ejecutarse en CPU y en GPU de gama baja, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de memoria, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime a través de `onnx-asr` y del plugin `ovos-stt-plugin-onnx-asr`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-ml-onnx (este) | Conformer CTC (ONNX) | malayalam | ONNX (fp32/int8) | MIT | Hugging Face |
| ai4bharat/indicconformer_stt_ml_hybrid_ctc_rnnt_large | Conformer híbrido CTC/RNNT | malayalam | NeMo | no disponible | Hugging Face |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingüe (incluye malayalam) | múltiples | MIT | Hugging Face / OpenAI |

La comparación con Whisper es orientativa: se trata de un modelo multilingüe de propósito general, mientras que este modelo está especializado en malayalam y optimizado para despliegue ligero en ONNX. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Especializado exclusivamente en malayalam; no transcribe otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos de habla, puede presentar sesgos dialectales o de género no evaluados.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico.
- No se especifican limitaciones de longitud de audio ni de contexto; el rendimiento puede degradarse en grabaciones muy largas.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo original de AI4Bharat, ya que este repositorio es una copia sin modificar.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria documentada.
- La fecha de creación indicada (2026) es futura respecto a la información habitual; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-ml-onnx
- Repositorio original de OpenVoiceOS: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ml-onnx
- Modelo de origen de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_ml_hybrid_ctc_rnnt_large
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin de STT de OpenVoiceOS: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
