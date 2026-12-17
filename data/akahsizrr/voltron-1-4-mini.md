# Akahsizrr/voltron-1.4-mini

## Resumen

Voltron-1.4 Mini es un modelo de lenguaje de 1,73B parámetros activos desarrollado por Akahsizrr, construido como un ajuste fino de LiquidAI/LFM3-1.7B y de su propia iteración anterior, Voltron-1.3 Mini. Su objetivo es mejorar el razonamiento, la programación competitiva, las matemáticas de nivel olimpiada, la ciencia de posgrado y el seguimiento de instrucciones verificable en un modelo de tamaño reducido, manteniendo cero regresiones frente a su predecesor.

La arquitectura subyacente es Lfm3ForCausalLM, un backbone tri-híbrido de 24 capas que combina 13 capas convolucionales, 5 de atención deslizante y 6 de atención completa, con un tamaño oculto de 2.048 y FFN SwiGLU de 7.680. El modelo se distribuye con un motor de memoria N-gram denominado TransmuteLM M8.5 (tabla N-gram de 6 vistas con mmap/SSD de 2,1 GB más un adaptador de 326 MB con 2.048 morfismos locales de rango 8 y un router de zona de 16 tokens), que puede usarse o bien de forma independiente con safetensors o GGUF.

Su relevancia radica en que demuestra que un modelo de menos de 2B parámetros puede alcanzar resultados competitivos en benchmarks de código y matemáticas (97,0% en HumanEval, 94,4% en MATH-500, 63,6% en GPQA Diamond) mediante una combinación de ajuste fino y un sistema de memoria externa en espacio de logits, sin modificar el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM, 24 capas (13 conv, 5 sliding_attention, 6 full_attention) |
| Parametros totales | 1.990.945.536 (1,73B activos en el backbone) |
| Parametros activos | No es MoE; 1,73B activos en el backbone |
| Longitud de contexto | 262.144 tokens (evaluado a 32K de contexto / 24K de salida máxima) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (en el repo GGUF) |
| Idiomas soportados | No disponible |
| Licencia | other (LFM Open License, heredada de LiquidAI/LFM3-1.7B) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El backbone es Lfm3ForCausalLM, un transformer híbrido de 24 capas con 13 capas convolucionales, 5 de atención deslizante y 6 de atención completa. Tiene un tamaño oculto de 2.048, FFN SwiGLU de 7.680, 16 cabezas de consulta y 4 de clave/valor con head_dim de 128, y un vocabulario de 128.000 tokens compartido con el tokenizador de LFM3, que incluye etiquetas think nativas para el razonamiento. Los pesos en BF16 ocupan aproximadamente 3,98 GB.

El modelo se apoya en el motor TransmuteLM M8.5, un sistema de memoria en espacio de logits que inyecta priors de razonamiento de un profesor de 27B (Qwen/Qwen3.8-27B, vocabulario de 248k) mediante transmutación entre tokenizadores distintos. Para ello se usó un mapa de vocabulario por spans de bytes UTF-8 y una proyección latente de Johnson-Lindenstrauss. La memoria N-gram tiene 6 vistas multiorden (n = 2..6 más vistas estructurales en torno a etiquetas think, saltos de línea y delimitadores de código y matemáticas), almacenada en tablas mmap de 2,1 GB que pueden residir en RAM/NVMe con uso casi nulo de VRAM. Se complementa con 2.048 morfismos lineales locales de rango 8 (326 MB) pegados mediante un adaptador de haz de Grothendieck, con hasta 4 bucles de refinamiento iterativo y parada temprana en un umbral de 0,8. El router de zona de 16 tokens decide cuándo intervenir. Los datos de entrenamiento se filtraron con decontaminación estricta de 13-gramas sobre trazas de matemáticas de competición, código competitivo y ciencia de doctorado. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y capacidades conversacionales de seguimiento de instrucciones.
- Razonamiento con modo de pensamiento nativo mediante etiquetas think.
- Programación y código competitivo: resolución de problemas de LiveCodeBench y generación de funciones verificables (HumanEval).
- Matemáticas de nivel olimpiada y de competición: MATH-500, AIME 2026.
- Ciencia de nivel posgrado: GPQA Diamond.
- Seguimiento de instrucciones verificable (IFEval en métricas strict y loose).
- Modo de memoria N-gram opcional con refinamiento iterativo en tokens de razonamiento inciertos.
- Despliegue independiente sin dependencias externas, compatible con vLLM, Transformers y llama.cpp (GGUF).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Resolución de problemas de programación competitiva: el modelo obtiene 47,7% pass@1 y 61,7% pass@5 en LiveCodeBench (test6), por lo que es adecuado para generar soluciones a problemas algorítmicos con verificación automática contra conjuntos de tests.
- Generación de funciones y tests unitarios: con 97,0% pass@1 en HumanEval, puede integrarse en pipelines de generación de código con validación automática de correctness.
- Tutoría de matemáticas de competición: con 94,4% en MATH-500 y 61,7% en AIME 2026, sirve para explicar y resolver problemas de olimpiada paso a paso con el modo de razonamiento activado.
- Asistencia en preguntas de ciencia de posgrado: el 63,6% en GPQA Diamond lo hace útil para responder y razonar preguntas técnicas de física, química y biología a nivel avanzado.
- Evaluación de instrucciones y prompts en producción: con 93,8% strict y 96,7% loose en IFEval, es adecuado para tareas donde el cumplimiento estricto de formato y restricciones es crítico.
- Despliegue en entornos con VRAM limitada: al caber en cuantizaciones Q4_K_M y Q2_K y disponer de un modo de memoria con mmap en RAM/NVMe, puede ejecutarse en GPUs de consumo para prototipado y aplicaciones de bajo tráfico.
- Investigación sobre memoria externa en modelos pequeños: el motor TransmuteLM M8.5 permite estudiar cómo inyectar priors de un profesor de 27B en un modelo de 1,7B sin reentrenar el backbone.

