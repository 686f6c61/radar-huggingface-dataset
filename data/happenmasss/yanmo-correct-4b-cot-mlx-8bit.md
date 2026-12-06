# Happenmasss/yanmo-correct-4b-cot-mlx-8bit

## Resumen

Yanmo Correct 4B CoT V14 (MLX 8-bit) es un modelo de lenguaje especializado en el pulido de texto dictado (text polishing) y en la extracción de términos corregidos para un léxico personal. Lo desarrolla el autor independiente Happenmasss y se distribuye como un fine-tuning del modelo base Qwen/Qwen3.5-4B, empaquetado con la librería MLX para su ejecución nativa en Apple Silicon. Resuelve un problema muy concreto: tomar transcripciones ASR (reconocimiento automático del habla) y convertirlas en texto limpio y coherente según distintos estilos de salida, además de aislar las correcciones terminológicas para alimentar un diccionario personal.

El modelo parte de una arquitectura transformer (familia Qwen3.5) con 4.205.751.296 parámetros totales y una ventana de contexto que no se detalla en la información disponible. Su valor diferencial no está en el rendimiento generalista, sino en el ajuste fino con 10.453 ejemplos orientados a la tarea, incluyendo alineación con un pipeline dual-ASR de producción (Qwen3-ASR + SenseVoice Small) y ejemplos de extracción de términos con trampas de abstención negativa.

Es relevante ahora porque demuestra un patrón de especialización vertical sobre modelos pequeños: un modelo de 4B cuantizado a 8 bits que corre en un Mac con latencias de primera pasada inferiores a un segundo (p50 < 1,0 s) y que reporta métricas de tarea muy ajustadas (F1 de 0,9790 en extracción de términos, 86,67% de cumplimiento de restricciones en el holdout val210). Es, en la práctica, un componente de infraestructura para aplicaciones de dictado por voz en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), fine-tuning LoRA de 32 capas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit, group size 64 (bfloat16) |
| Idiomas soportados | zh, en (la model card declara ademas ja en el campo language) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8-bit |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 con 4B de parámetros, ajustado mediante LoRA completo sobre las 32 capas con rango 16 (21,2 millones de parámetros entrenables), programación de learning rate coseno a 1 época y cálculo de la pérdida únicamente sobre los tokens del asistente. El entrenamiento supervisado empleó 10.453 ejemplos: 9.371 de pulido ASR alineados con el orden de candidatos del pipeline dual `[Qwen3-ASR, SenseVoice Small]` (con re-inferencia local en CPU mediante ONNX de SenseVoice Small sobre clips reales y 14 shards de calidad/estilo auditados por varios revisores), 82 ejemplos de pulido editados por usuarios y 1.000 ejemplos de extracción de términos de léxico con trampas de abstención negativa.

La innovación técnica destacable es la alineación directa con las salidas reales de un segundo flujo ASR en el orden de producción (~83% dual-stream, ~11% solo Qwen, ~6% fallback solo SenseVoice), lo que hace que el modelo aprenda a corregir exactamente el tipo de errores que genera el pipeline en vivo. La plantilla de chat soporta modo de razonamiento (etiquetas think), lo que permite a `AcpmRuntime` separar el razonamiento interno de la salida final pulida. El release se distribuye con cuantización MLX affine de 8 bits y group size 64, con un tamaño de pesos de 4.469.632.533 bytes.

## Capacidades

