# chienhsinlin/helioslm

## Resumen

HeliosLM (羲和) es una familia de modelos abiertos orientada al chino tradicional de Taiwán, desarrollada por el usuario chienhsinlin. La familia se compone de varios modelos derivados de bases conocidas: los modelos de chat y seguridad parten de Google Gemma 4 (E4B-it y 26B-A4B-it), los de reconocimiento de voz de OpenAI Whisper large-v3, y existe además un modelo base propio de 0,5B entrenado desde cero. El repositorio `chienhsinlin/helioslm` actúa como punto de entrada y, además, aloja checkpoints de investigación de bloques constructivos de LLM (atención latente, routing MoE, atención lineal, decodificación especulativa) con tests oráculo.

El modelo concreto indexado en el Hub tiene 9.020.056 parámetros de pesos completos en formato GGUF y un tamaño de repositorio de 1,7 GB. Por los tags (`gguf`, `traditional-chinese`, `taiwan`, `reference-implementation`) y la descripción de la model card, corresponde a los checkpoints de referencia de pequeño tamaño (el rango declarado es de 8,5M a 360M parámetros) que el autor indica explícitamente que son para aprendizaje e investigación, no para producción.

Su relevancia radica en dos aspectos: por un lado, cubre un nicho poco atendido como es el chino tradicional de Taiwán (incluyendo variedades como el hokkien taiwanés en los modelos ASR); por otro, publica implementaciones de referencia ejecutables en CPU de técnicas habituales en LLMs modernos, con tests y un working paper, lo que lo convierte en material didáctico y de validación más que en un modelo de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para este checkpoint concreto; la familia incluye implementaciones de referencia de atención latente, routing MoE, atención lineal y decodificación especulativa |
| Parametros totales | 9.020.056 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo se distribuye en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | Chino (zh, con foco en chino tradicional de Taiwán) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe el repositorio como contenedor de los checkpoints originales de investigación de HeliosLM: implementaciones de referencia pequeñas y ejecutables en CPU de bloques constructivos comunes en LLMs (atención latente, routing de mezcla de expertos, atención lineal y decodificación especulativa), acompañadas de tests oráculo, más un experimento de capa de decisión calibrada y su working paper en `docs/`. El rango de parámetros de estos checkpoints de juguete va de 8,5M a 360M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO para este checkpoint. Los modelos de la familia orientados a uso real (chat, guard, HDL, ASR) se construyen sobre bases de terceros: Gemma 4 E4B-it y 26B-A4B-it para texto y Whisper large-v3 para voz. El modelo `helioslm-native-0.5b-base` es el único entrenado desde cero según la card, aunque no se detallan sus datos de entrenamiento.

## Capacidades

- Generación de texto y conversación en chino tradicional de Taiwán e inglés (en los modelos de chat de la familia).
- Clasificación de seguridad de contenido (modelo `helioslm-guard-e4b`).
- Asistencia en diseño de hardware: Verilog y SystemVerilog, con modelos HDL dedicados y una demo verificada con simulador y testbenches propios (FIFO síncrono, árbitro round-robin con SVA, depuración en el módulo UART de OpenTitan).
- Reconocimiento automático de voz en mandarín y con refuerzo de hokkien taiwanés (modelos ASR basados en Whisper large-v3).
- Capacidad de ejecución en CPU para los checkpoints de referencia, orientada a aprendizaje y validación de bloques arquitectónicos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni modo de razonamiento extendido para este checkpoint.

## Casos de uso

