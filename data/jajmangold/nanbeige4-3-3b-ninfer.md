# jajmangold/Nanbeige4.3-3B-ninfer

## Resumen

Nanbeige4.3-3B-ninfer es una conversión al formato NInfer del modelo Nanbeige4.3-3B, un LLM compacto de 3B parámetros no-embedding desarrollado por Nanbeige. El artefacto, publicado por el usuario jajmangold, almacena los pesos directamente en BF16 (sin pérdida respecto al checkpoint original) y existe para permitir servir el modelo con el motor NInfer sobre hardware SM70 (NVIDIA V100), que no es compatible con las pilas de inferencia habituales.

El modelo base emplea una arquitectura Looped Transformer y está orientado a tareas agénticas: uso de herramientas, programación, trabajo de oficina, investigación profunda y razonamiento. Según la model card, supera a todas las líneas base de hasta 4B parámetros en 41 benchmarks y se sitúa por delante de modelos de 9B y 15B en conjunto, con soporte de un modo "Non-Thinking" de baja latencia.

Este artefacto concreto no es cargable con transformers estándar: requiere una build de NInfer que incluya los PR #797 (tokenizer Metaspace), #798 (modelo y forward), #800 (wiring del motor, decodificación con CUDA graphs, especulación n-gram y recuantización Q8_0 al cargar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (según model card del modelo base) |
| Parametros totales | 3B parámetros no-embedding (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el artefacto; Q8_0 mediante recuantización al cargar en NInfer |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato NInfer (conversión directa BF16 del checkpoint original); tamaño de repo 8,4 GB |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer con 3B parámetros no-embedding. El entrenamiento incluye una etapa de On-Policy Distillation (OPD) situada entre SFT y RL, en la que se destila el modelo Nanbeige4.3-33B hacia el estudiante de 3B. La OPD combina alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta, y cura los datos priorizando turnos críticos, difíciles y propensos a error donde el profesor destaca y el estudiante aún falla. La curación incluye mezcla híbrida de formatos con y sin razonamiento (Hybrid-Thinking Mixing) y sobremuestreo de casos de recuperación de fallos (errores de herramienta y bucles de repetición).

El artefacto NInfer añade innovaciones de despliegue: decodificación con CUDA graphs, especulación n-gram y recuantización Q8_0 al cargar. La model card reporta verificación en SM70 (V100): los numéricos del forward coinciden con la referencia FP32 de Hugging Face (argmax 67/67 posiciones de prefill) y el motor pasa las pruebas end-to-end de tokens, chat y reutilización de prefijo.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo thinking y modo Non-Thinking de baja latencia (desactivando el razonamiento con `enable_thinking=False`).
- Programación y tareas de ingeniería de software (evaluado en DeepSWE).
- Uso de herramientas y function calling en entornos agénticos.
- Ejecución de tareas de largo horizonte con múltiples pasos (evaluado en Terminal-Bench 4.1).
- Trabajo profesional de oficina e investigación profunda (evaluado en OfficeQA-Pro v2).
- Generalización entre distintos harness de agentes (CodeBuddy Code, DeepSeek Harness y Claude Code).
- Recuperación de errores de herramienta y bucles de repetición (casos incluidos en el entrenamiento OPD).

## Casos de uso

- Agentes de programación locales: el modelo puede ejecutarse como backend de harness tipo Claude Code o CodeBuddy Code sobre una V100, resolviendo tareas de edición de código multi-paso con uso de herramientas y verificación en terminal.
- Automatización de terminal y administración de sistemas: con soporte de tool calling y tareas de largo horizonte, puede encadenar comandos, interpretar salidas y corregir errores en Terminal-Bench-style workflows.
- Asistente de oficina y documentos: tareas de OfficeQA-Pro (análisis de documentos, resúmenes estructurados, extracción de datos) con el modo Non-Thinking para respuestas rápidas en entornos interactivos.
- Investigación profunda asistida: el modelo puede planificar búsquedas, sintetizar fuentes y generar informes multi-sección, aprovechando su entrenamiento en trayectorias agénticas largas.
- Chat multi-turno bilingüe inglés-chino: atención al cliente o soporte técnico en ambos idiomas, con la ventaja de que el modo Non-Thinking reduce la latencia en conversaciones en tiempo real.
- Despliegue en infraestructura legacy con V100: el caso de uso principal de este artefacto concreto es servir el modelo en GPUs SM70 donde vLLM o transformers no son viables, usando NInfer con cuantización Q8_0 al cargar.
- Pipelines de CI/CD con agentes de código: integración del modelo como paso de revisión o generación de parches en un runner con V100, aprovechando la especulación n-gram para acelerar la decodificación.

## Benchmarks y rendimiento

La model card del modelo base afirma que Nanbeige4.3-3B supera a todas las líneas base de hasta 4B parámetros en 41 benchmarks y lidera en conjunto frente a modelos de 9B y 15B, pero no se han publicado en la información disponible los números concretos por benchmark (MMLU, HumanEval, GSM8K, etc.).

Datos de rendimiento del artefacto NInfer en SM70 (V100) reportados en la model card:

| Metrica | Valor |
|---|---|
| Decodificación Q8 | ≈59 tok/s |
| Prefill (128 tokens, Q8 activado) | ≈1100 tok/s |
| Coincidencia numérica con referencia FP32 HF | argmax 67/67 posiciones de prefill |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 8,4 GB en BF16; en Q8_0 la huella de pesos se reduce aproximadamente a la mitad (≈4-5 GB), aunque la model card no da la cifra exacta de VRAM total con overhead.
- GPU objetivo del artefacto: NVIDIA V100 (SM70), verificado por el autor.
- GPU recomendadas: V100 para este artefacto; el modelo base de 3B podría caber en GPUs consumer con suficiente VRAM en cuantizaciones bajas, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: exclusivamente NInfer (build con los PR #797, #798 y #800 de ninfer-3090). No es cargable con transformers estándar; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ≈59 tok/s en decodificación Q8 y ≈1100 tok/s en prefill de 128 tokens sobre V100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ninfer (este) | 3B no-embedding | no disponible | Supera a ≤4B en 41 benchmarks según model card; ≈59 tok/s en V100 Q8 | Apache 2.0 | Solo NInfer (SM70) |
| Nanbeige4.3-3B (base) | 3B no-embedding | no disponible | Igual al anterior | Apache 2.0 | Hugging Face, transformers |
| Nanbeige4.3-33B | 33B | no disponible | Profesor del que se destila el 3B | no disponible | Hugging Face |
| Nanbeige4.2-3B | 3B | no disponible | Modelo previo sobre el que se construye el 4.3-3B | no disponible | Hugging Face |

No se dispone de comparativas numéricas detalladas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay datos de rendimiento en castellano.
- No es cargable con transformers estándar ni con las pilas de inferencia habituales: requiere una build específica de NInfer con los PR citados, lo que limita su portabilidad.
- El artefacto está verificado únicamente en SM70 (V100); el comportamiento en otras arquitecturas de GPU no está documentado.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de NInfer.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación comunitaria amplia.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/jajmangold/Nanbeige4.3-3B-ninfer
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo previo: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio NInfer: https://github.com/ashalliants/ninfer-3090
- Informe técnico: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
