# KeremTT/paladin-v4

## Resumen

Paladin v4 es un ajuste fino mediante LoRA del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario independiente KeremTT y orientado a un caso de uso muy concreto: asistente de aprendizaje para estudiantes turcoparlantes. El modelo base aporta una arquitectura transformer densa de aproximadamente 4.022 millones de parámetros (4B), con una ventana de contexto nativa de 262.144 tokens en la familia Qwen3-4B-Instruct-2507, si bien el entrenamiento de este ajuste se realizó con una longitud de contexto de 8192 tokens.

El repositorio contiene únicamente el adaptador LoRA (r=16, alpha=32, aplicado a todas las capas lineales) y una cuantización GGUF de 4 bits (Q4_K_M, aproximadamente 2,5 GB), además de un Modelfile para Ollama. Los pesos completos fusionados en bf16 se publican en un repositorio aparte (KeremTT/paladin-4b-v4). El autor ha marcado explícitamente este repositorio como archivado y remite a Paladin v5 como versión vigente.

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste fino de un solo autor, con bajo número de descargas (119) y sin likes, publicado bajo licencia Apache 2.0. Resulta útil como referencia de cómo se construye un asistente educativo bilingüe turco-inglés sobre un modelo base pequeño, pero no debe considerarse una alternativa de producción frente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en entrenamiento; contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits, aproximadamente 2,5 GB); pesos LoRA en safetensors |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M), Modelfile para Ollama |
| Tamano del repositorio | 2,6 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Metodo de ajuste | QLoRA, 1 epoca, 378 pasos, LoRA r=16, alpha=32 |
| Estado | Archivado; sustituido por Paladin v5 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros. Sobre esa base se aplicó un ajuste QLoRA con rango 16 y alpha 32 sobre todas las capas lineales, partiendo del adaptador de la versión anterior (Paladin v3). El entrenamiento consistió en una única época de 378 pasos con longitud de contexto de 8192 tokens, y la pérdida de validación descendió de 0,676 en el paso 200 a 0,664 en el paso 378, lo que indica una mejora marginal y un margen de sobreajuste limitado pero escaso.

El conjunto de datos empleado ronda las 8600 conversaciones con predominio del turco, e incluye preguntas y respuestas con fuentes citadas, ejemplos de uso de herramientas verificados con herramientas reales, conversaciones multiturno y muestras de identidad y seguridad. Los conjuntos de entrenamiento combinados se publican en el dataset KeremTT/paladin-v3-egitim, carpeta `birlesik_v4/`. No se documenta en la información disponible el uso de RLHF ni DPO en esta versión (el DPO se introduce en v5). Tampoco se detalla la composición exacta del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en turco e inglés, con orientación a explicaciones educativas.
- Respuestas con citación de fuentes, según el diseño del dataset de entrenamiento.
- Uso de herramientas (tool calling) con ejemplos verificados durante el entrenamiento; el autor reporta un 76 % de acierto en uso de herramientas en su propia evaluación.
- Conversación multiturno dentro de la ventana de 8192 tokens usada en entrenamiento.
- Comportamiento de identidad y seguridad modelado mediante ejemplos específicos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible, más allá de lo que herede del modelo base.

## Casos de uso

- Asistente educativo para estudiantes turcos: el ajuste se entrenó sobre preguntas y respuestas con fuentes, por lo que puede emplearse para explicar conceptos y remitir a referencias en turco, aprovechando el sesgo idiomático del dataset.
- Tutor de refuerzo en secundaria y bachillerato: con contexto de 8192 tokens puede mantener una sesión de estudio con el historial de ejercicios previos y adaptar las explicaciones.
- Práctica de inglés para hablantes de turco: el modelo es bilingüe tr/en y puede generar explicaciones en turco con ejemplos en inglés, útil en herramientas de aprendizaje de idiomas.
- Integración en asistentes con llamada a herramientas: los ejemplos de tool calling permiten conectarlo a calculadoras, buscadores o APIs educativas dentro de un agente sencillo.
- Despliegue local en entornos con pocos recursos: la cuantización Q4_K_M de aproximadamente 2,5 GB permite ejecutarlo en portátiles con GPU modesta o incluso en CPU mediante Ollama.
- Prototipado rápido de chatbots educativos: al estar disponible como Modelfile de Ollama, se puede levantar un servicio de demostración en minutos para validar una idea de producto.
- Generación de material de estudio con citas: para crear resúmenes o cuestionarios con referencias, aunque requiere revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

El autor reporta dos métricas propias, sin comparación con benchmarks estándar:

| Evaluacion | Resultado | Conjunto |
|---|---|---|
| Precisión en preguntas | 82,6 % | 200 preguntas (set propio del autor) |
| Acierto en uso de herramientas | 76 % | Set propio del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de evaluaciones internas del autor y no son directamente comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 3-4 GB, incluyendo overhead de contexto.
- VRAM estimada en bf16 (pesos completos fusionados): aproximadamente 8-9 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) para cuantización 4 bits; A100 o H100 solo si se necesita alto throughput o contexto largo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más usando GGUF Q4_K_M.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp con GGUF, vLLM o TGI para los pesos fusionados en bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Paladin v4 | 4B | 8192 (entrenamiento) | tr, en | Apache 2.0 | Ajuste LoRA educativo, archivado |
| Qwen3-4B-Instruct-2507 | 4B | contexto nativo de la familia Qwen3 (no confirmado aquí) | multilingüe | Apache 2.0 | Modelo base, más general y mantenido |
| Paladin v5 | 4B (base Qwen3-4B) | no disponible | tr, en | Apache 2.0 | Versión vigente con SFT + DPO y 13 herramientas |

La comparación con otros ajustes turcos de 4B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Repositorio archivado por el propio autor: no recibirá mantenimiento ni correcciones; se recomienda evaluar Paladin v5 o el modelo base.
- Evaluación limitada a sets propios del autor (200 preguntas), sin benchmarks estándar ni validación independiente.
- Riesgo de alucinación inherente a un modelo de 4B, agravado por el énfasis del entrenamiento en respuestas con citas: puede inventar fuentes.
- Ventana de contexto efectiva de 8192 tokens en el ajuste, muy inferior al contexto nativo del base; no se garantiza buen rendimiento más allá de esa longitud.
- Cobertura idiomática limitada a turco e inglés; el rendimiento en castellano no está documentado.
- Dataset de entrenamiento pequeño (aproximadamente 8600 conversaciones) y de un solo autor, con posible sesgo hacia el estilo y los temas del corpus.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Instruct-2507 conviene revisar también las condiciones del modelo base.
- Sin datos publicados de latencia, throughput ni comportamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeremTT/paladin-v4
- Pesos completos fusionados en bf16: https://huggingface.co/KeremTT/paladin-4b-v4
- Versión vigente (v5): https://huggingface.co/KeremTT/paladin-v5
- Versión anterior (v3): https://huggingface.co/KeremTT/paladin-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/KeremTT/paladin-v3-egitim
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