- Estudio y docencia de arquitecturas de LLM: los checkpoints de referencia permiten ejecutar en CPU implementaciones de atención latente, routing MoE, atención lineal y decodificación especulativa con tests oráculo, ideales para cursos, talleres o validación de implementaciones propias.
- Investigación reproducible en técnicas de atención y decodificación: al incluir tests y un working paper sobre una capa de decisión calibrada, sirve como base para replicar experimentos y comparar variantes arquitectónicas sin necesidad de GPU.
- Desarrollo de asistentes en chino tradicional de Taiwán: los modelos de chat de la familia (sobre Gemma 4) cubren conversación en zh-TW y en, un nicho con poca oferta de modelos abiertos específicos.
- Moderación de contenido en plataformas en chino: el clasificador `helioslm-guard-e4b` puede integrarse en pipelines de filtrado previo o posterior a la publicación de contenido generado por usuarios.
- Asistencia en diseño RTL/HDL: los modelos `helioslm-hdl-e4b` y su versión GGUF permiten generar y revisar código Verilog/SystemVerilog en entornos con GPU de 8 GB, con verificación mediante simuladores open source.
- Transcripción de audio en contextos taiwaneses: los modelos ASR basados en Whisper large-v3 permiten transcribir audio en mandarín y, en la variante v6m, con mejor cobertura de hokkien taiwanés, útil para archivos, subtitulado o atención al cliente local.
- Prototipado de pipelines de inferencia en GGUF: el formato GGUF del repositorio permite probar integraciones con llama.cpp u Ollama en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint. La model card indica que cada modelo de la familia lista sus propios datos de entrenamiento, configuración de evaluación y puntuaciones en su página correspondiente, y que todas las puntuaciones son auto-medidas por el autor; el dataset de evaluación se referencia como `chienhsinlin/helioslm-tw-eval`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para este checkpoint; con 9,02M de parámetros en GGUF, el peso en disco es muy reducido (el repo completo ocupa 1,7 GB, pero incluye otros artefactos), por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente. La card menciona que los modelos GGUF de la familia de 26B-A4B están pensados para GPUs de 8 GB, pero no aplica a este checkpoint.
- Cabe en GPU consumer: sí, con amplio margen, y también en CPU (la card indica explícitamente que los checkpoints de referencia son ejecutables en CPU).
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; también es posible ejecutarlo con frameworks de Python estándar dado su tamaño. No se documentan integraciones con vLLM o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El checkpoint indexado es una implementación de referencia de investigación de ~9M de parámetros, una categoría en la que no hay modelos de producción comparables publicados en la información disponible. A nivel de familia, los modelos de chat se basan en Gemma 4 E4B-it y 26B-A4B-it, y los ASR en Whisper large-v3, por lo que su rendimiento estará condicionado por esas bases, pero no se aportan cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `chienhsinlin/helioslm` (este checkpoint) | 9,02M | No disponible | Apache-2.0 | GGUF en HF |
| `helioslm-chat-e4b` (familia) | Base Gemma 4 E4B-it | No disponible | Según su card | HF |
| `helioslm-chat-26b-a4b-GGUF` (familia) | Base Gemma 4 26B-A4B-it | No disponible | Según su card | GGUF en HF |
| `helioslm-asr-tw-v5` / `v6m` (familia) | Base Whisper large-v3 | No disponible | Según su card | HF |

## Limitaciones y advertencias

- La model card advierte explícitamente de que los checkpoints de referencia (8,5M a 360M parámetros) son para aprendizaje e investigación, no para uso en producción.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de robustez para este checkpoint.
- El soporte de idiomas se limita a chino (con foco en chino tradicional de Taiwán) e inglés; no se documentan otros idiomas.
- La licencia del repositorio es Apache-2.0, pero cada modelo de la familia sigue la licencia de su propia card; conviene verificar la licencia de cada derivado antes de uso comercial (en particular los basados en Gemma 4, que pueden tener términos adicionales).
- Ausencia de datos de contexto máximo, cuantizaciones concretas y benchmarks públicos; cualquier decisión de despliegue debería basarse en pruebas propias.
- El repositorio mezcla artefactos de distinta naturaleza (checkpoints de investigación, referencias a otros modelos de la familia, datasets y demos), por lo que el tamaño del repo (1,7 GB) no debe interpretarse como el tamaño del checkpoint indexado.
- La fecha de creación y actualización de los metadatos (2026) indica que se trata de material reciente y poco contrastado por la comunidad (64 descargas, 0 likes), sin validación externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chienhsinlin/helioslm
- Sitio web del proyecto: https://helioslm.pages.dev/
- Demo HDL en web: https://helioslm.pages.dev/hdl/demo.html
- Código en GitHub: https://github.com/tonythetiger168/helioslm
- Space de demo CPU: https://huggingface.co/spaces/chienhsinlin/helioslm
- Space de demo HDL: https://huggingface.co/spaces/chienhsinlin/helioslm-hdl-demo
- Dataset de demo HDL: https://huggingface.co/datasets/chienhsinlin/helioslm-hdl-demo
- Dataset de evaluación: https://huggingface.co/datasets/chienhsinlin/helioslm-tw-eval
- Modelo de chat E4B: https://huggingface.co/chienhsinlin/helioslm-chat-e4b
- Modelo guard E4B: https://huggingface.co/chienhsinlin/helioslm-guard-e4b
- Modelo de chat 26B-A4B GGUF: https://huggingface.co/chienhsinlin/helioslm-chat-26b-a4b-GGUF
- Modelo HDL E4B: https://huggingface.co/chienhsinlin/helioslm-hdl-e4b
- Modelo HDL E4B GGUF: https://huggingface.co/chienhsinlin/helioslm-hdl-e4b-GGUF
- Modelo ASR v5: https://huggingface.co/chienhsinlin/helioslm-asr-tw-v5
- Modelo ASR v6m: https://huggingface.co/chienhsinlin/helioslm-asr-tw-v6m
- Modelo base nativo 0.5B: https://huggingface.co/chienhsinlin/helioslm-native-0.5b-base
