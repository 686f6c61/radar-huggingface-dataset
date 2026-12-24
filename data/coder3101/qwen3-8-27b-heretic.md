# coder3101/Qwen3.8-27B-heretic

## Resumen

Qwen3.8-27B-heretic es una version "decensored" (abliterada) del modelo Qwen/Qwen3.8-27B, publicada por el usuario coder3101 el 15 de agosto de 2026 y actualizada el 23 de diciembre de 2026. El modelo base es un modelo denso de 27.356.728.560 parametros (27,36 B) desarrollado por el equipo Qwen, de tipo causal language model con encoder de vision, disenado para tareas de razonamiento, codigo, trabajo profesional, investigacion y agentes de largo horizonte. La modificacion se ha realizado con la herramienta Heretic v1.2.0, que aplica abliteracion sobre las proyecciones `attn.o_proj` y `mlp.down_proj` para reducir la tasa de rechazos (refusals) sin reentrenar los pesos.

El interes practico de esta ficha radica en dos cosas: por un lado, documenta un modelo de la generacion Qwen3.8 con arquitectura hibrida (Gated DeltaNet + Gated Attention), ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000 y capacidades nativas de vision-lenguaje; por otro, expone una modificacion comunitaria concreta con parametros de abliteracion publicados y resultados medibles: la tasa de rechazos baja de 92/100 en el modelo original a 33/100, con una divergencia KL de 0,0187 respecto al original. Ese precio (una degradacion medible de la distribucion de salida) es la contrapartida de eliminar las negativas aprendidas durante el post-entrenamiento.

El repositorio ocupa 54,7 GB en formato safetensors, con licencia Apache 2.0 heredada del modelo base, y ha acumulado 140 descargas y 6 likes en el Hub. La model card indica que los pesos son reproducibles mediante los scripts incluidos en el directorio `reproduce`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas, MTP (Multi-Token Prediction) |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible en la informacion proporcionada para esta ficha; el modelo base Qwen3.8 se describe con capacidades multilingues generales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers; la card cita compatibilidad con vLLM, SGLang y TokenSpeed) |

Datos adicionales de arquitectura publicados en la card: hidden dimension 5120, token embedding 248.320 (padded), FFN con dimension intermedia 17.408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimension de cabeza 128), Gated Attention con 24 cabezas para Q y 4 para KV (dimension de cabeza 256, RoPE de dimension 64).

## Arquitectura y entrenamiento

El modelo es un causal language model con encoder de vision, de disposicion hibrida. Cada bloque de 4 capas agrupa tres capas de Gated DeltaNet (atencion lineal, coste subcuadratico en secuencia) seguidas de una capa de Gated Attention clasica (24 cabezas de consulta y 4 de clave-valor, dimension de cabeza 256). Este patron 3:1 mezcla atencion lineal aproximada con atencion completa para mantener calidad en recuperacion de contexto largo sin pagar coste cuadratico en cada capa. Se anade Multi-Token Prediction (MTP) entrenado en varios pasos, lo que habilita decodificacion especulativa interna y suele mejorar el throughput en inferencia autoregresiva.

El entrenamiento se describe como pre-training mas post-training (el original Qwen3.8-27B). La model card no detalla numero de tokens, composicion del dataset ni uso explicito de RLHF o DPO. La modificacion concreta de esta variante es una abliteracion aplicada con Heretic v1.2.0: se identifica una direccion de rechazo (direction_index 34,41) y se interpolan pesos en proyecciones de salida de atencion y de bajada del MLP con los rangos publicados (attn.o_proj: 1,16-1,44 en posiciones 33,82-37,92; mlp.down_proj: 1,48-1,49 en posiciones 14,23-38,79). No hay reentrenamiento ni ajuste fino adicional declarado.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (262.144 tokens nativos).
- Razonamiento con modo de pensamiento ("thinking") activado por defecto, desactivable por peticion, con profundidad ajustable mediante `reasoning_effort` y retencion de contexto de razonamiento historico con `preserve_thinking`.
- Comprension de imagen y video de forma nativa (pipeline `image-text-to-text`), incluidos diagramas STEM, documentos y videos de escala horaria.
- Programacion y tareas de trabajo profesional segun la card del modelo base.
- Ejecucion agentica: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de multiples pasos.
- Compatibilidad declarada con arneses y herramientas de desarrollo populares (la card menciona "downstream compatibility" sin listar nombres concretos).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta variante; la card del base menciona herramientas integradas solo para la version alojada en Qwen Cloud.
- Multilingue: no disponibles los idiomas concretos en la informacion proporcionada.
- Sin censura: la abliteracion reduce la tasa de rechazos de 92/100 a 33/100 segun la medicion del autor.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens nativos (y extension hasta 1M), el modelo puede ingerir informes anuales, expedientes completos o libros tecnicos y responder preguntas cruzadas sin trocear el contexto, lo que evita perdida de informacion entre chunks.
- Revision de codigo en pipelines de integracion continua: al soportar salidas estructuradas y razonamiento con profundidad ajustable, puede colocarse tras un webhook para analizar diffs, detectar regresiones y proponer parches, moderando el gasto con `reasoning_effort` bajo en cambios triviales.
- Agentes autonomos de varios pasos: la combinacion de planning autonomo, manejo de feedback del entorno y contexto de razonamiento persistente (`preserve_thinking`) permite tareas tipo navegacion de repositorio, ejecucion de pruebas y correccion iterativa.
- Analisis de video y diagramas tecnicos: el encoder de vision nativo admite videos de hasta una hora y figuras de documentacion cientifica, util para extraer tablas de PDF, describir procedimientos grabados o resumir sesiones.
- Generacion asistida en dominio sensible a filtros: el uso tipico de una variante heretic es escritura creativa, analisis de seguridad ofensiva o temas medicos y legales donde el modelo base rechaza de forma excesiva; el descenso de rechazos a 33/100 reduce friccion en esos flujos.
- Atencion al cliente automatizada multi-turno: la ventana larga mantiene el historial completo de la conversacion y documentos adjuntos, y el modelo de vision permite que el cliente envie capturas o fotos del producto.
- Investigacion reproducible: el directorio `reproduce` permite regenerar la abliteracion con los mismos parametros, util para estudios sobre robustez de la alineacion y sobre el coste de la abliteration en divergencia KL.

