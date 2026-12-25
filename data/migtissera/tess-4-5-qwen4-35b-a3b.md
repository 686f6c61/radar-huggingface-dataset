# migtissera/Tess-4.5-Qwen4-35B-A3B

## Resumen

Tess-4.5-Qwen4-35B-A3B es un fine-tune de tipo instructivo y agéntico desarrollado por Continuity Research (migtissera) sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. Aplica la receta de post-entrenamiento Tess-4.5, orientada a sesiones reales de ingeniería de software, sobre una arquitectura híbrida de mezcla de expertos (MoE) con 3B parámetros activos por token y una ventana de contexto nativa de 1M tokens.

El modelo está diseñado para tareas de agente, programación, razonamiento y uso de herramientas (tool calling), con soporte de entrada image-text-to-text. Su propuesta principal es reducir el gasto de tokens en un 30% frente al modelo base manteniendo o mejorando la precisión en evaluación agéntica: según la model card, obtiene 128/150 Pass@1 frente a 123/150 del base en el conjunto BenchLocal de 150 escenarios, con un 30,3% menos de tokens totales y un 33,8% menos de tiempo de reloj.

Es relevante ahora porque demuestra que un ajuste fino especializado sobre un MoE ultra-disperso (3B activos) puede igualar a modelos densos mucho más costosos en ejecución local, con licencia Apache 2.0 y despliegue viable en hardware de consumo mediante llama.cpp y decodificación especulativa con cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida qwen4_moe con tabla n-gram de embeddings PLE de 20B en capa 2 y cabeza MTP de 2B |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); el backbone MoE se describe como de 35B, más 20B de PLE y 2B de MTP |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M del backbone, Q8_0 del shard PLE (carga perezosa por mmap), Q8_0 de la cabeza MTP; GGUF disponible en repositorio aparte |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura híbrida de mezcla de expertos que separa una tabla de embeddings n-gram de capa 2 de 20B parámetros (PLE) del backbone MoE de 35B parámetros, al que se añade una capa de Multi-Token Prediction (MTP) de 2B parámetros que actúa como borrador para decodificación especulativa. Con solo 3B parámetros activos por token, el coste computacional de inferencia es bajo en relación a su tamaño total. La ventana nativa es de 1 millón de tokens.

El post-entrenamiento de Tess-4.5 se realizó sobre sesiones reales de ingeniería de software, según la model card. Los datos concretos de volumen de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. Como evidencia de la mejora, la model card reporta una caída de la NLL held-out en 49 sesiones de ingeniería reservadas (751K tokens de pérdida de asistente): de 0,8815 en el base a 0,8071 en Tess, con test/nll de 0,9584 a 0,8584 y test/bpb de 0,3127 a 0,2864.

La innovación técnica destacable es el uso combinado de la cabeza MTP para decodificación especulativa (65,6% de aceptación de borradores y 2,97 tokens por paso en generación de código) con carga perezosa por mmap del shard PLE, que no consume VRAM adicional.

## Capacidades

