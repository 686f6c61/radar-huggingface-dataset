# AmphionLive/AmphionLive-VoiceControl-9B-FP8

## Resumen

AmphionLive-VoiceControl-9B-FP8 es una variante cuantizada en FP8 del modelo AmphionLive-VoiceControl-9B, desarrollado por AmphionLive. Se trata de un modelo especializado en control por voz que procesa habla en streaming y genera texto en pantalla y llamadas a herramientas (tool calls). Su arquitectura se etiqueta como `qwen3_5_text`, lo que indica que parte de una base de la familia Qwen 3.5 de aproximadamente 9.000 millones de parametros.

La version FP8 reduce el peso de las capas de texto a formato E4M3 con escalas FP32 por tensor y cuantizacion dinamica de activaciones, mientras que los embeddings de entrada y la proyeccion de salida permanecen en BF16. El modelo no sintetiza voz: su funcion es interpretar entrada de audio y producir texto y comandos estructurados, lo que lo orienta a interfaces de control manos libres y agentes activados por voz.

Es relevante porque combina un reloj de entrada de 80 ms con generacion de texto independiente de ese reloj, y utiliza llamadas XML orientadas a herramientas ("tool-first"). No obstante, requiere un runtime especifico de VoiceControl y un encoder de ASR en streaming separado (Nemotron streaming encoder), por lo que no puede ejecutarse con un pipeline de texto generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `qwen3_5_text`) con modulo de control de voz y head de rendimiento ("yield head") |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 en capas de texto con escalas FP32 por tensor; embeddings y proyeccion de salida en BF16 |
| Idiomas soportados | No disponible (la model card menciona pruebas sinteticas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una base de texto de la familia Qwen 3.5 (etiqueta `qwen3_5_text`) de unos 8,95 mil millones de parametros, sobre la que AmphionLive anade un modulo de control de voz. El checkpoint corresponde al paso 10.000 de la etapa 3 ("Stage 3 step 10,000") de un proceso de entrenamiento por etapas no detallado en la informacion disponible. El modelo consume habla en streaming con un reloj de entrada de 80 ms, mientras que la generacion de texto corre de forma independiente a ese reloj.

Entre las innovaciones tecnicas destacadas en la model card figuran: llamadas a herramientas en formato XML con enfoque "tool-first", una head de rendimiento ("yield head") que emplea un estado nulo aprendido durante la generacion de texto, y la cuantizacion FP8 E4M3 de las capas de texto con escalas FP32 por tensor y cuantizacion dinamica de activaciones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Procesamiento de habla en streaming con reloj de entrada de 80 ms.
- Generacion de texto en pantalla a partir de entrada de voz.
- Llamadas a herramientas (tool calling) en formato XML con enfoque "tool-first".
- Generacion de texto independiente del reloj de audio.
- Head de rendimiento con estado nulo aprendido durante la generacion de texto.
- No sintetiza voz (sin salida de audio).
- No incluye ejecutor de escritorio: el modelo genera comandos, no los ejecuta.
- Capacidades multilingues: no disponibles en la informacion proporcionada (solo se mencionan pruebas sinteticas en ingles).

## Casos de uso

- Control manos libres de aplicaciones de escritorio: el modelo recibe voz en streaming y emite comandos XML que un ejecutor externo interpreta; es adecuado porque su diseno "tool-first" prioriza la generacion de llamadas estructuradas frente a texto libre.
- Asistentes de voz para agentes: al separar la generacion de texto del reloj de audio de 80 ms, permite mantener conversaciones fluidas mientras se generan respuestas y acciones en paralelo.
- Automatizacion de tareas con confirmacion previa: el modelo puede proponer acciones con efectos secundarios que el sistema anfitrion debe confirmar antes de despachar, lo que encaja en flujos de trabajo con supervision humana.
- Interfaz de voz para entornos de accesibilidad: usuarios que necesitan operar software sin teclado pueden dictar instrucciones que el modelo traduce en llamadas a herramientas concretas.
- Prototipado de pipelines de voz a accion: investigadores pueden combinar el modelo con el encoder Nemotron streaming y un runtime VoiceControl para evaluar estrategias de tool calling en dominios especificos.
- Integracion en sistemas de control industrial o domotica: el modelo puede mapear ordenes habladas a comandos estructurados que un middleware verifica antes de ejecutar, reduciendo el riesgo de acciones no deseadas.
- Evaluacion de cuantizacion FP8 en cargas de voz: sirve como referencia para medir el impacto de la cuantizacion E4M3 en tareas de tool calling en comparacion con la version BF16 fusionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica referencia cuantitativa es una prueba sintetica de negacion en ingles: en cinco pruebas, el checkpoint original de 10k emitio cuatro comandos de cierre no deseados, sin que se ejecutara ninguna accion. No se proporcionan metricas para la variante FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 11,5 GB en safetensors; con pesos FP8 en capas de texto y BF16 en embeddings y proyeccion de salida, se estima un consumo en torno a 10-12 GB de VRAM para los pesos, mas el overhead del runtime y del encoder de ASR separado.
- GPU recomendadas: no disponible en la informacion proporcionada; se requiere una GPU con soporte de kernels FP8 compatibles (por ejemplo, arquitecturas Hopper o Ada, segun el runtime).
- Cabe en GPU de consumo: no disponible; depende de la disponibilidad de kernels FP8 en la GPU concreta.
- Opciones de despliegue: requiere un runtime compatible con VoiceControl; no funciona con un pipeline de texto generico (vLLM, llama.cpp, Ollama o TGI no estan mencionados como soportados). Necesita ademas el encoder Nemotron streaming (nvidia/nemotron-3.5-asr-streaming-0.6b).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (control por voz con tool calling en streaming).

## Limitaciones y advertencias

- Requiere un runtime especifico de VoiceControl; un pipeline de texto generico no puede procesar habla con estos archivos.
- Necesita el encoder Nemotron streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) como frontend de voz, que debe desplegarse por separado.
- No incluye ejecutor de escritorio: el modelo genera comandos pero no los ejecuta.
- No sintetiza voz; no produce salida de audio.
- Riesgo de comandos no deseados: en cinco pruebas sinteticas de negacion en ingles, el checkpoint original de 10k emitio cuatro comandos de cierre no deseados. La model card recomienda exigir confirmacion para acciones con efectos secundarios y verificar independientemente el objetivo y los argumentos antes de despachar herramientas.
- Las variantes cuantizadas pueden comportarse de forma distinta a la version BF16; no se han publicado evaluaciones especificas para la variante FP8.
- Idiomas soportados no disponibles; solo hay evidencia de pruebas en ingles.
- Longitud de contexto no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- En produccion, conviene aplicar validacion estricta de los comandos XML generados y limitar los permisos del ejecutor de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B-FP8
- Modelo base (BF16 fusionado): https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Modulos LoRA y audio sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B/tree/lora-10k
- Encoder Nemotron streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
