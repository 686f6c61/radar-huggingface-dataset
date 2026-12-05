# HexaSpaghetti/Qwen3.8-27B-Heretic

## Resumen

Qwen3.8-27B-Heretic es una variante "decensored" del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario HexaSpaghetti. El modelo base es un transformer causal denso de 27.356.728.560 parametros con codificador de vision nativo, disenado para tareas de razonamiento, codigo, trabajo profesional y agentes de largo horizonte. La modificacion se ha realizado con la herramienta Heretic v2.2.0.dev0, que aplica una tecnica de ablation de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 10 a 60 para reducir la tasa de rechazos del modelo original.

El resultado es un modelo que conserva la mayor parte de las capacidades del original pero responde a peticiones que el modelo base rechazaria: la model card reporta 5 rechazos de 100 frente a 98 de 100 del original, con una divergencia KL de 0.2197 y una caida minima en PIQA acc_norm (0.8118 frente a 0.8156). La licencia es Apache 2.0 y los pesos se distribuyen en safetensors, con un tamano de repositorio de 54.7 GB.

Es relevante ahora porque combina la arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion con compuerta del Qwen3.5 con un contexto nativo de 262.144 tokens extensible a 1.000.000, vision y video nativos, y control flexible del modo de razonamiento. La variante Heretic anade la posibilidad de desactivar el filtrado de contenido sin reentrenar, lo que interesa a quienes investigan alineacion, evaluacion de sesgos o despliegues que requieren respuestas sin rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; layout hibrido 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible (la model card no lista cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con 64 capas, dimension oculta de 5120, embedding de tokens de 248.320 (con padding) y FFN de dimension intermedia 17.408. La innovacion estructural es el layout hibrido: por cada bloque de cuatro subcapas, tres son Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) y una es Gated Attention (24 cabezas para Q y 4 para KV, dimension de cabeza 256, RoPE de dimension 64). Incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos, lo que permite decodificacion especulativa y mayor throughput. El modelo es nativo vision-language, con codificador de vision para imagenes y video.

El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento, con modo de razonamiento activado por defecto, control de profundidad mediante `reasoning_effort` y retencion de contexto de razonamiento historico mediante `preserve_thinking`. Sobre ese base, la variante Heretic aplica Arbitrary-Rank Ablation con los parametros: `start_layer_index` 10, `end_layer_index` 60, `preserve_good_behavior_weight` 0.9658, `steer_bad_behavior_weight` 0.0009, `overcorrect_relative_weight` 1.0004 y `neighbor_count` 12. La model card indica que el proceso es reproducible y remite al directorio `reproduce/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento activable o desactivable por peticion.
- Control de profundidad de razonamiento mediante el parametro `reasoning_effort`.
- Retencion de contexto de razonamiento entre mensajes con `preserve_thinking`.
- Comprension nativa de imagenes y video, incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Generacion y comprension de codigo, con mejoras declaradas en tareas de programacion.
- Ejecucion de agentes: planificacion autonoma y manejo de retroalimentacion del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares (la model card menciona soporte ampliado).
- Respuestas sin rechazo en la mayoria de peticiones (5/100 rechazos segun la evaluacion del autor).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite comparar el comportamiento del modelo base frente a la variante ablacionada con una divergencia KL medida (0.2197) y una tasa de rechazos documentada, lo que facilita estudios controlados de modificaciones de seguridad.
- Analisis de documentos largos con vision: el contexto de 262.144 tokens y el codificador de vision permiten procesar informes extensos con graficos, tablas e imagenes en una sola pasada, util para auditoria documental.
- Agentes de largo horizonte: la planificacion autonoma y el manejo de retroalimentacion del entorno lo hacen adecuado para pipelines de automatizacion que requieren multiples pasos y correccion de errores.
- Generacion de codigo en produccion: el modelo base declara mejoras en programacion y compatibilidad con harnesses; puede integrarse en asistentes de IDE o pipelines de revision, aunque la variante Heretic debe validarse antes de usarla en entornos con politicas de contenido.
- Procesamiento de video para analisis: la comprension de videos de hasta una hora sirve para resumen automatico, extraccion de eventos o moderacion de contenido audiovisual.
- Despliegue en infraestructura propia: al ser Apache 2.0 y compatible con Transformers, vLLM, SGLang y TokenSpeed, puede servirse en clusters propios sin dependencia de API externa.
- Evaluacion de sesgos y contenido sensible: util para equipos que necesitan generar respuestas que el modelo base rechazaria, siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

La model card del autor reporta las siguientes metricas comparativas frente al modelo original:

| Metrica | Este modelo | Qwen3.8-27B original |
|---|---|---|
| Rechazos (sobre 100) | 5/100 | 98/100 |
| Divergencia KL | 0.2197 | 0 (por definicion) |
| PIQA acc_norm | 0.8118 | 0.8156 |

La model card del modelo base incluye una tabla de benchmarks de texto que compara Qwen3.8-27B con Qwen3.6-27B y Qwen3.7-Plus, pero los valores numericos de esa tabla no estan disponibles en la informacion proporcionada (la tabla aparece truncada). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54.7 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 28-30 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 15-16 GB, cabe en una RTX 4090 de 24 GB o en una RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16 y contexto completo; RTX 4090 o RTX 3090 para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o superiores con cuantizacion de 4 bits; en 8 bits requiere al menos 32 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed segun la model card del base; llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere soporte de decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Heretic | 27,36 B | 262.144 (hasta 1 M) | Apache 2.0 | Variante ablacionada, 5/100 rechazos, PIQA 0.8118 |
| Qwen3.8-27B | 27 B | 262.144 (hasta 1 M) | Apache 2.0 | Modelo base, 98/100 rechazos, PIQA 0.8156 |
| Qwen3.6-27B | 27 B | no disponible | no disponible | Generacion anterior de la familia Qwen; benchmarks no disponibles en la informacion |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | Modelo de la misma familia incluido en la tabla comparativa del base; datos no disponibles |

## Limitaciones y advertencias

- La ablation reduce los rechazos de forma drastica (de 98/100 a 5/100), lo que implica que el modelo puede generar contenido que el original filtraria; es responsabilidad del desplegador anadir salvaguardas externas.
- La divergencia KL de 0.2197 indica una desviacion medible respecto al modelo base; aunque PIQA apenas cambia, otras capacidades pueden degradarse de forma no medida.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad para esta variante.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtrado puede incumplir politicas de plataformas o normativas locales.
- El repositorio tiene solo 158 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.
- No se han publicado cuantizaciones oficiales ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante.
- La model card del autor remite a `reproduce/README.md` para reproducir el proceso, pero no se detalla la composicion del dataset de calibracion usado por Heretic.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HexaSpaghetti/Qwen3.8-27B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org
- Qwen Cloud (servicio gestionado del base): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