- Generación de texto, razonamiento y matemáticas (pack `reasonmath-15` de BenchLocal).
- Generación y depuración de código, incluyendo búsqueda de bugs en entornos aislados (`bugfind-15`: 15/15 Pass@1).
- Uso de herramientas y function calling sobre registros de hasta 54 herramientas.
- Comportamiento agéntico multi-paso, con separación limpia del razonamiento entre turnos y cero fugas de etiquetas think en el texto visible (0 fugas en 12 y 4 pruebas respectivamente).
- Seguimiento de instrucciones y salida estructurada (`instructfollow-15`, `structoutput-15`).
- Extracción de datos de contexto (`dataextract-15`).
- Capacidad multimodal de entrada image-text-to-text (pipeline declarado), con proveedor mmproj en BF16 para llama.cpp.
- Modo de esfuerzo de razonamiento configurable (`reasoning_effort` con valores como `high` y `xhigh`).
- Capacidad conversacional: responde en texto plano cuando no se necesita herramienta.
- Multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Agentes de programación en terminal: el modelo llama correctamente a herramientas Bash y opera en bucles agénticos de hasta 54 herramientas, con 110 tok/s y 97-119 tok/s incluso con prompts de 37,5K tokens en un Apple M4 Max. Adecuado para asistentes CLI locales.
- Depuración automática en CI/CD: el pack `bugfind-15` muestra 15/15 Pass@1 con un 48,7% menos de tokens en primer intento que el base, lo que reduce el coste de pipelines de detección de bugs en entornos aislados.
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener conversaciones largas sin truncar historial, y el modelo distingue cuándo responder en texto plano y cuándo invocar herramientas.
- Generación de salida estructurada para integración con APIs: scrubbing de datos y respuestas JSON en pipelines de extracción (`structoutput-15`: 14/14, `dataextract-15`: 12/13).
- Automatización de tareas de ingeniería de software: la receta se entrenó sobre sesiones reales de ingeniería, y las métricas held-out indican menor perplejidad en ese dominio.
- Asistente de razonamiento matemático y resolución de problemas: pack `reasonmath-15` con 14/15 Pass@1 y 15/15 Pass@3.
- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a la cuantización Q4_K_M del backbone (~21 GB) y la carga perezosa del PLE, cabe en GPUs de 24 GB como la RTX 4090.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite tareas de lectura de capturas o diagramas, aunque no se detallan benchmarks de visión en la información disponible.

## Benchmarks y rendimiento

Resultados de la model card en BenchLocal (150 escenarios, `reasoning_effort: "xhigh"`, mismo arnés para ambos modelos):

| Pack de BenchLocal | Tess-4.5-Qwen4-35B-A3B (@1 / @3) | Qwen4-35B-A3B base (@1 / @3) | Delta primer intento |
|---|---:|---:|---:|
| `toolcall-15` | 13 / 13 | 13 / 13 | 0 |
| `instructfollow-15` | 13 / 14 | 12 / 15 | +1 |
| `structoutput-15` | 14 / 14 | 13 / 14 | +1 |
| `dataextract-15` | 12 / 13 | 12 / 14 | 0 |
| `reasonmath-15` | 14 / 15 | 15 / 15 | −1 |
| `bugfind-15` (aislado) | 15 / 15 | 14 / 15 | +1 |
| `hermesagent-20` (aislado) | 16 / 18 | 14 / 14 | +2 (+4 en @3) |
| `cli-40` (aislado) | 31 / 33 | 30 / 36 | +1 |
| Total (150 escenarios) | 128 / 150 (85,3%) · 135 @3 | 123 / 150 (82,0%) · 136 @3 | +5 (+3,3 pp) |

Consumo de tokens en BenchLocal (incluyendo razonamiento):

| Conjunto | Tess-4.5-Qwen4-35B-A3B | Qwen4-35B-A3B base | Diferencia |
|---|---:|---:|---:|
| 150 escenarios, primer intento | 133,0K | 174,4K | −23,7% |
| 150 escenarios, con reintentos | 182,7K | 262,1K | −30,3% |
| `bugfind-15` (primer intento / con reintentos) | 13,1K / 13,1K | 25,5K / 37,7K | −48,7% / −65,3% |
| `cli-40` (primer intento / con reintentos) | 45,1K / 64,1K | 73,7K / 98,0K | −38,8% / −34,6% |
| `hermesagent-20` (con reintentos) | 64,1K | 84,0K | −23,7% |

Tiempo total del conjunto completo: 38m 08s frente a 57m 35s (−33,8%).

Sondas de comportamiento con registro de 54 herramientas (`high`):

| Sonda | Tinker BF16 (n=12) | llama.cpp local Q4_K_M (n=4, prompt de 37,5K) |
|---|---:|---:|
| Saludo, respuesta en texto plano | 11 / 12 (1 llamada a herramienta) | 4 / 4 |
| Pregunta conceptual sin herramienta, texto plano | 12 / 12 | 4 / 4 |
| Tarea de código, llamada a `Bash` | 12 / 12 | 4 / 4 |
| Fugas de etiquetas think en texto visible | 0 | 0 |

