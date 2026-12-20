# mahiatlinux/LiquidLilly1-INT8

## Resumen

LiquidLilly1-INT8 es la versión cuantizada a 8 bits de LiquidLilly1, un sistema de voz full-duplex (speech-to-speech) en inglés desarrollado por el usuario de Hugging Face mahiatlinux. El modelo combina LFM3-Audio-2B de Liquid AI (encoder de audio y "Thinker" de lenguaje) con Caramel-2 de naklecha (síntesis de voz), y añade un adaptador de rango 64 fusionado en el Thinker, una cabeza de detección de interrupciones y una interfaz de audio que mezcla las señales de micrófono y reproducción.

La propuesta técnica es eliminar el pipeline clásico de tres etapas (speech-to-text, LLM, text-to-speech) y procesar directamente el audio del usuario junto con el audio que el propio sistema está reproduciendo, permitiendo que el asistente escuche mientras habla, detecte interrupciones y reaccione a correcciones a mitad de frase. Es relevante para desarrolladores que quieran experimentar con conversación de voz local, de baja latencia y en una sola GPU, sin depender de APIs en la nube.

La cuantización INT8 reduce el peso total a 5,03 GB repartidos en siete ficheros safetensors y requiere aproximadamente 5,2 GiB de VRAM en una RTX 5060 Ti. El modelo base tiene del orden de 2B parámetros en el componente LFM3-Audio-2B, aunque el autor no desglosa el total exacto del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido speech-to-speech: encoder de audio + Thinker (LFM3-Audio-2B, transformer) + generador de voz Caramel-2 + cabeza causal de interrupción |
| Parametros totales | No disponible (LFM3-Audio-2B como base del Thinker; el conjunto completo no está desglosado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (grupos de 64 pesos con una escala FP32 compartida en 142 proyecciones grandes del LLM); activaciones, tabla de tokens, encoder de escucha y pipeline de voz en precisión original |
| Idiomas soportados | Inglés |
| Licencia | Component-specific (ver LICENSE.md en el repositorio) |
| Formato de pesos | Safetensors (7 ficheros, 5,03 GB) |

## Arquitectura y entrenamiento

LiquidLilly1 sustituye el pipeline speech-to-text → LLM → text-to-speech por un bucle full-duplex. Cada 80 ms, un encoder procesa conjuntamente el audio del micrófono y la señal de retorno del altavoz; una gate aprendida de rango 64 mezcla las características de reproducción en el embedding del micrófono. Cada embedding de audio va seguido de una decisión del Thinker (LFM3): esperar, generar un token, elegir un tono, pausar o terminar la respuesta. La voz Caramel-2 empieza a hablar tras dos palabras completas (o antes si la respuesta es más corta), actualiza su condicionamiento a medida que llegan palabras nuevas y emite paquetes de audio de 160 ms. Una cabeza causal de interrupción mira hacia atrás 37 frames de características de audio y estados del Thinker; cuando detecta una interrupción y el micrófono confirma actividad, la reproducción se desvanece y las palabras no pronunciadas se descartan.

En la versión INT8, el autor fusionó el adaptador de rango 64 del Thinker en LFM3-Audio-2B y cuantizó 142 proyecciones grandes del modelo de lenguaje con grupos de 64 pesos y una escala FP32 compartida. Las activaciones, la tabla de tokens atada, el encoder de escucha y el pipeline de voz conservan su precisión original; la tabla de embeddings de texto de Caramel se mantiene en RAM del sistema. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles; el autor indica explícitamente que el código de entrenamiento todavía no se ha publicado.

## Capacidades

- Conversación de voz full-duplex en inglés: el modelo escucha mientras habla y puede ser interrumpido a mitad de frase.
- Detección de interrupciones con confirmación de actividad del micrófono y descarte de palabras no pronunciadas.
- Generación de respuestas como flujo de tokens de texto, elecciones de tono y pausas, convertidas a voz por Caramel-2.
- Procesamiento conjunto de micrófono y retorno del altavoz mediante una gate de rango 64.
- Control de turnos: el Thinker decide cuándo esperar, hablar, pausar o ceder el turno.
- Salida de audio en paquetes de 160 ms con actualización incremental del condicionamiento de voz.
- No se documentan capacidades de visión, tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Asistente de voz local en una sola GPU: el sistema completo cabe en unos 5,2 GiB de VRAM, lo que permite ejecutar conversaciones de voz en un equipo con RTX 5060 Ti sin depender de servicios en la nube.
- Pruebas de interacción conversacional con interrupciones: útil para evaluar cómo se comporta un asistente cuando el usuario corrige a mitad de frase, gracias a la cabeza de interrupción y a la ventana de 37 frames.
- Prototipos de telefonía o recepción automatizada en inglés: el control de turnos y la detección de interrupciones permiten simular el ritmo de una llamada real.
- Investigación en diálogo full-duplex: el stack separa Thinker, voz, interfaz de audio y cabeza de interrupción, lo que facilita sustituir componentes o medir latencias por etapa.
- Demos interactivas en navegador: el repositorio LiquidLilly-stack incluye un cliente web en 127.0.0.1:8765 para iniciar llamadas y permitir acceso al micrófono.
- Evaluación de cuantización INT8 en modelos de audio: el modelo permite comparar calidad de voz y estabilidad conversacional frente al checkpoint original LiquidLilly1.
- Integración en entornos offline: tras la descarga inicial de pesos, tokenizadores y código, las llamadas pueden ejecutarse sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,2 GiB en la RTX 5060 Ti del autor para la versión INT8.
- GPU recomendadas: NVIDIA con soporte bfloat16 y driver compatible con CUDA 13; el autor reporta funcionamiento en RTX 5060 Ti.
- Cabe en GPU de consumo: sí, según el dato del autor (RTX 5060 Ti).
- Plataformas soportadas: Apple silicon con macOS 15 o posterior, o Linux x86-64 con GPU NVIDIA bfloat16 y CUDA 13.
- Despliegue: stack propio LiquidLilly-stack con Python 3.13 y uv; el servidor sirve un cliente web en 127.0.0.1:8765. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño indica procesamiento de audio cada 80 ms, inicio de voz tras dos palabras completas y paquetes de audio de 160 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidLilly1-INT8 | Speech-to-speech full-duplex (LFM3-Audio-2B + Caramel-2) | No disponible (base 2B en el Thinker) | No disponible | Component-specific | Hugging Face, 7 safetensors, 5,03 GB |
| LiquidLilly1 | Speech-to-speech full-duplex (versión original sin cuantizar) | No disponible | No disponible | Component-specific | Hugging Face |
| LFM3-Audio-2B | Audio/voice chat con respuestas en streaming | 2B (según nombre) | No disponible | No disponible | Hugging Face (LiquidAI) |
| Caramel-2 | Modelo de síntesis de voz | No disponible | No disponible | No disponible | Hugging Face (naklecha) |

## Limitaciones y advertencias

- Solo soporta inglés; no hay indicios de capacidades multilingües.
- El código de entrenamiento no está publicado, lo que limita la reproducibilidad y la auditoría del proceso.
- La licencia es component-specific: hay que revisar LICENSE.md y las licencias de LFM3-Audio-2B y Caramel-2 antes de cualquier uso comercial.
- La cuantización INT8 afecta a 142 proyecciones del LLM; no se han publicado métricas de degradación frente al modelo original.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad conversacional ni de tasa de falsos positivos en la detección de interrupciones.
- El modelo está diseñado para conversación de voz; no se documentan capacidades de razonamiento, código, matemáticas ni tool calling.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Dependencia de un stack específico (Python 3.13, uv, CUDA 13 o macOS 15) que puede complicar el despliegue en entornos de producción existentes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/mahiatlinux/LiquidLilly1-INT8
- Modelo base: https://huggingface.co/mahiatlinux/LiquidLilly1
- Licencia: https://huggingface.co/mahiatlinux/LiquidLilly1-INT8/blob/main/LICENSE.md
- Repositorio de código: https://github.com/mahiatlinux/LiquidLilly-stack
- LFM3-Audio-2B: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Caramel-2: https://huggingface.co/naklecha/caramel-2
- Referencia a GPT-Realtime: https://openai.com/index/introducing-gpt-realtime/
