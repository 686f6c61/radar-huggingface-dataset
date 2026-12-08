# internlm/Sage-Evolve-35B

## Resumen

Sage-Evolve-35B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.951.822.704 parámetros totales y 3B activos, desarrollado por el Shanghai Artificial Intelligence Laboratory (InternLM). Se trata de un modelo derivado de la familia Qwen3.5 que ha sido sometido a un proceso de post-entrenamiento automatizado denominado Sage Evolve 1.0, un marco de auto-evolución guiado por observación dinámica de capacidades en caja negra.

El modelo resuelve el problema del sobreajuste a benchmarks estáticos mediante un bucle continuo y verificable de diagnóstico, planificación, construcción de datos, entrenamiento y validación de resultados. En lugar de optimizar contra conjuntos de test fijos, Sage Evolve emplea bancos de tareas dinámicos (Sage Atlas) que se actualizan cuando el progreso del modelo se estanca, manteniendo así el poder discriminativo de la evaluación.

Es relevante ahora porque demuestra que un modelo de 35B con solo 3B activos puede competir con modelos de referencia de mayor tamaño en tareas de contexto largo y programación competitiva, posicionándose primero entre modelos de escala comparable en 9 de 13 benchmarks según el autor. La arquitectura subyacente es qwen3_5_moe, con soporte multimodal image-text-to-text y ventana de contexto que alcanza los 256K tokens según los benchmarks reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en qwen3_5_moe |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B |
| Longitud de contexto | 256K tokens (validado en RULER 256K y MRCR v2 256K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Sage-Evolve-35B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, construida sobre la base qwen3_5_moe. El modelo soporta entrada image-text-to-text, lo que indica capacidades multimodales heredadas de la arquitectura base. La ventana de contexto se extiende hasta 256K tokens, con rendimiento validado en pruebas de recuperación de contexto largo como RULER y MRCR.

El entrenamiento se realizó mediante Sage Evolve 1.0, un framework de post-entrenamiento auto-evolutivo. Agentes de investigación autónomos ejecutan un bucle de diagnóstico, planificación, construcción de datos, entrenamiento y validación de resultados. La evaluación se rediseña en tres ejes: de conjuntos de test estáticos a bancos de tareas dinámicos (Sage Atlas), de benchmarks agregados a una matriz de capacidades de grano fino, y de acceso en caja blanca a aislamiento en caja negra. El sistema mantiene un árbol de experimentos que registra hipótesis, ramas de estrategia, comprobaciones de replicación y calibración de ganancias, consolidando métodos verificados en habilidades reutilizables. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset, ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de contexto largo: validado en LongBench v2, RULER 128K, RULER 256K y MRCR v2 256K.
- Seguimiento de instrucciones (instruction following).
- Programación y programación competitiva.
- Traducción automática.
- Revisión académica y escritura.
- Procesamiento multimodal image-text-to-text (heredado de la arquitectura base).
- Auto-mejora mediante el framework Sage Evolve, con habilidades reutilizables consolidadas a partir de experimentos verificados.
- No se menciona explícitamente soporte de tool calling ni function calling en la información disponible.
- No se menciona explícitamente soporte de agentes multi-paso ni modo de razonamiento (thinking mode) en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes técnicos o expedientes de hasta 256K tokens en una sola pasada, gracias a su ventana de contexto validada en RULER 256K y MRCR v2 256K, lo que permite resumir y extraer información de corpus que superan ampliamente el contexto de modelos convencionales.
- Programación competitiva y generación de código: adecuado para resolver problemas algorítmicos y generar soluciones en entornos de evaluación automatizada, dado su rendimiento en benchmarks de coding reportado por el autor.
- Traducción automática EN-ZH: el modelo soporta ambos idiomas de forma nativa, lo que lo hace utilizable en pipelines de localización de documentación técnica y contenido web entre inglés y chino.
- Revisión y escritura académica: puede asistir en la revisión de manuscritos, generación de resúmenes críticos y mejora de redacción técnica, una de las cinco áreas de capacidad evaluadas por el autor.
- Atención al cliente multilingüe: con contexto largo y soporte EN/ZH, puede gestionar conversaciones multi-turno con historial extenso e información de producto embebida en el contexto.
- Procesamiento de documentación multimodal: al soportar image-text-to-text, puede integrarse en flujos que combinen capturas, diagramas o PDFs escaneados con texto para tareas de extracción y análisis.
- Investigación sobre auto-mejora de modelos: el framework Sage Evolve y sus habilidades reutilizables pueden servir como base para experimentos de post-entrenamiento automatizado en entornos de investigación.

## Benchmarks y rendimiento

Resultados reportados por el autor en 13 benchmarks (se muestran los disponibles en la información proporcionada):

| Categoria | Benchmark | Sage-Evolve-35B | Qwen3.5-35B-A3B-Base | Qwen3.5-35B-A3B | Qwen3.6-35B-A3B | Qwen3.8-27B | GLM-5.3-Flash | DeepSeek-V4.1-Flash-1017 |
|---|---|---|---|---|---|---|---|---|
| Long-Context | LongBench v2 | 66.00 | 52.09 | 58.05 | 55.07 | 63.82 | 61.03 | 68.59 |
| Long-Context | RULER 128K | 97.78 | 87.70 | 97.50 | 97.30 | 97.50 | 89.10 | 93.83 |
| Long-Context | RULER 256K | 97.21 | 79.10 | 95.80 | 96.60 | 96.60 | 95.82 | 97.84 |
| Long-Context | MRCR v2 256K | 95.84 | 12.92 | 39.32 | 65.87 | 85.71 | 59.46 | no disponible en la información |

El autor indica que Sage-Evolve-35B ocupa el primer lugar entre modelos de escala comparable en 9 de 13 benchmarks. Los resultados completos de los 13 benchmarks no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 35B parámetros en safetensors requiere aproximadamente 72 GB en precisión completa (el repo pesa 71.9 GB), por lo que la inferencia en FP16/BF16 necesitaría al menos 2 GPUs de 48 GB o una de 80 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en A100 80GB, H100 80GB o configuraciones multi-GPU con A6000/L40S.
- Cabe en GPU de consumo: no en FP16 completo; requeriría cuantización (no se documentan tipos de cuantización en la información disponible) para caber en RTX 4090 (24 GB) o similares, aunque al ser MoE con 3B activos el throughput podría ser favorable.
- Opciones de despliegue: transformers (librería indicada), endpoints_compatible según tags. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | LongBench v2 | RULER 256K | MRCR v2 256K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Sage-Evolve-35B | 35B / 3B | 256K | 66.00 | 97.21 | 95.84 | MIT | HF |
| Qwen3.5-35B-A3B | 35B / 3B | no disponible | 58.05 | 95.80 | 39.32 | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B / 3B | no disponible | 55.07 | 96.60 | 65.87 | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 63.82 | 96.60 | 85.71 | no disponible | no disponible |
| GLM-5.3-Flash | no disponible | no disponible | 61.03 | 95.82 | 59.46 | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 68.59 | 97.84 | no disponible | no disponible | no disponible |

Sage-Evolve-35B destaca especialmente en MRCR v2 256K (95.84), superando ampliamente a Qwen3.5-35B-A3B (39.32) y a GLM-5.3-Flash (59.46), y situándose por encima de Qwen3.8-27B (85.71). En LongBench v2 solo es superado por DeepSeek-V4.1-Flash-1017 (68.59 frente a 66.00).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos en inglés y chino, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es susceptible de generar contenido plausible pero incorrecto, especialmente en tareas de contexto muy largo.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está validado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El modelo se presenta como resultado de un framework de auto-evolución; los benchmarks reportados son los del autor y no han sido verificados de forma independiente en la información disponible.
- El informe técnico (Technical Report) figura como "Coming Soon", por lo que no hay documentación detallada de datos de entrenamiento, composición del dataset ni metodología de RLHF/DPO.
- No se documentan tipos de cuantización ni soporte confirmado de frameworks de despliegue de alto rendimiento (vLLM, TGI), lo que puede complicar el despliegue en producción.
- El número de descargas es 0 en el momento de la consulta, lo que sugiere un modelo recién publicado con escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-Evolve-35B
- Página del proyecto: https://sage-evolve.github.io/
- GitHub: https://github.com/InternLM/Sage-Evolve
- Colección HF: https://huggingface.co/collections/internlm/sage-evolve
- Technical Report: no disponible (Coming Soon)
