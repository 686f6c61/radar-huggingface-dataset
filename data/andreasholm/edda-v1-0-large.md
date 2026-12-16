# AndreasHolm/edda-v1.0-large

## Resumen

Edda v1.0 large es un modelo de reconocimiento automático del habla (ASR) en danés, desarrollado por AndreasHolm como un ajuste fino (fine-tuning) de `openai/whisper-large-v3`. Está orientado a la transcripción de audio en lengua danesa y se distribuye en formato compatible con la librería `transformers` mediante pesos `safetensors`.

El modelo cuenta con aproximadamente 1.543 millones de parámetros y ocupa 3,1 GB en el repositorio de Hugging Face. La model card es mínima ("Coming soon"), por lo que no se han publicado detalles sobre el proceso de entrenamiento, los datos utilizados ni resultados de evaluación. Su relevancia radica en ser una alternativa especializada para ASR en danés, un idioma con menos recursos que el inglés dentro del ecosistema Whisper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parámetros totales | 1.543.490.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper-large-v3 admite ventanas de audio de 30 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | danés (da) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para transcripción y traducción de voz. El ajuste fino se ha realizado sobre el checkpoint base de Whisper large-v3, según los metadatos del Hub (`base_model:finetune:openai/whisper-large-v3`).

No se ha publicado información sobre el número de tokens de audio utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica únicamente que parte de las transcripciones de entrenamiento toman su puntuación y capitalización del dataset MOSEL (CC BY 4.0). No se documentan innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento automático del habla en danés.
- Transcripción de audio con puntuación y capitalización (heredadas parcialmente del dataset MOSEL).
- Compatibilidad con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en danés: el modelo puede convertir grabaciones de audio en texto con puntuación y mayúsculas, aprovechando la ventana de 30 s de Whisper y el procesamiento por segmentos.
- Subtitulado automático de contenido audiovisual danés: útil para generar subtítulos en plataformas de vídeo o archivos de medios.
- Atención al cliente con voz: integración en sistemas de call center para transcribir llamadas en danés y alimentar análisis posteriores.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en entornos danófonos.
- Archivado y búsqueda de contenido hablado: transcripción de podcasts o emisiones de radio en danés para indexación y búsqueda textual.
- Investigación lingüística: generación de corpus transcritos en danés a partir de grabaciones, con posible uso en estudios fonéticos o de análisis del discurso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo (1.543 M de parámetros, 3,1 GB en safetensors), se estima que en precisión completa (fp32) requeriría alrededor de 6 GB de VRAM, y en fp16 aproximadamente 3 GB.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3090 o RTX 4090 en fp16, y potencialmente en GPUs con 8 GB o más según la cuantización.
- Cabe en GPU consumer: probablemente sí en GPUs con 8 GB o más en fp16, aunque no hay confirmación oficial.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edda v1.0 large | 1.543 M | no disponible (Whisper: 30 s de audio) | danés | no disponible | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | 30 s de audio | multilingüe | MIT (según el modelo base) | Hugging Face |
| Modelos ASR daneses específicos | no disponible | no disponible | danés | no disponible | no disponible |

El modelo base `openai/whisper-large-v3` es la referencia directa; Edda v1.0 large se presenta como un ajuste fino especializado en danés. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La model card está prácticamente vacía ("Coming soon"), lo que impide conocer detalles de entrenamiento, evaluación y uso previsto.
- No se especifica la licencia, lo que supone un riesgo para uso comercial hasta que se aclare.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio ambiguos o con ruido.
- Limitado al idioma danés; no se garantiza un buen rendimiento en otros idiomas.
- Ventana de contexto de audio limitada a 30 s por segmento (heredada de Whisper), lo que requiere segmentación para audios largos.
- Sin benchmarks publicados, no es posible verificar mejoras frente al modelo base.
- Sesgos desconocidos por falta de documentación sobre los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/AndreasHolm/edda-v1.0-large
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset MOSEL: https://huggingface.co/datasets/FBK-MT/mosel
