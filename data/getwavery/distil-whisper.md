# getwavery/distil-whisper

## Resumen

distil-whisper es una conversión a formato GGUF del modelo distil-whisper/distil-large-v3, publicada por el usuario getwavery para su uso con transcribe.cpp 0.6.0, el motor de transcripción que alimenta Wavery Studio. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución cuantizada del checkpoint destilado de Whisper large-v3 desarrollado originalmente por el equipo de distil-whisper (Hugging Face, con participación de autores como Sanchit Gandhi). El problema que resuelve es el de ofrecer un artefacto de inferencia ligero y reproducible para reconocimiento automático de voz en entornos donde no se dispone de infraestructura Python/PyTorch.

El modelo base distil-large-v3 es una versión destilada de Whisper large-v3 que reduce el número de capas del decodificador de 32 a 2, manteniendo el encoder, lo que rebaja los parámetros a aproximadamente 756 millones y acelera la inferencia entre 5 y 6 veces respecto al original con una degradación mínima de WER. Esta conversión concreta emplea cuantización Q6_K y ocupa 649.351.904 bytes (unos 0,6 GB), lo que la hace apta para ejecución en CPU y en GPU de gama consumer.

La relevancia actual del artefacto radica en su formato inmutable y versionado: cada fichero GGUF lleva la versión en el nombre y nunca se sobrescribe, lo que facilita la trazabilidad en pipelines de producción. Está pensado específicamente para transcribe.cpp, no para llama.cpp ni para Whisper.cpp genérico, lo que conviene tener en cuenta al integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado: encoder completo, decoder reducido a 2 capas) |
| Parametros totales | 756.431.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, heredada de Whisper) |
| Tipos de cuantizacion | Q6_K (unica publicada en este repo) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base distil-large-v3 soporta multilingue, pero el autor no lo declara) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `distil-large-v3-Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es distil-large-v3, una destilación de Whisper large-v3 en la que se conserva el encoder original y se reduce el decodificador de 32 a 2 capas. El entrenamiento de destilación se realiza sobre pares de pseudo-etiquetas generadas por el modelo profesor y datos de audio reales, con el objetivo de igualar la distribución de salida del profesor minimizando la divergencia entre logits. El resultado es un modelo de aproximadamente 756 millones de parámetros que mantiene la arquitectura encoder-decoder estándar de Whisper, con atención completa y sin mecanismos experimentales como atención lineal o SSM.

Esta publicación concreta no aporta información sobre el proceso de entrenamiento: es únicamente una conversión de pesos a GGUF con cuantización Q6_K, realizada para transcribe.cpp 0.6.0. No se documentan en la model card detalles sobre el dataset de destilación, el número de tokens de audio, ni si hubo ajuste fino posterior con RLHF o DPO (Whisper no emplea RLHF en su pipeline habitual). La innovación técnica relevante aquí es la propia destilación del decodificador, que reduce el coste de inferencia manteniendo la calidad del encoder para la representación acústica.

## Capacidades

- Reconocimiento automático de voz (ASR) en formato encoder-decoder, orientado a transcripción de audio.
- Transcripción por segmentos de hasta 30 segundos, con marcas de tiempo a nivel de segmento (heredadas de Whisper).
- Soporte multilingüe heredado del modelo base distil-large-v3 (el autor no declara la lista concreta de idiomas en esta conversión).
- Detección de idioma y traducción al inglés, en la medida en que el modelo base las soporte (no verificado en esta conversión).
- Ejecución nativa en transcribe.cpp 0.6.0, sin dependencia de PyTorch ni de Python en tiempo de inferencia.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No se documentan capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo puede procesar audio de hasta 30 s por segmento en CPU o GPU consumer gracias a su tamano de 0,6 GB en Q6_K, sin enviar datos a la nube.
- Subtitulado automático de vídeo en pipelines de edición: la salida con marcas de tiempo por segmento permite generar ficheros SRT directamente desde transcribe.cpp.
- Transcripción embebida en aplicaciones de escritorio: al no requerir Python ni PyTorch, se puede integrar como biblioteca nativa en herramientas de escritorio o móviles.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la cuantización Q6_K y el reducido número de parámetros permiten ejecutar la inferencia en CPU con un consumo de memoria moderado.
- Indexación y búsqueda de contenido hablado: transcribir archivos de audio de un repositorio documental para alimentar un motor de búsqueda de texto completo.
- Asistentes de accesibilidad: generar transcripciones en tiempo real de conversaciones presenciales o llamadas, con latencia baja gracias a la destilación del decodificador.
- Preprocesado de datasets de audio para investigación: convertir grandes volúmenes de audio a texto con un modelo ligero antes de un análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni comparativas con otros modelos; únicamente documenta el tamaño del fichero, la cuantización y el hash SHA-256.

## Requisitos de hardware

- VRAM estimada: al tratarse de un fichero de 649 MB en Q6_K, la inferencia requiere aproximadamente 0,7-1 GB de memoria, dependiendo del búfer de audio y de la implementación de transcribe.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se beneficia de GPUs modernas (RTX 3060 en adelante) pero no las necesita.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer de los últimos diez años, e incluso en iGPU con memoria unificada.
- Opciones de despliegue: transcribe.cpp 0.6.0 es el motor previsto por el autor. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, dado que el formato GGUF de este repo está adaptado a transcribe.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/distil-whisper (esta ficha) | 756 M | 30 s/segmento | GGUF Q6_K | MIT | Hugging Face |
| distil-whisper/distil-large-v3 (original) | 756 M | 30 s/segmento | safetensors | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s/segmento | safetensors | MIT | Hugging Face |
| openai/whisper-small | 244 M | 30 s/segmento | safetensors | MIT | Hugging Face |

La comparación con whisper-large-v3 es la más directa: comparten encoder y tarea, pero el destilado reduce el decodificador y por tanto el coste computacional. Frente a whisper-small, esta conversión ofrece mayor capacidad (756 M frente a 244 M) a costa de un fichero algo mayor. No se dispone de datos de WER para esta conversión concreta, por lo que la comparación de rendimiento queda pendiente de validación empírica.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado: cualquier sesgo o limitación del modelo base distil-large-v3 se hereda sin cambios.
- Riesgo de alucinación en audio con ruido, silencios largos o música, comportamiento conocido en la familia Whisper.
- La ventana de audio es de 30 segundos por segmento; audios más largos requieren segmentación previa por parte del motor de inferencia.
- La lista de idiomas soportados no está declarada en esta conversión; conviene verificar el comportamiento multilingüe antes de usarla en producción con idiomas distintos del inglés.
- El formato GGUF está adaptado a transcribe.cpp 0.6.0; no se garantiza su carga en llama.cpp, Ollama u otros motores GGUF.
- Licencia MIT: permite uso comercial y modificación, pero requiere conservar la atribución a los autores originales del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se proporcionan métricas de calidad (WER) para esta cuantización Q6_K concreta, por lo que la degradación respecto al modelo original no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/distil-whisper
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3
- Revisión concreta del modelo base: https://huggingface.co/distil-whisper/distil-large-v3/tree/8d451f7dd78e428d06b6b2f4ee2b2b43f24932f5
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Whisper large-v3 (OpenAI): https://huggingface.co/openai/whisper-large-v3
