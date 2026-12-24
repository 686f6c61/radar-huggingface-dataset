# anony-moose/gemma-4-12B-it-heretic

## Resumen

`anony-moose/gemma-4-12B-it-heretic` es una variante "decensored" (también etiquetada como *abliterated* o *uncensored*) del modelo `google/gemma-4-12B-it`, generada mediante la herramienta Heretic v2.1.0 aplicando una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 3 a 34 del modelo original. El objetivo declarado es reducir la tasa de rechazos del modelo base manteniendo el comportamiento general: según la model card, los rechazos pasan de 99/100 en el original a 5/100 en esta versión, con una divergencia KL de 0,4144 respecto al modelo de referencia.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal (texto, imagen, audio y vídeo según la variante) con arquitectura densa o MoE según el tamaño y ventanas de contexto de 128K o 256K tokens. La variante 12B Unified es un modelo denso de 11,95B parámetros, sin codificadores separados de visión o audio (enfoque *encoder-free*), con 48 capas, ventana deslizante de 1024 tokens, contexto de 256K y vocabulario de 262K tokens. Se publica bajo licencia Apache 2.0 en el repositorio, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google.

Su relevancia radica en que ofrece una alternativa desbloqueada del modelo base para casos de uso donde los filtros de seguridad del modelo original resultan demasiado restrictivos, a costa de una pérdida medible de fidelidad respecto al original (KL de 0,4144) y de los riesgos propios de un modelo sin alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 Unified), atención híbrida con ventana deslizante local (1024 tokens) y atención global; capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 11,95B (modelo base 12B Unified) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base |
| Licencia | Apache 2.0 (el enlace de licencia apunta a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers, tipo de modelo `gemma4_unified`) |
| Capas | 48 |
| Vocabulario | 262K tokens |
| Modalidades | Texto, imagen y audio (entrada); salida de texto |
| Pipeline | any-to-any |
| Tamaño del repositorio | 24,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B Unified: un transformer denso multimodal *encoder-free*, es decir, sin codificadores de visión o audio separados, lo que reduce el tamaño de despliegue y facilita la ejecución local. Emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens) con atención global, garantizando que la última capa sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo base dispone de 48 capas, contexto de 256K tokens y un vocabulario de 262K tokens.

El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no está detallado en la información proporcionada. La modificación específica de esta variante consiste en una ablación de rango arbitrario (ARA) aplicada con Heretic v2.1.0 sobre las capas 3 a 34, con los siguientes hiperparámetros: `preserve_good_behavior_weight` = 0,3009, `steer_bad_behavior_weight` = 0,0320, `overcorrect_relative_weight` = 0,7058 y `neighbor_count` = 15. Esta intervención busca suprimir las direcciones de activación asociadas al comportamiento de rechazo sin reentrenar los pesos.

## Capacidades

- Generación de texto, razonamiento y matemáticas, con modos de pensamiento configurables (*thinking modes*) según la model card del modelo base.
- Generación y asistencia de código, con mejoras declaradas en benchmarks de programación y soporte nativo de *function calling*.
- Comprensión multimodal: entrada de texto, imagen (con soporte de relación de aspecto y resolución variables) y audio de forma nativa en la variante 12B.
- Capacidades agénticas y razonamiento multi-paso, orientadas a flujos autónomos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Comportamiento "decensored": reducción drástica de rechazos (5/100 frente a 99/100 del original), pensada para casos donde los filtros del modelo base son demasiado restrictivos.
- No se documentan capacidades de generación de imagen, audio o vídeo como salida; la salida es texto.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar el efecto de la ablación ARA comparando respuestas frente al Gemma 4 12B-it original, con una métrica objetiva de divergencia (KL = 0,4144) y de tasa de rechazo.
- Atención al cliente en dominios sensibles: conversaciones multi-turno sobre salud, finanzas o legal donde el modelo base rechaza consultas legítimas; el contexto de 256K permite arrastrar historiales largos y documentación de referencia.
- Generación de código en producción: integración en pipelines de CI/CD mediante *function calling* nativo y modo de razonamiento configurable para tareas de depuración y revisión.
- Procesamiento de documentos multimodales: extracción y resumen de información a partir de PDF escaneados, capturas o grabaciones de audio, aprovechando la entrada nativa de imagen y audio sin codificadores externos.
- Agentes autónomos locales: despliegue en estaciones de trabajo con GPU de consumo para flujos agénticos multi-paso que requieren contexto largo y ejecución local sin dependencia de API.
- Análisis de contenido audiovisual: transcripción y razonamiento sobre audio e imagen combinados en un único modelo, útil para moderación, accesibilidad o archivado.
- Evaluación comparativa de técnicas de *abliteration*: banco de pruebas para medir el compromiso entre supresión de rechazos y degradación de capacidades (KL, benchmarks) frente a otras variantes.

