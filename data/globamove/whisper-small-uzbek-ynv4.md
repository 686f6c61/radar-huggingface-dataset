# GlobaMove/whisper-small-uzbek-ynv4

## Resumen

Whisper Small · Uzbek v4 es un checkpoint de reconocimiento automático del habla (ASR) derivado de la arquitectura Whisper Small de OpenAI, especializado en la transcripción de uzbeko (`uz`). Lo publica la organización GlobaMove como una réplica de pesos y ficheros de procesador del checkpoint original de Yorkinjon (`Yorkinjon/whisper-small-uzbek-ynv4`), a su vez ajustado fino desde `Yorkinjon/whisper-small-uzbek-ynv3`.

El modelo resuelve la conversión de audio en texto para uzbeko, un idioma de bajos recursos donde los modelos multilingües genéricos suelen presentar tasas de error elevadas. Con 241.734.912 parámetros y un tamaño de repositorio de 1,0 GB en formato safetensors, es lo bastante ligero para ejecutarse en GPU de consumo y en CPU con cuantización, lo que facilita su despliegue en servicios de transcripción de bajo coste.

Su relevancia actual radica en que la model card reporta un 6,6564 % de word error rate (WER) en el conjunto de validación del entrenamiento, un dato competitivo para uzbeko, aunque el conjunto de evaluación no está especificado y no es comparable directamente con resultados de Common Voice. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper Small de OpenAI, un transformer encoder-decoder entrenado para transcripción de audio, con 241,7 millones de parámetros. El checkpoint es un ajuste fino de `Yorkinjon/whisper-small-uzbek-ynv3` y la release de GlobaMove conserva los pesos y ficheros de procesador originales sin modificaciones.

Los hiperparámetros de entrenamiento documentados en la model card de origen son: learning rate de 1e-05, batch size de entrenamiento 2 con 8 pasos de acumulación de gradiente (batch total 16), optimizador AdamW (`adamw_torch`, betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal con 500 pasos de warmup, 5000 pasos totales, semilla 42 y precisión mixta Native AMP. El framework utilizado fue Transformers 4.49.0, PyTorch 2.6.0+cu118, Datasets 3.3.2 y Tokenizers 0.21.0. No se detalla el número de tokens de audio ni la composición del dataset de entrenamiento.

La evolución del entrenamiento muestra una mejora sostenida del WER de validación: 8,5583 % en el paso 1000, 7,3160 % en el 2000, 6,4264 % en el 3000, un repunte a 6,9172 % en el 4000 y 6,6564 % en el 5000, valor final reportado.

## Capacidades

- Transcripción de voz a texto en uzbeko (`automatic-speech-recognition`).
- Procesamiento de audio mediante el pipeline estándar de `transformers` (`pipeline("automatic-speech-recognition", ...)`).
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma ni tool calling.
- No dispone de modo de razonamiento ni etiquetas think.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de llamadas de atención al cliente en uzbeko: el modelo convierte grabaciones de audio en texto para su posterior análisis, clasificación o archivado, con un WER de validación del 6,6564 % que resulta adecuado para resúmenes y búsqueda, no para actas literales sin revisión.
- Subtitulado de vídeo y podcast en uzbeko: integrado en un pipeline de procesamiento por lotes, permite generar subtítulos automáticos para contenido en uzbeko, un idioma con poca cobertura en servicios comerciales de ASR.
- Accesibilidad y dictado: aplicaciones de escritorio o web que transcriben dictado de voz en uzbeko en tiempo casi real, aprovechando el tamaño reducido del modelo (241,7 M de parámetros) para ejecutarse en portátiles con GPU integrada o CPU.
- Documentación clínica o legal asistida: transcripción de notas de voz de profesionales uzbekoparlantes para su revisión posterior, con la advertencia de verificar nombres, fechas y números contra la grabación original, tal como indica la propia model card.
- Análisis de encuestas y entrevistas cualitativas: conversión masiva de grabaciones de campo en uzbeko a texto para su codificación y análisis con herramientas de NLP, reduciendo el coste frente a la transcripción manual.
- Búsqueda y recuperación sobre archivos de audio: indexación de grabaciones históricas en uzbeko mediante transcripción previa, habilitando búsqueda por palabras clave en un corpus de audio.
- Integración en asistentes de voz locales: el modelo puede servir como etapa ASR en un pipeline de asistente conversacional en uzbeko, combinado con un LLM para la generación de respuestas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| WER (validacion, paso 5000) | 6,6564 % | No especificado |
| WER (validacion, paso 3000) | 6,4264 % | No especificado |
| WER (validacion, paso 1000) | 8,5583 % | No especificado |

La model card advierte explícitamente de que el conjunto de evaluación no está especificado, por lo que la cifra de 6,6564 % no puede compararse directamente con resultados de Common Voice. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP32 (241,7 M de parámetros) y en torno a 0,5 GB en FP16/BF16; con cuantización de 8 bits o 4 bits, por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3050, RTX 3060, RTX 4090, A100 y H100; el modelo es sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline de ASR), servidores de inferencia compatibles con Whisper como vLLM (soporte ASR), TGI, y conversión a GGUF para llama.cpp u Ollama si se dispone de la herramienta de conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia arquitectónica de Whisper Small, el modelo procesa ventanas de audio de 30 segundos por pasada, pero no se han publicado mediciones concretas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobaMove/whisper-small-uzbek-ynv4 | 241,7 M | Ventana de 30 s (Whisper) | WER 6,6564 % (conjunto no especificado) | Apache 2.0 | Hugging Face |
| Yorkinjon/whisper-small-uzbek-ynv3 | 241,7 M | Ventana de 30 s (Whisper) | no disponible | no disponible | Hugging Face |
| openai/whisper-small | 244 M | Ventana de 30 s (Whisper) | Multilingue, sin ajuste especifico para uzbeko | MIT | Hugging Face / OpenAI |

El checkpoint de Yorkinjon es el modelo base directo del que deriva esta versión; GlobaMove reproduce sus pesos sin cambios. Frente a `openai/whisper-small` original, el ajuste fino específico para uzbeko debería reducir el WER en ese idioma, aunque no se dispone de una comparación directa publicada en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación del WER reportado (6,6564 %) no está especificado, por lo que la cifra no es directamente comparable con resultados de Common Voice ni con otros checkpoints.
- La model card recomienda revisar nombres, fechas y números contra la grabación original antes de confiar en una transcripción, lo que indica un riesgo real de errores en entidades y cifras.
- El modelo está ajustado únicamente para uzbeko (`uz`); su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No se documentan sesgos conocidos, pero al tratarse de un ajuste fino sobre un dataset no descrito, pueden existir sesgos de dominio (acentos, dialectos o vocabulario no representados en el entrenamiento).
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no impone restricciones de uso adicionales.
- El checkpoint es una réplica de pesos de un modelo de terceros; la responsabilidad sobre la calidad del ajuste fino recae en el autor original (Yorkinjon).
- No se documentan mecanismos de detección de alucinaciones en ASR, un fenómeno conocido en Whisper cuando el audio es ruidoso o contiene silencios largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobaMove/whisper-small-uzbek-ynv4
- Checkpoint original de Yorkinjon: https://huggingface.co/Yorkinjon/whisper-small-uzbek-ynv4/tree/b1c0a6888e9703f05e1a43fa85e53d061a3d110f
- Modelo base: https://huggingface.co/Yorkinjon/whisper-small-uzbek-ynv3
- Organización GlobaMove: https://huggingface.co/GlobaMove
- Perfil de Yorkinjon: https://huggingface.co/Yorkinjon
