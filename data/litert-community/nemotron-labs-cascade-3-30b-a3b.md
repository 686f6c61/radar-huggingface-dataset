# litert-community/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B en formato LiteRT-LM es una conversión cuantizada del modelo base de NVIDIA `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por la comunidad `litert-community` para su uso con el runtime LiteRT-LM de Google. El modelo original es una arquitectura híbrida que combina capas Mamba-2 con mezcla de expertos (MoE), con 52 capas y un total de 30 000 millones de parámetros de los cuales 3 000 millones están activos por token, lo que reduce el coste computacional por paso de decodificación.

La conversión empaqueta todos los pesos en un único fichero `.litertlm` de 20,6 GB con cuantización mixta: expertos enrutados en int4 por bloques de 32 valores, capas lineales, tabla de tokens y cabeza de salida en int8 por canal, y router, normalizaciones y convolución Mamba-2 en fp32. El contexto máximo del fichero es de 4096 tokens. Está orientada a ejecución local en equipos de escritorio con GPU (WebGPU) o CPU, no a dispositivos móviles, y soporta modo de razonamiento (etiquetas think) activable o desactivable.

Su relevancia radica en que permite ejecutar un modelo MoE híbrido de 30B en un Apple M4 Max a 74,2 tokens/s en decodificación con WebGPU, con un pico de memoria de 23,1 GB, algo inusual para un modelo de este tamaño y que lo sitúa como opción para inferencia local de razonamiento y generación de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + transformer con mezcla de expertos (MoE), 52 capas |
| Parametros totales | 30B (30 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | 4096 tokens (fichero `.litertlm`) |
| Tipos de cuantizacion | Mixta: int4 por bloques de 32 en expertos enrutados, int8 por canal en lineales/tabla de tokens/cabeza, fp32 en router, normas y convolución Mamba-2 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | openmdw-1.1 (Open Model Development Weights) |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero único de 20,6 GB |

## Arquitectura y entrenamiento

El modelo base de NVIDIA emplea una arquitectura híbrida que alterna capas Mamba-2 (modelo de espacio de estados) con capas de mezcla de expertos, sumando 52 capas en total. Con 30B parámetros totales y 3B activos por token, el coste de inferencia se aproxima al de un modelo denso de 3B, lo que explica el rendimiento en decodificación observado. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La conversión a LiteRT-LM introduce varias decisiones técnicas destacables. Los expertos enrutados se agrupan en una operación personalizada `moe` que aproxima la activación relu² mediante `gelu_tanh` con la entrada escalada por 256 y una escala por experto de 1/256²; según el autor de la conversión, esta aproximación se verificó de extremo a extremo contra el modelo original con resultados idénticos en las 12 preguntas de prueba con el modo de razonamiento desactivado. Cada salida `moe` tiene un segundo consumidor (`moe * 0`) para evitar que el delegado de GPU fusione la operación siguiente. La versión 0.18.0 de LiteRT-LM no puede ejecutar este fichero porque su operación `moe` solo soporta la activación `gelu`.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activable o desactivable mediante `ThinkingConfig(enable_thinking=False)`.
- Razonamiento aritmético y resolución de problemas verbales: en las pruebas del autor acierta 12/12 preguntas cortas de aritmética, problemas verbales, hechos, un silogismo, una rima y una traducción.
- Conversaciones multiturno: el chat de tres turnos de la prueba (recordar un nombre, recuperarlo y calcular 17 × 23) se resuelve correctamente con razonamiento activado y desactivado.
- Capacidad multilingüe limitada: el modelo está etiquetado solo en inglés, aunque en las pruebas respondió correctamente a una pregunta en japonés.
- Soporte de tool calling: el modelo emite las llamadas a herramientas como texto en su formato `<tool_call>`, sin integración nativa de function calling en el runtime.
- Ejecución en GPU vía WebGPU y en CPU con hilos configurables (`litert_lm.Backend.CPU(thread_count=8)`).

## Casos de uso

- Asistente local de razonamiento en estación de trabajo: un desarrollador puede ejecutar el modelo en un Apple M4 Max con WebGPU a 74,2 tokens/s de decodificación y 814 tokens/s de prefill, usando el modo de razonamiento para problemas de aritmética o lógica sin depender de la nube.
- Automatización de cálculo y problemas verbales en pipelines internos: el modelo resuelve correctamente problemas aritméticos y silogismos, por lo que puede integrarse como paso de verificación o resolución en flujos de procesamiento de documentos en inglés.
- Chat multiturno de contexto corto: con 4096 tokens de ventana, es adecuado para conversaciones de soporte o consulta de pocos turnos donde el historial no supere ese límite, siempre que se reinicie la conversación tras un desbordamiento.
- Generación de texto en inglés con control de latencia: la combinación de 3B parámetros activos y cuantización int4 permite respuestas rápidas en hardware de consumo, útil para borradores, resúmenes o reescritura de textos cortos.
- Evaluación e investigación de arquitecturas híbridas Mamba-2 + MoE: el fichero permite reproducir localmente el comportamiento del modelo de NVIDIA y comparar la aproximación de activación relu² frente al modelo original.
- Prototipado de agentes con tool calling en local: aunque las llamadas a herramientas vuelven como texto `<tool_call>`, un orquestador puede parsearlas y ejecutar acciones, útil para experimentar con agentes de un solo paso en entornos sin conexión.
- Despliegue en CPU para entornos sin GPU: con 8 hilos en un Apple M4 Max alcanza 8,76 tokens/s de decodificación y 125 tokens/s de prefill, suficiente para tareas por lotes no interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor de la conversión sí publica métricas de rendimiento y una prueba de precisión cualitativa:

| Backend | Prefill (1024 tokens) | Decode (256 tokens) | Memoria pico |
|---|---:|---:|---:|
| GPU (WebGPU) | 814 tokens/s | 74,2 tokens/s | 23,1 GB |
| CPU (8 hilos) | 125 tokens/s | 8,76 tokens/s | 6,9 GB (RSS máximo 27,3 GB) |

Medido en Apple M4 Max (128 GB) con LiteRT-LM 0.21.0, contexto 2048, caché del motor desactivada. En precisión, el fichero obtuvo 12/12 en las preguntas cortas y acierto en el chat de tres turnos tanto en GPU como en CPU, con razonamiento activado y desactivado; el modelo original solo se probó con razonamiento desactivado (12/12 y chat correcto).

## Requisitos de hardware

- VRAM/memoria estimada: 23,1 GB de pico en GPU (WebGPU) y 6,9 GB de huella en CPU con RSS máximo de 27,3 GB, para el fichero de 20,6 GB.
- GPU recomendadas: Apple M4 Max (128 GB) es el hardware de referencia medido; no se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: el pico de 23,1 GB supera la VRAM de una RTX 4090 (24 GB) por poco margen y no cabe en GPUs de 16 GB o menos; en CPU puede ejecutarse con suficiente RAM del sistema.
- Opciones de despliegue: LiteRT-LM 0.21.0 (Python 3.11 o superior) con backend GPU (WebGPU) o CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 74,2 tokens/s de decodificación y 814 tokens/s de prefill en GPU; 8,76 tokens/s y 125 tokens/s en CPU de 8 hilos; en dos máquinas x86 Linux con 14 hilos se midieron 2,2–2,3 tokens/s.
- No apto para móviles: el fichero de 20,6 GB no se ha probado en teléfono.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (MoE híbrido Mamba-2 de 30B con 3B activos) ni de sus benchmarks, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` comparte arquitectura y parámetros, pero se distribuye en formato original y no en `.litertlm`; las diferencias de rendimiento entre ambos no se han medido en GPU (el modelo original no se ejecutó en las pruebas de precisión).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; las pruebas se limitan a 12 preguntas cortas y un chat de tres turnos.
- Idioma: el modelo está etiquetado solo en inglés; el soporte de otros idiomas es anecdótico (una pregunta en japonés).
- Contexto limitado a 4096 tokens: tras un mensaje que desborda la ventana, todos los mensajes posteriores de esa conversación fallan en LiteRT-LM 0.19.1 (`Task failed with state: 7`); es necesario iniciar una conversación nueva en un motor nuevo.
- Razonamiento activado en varios turnos: con LiteRT-LM 0.19.1 el segundo turno no veía el primero (respondía "I do not know your name." en GPU o no terminaba en CPU); se recomienda LiteRT-LM 0.21.0.
- Respuestas largas en CPU lenta: `send_message` bloqueante corta a los 10 minutos (`DEADLINE_EXCEEDED`) y el proceso puede caerse; usar `send_message_async` o reducir `max_output_tokens`.
- Re-prefill de respuestas con razonamiento: tras cada respuesta se vuelve a prefillar el mensaje del usuario y toda la respuesta, incluido el pensamiento, con `filter_channel_content_from_kv_cache` activado por defecto.
- Un motor por conversación: en LiteRT-LM 0.19.1 una conversación nueva sobre un motor usado parte del estado Mamba-2 anterior (issue #3165); la versión 0.20.0 incluye una corrección no verificada en este fichero.
- Tool calls como texto: las llamadas a herramientas se devuelven en formato `<tool_call>` y requieren parseo externo.
- Caché de GPU: debe mantenerse desactivada (`cache_dir=":nocache"` en Python, `--disable_cache=true` en CLI).
- Compatibilidad de runtime: LiteRT-LM 0.18.0 no ejecuta el fichero por la activación `gelu` de su operación `moe`.
- Licencia openmdw-1.1: es una licencia de pesos abiertos con condiciones propias; deben revisarse los términos antes de uso comercial.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/litert-community/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Issue de LiteRT-LM sobre estado Mamba-2 entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
