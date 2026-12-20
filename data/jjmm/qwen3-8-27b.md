# jjmm/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de vision, de tipo denso y 27.781 millones de parametros, publicado por el usuario jjmm en Hugging Face como espejo del modelo original de Qwen (repositorio `Qwen/Qwen3.8-27B`, licencia Apache-2.0). Se presenta como la generacion mas capaz de la familia abierta Qwen hasta la fecha, construida sobre la base arquitectonica de Qwen3.5, con mejoras en programacion, trabajo profesional, investigacion y tareas agenticas de horizonte largo.

El modelo es multimodal nativo (pipeline `image-text-to-text`): comprende imagenes y videos, incluidos diagramas STEM, documentos y videos de hasta una hora de duracion. Incorpora control flexible de razonamiento (modo think activado por defecto, desactivable por peticion, con parametros `reasoning_effort` y `preserve_thinking`) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000.

Su relevancia radica en combinar un tamano compacto y desplegable (27B densos, 55,6 GB en safetensors) con capacidades de agente autonomo y vision, lo que permite ejecutarlo en infraestructura propia con vLLM, SGLang o Transformers sin depender de APIs gestionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; layout hibrido 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Datos adicionales de arquitectura: dimension oculta de 5120, 64 capas, embedding de tokens de 248.320 (con padding), dimension intermedia del FFN de 17.408, salida LM de 248.320 (con padding).

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet (atencion lineal) con bloques de Gated Attention clasica. En concreto, el layout repite 16 veces la secuencia de tres bloques Gated DeltaNet seguidos de un bloque Gated Attention, cada uno acompanado de su FFN. Los bloques Gated DeltaNet usan 48 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Los bloques Gated Attention usan 24 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. Esta combinacion de atencion lineal y atencion completa es lo que permite sostener contextos de 262.144 tokens nativos y extenderlos hasta 1M.

El entrenamiento cubre las fases de pre-entrenamiento y post-entrenamiento, e incluye Multi-Token Prediction (MTP) entrenado con multiples pasos, una tecnica que acelera la decodificacion al predecir varios tokens por paso. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto y razonamiento con modo think activado por defecto, desactivable por peticion y ajustable en profundidad mediante `reasoning_effort`; el contexto de razonamiento de mensajes historicos se conserva con `preserve_thinking`.
- Comprension nativa de imagenes y videos: diagramas STEM, documentos escaneados y videos de hasta una hora.
- Programacion y trabajo agentico en terminal, con mejoras especificas en tareas de codigo agentico (benchmark Terminal Bench 2.1).
- Planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares, lo que facilita la integracion en stacks existentes.
- Soporte de tool calling y function calling: no se detalla explicitamente en la informacion disponible, aunque la orientacion agentica y la mencion de "official built-in tools" en el servicio gestionado sugieren soporte; debe verificarse en la documentacion oficial.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion agentica en terminal: el modelo puede operar sobre entornos de linea de comandos, interpretar la salida de comandos y corregir errores de forma iterativa, gracias a su rendimiento en Terminal Bench 2.1 y a su planificacion autonoma.
- Analisis de documentos tecnicos y diagramas STEM: con su codificador de vision nativo, puede extraer informacion de figuras, esquemas y PDFs complejos, util en flujos de investigacion y auditoria tecnica.
- Procesamiento de video de larga duracion: su soporte de videos de hasta una hora permite resumir reuniones, generar actas o extraer eventos de grabaciones sin segmentacion manual previa.
- Atencion al cliente multi-turno: la ventana de 262.144 tokens (extensible a 1M) permite mantener conversaciones largas con historial completo, incluidos adjuntos de imagen, sin truncar contexto.
- Agentes autonomos de investigacion: el control de profundidad de razonamiento (`reasoning_effort`) permite ajustar el coste computacional segun la complejidad de la tarea, desde consultas rapidas hasta analisis multi-paso.
- Revision de codigo en pipelines de CI/CD: integrable via vLLM o SGLang con API compatible con OpenAI, puede analizar diffs, detectar regresiones y sugerir parches dentro de un flujo automatizado.
- Generacion de codigo asistida en IDE: con 27B densos y cuantizacion adecuada cabe en GPUs de gama alta de consumo, lo que permite despliegue local para autocompletado y refactorizacion con privacidad de codigo.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos, pero el contenido de la tabla esta truncado en la informacion proporcionada: solo se muestra la cabecera de columnas (Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B, Opus4.6 Max) y la fila de categoria "Coding" con el benchmark "Terminal Bench 2.1 (Terminus)", sin los valores numericos. Por tanto, no se pueden reproducir cifras concretas.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.781 millones de parametros en safetensors (55,6 GB en fp16/bf16), se requieren aproximadamente 56 GB de VRAM en precision completa. En cuantizacion de 8 bits, alrededor de 28-30 GB; en 4 bits, alrededor de 14-16 GB (estimaciones basadas en el tamano de parametros; no confirmadas en la model card).
- GPU recomendadas: para precision completa, A100 80GB, H100 80GB o H200. Para cuantizacion 8 bits, A100 40GB o L40S. Para cuantizacion 4 bits, RTX 4090 (24 GB) o RTX 5090.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en tarjetas de 24 GB o superiores; en 8 bits, en tarjetas de 32-48 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte explicito de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El uso de Multi-Token Prediction (MTP) sugiere aceleracion de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B | 27B densos | 262.144 (hasta 1M) | Apache-2.0 | Hugging Face (espejo jjmm y original Qwen) | Multimodal nativo, MTP, modo think |
| Qwen3.6-27B | 27B | No disponible | No disponible | No disponible | Generacion anterior de la misma familia; aparece en la tabla comparativa de la model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible | Variante "Plus" de la familia; aparece en la tabla comparativa |
| Muse Glimmer-30B | 30B | No disponible | No disponible | No disponible | Modelo comparable de otro laboratorio; aparece en la tabla comparativa |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible | Referencia de modelo propietario en la tabla comparativa |

Los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada, salvo el nombre y el tamano aproximado de Muse Glimmer-30B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; como modelo entrenado sobre datos web, es previsible que herede sesgos de dichos datos.
- Riesgo de alucinacion: no se cuantifica; el modo think activado por defecto puede mitigar errores en tareas de razonamiento, pero no los elimina.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; la ventana de 262.144 tokens es amplia pero el rendimiento en el extremo superior de contexto no esta verificado con datos publicados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el repositorio es un espejo de terceros (autor jjmm) y conviene verificar la integridad de los pesos frente al repositorio original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una copia reciente y poco validada por la comunidad; para produccion se recomienda usar el repositorio oficial `Qwen/Qwen3.8-27B`.
- La tabla de benchmarks esta truncada en la informacion disponible, por lo que no se pueden verificar las afirmaciones de rendimiento.
- El servicio gestionado Qwen Cloud con contexto de 1M por defecto y herramientas integradas esta anunciado como "coming soon"; las capacidades exactas del modelo autoalojado pueden diferir de las del servicio.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/jjmm/Qwen3.8-27B
- Repositorio original: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Servicio Qwen Cloud: https://www.qwencloud.com