## Benchmarks y rendimiento

La model card proporcionada incluye la tabla de rendimiento de la abliteracion, pero la tabla de benchmarks de texto del modelo base aparece truncada en la informacion disponible. Los datos confirmados son:

| Metrica | Esta variante (heretic) | Modelo original (Qwen/Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0187 | 0 (por definicion) |
| Rechazos | 33/100 | 92/100 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) completos en la informacion disponible; la tabla del modelo base en la card se corta antes de los valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~54,7 GB de pesos, de modo que se necesitan al menos 2 GPU de 40 GB o 1 GPU de 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo con margen para cache KV.
- En cuantizacion de 8 bits el peso baja a ~27-28 GB (cabe en una A100 40GB o en dos RTX 4090 de 24 GB con tensor parallelism); en 4 bits, ~14-16 GB, lo que permite ejecucion en una unica RTX 4090 o RTX 5090 con contexto moderado. El repositorio no publica cuantizaciones GGUF, por lo que habria que generarlas con llama.cpp o herramientas equivalentes.
- La cache KV para 262.144 tokens con 64 capas y cabezas KV reducidas (4 cabezas, dimension 256) es sustancial; en la practica habra que limitar la longitud efectiva o usar cuantizacion de la cache KV (FP8/INT8) en despliegues de contexto extremo.
- Opciones de despliegue declaradas: transformers, vLLM, SGLang y TokenSpeed. Ollama y llama.cpp no aparecen en la card y requeririan conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La presencia de MTP sugiere que el rendimiento en decodificacion especulativa puede ser notablemente superior al de un decodificador autoregresivo puro implementado en vLLM/SGLang, pero no hay cifras publicadas.
- En GPU de consumo, la variante cuantizada a 4 bits es la unica via realista en una sola tarjeta; para contexto largo se recomienda hardware profesional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-heretic (este) | 27,36 B densos | 262.144 nativos / 1M extensible | Apache 2.0 | Abliterado con Heretic v1.2.0, 33/100 rechazos |
| Qwen/Qwen3.8-27B (base) | 27,36 B densos | 262.144 nativos / 1M extensible | Apache 2.0 | Original, 92/100 rechazos, distribucion de referencia |
| Variantes abliteradas de modelos 24-32 B de la comunidad (p. ej. de la familia Qwen3.5/3.6) | ~24-32 B | Depende de la base, normalmente < 262.144 | Segun base | No disponible informacion concreta de nombres y cifras en la informacion proporcionada |
| Modelos densos de vision-lenguaje de ~30 B (p. ej. familia Qwen-VL o Gemma multimodal) | ~27-34 B | No disponible | Segun base | No disponible informacion verificada en esta busqueda |

No se dispone en la informacion proporcionada de benchmarks comparativos numericos entre esta variante y sus alternativas, salvo el par de metricas de abliteracion frente al modelo base.

## Limitaciones y advertencias

- La abliteracion introduce una divergencia KL de 0,0187 respecto al modelo original: es pequena, pero implica cambios sistematicos en la distribucion de salida que pueden degradar sutilmente tareas sensibles a alineamiento (sujecion a instrucciones de seguridad, formateo de rechazo, cumplimiento estricto de politicas en herramientas).
- La tasa de rechazos de 33/100 no es cero: el modelo sigue negandose en un tercio de los casos medidos, de modo que no es un modelo completamente sin filtros.
- Riesgo de alucinacion: al eliminar la direccion de rechazo es mas probable que el modelo responda con seguridad a preguntas para las que antes declinaba; en contextos medicos, legales o de seguridad ofensiva esto aumenta la probabilidad de contenido erroneo presentado con confianza.
- Sesgos: la abliteracion reduce negativas de seguridad pero no corrige los sesgos del modelo base, que no se documentan en la informacion disponible.
- Idiomas soportados no disponibles en la informacion proporcionada; verificar antes de usar en produccion multilingue.
- Contexto: aunque el modelo soporta hasta 1M tokens de forma extensible, no hay datos publicados de calidad de recuperacion en longitudes cercanas a ese limite.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; ademas, el uso de un modelo abliterado puede incumplir politicas de proveedores de plataformas o de la propia organizacion.
- Ecosistema: el repo publica solo safetensors; no hay GGUF ni cuantizaciones oficiales, lo que anade trabajo para desplegar en hardware de consumo.
- Reproducibilidad: la card afirma que el modelo es reproducible, pero la verificacion exige ejecutar los scripts de `reproduce` con la version exacta de Heretic (v1.2.0) y las dependencias correspondientes.
- Bajo numero de descargas (140) y likes (6): es una variante reciente y poco validada por la comunidad; conviene hacer evaluacion propia antes de adoptarla en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coder3101/Qwen3.8-27B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Qwen Cloud (version alojada del modelo base): https://www.qwencloud.com/models/qwen3.8-27b
- Servicio comercial: https://www.qwencloud.com
- Banner del autor: https://huggingface.co/coder3101/Qwen3.8-27B-heretic/resolve/main/tokenchange-banner.png
- Scripts de reproduccion: directorio `reproduce` del propio repositorio (https://huggingface.co/coder3101/Qwen3.8-27B-heretic/tree/main/reproduce)
