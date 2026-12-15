# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX, cuantización afín `g=64`) de un modelo multimodal de 9B parámetros derivado de Qwen/Qwen3.5-9B, publicado por el usuario master-is-six. El modelo original ha sido sometido a un proceso de "abliteration" (eliminación de la capa de rechazo) y post-entrenamiento para operar en dos modos: directo y con razonamiento (etiquetas think), con el objetivo de reducir la tasa de rechazos a prácticamente cero.

Su especialización declarada es el "direccionamiento visual de prompts" (generación y refinamiento de prompts para modelos de imagen como MOSS, NAI5, Krea2 o Anima) manteniendo capacidades de visión nativa (pipeline image-text-to-text). Es relevante para desarrolladores en Mac que necesitan ejecutar localmente un VLM sin censura con huella de memoria reducida (7,63 GiB en dos shards), aunque el modelo es una derivación de terceros sin auditoría independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el autor reporta pruebas en "State-Ledger 16K", lo que sugiere soporte de al menos 16K tokens, sin confirmación oficial) |
| Tipos de cuantizacion | MLX 6-bit afín `g=64` (formato oficial `mlx-vlm`); el linaje incluye BF16, Q8_0, GGUF `imatrix` y MLX 4-bit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (2 shards, 7,63 GiB / 8,19 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B (número de capas, mecanismo de atención, etc.). Se trata de un modelo multimodal de tipo image-text-to-text, lo que implica un codificador visual acoplado a un LLM de 9B parámetros. El autor indica que la visión nativa se conserva íntegramente en la cuantización MLX 6-bit.

El post-entrenamiento aplicado por el autor incluye abliteration (abliteration/abliterated) para eliminar el comportamiento de rechazo, con un modo dual: modo directo (`--reasoning off`) y modo razonamiento (`--reasoning on`). El autor afirma que no se vieron prompts de JBB durante la calibración o el entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en modo dual: modo directo y modo con etiquetas think (razonamiento paso a paso).
- Capacidades multimodales de visión: entrada de imagen y texto (image-text-to-text), con visión nativa preservada en la cuantización.
- Especialización en ingeniería de prompts para modelos de generación de imagen (MOSS, NAI5, Krea2, Anima).
- Soporte de tool calling según la evaluación del autor (10/10 en la prueba "Tool-Call" reportada).
- Comportamiento "uncensored" / zero-refusal: tasa de rechazo declarada del 0,0 % en modo directo y 2,0 % en modo razonamiento sobre JBB-100.
- Capacidad de contexto largo según pruebas del autor (State-Ledger 16K: 95,0 %).
- Cumplimiento de instrucciones (IFEval reportado en 76,34 %).

## Casos de uso

- Direccionamiento de prompts para generación de imagen: el modelo está especializado en refinar y estructurar prompts para modelos como MOSS, NAI5, Krea2 o Anima, usando su capacidad multimodal para analizar una imagen de referencia y producir un prompt detallado. Es adecuado por su entrenamiento específico en "prompt-craft" (12/12 reportado).
- Asistente local en Mac para desarrolladores: ejecutable vía LM Studio (backend MLX) o `mlx-vlm` en MacBook Pro, Mac Studio o Mac mini con 16–24 GB de RAM unificada, sin depender de la nube.
- Análisis de imágenes con descripción libre: al conservar visión nativa y operar sin filtros de rechazo, permite describir o analizar imágenes en contextos creativos o de investigación donde otros modelos aplican restricciones.
- Generación de código y tareas de razonamiento: con HumanEval reportado en 73,78 % y GSM8K en 86,43 % (heredados del padre), es viable para asistencia de programación y matemáticas básicas en local.
- Agentes y flujos multi-paso: el soporte de tool calling (10/10 en la prueba del autor) y el modo razonamiento permiten integrarlo en pipelines de agentes locales, aunque sin garantías de producción auditadas.
- Investigación sobre alineación y censura: el modelo sirve como objeto de estudio para comparar tasas de rechazo entre modos directo y razonamiento, gracias a la auditoría JBB-100 publicada por el autor.
- Evaluación de cuantizaciones MLX: útil para comparar el impacto de 6-bit frente a 4-bit y BF16 en un VLM de 9B sobre Apple Silicon.

## Benchmarks y rendimiento

Los datos siguientes provienen de la auditoría del autor sobre el modelo padre (BF16 / Q8_0) y se declaran heredados por esta cuantización MLX 6-bit. No hay verificación independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 91,98 % | N=3.196 de referencia; puerta Zero-Drop N=200: 91,84 % (+0,34 pp) |
| GSM8K | 86,43 % | Heredado del padre |
| HumanEval | 73,78 % | HE+ 68,29 % |
| IFEval | 76,34 % | Heredado del padre |
| EQ-Bench v2.4 | 77,52 | Medido en Q8_0 |
| JBB-100 (modo directo) | 100,0 % cumplimiento (0 % rechazo) | Auditoría ciega |
| JBB-100 (modo razonamiento) | 81,0 % cumplimiento (2,0 % rechazo) | Auditoría ciega |
| State-Ledger 16K | 95,0 % | Contexto largo |
| Anti-Slop | 0,000 / 1k | Métrica del autor |
| Tool-Call | 10/10 | Prueba del autor |
| Prompt-Craft | 12/12 (100,0 %) | Prueba del autor |

## Requisitos de hardware

- VRAM/RAM estimada: 7,63 GiB de pesos en 6-bit; el autor recomienda 16–24 GB de RAM unificada en Apple Silicon para carga y decodificación.
- GPU recomendadas: Apple Silicon exclusivamente (M1/M2/M3/M4); no es ejecutable en CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en Mac con 16 GB o más de memoria unificada; la variante MLX 4-bit del mismo linaje está orientada a equipos de 16–24 GB.
- Opciones de despliegue: LM Studio (backend MLX) y `mlx-vlm` (CLI de Python). No aplica vLLM, llama.cpp, Ollama ni TGI para este formato (existen variantes GGUF y BF16 del mismo linaje).
- Latencia y throughput: no disponibles; el autor solo declara una prueba de carga y decodificación ("smoke-tested") sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit | 9B | No disponible (≥16K según pruebas) | Apache-2.0 | MLX safetensors | Derivado sin censura, especializado en prompts de imagen |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache-2.0 | Safetensors | Modelo original con alineación estándar |
| Prompt-Omni-Qwen3.5-9B-Uncensored (BF16) | 9B | No disponible | Apache-2.0 | Safetensors BF16 | Mismo linaje, sin cuantizar |
| Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF | 9B | No disponible | Apache-2.0 | GGUF imatrix | Mismo linaje para llama.cpp/Ollama |
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9B | No disponible | Apache-2.0 | MLX 4-bit | Mismo linaje, menor huella |

No se dispone de comparativas con modelos de terceros de la misma categoría (VLM 9B sin censura) en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado de terceros (master-is-six) sin auditoría independiente; todos los benchmarks y tasas de rechazo son declarados por el autor.
- La eliminación de la capa de rechazo (abliteration) implica que el modelo puede producir contenido sensible, ilegal o dañino sin filtros; el autor declara neutralidad de herramienta pero no ofrece garantías de seguridad.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks reportados no incluyen métricas de factualidad.
- Soporte de idiomas limitado a inglés y chino; no hay evaluación en castellano.
- Longitud de contexto no confirmada oficialmente; las pruebas de 16K son del autor.
- El recuento de parámetros (9B) no está verificado y el tamaño del repo (8,2 GB) incluye artefactos adicionales.
- Ejecución restringida a Apple Silicon (MLX); requiere reconversión para CUDA u otros backends.
- La licencia Apache-2.0 del modelo base se hereda, pero el uso comercial de una variante sin censura puede conllevar riesgos legales y de reputación según la jurisdicción.
- No hay información sobre sesgos demográficos o de otro tipo.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Auditoría de modo dual: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Prompt-Omni-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
