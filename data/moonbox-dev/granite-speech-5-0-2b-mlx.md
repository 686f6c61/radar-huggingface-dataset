# moonbox-dev/granite-speech-5.0-2b-MLX

## Resumen

Granite Speech 5.0 2B MLX es una conversión al formato MLX del modelo Granite Speech 5.0 2B de IBM, realizada por el usuario moonbox-dev para su ejecución en Macs con Apple Silicon. El modelo original es un sistema de reconocimiento automático del habla (ASR) y traducción de voz multilingüe, construido sobre la familia Granite de IBM. Esta versión MLX mantiene únicamente las partes necesarias del pipeline en formato MLX, delegando el resto al repositorio original de PyTorch.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de 2B parámetros de forma local en hardware Apple, algo poco habitual en el ecosistema de reconocimiento de voz, donde la mayoría de builds optimizados se centran en CUDA. El repositorio incluye dos precisiones (bf16 y fp16) con verificaciones de fidelidad frente al modelo original, reportando una tasa de error de palabra (WER) del 0,38 % idéntica a la del modelo PyTorch de referencia.

El modelo base, Granite Speech 5.0 2B, está publicado bajo licencia Apache 2.0 por IBM, lo que facilita su uso comercial. Esta conversión hereda esa licencia. No obstante, la información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es limitada en la model card de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Granite Speech 5.0 2B de IBM; pipeline ASR multimodal voz-texto) |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y fp16 (dos carpetas separadas en el repo) |
| Idiomas soportados | multilingüe (según tags; lista concreta no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con tokenizer.json, vocab.json, merges.txt, configs JSON |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base. Por el pipeline declarado (automatic-speech-recognition) y el nombre, se trata de un modelo de voz a texto de la familia Granite Speech de IBM. El repositorio incluye artefactos típicos de un pipeline multimodal: un fichero `model.safetensors` de 4,63 GB (probablemente el encoder de audio y componentes asociados) y un `out_llm.safetensors` de 411,4 MB (probablemente la cabeza o adaptador del LLM), además de tokenizer y configuraciones de preprocesado de audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones técnicas como decodificación especulativa o atención lineal. La conversión a MLX se limita a transformar los pesos y configuraciones necesarios para la librería mlx-audio, manteniendo el resto del pipeline desde el repositorio original de IBM.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto.
- Traducción de voz (speech-translation): según los tags del repositorio.
- Capacidades multilingües: el modelo se etiqueta como multilingual, aunque la lista concreta de idiomas no está disponible.
- Integración con la librería mlx-audio para inferencia en Apple Silicon.
- Fidelidad verificada: transcripciones idénticas al modelo original en las pruebas realizadas (WER 0,38 %).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio bidireccional): no disponible.

## Casos de uso

- Transcripción local en Mac: ejecutar ASR directamente en un Mac con Apple Silicon sin depender de servicios en la nube, usando la build MLX con mlx-audio. Adecuado por la naturaleza local y la licencia permisiva.
- Subtitulado automático de vídeo y audio: generar transcripciones para contenido audiovisual en flujos de postproducción sobre hardware Apple, aprovechando la fidelidad de transcripción verificada.
- Traducción de voz en tiempo casi real: usar la capacidad de speech-translation para convertir audio de un idioma a texto en otro, en escenarios de reuniones o atención multilingüe.
- Prototipado de asistentes de voz: integrar el modelo como componente ASR en un pipeline mayor (por ejemplo, ASR + LLM + TTS) para demos y pruebas de concepto en entornos de desarrollo con Mac.
- Accesibilidad: transcripción de conversaciones o contenido hablado para personas con discapacidad auditiva, ejecutándose localmente para preservar la privacidad del audio.
- Investigación en ASR: comparar el comportamiento del modelo en formato MLX frente a PyTorch, o evaluar su rendimiento en distintos idiomas y acentos, dado que la conversión reporta paridad con el original.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la verificación de fidelidad de la conversión frente al modelo original:

| Build | WER reportado | WER original | Transcripciones |
|---|---|---|---|
| bf16 | 0,38 % | 0,38 % | Idénticas al original |
| fp16 | 0,38 % | 0,38 % | Idénticas al original |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que se trata de un modelo ASR y no de un LLM de propósito general.

## Requisitos de hardware

- VRAM/unificada estimada: el fichero principal pesa 4,63 GB más 411,4 MB del componente LLM, por lo que se recomienda al menos 8 GB de memoria unificada para bf16/fp16; el repo completo ocupa 17,0 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para CUDA.
- Cabe en consumer GPU: sí, en Macs con memoria unificada suficiente (8 GB o más recomendable).
- Opciones de despliegue: librería mlx-audio sobre MLX; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Granite Speech 5.0 2B MLX (este) | 2B | no disponible | Apache 2.0 | MLX / Apple Silicon | Conversión comunitaria, fidelidad verificada |
| Granite Speech 5.0 2B (original, IBM) | 2B | no disponible | Apache 2.0 | PyTorch / HF | Modelo de referencia |
| Whisper (OpenAI) | variable (tiny a large) | no disponible | MIT (según variante) | Amplia (PyTorch, CTranslate2, etc.) | ASR multilingüe muy extendido |
| Otros ASR ligeros | no disponible | no disponible | variable | variable | No disponible en la información |

La comparación con Whisper u otros ASR se ofrece a título orientativo de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo se convierten las partes indicadas en la model card; el resto del pipeline proviene del repositorio original de IBM y debe obtenerse por separado.
- Cada precisión es una carpeta independiente; hay que mantener juntos todos los ficheros de una misma carpeta.
- Orientado exclusivamente a Apple Silicon vía MLX; no funciona en CUDA ni en CPU genérica sin adaptación.
- La lista concreta de idiomas soportados no está disponible, lo que dificulta planificar despliegues multilingües específicos.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones de contexto del modelo base en esta model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base de IBM y las dependencias (mlx-audio).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de una conversión comunitaria sin validación externa amplia.
- La fidelidad reportada (WER 0,38 %) se basa en pruebas del autor; no hay evaluación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/granite-speech-5.0-2b-MLX
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- Paper referenciado (arxiv:2310.02943): https://arxiv.org/abs/2310.02943
- Paper referenciado (arxiv:2505.08699): https://arxiv.org/abs/2505.08699
- Paper referenciado (arxiv:2603.11243): https://arxiv.org/abs/2603.11243
- Paper referenciado (arxiv:2604.12398): https://arxiv.org/abs/2604.12398
- Paper referenciado (arxiv:2604.22817): https://arxiv.org/abs/2604.22817
- Paper referenciado (arxiv:2604.11269): https://arxiv.org/abs/2604.11269
- Paper referenciado (arxiv:2603.08397): https://arxiv.org/abs/2603.08397
