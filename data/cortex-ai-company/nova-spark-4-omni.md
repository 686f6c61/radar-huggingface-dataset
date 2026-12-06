# Cortex-AI-Company/NOVA-Spark-4-Omni

## Resumen

NOVA-Spark-4-Omni es un ajuste fino de LiquidAI/LFM3-Omni-2B, un modelo multimodal de tipo omni (texto, imagen y audio) desarrollado por el usuario Cortex-AI-Company. El modelo base pertenece a la familia LFM3 de Liquid AI y emplea una arquitectura híbrida propietaria de la que no se detallan especificaciones en la información disponible. El ajuste se realizó mediante LoRA con rango 8, fusionado posteriormente en los pesos en precisión BF16, y afecta únicamente a la salida de texto; la generación de voz no fue reentrenada.

El modelo resuelve tareas de conversación multimodal imagen-texto y presumiblemente audio-texto, heredadas del modelo base, con un total de 2.166.928.384 parámetros (aproximadamente 2,17 mil millones). El repositorio ocupa 9,1 GB e incluye pesos en safetensors y GGUF, lo que facilita su despliegue tanto en transformers como en entornos de inferencia optimizados.

Su relevancia es limitada en el momento de la publicación: cuenta con cero descargas y cero "me gusta", y la model card está mayoritariamente en ruso y con escasa documentación técnica. La licencia LFM Open License v1.0 impone restricciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3, tipo omni multimodal; probable arquitectura híbrida propietaria) |
| Parametros totales | 2.166.928.384 (~2,17 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en el repositorio; cuantizaciones concretas no especificadas |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo multimodal de la familia LFM3 de Liquid AI etiquetado como `lfm3_omni` y con pipeline `image-text-to-text`. La información proporcionada no detalla la arquitectura interna del modelo base (si es transformer puro, híbrido con capas recurrentes o SSM), ni el número de tokens de entrenamiento, ni la composición del corpus original.

El ajuste fino se realizó con LoRA de rango 8 sobre los pesos del modelo base, fusionando después los adaptadores en BF16. Los datasets empleados fueron `yahma/alpaca-cleaned`, `mlabonne/FineTome-100k` y `hf-internal-testing/librispeech_asr_dummy`. El primero y el segundo son corpus de instrucciones en texto; el tercero es un conjunto de prueba de reconocimiento de voz de LibriSpeech. Según la model card, solo se ajustó la salida de texto y no la generación de voz. No se documentan etapas de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto conversacional e instrucciones, heredada del ajuste sobre alpaca-cleaned y FineTome-100k.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), según la etiqueta del modelo.
- Procesamiento de audio, dado que el modelo base es de tipo omni y se incluyó un dataset de ASR en el ajuste; el alcance exacto no está documentado.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue gestionado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión avanzada o audio de salida: no disponible; la model card indica explícitamente que la generación de voz no fue reentrenada.

## Casos de uso

- Asistente conversacional multimodal en prototipos: el modelo puede recibir imágenes y texto y devolver respuestas textuales, adecuado para demos de chat que combinen capturas o fotografías con preguntas en lenguaje natural.
- Transcripción y comprensión de audio en entornos de prueba: al derivar de un modelo omni y haberse incluido un dataset de ASR, puede emplearse para experimentar con entrada de voz y salida de texto, siempre validando la calidad real.
- Clasificación y descripción de imágenes en pipelines de preprocesado: útil para etiquetar contenido visual con descripciones generadas, integrándolo en flujos de datos donde el volumen no exija modelos de mayor tamaño.
- Generación de respuestas guiadas por instrucciones en texto: el ajuste sobre alpaca-cleaned y FineTome-100k permite usarlo como modelo de instrucciones ligero para tareas de redacción, resumen o reescritura.
- Despliegue en hardware de gama media: con ~2,17 B de parámetros y pesos GGUF, puede ejecutarse en GPUs de consumo para experimentación local o en el borde, sin depender de infraestructura de centro de datos.
- Evaluación comparativa de ajustes LoRA: sirve como caso de estudio de cómo un LoRA de rango 8 fusionado afecta al comportamiento de un modelo omni, útil en investigación sobre ajuste eficiente.
- Integración en endpoints compatibles: al estar marcado como `endpoints_compatible`, puede desplegarse en plataformas de inferencia gestionada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,3 GB solo para pesos (2,17 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,2 GB para pesos; en 4 bits, en torno a 1,1 GB, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante); A100 o H100 no son necesarias por tamaño, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en BF16 y en tarjetas con 4-6 GB usando GGUF cuantizado.
- Opciones de despliegue: transformers con `trust_remote_code=True` (según la model card), llama.cpp u Ollama para los pesos GGUF, y endpoints compatibles con la plataforma de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA-Spark-4-Omni | ~2,17 B | no disponible | LFM Open License v1.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM3-Omni-2B (base) | ~2 B (no confirmado) | no disponible | LFM Open License v1.0 | Hugging Face |
| Qwen2-VL-2B | ~2 B | no disponible en esta ficha | Apache 2.0 (según versión) | Hugging Face |
| SmolVLM-2B | ~2 B | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos multimodales de ~2 B) es aproximada: no se dispone de datos de rendimiento del modelo evaluado ni de especificaciones de contexto del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Documentación muy escasa: la model card está parcialmente en ruso y no detalla arquitectura, contexto, idiomas ni datos de entrenamiento completos.
- Sin validación comunitaria: cero descargas y cero "me gusta" en el momento de la consulta; no hay evidencia de uso en producción.
- El ajuste solo cubre la salida de texto; la generación de voz del modelo base no fue reentrenada y su comportamiento puede haberse degradado o no estar garantizado.
- Riesgo de alucinación inherente a los modelos de ~2 B, acentuado por un ajuste fino sobre datasets de instrucciones generales sin etapa de alineación documentada.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Idiomas soportados no disponibles; el ajuste se hizo sobre datasets mayoritariamente en inglés (alpaca-cleaned, FineTome-100k), lo que puede limitar el rendimiento en castellano.
- Licencia LFM Open License v1.0: conviene revisar sus términos en el enlace oficial antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de desplegar en entornos sensibles.
- Fecha de creación del repositorio en 2026 y ausencia de actualizaciones posteriores: posible falta de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cortex-AI-Company/NOVA-Spark-4-Omni
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LICENSE
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Dataset librispeech_asr_dummy: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
