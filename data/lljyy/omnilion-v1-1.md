# LLJYY/OmniLion-v1.1

## Resumen

OmniLion v1.1 es un modelo multimodal de comprensión que acepta texto, imagen, vídeo, audio e inputs audiovisuales conjuntos, y genera texto. Lo desarrolla el usuario LLJYY y se construye fusionando el backbone de lenguaje y visión Qwen-SEA-LION v4.5 27B IT de AI Singapore con un encoder de audio Qwen3-ASR 1.7B entrenado y un proyector de audio. El resultado es un modelo de aproximadamente 28.100 millones de parámetros con arquitectura Qwen3.5 de generación condicional.

El modelo resuelve la necesidad de un sistema único capaz de razonar sobre modalidades mixtas (por ejemplo, audio más vídeo) manteniendo un buen rendimiento en lenguas del sudeste asiático. Su ventana de contexto alcanza los 262.144 tokens, incluyendo las posiciones ocupadas por contenido multimedia, lo que permite procesar conversaciones largas con material audiovisual intercalado.

Es relevante ahora porque publica resultados competitivos en benchmarks de audio y audiovisual (MMAU y DailyOmni) frente a modelos propietarios y abiertos de mayor tamaño, y porque su release en BF16 safetensors está completamente fusionada, sin necesidad de adaptadores LoRA para inferencia. La licencia combina componentes MIT y Apache 2.0, detallados en un fichero LICENSES.md aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 de generacion condicional (backbone lenguaje/vision) con encoder de audio Qwen3-ASR y proyector de audio |
| Parametros totales | 28.120.923.504 (aprox. 28,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens, incluyendo posiciones de medios |
| Tipos de cuantizacion | no disponible (release oficial en BF16 safetensors) |
| Idiomas soportados | no disponibles (evaluado en siete lenguas del sudeste asiatico via SEA-HELM) |
| Licencia | other (mit-and-apache-2.0-components) |
| Formato de pesos | safetensors (BF16, fusionado) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen-SEA-LION v4.5 27B IT, que aporta la arquitectura nativa de lenguaje y visión de Qwen3.5 de generación condicional. Sobre esa base se incorpora un encoder de audio entrenado derivado de Qwen3-ASR 1.7B y un proyector de audio con la secuencia RMSNorm, capa lineal de 1024 a 4096, ReLU al cuadrado y capa lineal de 4096 a 5120. El release en BF16 safetensors está completamente fusionado: incluye las actualizaciones del decodificador, la torre de visión nativa, la torre de audio entrenada y el proyector, sin adaptadores LoRA.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se indica que el modelo se evaluó en SEA-HELM con una única semilla sobre 120 celdas de tarea e idioma en siete lenguas del sudeste asiático, y que los resultados de benchmarks están sujetos a exposición previa y selección de checkpoints, por lo que no se presentan como una evaluación limpia sobre datos no vistos. La inferencia se sirve mediante un plugin propio de vLLM que implementa el modelo compuesto.

## Capacidades

- Comprensión de texto, imagen, vídeo, audio y entradas audiovisuales conjuntas, con salida en texto.
- Generación de texto y texto en streaming.
- Campos de razonamiento (reasoning) en las respuestas.
- Generación de llamadas a funciones (function calling) a través de Chat Completions.
- Comprensión de audio nativa mediante el encoder Qwen3-ASR entrenado.
- Comprensión de vídeo y de combinaciones audio más vídeo.
- Capacidades multilingües orientadas al sudeste asiático (evaluado en siete lenguas de la región).
- El modelo no genera voz: la salida es exclusivamente texto.

## Casos de uso

- Transcripción y comprensión de reuniones: el modelo recibe el audio de una reunión y devuelve resúmenes, actas o respuestas a preguntas sobre lo discutido, aprovechando su encoder de audio y su contexto de 262.144 tokens para sesiones largas.
- Análisis de vídeo con audio: para moderación o extracción de información de clips, el modelo procesa conjuntamente pista de audio y fotogramas, lo que permite describir escenas, detectar temas o responder preguntas sobre el contenido.
- Asistencia al cliente multimodal: un usuario puede enviar una captura de pantalla o una nota de voz y el modelo responde en texto, con soporte de tool calling para consultar sistemas internos.
- Indexación y búsqueda semántica de archivos multimedia: combinado con un pipeline de ingesta, el modelo genera descripciones y metadatos en texto de imágenes, vídeos y audios para alimentar un buscador.
- Agentes con razonamiento multi-paso: los campos de razonamiento y el function calling permiten construir agentes que encadenan consultas a herramientas a partir de entradas mixtas.
- Atención al cliente en lenguas del sudeste asiático: el backbone SEA-LION y la evaluación en SEA-HELM lo hacen adecuado para despliegues en Indonesia, Malasia, Tailandia, Vietnam, Filipinas y mercados similares.
- Accesibilidad: conversión de contenido audiovisual en descripciones textuales y respuestas a preguntas para usuarios con discapacidad visual o auditiva.

## Benchmarks y rendimiento

| Benchmark | Entrada | OmniLion v1.1 | Referencia comparada |
|---|---|---:|---|
| MMAU test (9.000 items) | Audio | 69,43 % (6.249/9.000) | Gemini 2.5 Pro 69,36 %; MERaLiON-3 10B 68,71 % |
| DailyOmni | Audio + vídeo | 69,09 % (827/1.197) | no disponible |
| DailyOmni | Solo audio | 57,73 % (691/1.197) | MERaLiON-3 10B 47,70 % |
| SEA-HELM (120 celdas, 7 lenguas) | Texto | 74,14 | SEA-LION v4.5 Qwen 27B (BASE) 69,44; Gemma 4 31B 75,71 |

El autor advierte que la comparación con Gemini 2.5 Pro es una diferencia de estimación puntual y no una superioridad estadística establecida, y que los resultados de SEA-HELM son de una sola semilla y no una entrada oficial del leaderboard. En el cohorte de modelos abiertos por debajo de 200B parámetros, el resultado de SEA-HELM sitúa al modelo en segunda posición por puntuación, a 1,57 puntos de Gemma 4 31B.

## Requisitos de hardware

- VRAM estimada para inferencia: el release oficial es BF16 con unos 28,1B parámetros, lo que implica del orden de 56 GB solo en pesos, más overhead de KV cache y activaciones; la configuración de referencia usa cuatro GPU con tensor parallel 4 (TP4).
- GPU recomendadas: cuatro GPU con suficiente memoria agregada para BF16 (por ejemplo, A100 80 GB, H100 80 GB o similares); la configuración de vLLM incluida está pensada para cuatro GPU visibles.
- Cabe en GPU de consumo: no disponible en el release oficial BF16; no se documentan cuantizaciones GGUF ni versiones reducidas.
- Opciones de despliegue: vLLM 0.25.1 con el plugin `omnilion` (recomendado), endpoint Live WebSocket opcional sobre el mismo backend vLLM. No se documentan llama.cpp, Ollama ni TGI.
- Entorno: Python 3.11, PyTorch 2.11.0 con CUDA 13.0, Transformers 5.22.1, PyAV 16.1.0, SoundFile 0.13.1, SciPy 1.17.0 y cliente OpenAI 3.42.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMAU (audio) | DailyOmni (audio) | Licencia |
|---|---|---:|---:|---:|---|
| OmniLion v1.1 | 28,1B | 262.144 | 69,43 % | 57,73 % | MIT y Apache 2.0 por componentes |
| MERaLiON-3 10B | 10B (aprox.) | no disponible | 68,71 % | 47,70 % | no disponible |
| Gemini 2.5 Pro | no disponible | no disponible | 69,36 % | no disponible | propietaria |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible | no disponible (SEA-HELM 75,71) |

La comparación con Gemini 2.5 Pro y MERaLiON-3 10B procede de las mediciones del propio autor; la de Gemma 4 31B corresponde solo a la puntuación SEA-HELM y no a benchmarks de audio.

## Limitaciones y advertencias

- El modelo no genera audio ni voz; solo produce texto.
- Los resultados de benchmarks están sujetos a exposición previa y selección de checkpoints, según reconoce el autor, y no constituyen una evaluación limpia sobre datos no vistos.
- La comparación con Gemini 2.5 Pro es una diferencia puntual mínima (0,07 puntos) sin significación estadística establecida.
- El resultado de SEA-HELM es de una sola semilla y provisional, no una entrada oficial del leaderboard.
- No se documentan idiomas soportados de forma explícita ni sesgos conocidos.
- La licencia es "other" con componentes MIT y Apache 2.0; es necesario revisar LICENSES.md para confirmar las condiciones de uso comercial de cada componente.
- El despliegue depende de un plugin propio de vLLM con versiones muy concretas de dependencias, lo que añade fragilidad operativa.
- No hay cuantizaciones oficiales publicadas, lo que dificulta el despliegue en hardware de consumo.
- El modelo tiene muy poca tracción (32 descargas, 0 likes) y no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LLJYY/OmniLion-v1.1
- Fichero de licencias: https://huggingface.co/LLJYY/OmniLion-v1.1/blob/main/LICENSES.md
- Modelo base de lenguaje y visión: https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT
- Encoder de audio base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Leaderboard MMAU: https://sakshi113.github.io/mmau_homepage/
- Space de evaluación MMAU: https://huggingface.co/spaces/sonalkum/MMAU-Eval
- Leaderboard DailyOmni: https://lliar-liar.github.io/Daily-Omni/
- Leaderboard SEA-HELM (modelos abiertos por debajo de 200B): https://leaderboard.sea-lion.ai/detailed/SEA?maxSize=200&showQuantizedModels=true