## Benchmarks y rendimiento

| Benchmark | Voltron-1.4 Mini | Voltron-1.3 Mini | LFM3-1.7B |
|---|---|---|---|
| LiveCodeBench (test6) pass@1 | 47,7% | 39,0% (+8,7 pp) | no disponible |
| LiveCodeBench (test6) pass@5 | 61,7% | 48,0% (+13,7 pp) | no disponible |
| HumanEval pass@1 | 97,0% | 95,2% (+1,8 pp) | 64,0% (+33,0 pp) |
| MATH-500 accuracy | 94,4% (472/500) | no disponible | no disponible |
| GPQA Diamond accuracy | 63,6% | 62,1% (+1,5 pp) | 42,9% (+20,7 pp) |
| AIME 2026 accuracy | 61,7% | 57,5% (+4,2 pp) | no disponible |
| AIME 2026 pass@any (4 muestras) | 80,0% | no disponible | no disponible |
| IFEval strict | 93,8% | 92,8% (+1,0 pp) | no disponible |
| IFEval loose | 96,7% | 94,7% (+2,0 pp) | no disponible |
| IFEval loose pass@5 | 99,5% | 99,1% (+0,4 pp) | no disponible |

Las evaluaciones se realizaron en BF16 con contexto de 32K (24K tokens máximos de salida) y modo de pensamiento activado. Los valores de Voltron-1.3 Mini y LFM3-1.7B se derivan de las diferencias en puntos porcentuales indicadas en la model card; los datos no presentes se marcan como no disponibles.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,98 GB para los pesos del backbone; con el motor M8.5 completo se añaden 2,1 GB de tabla N-gram (que puede residir en RAM/NVMe vía mmap) y 326 MB de adaptador.
- VRAM estimada en cuantizaciones GGUF: Q8_0 en torno a 2 GB, Q6_K y Q5_K_M entre 1,5 y 1,8 GB, Q4_K_M en torno a 1,2-1,4 GB, Q3_K_M y Q2_K por debajo de 1 GB (estimaciones a partir del tamaño de los pesos; no se han publicado cifras oficiales de VRAM).
- GPUs recomendadas: A100, H100 o RTX 4090 para el modo completo con memoria fijada en GPU; GPUs de consumo con 8-12 GB (RTX 3060, RTX 4070) para cuantizaciones Q4_K_M y Q5_K_M en modo independiente.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: vLLM (con LogitsProcessor nativo y megakernel Triton SM80 para el motor M8.5), Transformers, llama.cpp con GGUF y el repositorio Akahsizrr/voltron-1.4-mini-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voltron-1.4 Mini | 1,73B activos | 262.144 tokens | 97,0% | 63,6% | LFM Open License | Hugging Face |
| Voltron-1.3 Mini | 1,73B activos | no disponible | 95,2% | 62,1% | LFM Open License | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | 64,0% | 42,9% | LFM Open License | Hugging Face |

Voltron-1.4 Mini mejora a su predecesor en todas las métricas documentadas y supera claramente al modelo base LiquidAI/LFM3-1.7B en HumanEval (+33,0 pp) y GPQA Diamond (+20,7 pp). No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado sobre datos de código, matemáticas y ciencia en inglés, es previsible un sesgo hacia esas temáticas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; las métricas de razonamiento y código no garantizan corrección factual en dominios abiertos.
- Limitaciones de contexto e idioma: la model card no especifica idiomas soportados; el tokenizador y los datos de entrenamiento están orientados al inglés. El contexto de 262.144 tokens se evaluó a 32K con 24K de salida máxima, por lo que el rendimiento a longitudes mayores no está verificado.
- Restricciones de licencia: la licencia es "other" (LFM Open License heredada de LiquidAI/LFM3-1.7B); es necesario revisar los términos del modelo base antes de uso comercial.
- El motor TransmuteLM M8.5 depende de tablas mmap de 2,1 GB y un adaptador de 326 MB; en modo completo requiere configuración adicional (LogitsProcessor en vLLM o carga del adaptador) y su rendimiento sin el motor no está documentado de forma separada.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El repositorio ocupa 6,5 GB, muy por encima de los 3,98 GB de pesos BF16, debido a los artefactos del motor M8.5 y a posibles archivos adicionales.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocación de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akahsizrr/voltron-1.4-mini
- Versión GGUF: https://huggingface.co/Akahsizrr/voltron-1.4-mini-GGUF
- Modelo predecesor: https://huggingface.co/Akahsizrr/voltron-1.3-mini
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