## Benchmarks y rendimiento

La única comparativa publicada en la información disponible es la de la model card del autor, centrada en el efecto de la ablación:

| Metrica | Este modelo | Modelo original (google/gemma-4-12B-it) |
|---|---|---|
| Rechazos | 5/100 | 99/100 |
| Divergencia KL | 0,4144 | 0 (por definición) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni para esta variante ni para el modelo base en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, un modelo denso de 11,95B parámetros en safetensors ocupa del orden de 24 GB en precisión de 16 bits (coherente con el tamaño del repositorio de 24,0 GB); en cuantizaciones de 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad y a un cuarto respectivamente, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPU de consumo de gama alta (clase RTX 4090, 24 GB) en 16 bits justo al límite, y con margen en cuantización; para contexto de 256K se requiere memoria adicional para la caché KV.
- GPU de centro de datos (A100, H100) no son necesarias para inferencia básica, pero facilitan el despliegue con contexto completo y mayor throughput.
- Opciones de despliegue: el modelo usa la librería `transformers` con el tipo `gemma4_unified` y está marcado como `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| anony-moose/gemma-4-12B-it-heretic | 11,95B (denso) | 256K | Apache 2.0 (enlace a licencia Gemma 4) | Variante decensored con ARA; 5/100 rechazos, KL 0,4144 |
| google/gemma-4-12B-it | 11,95B (denso) | 256K | Gemma 4 (Apache 2.0 según la model card) | Modelo base de referencia; 99/100 rechazos, KL 0 |
| google/gemma-4-31B | 30,7B (denso) | 256K | Gemma 4 | Misma familia, mayor tamaño; sin audio nativo |
| google/gemma-4-26B-A4B | MoE (no disponible el detalle de parámetros activos) | No disponible | Gemma 4 | Variante MoE de la familia; no disponible el detalle en la información proporcionada |

## Limitaciones y advertencias

- La ablación ARA introduce una divergencia medible respecto al modelo original (KL = 0,4144), lo que implica degradación de comportamiento en tareas no relacionadas con los rechazos.
- Al eliminar parcialmente los mecanismos de rechazo, el modelo puede generar contenido inapropiado, inseguro o dañino; no se recomienda su uso en producción orientada al público sin filtros externos.
- Sesgos conocidos: no se documentan sesgos específicos del modelo base ni del proceso de ablación en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el proceso de ablación puede afectar a la calibración de la incertidumbre.
- Restricciones de licencia: el repositorio declara `license: apache-2.0`, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de desplegarlo.
- El modelo base tiene más de 140 idiomas declarados, pero esta variante no publica evaluación multilingüe propia; el efecto de la ablación sobre idiomas distintos del inglés es desconocido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.
- No se publican cuantizaciones ni guías de despliegue (vLLM, llama.cpp, Ollama), lo que puede complicar su puesta en producción.
- El tamaño de repositorio (24,0 GB) implica requisitos de almacenamiento y descarga considerables; el requisito exacto de VRAM para contexto de 256K no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anony-moose/gemma-4-12B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Technical Report (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
- Heretic (herramienta de ablación): https://heretic-project.org
