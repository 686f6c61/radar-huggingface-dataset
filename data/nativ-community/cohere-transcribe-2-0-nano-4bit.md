# nativ-community/cohere-transcribe-2.0-nano-4bit

## Resumen

Cohere Transcribe 2.0 Nano 4-bit es una conversión a MLX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por la comunidad nativ-community (mantenida por Neywa Labs Inc.) para su ejecución local en Apple silicon. El modelo original lo desarrolla Cohere Labs y resuelve la transcripción de audio a texto en 14 idiomas, con soporte de marcas de tiempo a nivel de palabra y dos modos de salida: verbatim (texto literal) y clean (texto editado que elimina muletillas y repeticiones).

La conversión aplica cuantización afín de 4 bits (group size 64) a los pesos lineales y de embedding elegibles, manteniendo el resto de pesos principales en BF16 y las dos cabezas de alineamiento en FP32 fuera de la cuantización. El resultado es un checkpoint de 455.985.527 parámetros (aproximadamente 0,45B) que ocupa 0,365 GB en disco, lo que permite transcripción local en un Mac sin depender de servicios en la nube.

Es relevante ahora por tres motivos: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, la integración con MLX Audio (PR #1281) habilita un pipeline Python y CLI listo para producción en Apple silicon, y la selección automática de idioma junto con las marcas de tiempo por palabra cubren casos de subtitulado, actas y análisis de audio sin infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer de reconocimiento del habla), conversión MLX |
| Parametros totales | 455.985.527 (aproximadamente 0,45B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el audio largo se divide en ventanas de 35 segundos cerca de puntos de silencio |
| Tipos de cuantizacion | 4-bit afín con group size 64 en pesos lineales y de embedding; pesos principales restantes en BF16; cabezas de alineamiento en FP32 |
| Idiomas soportados | Árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); 0,365 GB (365.132.891 bytes) |
| Frecuencia de muestreo de entrada | 16 kHz; los archivos se remuestrean automáticamente |
| Modos de transcripción | verbatim y clean |
| Marcas de tiempo | A nivel de palabra, en segundos respecto a la grabación original |

## Arquitectura y entrenamiento

El modelo base es Cohere ASR v2, una arquitectura de reconocimiento automático del habla implementada en Transformers (cohere_asr_v2). La conversión a MLX reproduce esa arquitectura y aplica cuantización afín de 4 bits con group size 64 a los pesos lineales y de embedding elegibles, mientras que los pesos principales no cuantizados permanecen en BF16. Las dos cabezas de alineamiento se mantienen en FP32 y quedan excluidas de la cuantización, lo que es relevante para preservar la precisión de las marcas de tiempo por palabra.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La model card de esta conversión tampoco detalla innovaciones de decodificación especulativa ni atención lineal: la inferencia es greedy y secuencial, y el audio largo se segmenta en ventanas de 35 segundos cerca de puntos de baja energía. La validación realizada por el autor consistió en recargar el export con strict=True y ejecutar pruebas funcionales de humo (transcripción verbatim y clean en inglés, una muestra más larga en inglés y selección automática de español, todas con marcas de tiempo), además de comprobar la integridad de shards e índices y la preservación exacta de los tensores de alineamiento en FP32. No se trata de un benchmark de precisión completo.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Dos modos de salida: verbatim (transcripción literal) y clean (texto editado que elimina muletillas y repeticiones).
- Selección automática de idioma mediante language="auto", aunque no devuelve la etiqueta del idioma detectado.
- Marcas de tiempo a nivel de palabra en segundos, relativas a la grabación original, mediante word_timestamps=True.
- Remuestreo automático de audio de entrada a 16 kHz.
- Procesamiento de audio largo mediante segmentación en ventanas de 35 segundos cerca de puntos de silencio.
- Interfaz Python (mlx_audio.stt.load y model.generate) y CLI (python -m mlx_audio.stt.generate) con salida JSON.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera marcas de tiempo por palabra en segundos, lo que permite construir archivos SRT o VTT directamente y sincronizar subtítulos con precisión en 14 idiomas.
- Actas y notas de reuniones: con transcript_mode="verbatim" se obtiene una transcripción fiel de conversaciones multi-participante, y con "clean" se eliminan muletillas para generar documentos legibles.
- Transcripción local en Mac para privacidad: al ejecutarse sobre MLX en Apple silicon, el audio no sale del dispositivo, lo que encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Análisis de audio multilingüe: la selección automática de idioma permite procesar lotes de grabaciones en distintos idiomas sin etiquetado manual previo.
- Búsqueda y indexación de archivos de audio: las marcas de tiempo por palabra permiten indexar transcripciones y saltar al instante exacto de una palabra clave en un archivo largo.
- Generación de datos de entrenamiento para ASR: la salida verbatim con timestamps sirve para crear corpus etiquetados en los 14 idiomas soportados.
- Accesibilidad: conversión de audio a texto en tiempo casi real en un portátil con chip Apple, útil para personas con discapacidad auditiva sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son pruebas funcionales de humo y no un benchmark de precisión completo, y no afirma que las salidas cuantizadas sean siempre equivalentes a las del modelo original.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo de pesos ocupa 0,365 GB, pero el autor advierte que el tamaño del archivo no es una estimación de memoria pico; hay que prever margen adicional para activaciones, audio y cabezas de alineamiento en FP32.
- Hardware objetivo: Apple silicon (MLX). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con chip Apple de gama reciente; el requisito exacto de memoria unificada no está especificado en la información disponible.
- Despliegue: MLX Audio (versión validada en el commit 972abd575e6ac0e52026c4ced37bca1624ca50c7) con mlx==0.32.4; interfaz Python y CLI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia es greedy y secuencial, sin decodificación por lotes ni beam search, lo que limita el paralelismo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-4bit (este) | 0,45B | Ventanas de 35 s | 14 | Apache 2.0 | MLX, Apple silicon |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 0,45B | Ventanas de 35 s | 14 | Apache 2.0 | Transformers, multiplataforma |
| Whisper (variantes small/medium) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |

La comparación con otras familias de ASR (Whisper, Parakeet u otras) no está cubierta en la información proporcionada; los datos de esos modelos no se incluyen aquí para no inventar cifras.

## Limitaciones y advertencias

- La inferencia es greedy y secuencial: no hay decodificación por lotes ni beam search, lo que reduce el throughput en cargas masivas.
- No existe una API independiente de alineamiento forzado; las marcas de tiempo dependen del modo de generación integrado.
- La selección automática de idioma no devuelve la etiqueta del idioma detectado, lo que complica la auditoría de resultados multilingües.
- El audio largo se corta en ventanas de 35 segundos cerca de puntos de silencio; cortes mal situados pueden degradar la transcripción en los límites.
- Las pruebas de validación son funcionales, no benchmarks de precisión: no hay garantía de que la salida cuantizada a 4 bits sea idéntica a la del modelo original en BF16.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario técnico especializado; no se documentan sesgos específicos.
- Dependencia de Apple silicon y de una revisión concreta de MLX Audio; no es portable a CUDA sin una conversión adicional.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la model card del modelo original para las limitaciones de uso previstas por Cohere Labs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-nano-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Colección de variantes: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio: https://github.com/Neywa-Labs/mlx-audio
- PR de MLX Audio con soporte Cohere ASR v2: https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementación de referencia en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
