# iBinh/whisper-small-GGUF

## Resumen

`iBinh/whisper-small-GGUF` es una conversión a formato GGUF (compatible con whisper.cpp) del modelo `openai/whisper-small`, un sistema de reconocimiento automático del habla (ASR) de tipo encoder-decoder basado en transformer. El repositorio lo publica el usuario iBinh como copia destinada a un bot propio denominado FEIT Bot; el autor declara explícitamente que no ha entrenado ni cuantizado el modelo, sino que redistribuye ficheros procedentes de repositorios públicos de Hugging Face.

El modelo resuelve la transcripción de audio a texto y es relevante porque permite ejecutar Whisper small en entornos locales y con recursos limitados mediante whisper.cpp, sin necesidad de GPU ni de dependencias de Python pesadas. Con aproximadamente 244 millones de parámetros y una ventana de audio de 30 segundos por segmento, ofrece un equilibrio entre precisión y coste computacional adecuado para despliegues en CPU.

La información disponible en el repositorio es muy escasa: no se detallan idiomas, benchmarks ni cuantizaciones distintas de f16, y la model card está redactada en vietnamita con una descripción mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, modelo base `openai/whisper-small`) |
| Parametros totales | Aproximadamente 244 millones (heredados de `openai/whisper-small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; el modelo base procesa ventanas de audio de 30 segundos |
| Tipos de cuantizacion | f16 (segun los tags del repositorio) |
| Idiomas soportados | No disponible (no declarados en el repositorio; el modelo base de OpenAI es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF / ggml (libreria whisper.cpp) |

## Arquitectura y entrenamiento

Se trata de una conversión de formato del modelo `openai/whisper-small`, no de un entrenamiento nuevo. Whisper emplea una arquitectura transformer encoder-decoder: el encoder procesa espectrogramas log-Mel del audio de entrada y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para tareas como transcripción, traducción e identificación de idioma. El modelo base `whisper-small` tiene aproximadamente 244 millones de parámetros y fue entrenado por OpenAI sobre cientos de miles de horas de audio etiquetado de origen diverso (datos supervisados y no supervisados multimilingüe).

El repositorio redistribuye los pesos en formato ggml/GGUF con precisión f16, listos para su uso con whisper.cpp. El autor indica que no ha reentrenado ni recompresión el modelo, por lo que no hay innovaciones técnicas propias documentadas, ni datos sobre RLHF, DPO o composición del dataset de entrenamiento más allá de lo publicado para el modelo original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante whisper.cpp.
- Ejecución local en CPU y sin dependencias de Python pesadas, gracias al formato GGUF/ggml.
- Soporte de detección de idioma y traducción al inglés heredado del modelo base Whisper (no documentado explícitamente en este repositorio).
- Procesamiento de audio por segmentos de hasta 30 segundos por ventana, con segmentación automática del audio de entrada.
- No se documenta soporte de tool calling, agentes, visión, audio a parte de la transcripción ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en el repositorio; dependen del modelo base `whisper-small`.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo puede procesar ficheros de audio con whisper.cpp en una CPU estándar, generando transcripciones segmentadas sin enviar datos a servicios externos.
- Subtitulado automático de vídeo: se integraría en pipelines de postproducción para generar ficheros de subtítulos a partir de la pista de audio, con la ventaja de que el formato GGUF permite su ejecución en equipos sin GPU.
- Asistentes de voz y bots conversacionales: el repositorio se creó precisamente como copia para un bot (FEIT Bot), escenario en el que el modelo transcribe la entrada de voz del usuario antes de pasarla a un LLM.
- Dictado y accesibilidad: aplicaciones de escritorio que transcriben voz a texto en tiempo casi real en CPU, útiles para usuarios con discapacidad motriz o para toma de notas.
- Procesamiento por lotes de archivos de audio: transcripción masiva de grabaciones de llamadas o archivos de voz en servidores sin aceleración gráfica, aprovechando la baja huella de memoria de la versión f16.
- Prototipado de aplicaciones ASR en entornos embebidos: la librería whisper.cpp y el formato GGUF facilitan la integración en dispositivos de recursos limitados para pruebas de concepto.
- Clasificación y detección de idioma previa a otras tareas de NLP: la salida del modelo puede alimentar pipelines que necesiten saber el idioma del audio antes de aplicar otras etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de WER, MMLU ni de ningún otro tipo; solo enlaza al modelo base `openai/whisper-small`, cuyas métricas deberían consultarse en la documentación original de OpenAI.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB y los pesos están en f16, por lo que la memoria necesaria ronda los 500 MB para los pesos más el margen del contexto de audio; ejecutable en CPU con memoria RAM convencional.
- GPU recomendadas: no requiere GPU; con GPU, cualquier modelo con más de 1 GB de VRAM puede ejecutarlo (por ejemplo, RTX 4090, A100 o H100, aunque están sobredimensionadas).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna y también en equipos solo con CPU.
- Opciones de despliegue: whisper.cpp (formato nativo de este repositorio); también podría convertirse a otros formatos si se dispone del modelo base, pero la información disponible solo documenta whisper.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iBinh/whisper-small-GGUF` (este) | Aprox. 244 M | No disponible (ventanas de 30 s) | No documentado | Apache-2.0 | GGUF / whisper.cpp |
| `openai/whisper-small` | Aprox. 244 M | No disponible (ventanas de 30 s) | Métricas publicadas por OpenAI para el modelo base | Apache-2.0 | Transformers (safetensors) |
| `openai/whisper-tiny` | Aprox. 39 M | No disponible (ventanas de 30 s) | Menor precisión que small segun OpenAI | Apache-2.0 | Safetensors |
| `openai/whisper-medium` | Aprox. 769 M | No disponible (ventanas de 30 s) | Mayor precisión que small segun OpenAI | Apache-2.0 | Safetensors |

## Limitaciones y advertencias

- El autor declara que no ha entrenado ni recompresión el modelo: se trata de una copia redistribuida, sin garantías de integridad ni soporte por su parte.
- La model card apenas contiene información (dos líneas en vietnamita); no hay documentación de idiomas, cuantizaciones ni métricas.
- No se han publicado resultados de benchmarks propios, por lo que el rendimiento real debe inferirse del modelo base `openai/whisper-small`.
- Sesgos conocidos: no disponibles en la documentación del repositorio; el modelo base de OpenAI puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación en transcripción: como cualquier modelo Whisper, puede generar texto plausible en audios con ruido, silencios prolongados o habla solapada.
- Limitación de contexto de audio: las ventanas nativas son de 30 segundos; audios más largos requieren segmentación y pueden perder coherencia entre segmentos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar el fichero LICENSE del repositorio y los términos del modelo base original.
- Advertencia de producción: al no existir mantenimiento ni documentación, se recomienda descargar el modelo base `openai/whisper-small` desde el repositorio oficial de OpenAI y convertirlo con las herramientas oficiales de whisper.cpp si se necesita fiabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iBinh/whisper-small-GGUF
- Modelo base: https://huggingface.co/openai/whisper-small
- whisper.cpp (librería de inferencia): https://github.com/ggerganov/whisper.cpp
