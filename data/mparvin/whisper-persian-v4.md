# mparvin/whisper-persian-v4

## Resumen

whisper-persian-v4 es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla openai/whisper-large-v3, desarrollado por el usuario mparvin. Su objetivo es adaptar el modelo multilingüe original de OpenAI al idioma persa (farsi), mejorando la precisión de transcripción en ese idioma concreto. El modelo parte de la arquitectura Whisper-large-v3, un transformer encoder-decoder de aproximadamente 1.540 millones de parámetros, y se entrena sobre el dataset nezamisafa/ASR_fa_v1.

La relevancia de este modelo reside en que Whisper-large-v3, aunque multilingüe, no está optimizado específicamente para persa; el ajuste fino sobre un corpus dedicado reduce la tasa de error de palabras (WER) en el conjunto de evaluación hasta el 8,73 %. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de transcripción.

El repositorio tiene un tamaño de 6,2 GB y los pesos están en formato safetensors, compatibles con la librería transformers. Se trata de un modelo de nicho, con pocas descargas y un único "me gusta" en el momento de la consulta, lo que sugiere que es un experimento reciente del autor más que un modelo ampliamente validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper-large-v3: un transformer encoder-decoder con atención estándar, diseñado para recibir espectrogramas de audio y generar transcripciones de texto. Whisper-large-v3 tiene 1.543.490.560 parámetros y está preentrenado por OpenAI sobre una gran cantidad de audio multilingüe con supervisión débil. El ajuste fino de mparvin mantiene esa arquitectura y solo modifica los pesos mediante entrenamiento supervisado sobre el dataset nezamisafa/ASR_fa_v1.

Según la model card, el entrenamiento se realizó con los siguientes hiperparámetros: learning rate de 1e-05, batch size de entrenamiento de 16, batch size de evaluación de 8, semilla 42, optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal con 500 pasos de warmup, 5000 pasos de entrenamiento y precisión mixta nativa (AMP). No se documenta el número de tokens de audio ni la composición detallada del dataset, ni si hubo RLHF o DPO (en un modelo ASR no es lo habitual). La evolución del entrenamiento muestra una reducción del WER desde 17,11 % en el paso 1000 hasta 8,73 % en el paso 5000, con una loss de validación de 0,0858.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa: transcripción de audio a texto en farsi.
- Generación de transcripciones con puntuación y segmentación por segmentos de audio de hasta 30 segundos, comportamiento propio de Whisper.
- Soporte de audio de entrada mediante la pipeline `automatic-speech-recognition` de transformers.
- Capacidad multilingüe limitada: el ajuste fino está orientado a persa; el resto de idiomas del modelo base no se garantiza.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de propósito general).
- No se documenta modo "thinking", visión ni audio más allá de la transcripción.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo convierte audio de reuniones en texto con un WER de referencia del 8,73 % sobre el conjunto de test, adecuado para actas y resúmenes posteriores.
- Subtitulado automático de vídeo en farsi: se puede integrar en pipelines de generación de subtítulos para contenido audiovisual persa, segmentando el audio en ventanas de 30 segundos.
- Atención al cliente en persa: transcripción de llamadas o mensajes de voz para su análisis y enrutamiento, aprovechando la licencia Apache 2.0 para uso comercial.
- Archivado y búsqueda de contenido audio: convertir grabaciones históricas en persa a texto indexable, facilitando búsquedas por palabras clave.
- Investigación lingüística: generación de corpus transcritos de persa para estudios fonéticos o de procesamiento del lenguaje natural.
- Accesibilidad: transcripción en tiempo casi real de audio persa para personas con discapacidad auditiva, desplegando el modelo con transformers o un servidor de inferencia compatible.
- Evaluación comparativa de ASR en persa: servir como referencia de ajuste fino frente a otros modelos Whisper adaptados al farsi.

## Benchmarks y rendimiento

Los datos provienen del model-index declarado por el autor (no verificados por un tercero). El conjunto de evaluación es nezamisafa/ASR_fa_v1, configuración fa, split test.

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| whisper-persian-v4 (mparvin) | ASR_fa_v1 (fa, test) | WER | 8,73 % |

La model card también reporta la evolución del WER durante el entrenamiento:

| Paso | Epoca | Validation loss | WER |
|---|---|---|---|
| 1000 | 0,597 | 0,1537 | 17,11 % |
| 2000 | 1,194 | 0,1156 | 12,62 % |
| 3000 | 1,791 | 0,0965 | 11,20 % |
| 4000 | 2,388 | 0,0877 | 9,40 % |
| 5000 | 2,985 | 0,0858 | 8,73 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para los pesos (1.543 millones de parámetros × 2 bytes), más overhead de activaciones y del encoder de audio; en la práctica se recomienda al menos 6-8 GB de VRAM.
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos, más overhead; podría ejecutarse en GPUs consumer con 4-6 GB.
- GPU recomendadas: NVIDIA A100, H100 o L4 para producción; RTX 4090, RTX 3090 o RTX 4070 para desarrollo y despliegue en consumer.
- Cabe en GPUs consumer: sí, en tarjetas con 8 GB o más en fp16; en 8 bits podría caber en 6 GB.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM (soporte ASR limitado, verificar), TGI (soporte de Whisper), llama.cpp/Ollama (requiere conversión a GGUF, no documentada), Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER (persa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-persian-v4 (mparvin) | 1.543 M | 30 s por segmento | 8,73 % (ASR_fa_v1) | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | 30 s por segmento | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros ajustes Whisper para persa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos ajustados a persa en la información proporcionada, por lo que la comparación cuantitativa con otras alternativas queda como no disponible.

## Limitaciones y advertencias

- El WER de 8,73 % está declarado por el autor y marcado como no verificado (`verified: false`); conviene validarlo de forma independiente antes de usarlo en producción.
- El ajuste fino está orientado exclusivamente a persa; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente en segmentos con ruido o silencios.
- La model card está generada automáticamente y contiene secciones "More information needed"; no se documentan sesgos, composición del dataset ni limitaciones específicas.
- No se documenta el tamaño ni la procedencia del dataset de entrenamiento, lo que dificulta evaluar posibles sesgos de dominio o de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de openai/whisper-large-v3 conviene revisar las condiciones del modelo base (también Apache 2.0).
- El repositorio tiene muy pocas descargas e interacciones, por lo que no hay validación comunitaria ni reportes de uso en producción.
- No se documentan cuantizaciones GGUF ni formatos alternativos, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mparvin/whisper-persian-v4
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/nezamisafa/ASR_fa_v1