- Pulido de texto dictado en cuatro estilos de salida: `即时消息` (mensaje instantáneo), `自然整理` (organización natural), `文档段落` (párrafo de documento) e instrucciones personalizadas.
- Extracción de términos corregidos para un léxico personal, comparando el texto original con el editado.
- Modo de razonamiento (thinking mode) con etiquetas think, que separa el razonamiento del resultado final.
- Abstención negativa: el modelo está entrenado para no inventar términos cuando no hay correcciones reales (0/19 falsos positivos en trampas negativas).
- Retención de adverbios en estilo de mensajería instantánea (100% en los conjuntos coverage-120 y consecutive-30).
- Generación de texto conversacional en chino e inglés (y japonés declarado en la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Dictado por voz en macOS: el modelo recibe la transcripción ASR y devuelve texto pulido en el estilo elegido; su latencia de primera pasada (p50 < 1,0 s en un Mac con batch=1) lo hace apto para corrección casi en tiempo real mientras el usuario habla.
- Mensajería instantánea: con el estilo `即时消息` y la retención de adverbios al 100%, es adecuado para convertir dictados rápidos en mensajes de chat naturales sin perder matices como "muy" o "bastante".
- Redacción de documentos: el estilo `文档段落` permite transformar notas habladas en párrafos estructurados para informes o correos, manteniendo coherencia y puntuación.
- Mantenimiento de un léxico personal: el prompt de extracción de términos compara original y editado para alimentar un diccionario de correcciones (nombres propios, jerga, siglas) que mejora las transcripciones futuras; el F1 de 0,9790 en coincidencia estricta respalda esta tarea.
- Integración en pipelines de accesibilidad: personas con movilidad reducida que dictan texto pueden beneficiarse de un post-procesado local en su propio Mac, sin enviar audio ni transcripciones a la nube.
- Aplicaciones de notas por voz: grabaciones transcritas por Qwen3-ASR o SenseVoice Small se convierten en notas limpias y con términos corregidos, ejecutándose íntegramente en Apple Silicon.
- Prototipado de asistentes de escritura en chino e inglés: al ser un modelo de 4B con licencia Apache 2.0, sirve como base para experimentar con estilos de salida personalizados mediante instrucciones.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando V12 frente a V14 con MLX 8-bit, `max_tokens = 768` y arneses de evaluación idénticos en un Mac15,11:

| Metrica | V12 | V14 |
|---|---:|---:|
| Copia de contexto moat (`regression-*` + `holdout` + `coverage` + `single-real`) | 0/218 | 0/226 |
| Retención de adverbios en mensajería (`coverage-120`) | 97,94% (95/97) | 100,0% (97/97) |
| Retención de adverbios en mensajería (`consecutive-30`) | 100,0% (53/53) | 100,0% (53/53) |
| Extracción de términos, coincidencia estricta (60 casos) | 56/60 (F1 0,9714) | 58/60 (F1 0,9790) |
| Falsos positivos en trampas negativas (19 casos) | 0/19 | 0/19 |
| Tasa de cumplimiento de restricciones en `val210` (210 casos) | 79,52% (167/210) | 86,67% (182/210) |
| Primera pasada en producción single-stream (401 casos) | 401/401 | 401/401 (p50=22, p90=26) |
| Primera pasada en producción dual-stream con ONNX SenseVoice Small (401 casos) | — | 401/401 (p50=22, p90=26) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos 8-bit ocupan 4.469.632.533 bytes (~4,47 GB), por lo que se requiere memoria unificada suficiente para pesos, KV cache y overhead del runtime MLX.
- GPU recomendadas: Apple Silicon (el autor evalúa en un Mac15,11); la librería MLX es específica de Apple, por lo que no está pensada para GPUs NVIDIA.
- Cabe en Apple Silicon consumer: sí, dado el tamaño de pesos de ~4,47 GB en 8-bit; no se documentan requisitos mínimos de memoria unificada.
- Opciones de despliegue: MLX (librería nativa), con runtime propio `AcpmRuntime`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos.
- Latencia y throughput: primera pasada con `batch=1` en Mac con p50 < 1,0 s; en los benchmarks de 401 casos, p50 = 22 y p90 = 26 (unidades no especificadas en la model card, presumiblemente número de tokens de razonamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanmo Correct 4B CoT V14 (MLX 8-bit) | 4,2B | no disponible | Pulido de dictado y extracción de términos | Apache 2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas especializadas en corrección ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de las tareas de pulido de dictado y extracción de términos no está evaluado y probablemente sea limitado frente a un modelo generalista del mismo tamaño.
- Sesgos conocidos: no se documentan en la model card; al entrenarse con datos de audio y ediciones de usuarios concretos, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: el modelo está entrenado con trampas de abstención negativa para minimizar invenciones en la extracción de términos, pero no se han publicado evaluaciones de alucinación en generación libre.
- Limitaciones de idioma: los idiomas declarados son chino e inglés (y japonés en la model card), sin datos de cobertura ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, que no se detalla en la información disponible.
- Dependencia de Apple Silicon: al usar MLX, el despliegue queda restringido al ecosistema Apple; no hay pesos GGUF ni compatibilidad documentada con runtimes de GPU NVIDIA.
- Dependencia del pipeline ASR: el ajuste está alineado con el orden de candidatos de `[Qwen3-ASR, SenseVoice Small]`; usarlo con otro motor ASR puede degradar el rendimiento.
- Madurez: el repositorio tiene 99 descargas y 0 likes, y el autor es independiente; no hay evidencia de validación externa más allá de las métricas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Happenmasss/yanmo-correct-4b-cot-mlx-8bit
- ModelScope: https://modelscope.cn/models/Happenmass/yanmo-correct-4b-cot-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