Rendimiento en Apple M4 Max (`Q4_K_M` + PLE `Q8_0` perezoso + mmproj BF16 + MTP `Q8_0`): 110,3 tok/s en generación de código, 65,6% de aceptación de borradores MTP y 2,97 tokens por paso; 97-119 tok/s con contexto de prompt de 37,5K.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M el backbone ocupa aproximadamente 21 GB; el shard PLE Q8_0 de 20B se carga por mmap desde disco sin ocupar VRAM; la cabeza MTP Q8_0 añade 2B en cuantización de 8 bits. El repo completo en safetensors pesa 113,7 GB (60 GB aproximadamente en BF16 no cuantizado) y necesitaría hardware de centro de datos.
- GPU recomendadas: H100 o A100 para el modelo completo en BF16; para cuantizado, GPUs de 24 GB como la RTX 4090, con margen para el backbone Q4_K_M (~21 GB) siempre que el PLE se cargue por mmap.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M y carga perezosa del PLE; en Apple M4 Max se reportan 110 tok/s con el paquete completo.
- Opciones de despliegue: llama.cpp (inicio local documentado con `--ple -lzm auto`, mmproj BF16 y MTP Q8_0), transformers (librería declarada), GGUF disponible en repositorio aparte. vLLM, Ollama y TGI no están confirmados en la información disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: 110,3 tok/s en generación de código en Apple M4 Max con Q4_K_M + MTP Q8_0; 97-119 tok/s con contexto de 37,5K. Tiempo de suite BenchLocal completo de 38m 08s frente a 57m 35s del base.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | BenchLocal Pass@1 | Licencia |
|---|---|---:|---:|---|
| Tess-4.5-Qwen4-35B-A3B | 56,8B totales / 3B activos | 1M | 128 / 150 | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 1M | 123 / 150 | Apache 2.0 |
| Tess-4.5-27B (denso) | 27B | no disponible | 128 / 150 | no disponible |
| Tess-4.5-594B-A17B | 594B / 17B activos | no disponible | no disponible | no disponible |
| Tess-4.5-26B-A3B | 26B / 3B activos | no disponible | no disponible | no disponible |

El dato destacado es que Tess-4.5-Qwen4-35B-A3B iguala en Pass@1 al denso Tess-4.5-27B con 9 veces menos parámetros activos, y supera al base Qwen4-35B-A3B en 5 escenarios gastando un 30% menos de tokens.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no hay evidencia de calidad multilingüe en castellano.
- El modelo es un fine-tune especializado en agentes y programación; puede degradar en tareas generales fuera de dominio frente al base, como sugiere el retroceso de −1 en `reasonmath-15`.
- Los benchmarks son propietarios (BenchLocal, 150 escenarios) y no equivalen a evaluaciones estándar como MMLU o HumanEval; no hay resultados independientes publicados en la información disponible.
- Riesgo de alucinación estándar en modelos generativos; la model card no documenta tasas de alucinación específicas.
- Las capacidades multimodales (image-text-to-text) están declaradas en el pipeline, pero no hay benchmarks de visión en la información disponible.
- El requisito de 1M de contexto no implica calidad equivalente a esa longitud; el rendimiento medido solo cubre prompts de hasta 37,5K.
- La carga perezosa del PLE depende de soporte específico en llama.cpp (`--ple -lzm auto`); motores sin ese soporte pueden requerir cargar los 20B del PLE en memoria.
- Licencia Apache 2.0: permite uso comercial sin restricciones de atribución más allá de las estándar de la licencia.
- El modelo se publicó el 24 de diciembre de 2026, es muy reciente y no hay evidencia de comunidad ni de casos de producción documentados (0 descargas, 1 like en el Hub).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B
- Versión GGUF: https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de producto Tess-4.5: https://continuityresearch.ai/tess-4-5/
- Tess-4.5-594B-A17B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Tess-4.5-27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Perfil del autor en X: https://x.com/migtissera
