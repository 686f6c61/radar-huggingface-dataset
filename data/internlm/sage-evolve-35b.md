# internlm/Sage-Evolve-35B

## Resumen

Sage-Evolve-35B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.951.822.704 parámetros totales y 3.000 millones activos, desarrollado por Shanghai Artificial Intelligence Laboratory (InternLM). Se trata de un modelo base de la familia Qwen3.5 (`qwen3_5_moe`) sometido a un post-entrenamiento automatizado denominado Sage Evolve 1.0, un marco de auto-evolución que emplea agentes de investigación autónomos para ejecutar un bucle verificable de diagnóstico, planificación, construcción de datos, entrenamiento y validación de resultados.

Su relevancia radica en la metodología: en lugar de optimizar contra benchmarks estáticos, el sistema emplea bancos de tareas dinámicos (Sage Atlas) y una matriz de observación de capacidades multidimensional, con aislamiento de caja negra para evitar memorización y ajuste dirigido a métricas. El modelo está orientado a contexto largo (evaluado hasta 256K tokens en RULER) y declara soporte para inglés y chino, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen3.5 (`qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 (~35,95B) |
| Parametros activos | 3B (según la model card: "35B total / 3B active") |
| Longitud de contexto | Hasta 256K tokens (evaluado en RULER 128K y 256K); longitud máxima nominal no disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 71,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con 35,95B parámetros totales y 3B activos por token, construido sobre la base Qwen3.5 (`qwen3_5_moe`). El entrenamiento posterior se realizó mediante Sage Evolve 1.0, un framework de auto-evolución que combina dos bucles: un bucle de optimización del modelo, que ataca las carencias de capacidad diagnosticadas, y un bucle de observación dinámica que se activa cuando la mejora se estanca para ampliar cobertura, elevar la dificultad de las tareas y realimentar nuevas lagunas.

La innovación técnica principal es el sistema de evaluación Sage Atlas, que sustituye los conjuntos de test estáticos por bancos de tareas evolutivos organizados en una matriz de capacidades multidimensional, con detalles de evaluación ocultos al lado de entrenamiento (aislamiento de caja negra). El proceso registra un árbol de experimentos con hipótesis, ramas de estrategia, comprobaciones de replicación y calibración de ganancias, consolidando los métodos verificados en habilidades reutilizables. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multitarea.
- Comprensión de contexto largo, con rendimiento evaluado hasta 256K tokens (RULER 256K: 97,21).
- Programación competitiva y tareas de código (categoría "coding" evaluada en la comparativa del autor).
- Seguimiento de instrucciones (categoría "instruction following" evaluada).
- Traducción, escritura y revisión (categoría "translation, writing & review" evaluada).
- Capacidades multilingües limitadas a inglés y chino según los metadatos de la model card.
- Auto-mejora mediante post-entrenamiento automatizado con agentes de investigación (metodología Sage Evolve, no una capacidad de inferencia en tiempo de ejecución).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso en inferencia: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode), visión o audio: no disponible en la información proporcionada (el pipeline declarado es text-generation).

## Casos de uso

- Análisis de documentos extensos: con contexto evaluado hasta 256K tokens y 97,21 en RULER 256K, el modelo es adecuado para resumir, extraer y razonar sobre contratos, informes técnicos o expedientes completos sin fragmentación agresiva.
- Asistentes conversacionales multi-turno en inglés y chino: su nature conversacional y su ventana de contexto permiten mantener hilos largos con historial extenso, útil en atención al cliente o soporte técnico bilingüe.
- Programación competitiva y generación de código: la model card reporta mejoras sustanciales en programación competitiva frente a modelos de escala comparable, lo que lo hace apto para generación de soluciones algorítmicas y asistencia en entornos de desarrollo.
- Traducción y revisión de textos entre inglés y chino: la categoría de traducción, escritura y revisión está evaluada explícitamente, por lo que encaja en pipelines de localización y control de calidad editorial.
- Seguimiento de instrucciones complejas en producción: útil para tareas de extracción estructurada y transformación de datos donde se requiere obediencia estricta al formato solicitado.
- Investigación en post-entrenamiento y auto-evolución: el modelo y su framework sirven como referencia reproducible para estudiar evaluación dinámica y entrenamiento iterativo con agentes autónomos.
- Despliegue con requisitos de coste moderado: al activar solo 3B parámetros por token, el coste de inferencia es inferior al de un modelo denso de 35B, lo que facilita servir cargas de trabajo de contexto largo con menor presupuesto de cómputo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (14 benchmarks; se muestran los disponibles en la información proporcionada):

| Benchmark | Sage-Evolve-35B | Qwen3.5-35B-Base | Qwen3.5-35B-A3B | Qwen3.6-35B-A3B | Qwen3.8-27B | GLM-5.3-Flash | DeepSeek-V4.1-Flash |
|---|---|---|---|---|---|---|---|
| LongBench v2 | 66,00 | 52,09 | 58,05 | 55,07 | 63,82 | 61,03 | 68,59 |
| RULER 128K | 97,78 | 87,70 | 97,50 | 97,30 | 97,50 | 89,10 | 93,83 |
| RULER 256K | 97,21 | 79,10 | 95,80 | 96,60 | 96,60 | 95,82 | 97,84 |

El autor declara que Sage-Evolve-35B ocupa el primer puesto entre modelos de escala comparable en 10 de los 14 benchmarks evaluados. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni del resto de benchmarks de las categorías de instrucciones, código y traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los pesos en safetensors ocupan 71,9 GB en el repositorio, lo que implica que la carga en precisión completa requiere más de 72 GB de VRAM; con cuantización a 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad y a un cuarto, respectivamente, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; por el tamaño del repositorio, no cabe en GPU de consumo sin cuantización agresiva.
- Opciones de despliegue: el modelo declara compatibilidad con `transformers` y con endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LongBench v2 | RULER 256K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Evolve-35B | 35,95B totales / 3B activos | Hasta 256K evaluado | 66,00 | 97,21 | MIT | Hugging Face (internlm) |
| Qwen3.5-35B-A3B | 35B / A3B | No disponible | 58,05 | 95,80 | No disponible | Referenciado en la model card |
| Qwen3.6-35B-A3B | 35B / A3B | No disponible | 55,07 | 96,60 | No disponible | Referenciado en la model card |
| GLM-5.3-Flash | No disponible | No disponible | 61,03 | 95,82 | No disponible | Referenciado en la model card |
| DeepSeek-V4.1-Flash | No disponible | No disponible | 68,59 | 97,84 | No disponible | Referenciado en la model card |

Frente a los modelos de escala comparable (Qwen3.5-35B-A3B y Qwen3.6-35B-A3B), Sage-Evolve-35B supera a ambos en LongBench v2 y en RULER 256K. Frente a DeepSeek-V4.1-Flash queda por detrás en LongBench v2 (66,00 frente a 68,59) y en RULER 256K (97,21 frente a 97,84), aunque por delante en RULER 128K.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al estar entrenado principalmente en inglés y chino, es esperable un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: no cuantificado por el autor; como modelo generativo de texto, persiste el riesgo habitual en tareas factuales y de contexto largo.
- Limitaciones de contexto o idioma: cobertura lingüística declarada solo para inglés y chino; la longitud máxima nominal de contexto no se especifica, solo se evalúa hasta 256K.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: los benchmarks publicados proceden del propio autor y cubren solo 3 de los 14 benchmarks en la información disponible; no hay datos de cuantización, latencia ni throughput, por lo que la planificación de despliegue requiere pruebas propias. El pipeline declarado es text-generation, por lo que no debe asumirse soporte multimodal pese a la etiqueta `image-text-to-text` presente en los tags del Hub.
- La metodología de auto-evolución con evaluación de caja negra depende de infraestructura externa (Sage Atlas) que no forma parte del checkpoint distribuido.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-Evolve-35B
- Página del proyecto: https://sage-evolve.github.io/
- Repositorio GitHub: https://github.com/InternLM/Sage-Evolve
- Informe técnico (arXiv): https://arxiv.org/abs/2612.24800
- Colección en Hugging Face: https://huggingface.co/collections/internlm/sage-evolve
