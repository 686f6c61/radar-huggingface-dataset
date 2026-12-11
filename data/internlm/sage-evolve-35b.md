# internlm/Sage-Evolve-35B

## Resumen

Sage-Evolve-35B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.951.822.704 parámetros totales y 3.000 millones activos por token, desarrollado por el Shanghai Artificial Intelligence Laboratory (InternLM). Se basa en la arquitectura `qwen3_5_moe` y ha sido obtenido mediante Sage Evolve 1.0, un marco de post-entrenamiento auto-evolutivo automatizado que opera con agentes de investigación autónomos en un bucle de diagnóstico, planificación, construcción de datos, entrenamiento y validación de resultados.

Su relevancia radica en el método: en lugar de un ajuste fino clásico, el modelo se ha optimizado contra un banco de tareas dinámico (Sage Atlas) que evoluciona cuando el progreso se estanca, con una matriz de capacidades de grano fino y aislamiento de caja negra de los ítems de evaluación para evitar memorización y sobreajuste a benchmarks concretos. El resultado, según el autor, es un modelo que lidera 10 de 14 benchmarks entre modelos de escala comparable, con especial énfasis en contexto largo y programación competitiva.

El modelo está publicado con licencia MIT, soporta inglés y chino, y se distribuye en formato safetensors para `transformers`, con compatibilidad con endpoints. Es relevante ahora porque ofrece una alternativa de 35B totales con solo 3B activos, lo que reduce drásticamente el coste de inferencia frente a modelos densos del mismo tamaño, y porque documenta un pipeline de auto-mejora reproducible que otros equipos pueden estudiar o replicar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia `qwen3_5_moe`, transformer decoder |
| Parámetros totales | 35.951.822.704 (≈35B) |
| Parámetros activos | 3B por token (según el autor) |
| Longitud de contexto | Evaluado hasta 256K (RULER 256K); longitud máxima de entrenamiento no disponible |
| Tipos de cuantización | No disponible (repo en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); repo de 71,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE de tipo `qwen3_5_moe`, con 35B parámetros totales y 3B activos por token. El modelo parte de una base de la familia Qwen3.5 y se somete a Sage Evolve 1.0, un framework de post-entrenamiento auto-evolutivo. En cada iteración, agentes de investigación autónomos ejecutan un ciclo verificable de diagnóstico de carencias, planificación, construcción de datos de entrenamiento, entrenamiento y validación del resultado. Cuando la mejora se estanca, el sistema pasa al bucle de observación dinámica y actualiza el banco de tareas para elevar dificultad y cobertura.

La innovación principal no está en la arquitectura sino en el protocolo de evaluación y entrenamiento: Sage Atlas organiza la evaluación como una matriz multidimensional de capacidades con ítems ocultos al lado del entrenamiento (aislamiento de caja negra), lo que evita que el modelo memorice tests o explote detalles de puntuación. Además, un árbol de experimentos registra hipótesis, ramas de estrategia, comprobaciones de replicación y calibración de ganancias, consolidando los métodos verificados en habilidades reutilizables. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO; el informe técnico figura como "coming soon".

## Capacidades

- Generación de texto conversacional y multiturno en inglés y chino.
- Razonamiento sobre contexto largo: resultados sólidos en LongBench v2, RULER 128K y RULER 256K.
- Programación competitiva y generación de código, con mejoras destacadas según el autor.
- Seguimiento de instrucciones (instruction following) evaluado en el conjunto de 14 benchmarks.
- Traducción, escritura y revisión (translation, writing & review) como categorías evaluadas.
- Procesamiento image-text-to-text según los tags del repositorio (pipeline declarado como text-generation).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas de forma explícita, aunque el modelo se ha entrenado dentro de un pipeline de agentes.

## Casos de uso

- Análisis de documentación extensa: con contexto validado hasta 256K tokens (RULER 256K = 97,21), el modelo puede resumir contratos, informes técnicos o expedientes completos sin truncar y manteniendo coherencia entre secciones distantes.
- Asistentes de código en producción: su rendimiento en programación competitiva y su coste de inferencia reducido (3B activos) lo hacen adecuado para autocompletado y revisión de código en pipelines de CI/CD, siempre que se valide el soporte real de tool calling en despliegue.
- Atención al cliente multilingüe en inglés y chino: conversaciones multiturno con contexto largo para conservar el historial completo de la sesión y documentación de producto.
- Generación aumentada por recuperación (RAG) sobre corpus grandes: la ventana de 128K-256K permite inyectar muchos fragmentos recuperados y razonar sobre ellos, reduciendo la necesidad de re-ranking agresivo.
- Traducción y localización EN-ZH: el modelo declara ambos idiomas y ha sido evaluado en tareas de traducción, por lo que encaja en flujos de localización de documentación técnica.
- Escritura y revisión de contenido: generación de borradores, corrección y revisión editorial en inglés y chino, aprovechando la categoría "writing & review" de su evaluación.
- Investigación sobre auto-mejora de modelos: el checkpoint sirve como referencia reproducible para estudiar los efectos del post-entrenamiento guiado por observación dinámica.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (negrita = mejor global; subrayado = mejor entre modelos de escala comparable):

| Benchmark | Sage-Evolve-35B | Qwen3.5-35B-Base | Qwen3.5-35B-A3B | Qwen3.6-35B-A3B | Qwen3.8-27B | GLM-5.3-Flash | DeepSeek-V4.1-Flash |
|---|---|---|---|---|---|---|---|
| LongBench v2 | 66,00 | 52,09 | 58,05 | 55,07 | 63,82 | 61,03 | 68,59 |
| RULER 128K | 97,78 | 87,70 | 97,50 | 97,30 | 97,50 | 89,10 | 93,83 |
| RULER 256K | 97,21 | 79,10 | 95,80 | 96,60 | 96,60 | 95,82 | 97,84 |

Los resultados de MRCR v2 (128K) y del resto de las 14 categorías no están completos en la información disponible. El autor afirma que el modelo ocupa el primer puesto entre modelos de escala comparable en 10 de 14 benchmarks.

## Requisitos de hardware

- VRAM para inferencia en BF16/FP16: aproximadamente 72 GB solo para pesos (35,95B × 2 bytes), más caché KV; requiere GPUs de 80 GB (A100/H100) o múltiples GPUs.
- Cuantización a 8 bits: ~36 GB de pesos, viable en una A100 80GB o en dos RTX 4090 de 24 GB.
- Cuantización a 4 bits: ~18-20 GB de pesos, cabe en una RTX 4090 (24 GB) o RTX 3090, con contexto reducido.
- Al ser MoE con 3B activos, el throughput por token es notablemente superior al de un denso de 35B, aunque la VRAM viene determinada por los parámetros totales.
- Opciones de despliegue: `transformers` (soporte nativo declarado), vLLM y TGI previsiblemente compatibles por arquitectura Qwen MoE, aunque no se confirman en la información disponible; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | LongBench v2 | RULER 256K | Licencia |
|---|---|---|---|---|---|---|
| Sage-Evolve-35B | 35B | 3B | hasta 256K (evaluado) | 66,00 | 97,21 | MIT |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | 58,05 | 95,80 | no disponible |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | 55,07 | 96,60 | no disponible |
| GLM-5.3-Flash | no disponible | no disponible | no disponible | 61,03 | 95,82 | no disponible |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | 68,59 | 97,84 | no disponible |

Sage-Evolve-35B supera a los modelos Qwen de escala comparable en LongBench v2 y RULER, y queda por detrás de DeepSeek-V4.1-Flash en LongBench v2 (66,00 frente a 68,59) y RULER 256K (97,21 frente a 97,84), aunque con licencia MIT explícita.

## Limitaciones y advertencias

- Solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está validado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineación.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos de calibración publicados.
- La información sobre tool calling, function calling y modo thinking no está disponible, lo que limita la planificación de despliegues agénticos.
- El informe técnico está pendiente ("coming soon"), por lo que no se pueden verificar detalles de datos de entrenamiento ni metodología completa.
- Los benchmarks son autoinformados por el autor; conviene replicarlos antes de decisiones de producción.
- No hay pesos cuantizados oficiales (GGUF, AWQ, GPTQ) publicados, lo que añade trabajo de conversión para despliegues en consumer GPU.
- El repositorio pesa 71,9 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-Evolve-35B
- Colección HF: https://huggingface.co/collections/internlm/sage-evolve
- Página del proyecto: https://sage-evolve.github.io/
- GitHub: https://github.com/InternLM/Sage-Evolve
