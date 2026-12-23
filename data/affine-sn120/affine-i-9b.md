# affine-sn120/Affine-I-9B

## Resumen

Affine-I-9B es un modelo multimodal de tipo image-text-to-text de 9.409.813.744 parámetros, desarrollado por el colectivo affine-sn120 en el marco de Affine, la subred 120 de Bittensor. Se trata de un ajuste fino (finetune) del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, entrenado de forma abierta mediante un esquema de competición en el que cada actualización debe superar al modelo vigente en tareas reservadas antes de ser aceptada. El modelo se publica bajo licencia MIT y con pesos en formato safetensors para la librería transformers.

Su propuesta diferencial es el rendimiento en tareas agénticas de programación y en contexto largo: según la model card, alcanza un 70,1 % en SWE-bench Verified y un 60,2 % en Terminal-Bench 2.1, con una ventana de contexto de hasta 128K tokens en la que la puntuación de RULER se mantiene entre 96 y 97,5. Además, el modelo emplea presupuesto de razonamiento de forma selectiva (solo el 2,4 % de las respuestas de LiveCodeBench agotan el presupuesto de pensamiento), lo que reduce respuestas truncadas en producción.

Es relevante ahora porque combina un tamaño de 9B —desplegable en hardware de consumo— con capacidades de agente de terminal y parcheo de código que tradicionalmente requieren modelos mucho mayores, y lo hace con licencia permisiva y un proceso de entrenamiento verificable y abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Qwen; detalles internos no disponibles) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (según la model card) |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 18,8 GB) |
| Pipeline | image-text-to-text |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Librería | transformers |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer multimodal de 9.409.813.744 parámetros derivado de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, con pipeline image-text-to-text, lo que implica soporte de entrada de imagen y texto. No se especifican el número de capas, la dimensión de los estados ocultos, el mecanismo de atención ni si emplea alguna variante de atención lineal o decodificación especulativa.

El entrenamiento se realizó de forma abierta en la subred 120 de Bittensor (Affine), con un mecanismo de validación en el que cada actualización candidata debe superar al modelo actual en tareas reservadas antes de ser aceptada. No se dispone del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card destaca como innovación técnica el control del presupuesto de razonamiento: el modelo decide cuándo detener el pensamiento, con solo un 2,4 % de respuestas que agotan el presupuesto en LiveCodeBench frente al 25,5 % de Qwen3.5-9B y el 28,0 % de MiMo-V2.6-Distill-Qwen-9B.

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo de pensamiento (etiquetas think) que el modelo gestiona de forma adaptativa.
- Programación agéntica: escritura de parches funcionales, resolución de incidencias en repositorios y conducción de terminal durante sesiones prolongadas.
- Contexto largo de hasta 128K tokens con degradación mínima según la model card (RULER 96–97,5 de 4K a 128K).
- Razonamiento matemático de competición: AIME 2026 (90,8), HMMT Nov 2025 (83,8), HMMT Feb 2025 (80,4), BeyondAIME (65,3) y MATH-500 (98,2).
- Capacidad multimodal de entrada image-text-to-text (pipeline declarado), aunque la model card no detalla tareas de visión concretas.
- Soporte de tool calling y function calling, evidenciado por los benchmarks de la categoría "Tool use" de la model card.
- Capacidades de agente y razonamiento multi-paso, con benchmarks específicos de Terminal-Bench 2.1, JobBench y DeepSWE 1.1.
- Escritura creativa y de prompts difíciles: Arena-Hard v2.0 creative writing 51,1, hard prompts 35,3 y WritingBench 8,59.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de incidencias en repositorios: con un 70,1 % en SWE-bench Verified, el modelo puede recibir un issue y un checkout del repositorio, generar un parche y validarlo contra la suite de tests. Su tamaño de 9B permite ejecutarlo en una GPU de consumo o en una instancia pequeña de cloud.
- Agente de terminal autónomo: Terminal-Bench 2.1 de 60,2 indica que puede encadenar comandos de shell, interpretar salidas y corregir errores durante sesiones largas, útil para tareas de administración de sistemas, migraciones o depuración de entornos.
- Asistente de programación con contexto de repositorio completo: la ventana de 128K con RULER estable permite cargar varios ficheros y el historial de conversación sin perder el hilo, adecuado para integraciones en IDE o pipelines de revisión de código.
- Automatización de CI/CD con tool calling: el soporte de function calling permite que el modelo invoque herramientas de build, ejecute tests y decida el siguiente paso en un pipeline, reduciendo la intervención manual en tareas de mantenimiento.
- Tutoría y resolución de problemas matemáticos de nivel competitivo: los resultados en AIME, HMMT y MATH-500 lo hacen apto para generar explicaciones paso a paso y verificar soluciones en plataformas educativas.
- Generación de contenido técnico y creativo: WritingBench 8,59 y Arena-Hard v2.0 creative writing 51,1 permiten usarlo para redacción de documentación, artículos técnicos y prompts complejos con calidad comparable a modelos de mayor tamaño.
- Análisis de documentos e imágenes combinados: el pipeline image-text-to-text habilita casos como extracción de información de capturas de pantalla, diagramas o documentación escaneada junto con texto, aunque la model card no detalla el rendimiento en visión.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparados con Qwen3.5-9B y MiMo-V2.6-Distill-Qwen-9B):

| Benchmark | Affine-I-9B | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B |
|---|---|---|---|
| SWE-bench Verified | 70,1 | 50,5 | 40,7 |
| DeepSWE 1.1 | 3,24 | 0,00 | 0,88 |
| NL2Repo-Bench | 27,64 | 19,06 | 22,61 |
| Terminal-Bench 2.1 | 60,2 | 26,1 | 38,7 |
| JobBench | 23,96 | 5,32 | 17,54 |
| LiveCodeBench v6 | 69,1 | no disponible | no disponible |
| HLE | 16,5 | no disponible | no disponible |
| AIME 2026 | 90,8 | no disponible | no disponible |
| HMMT Nov 2025 | 83,8 | no disponible | no disponible |
| HMMT Feb 2025 | 80,4 | no disponible | no disponible |
| BeyondAIME | 65,3 | no disponible | no disponible |
| MATH-500 | 98,2 | no disponible | no disponible |
| Media de los cuatro sets de competición | 74,6 | 71,5 | 45,5 |
| RULER (4K–128K) | 96–97,5 | 88,4–77,5 | no disponible |
| AA-LCR | 74,3 | no disponible | no disponible |
| LongBench v2 | 57,1 | no disponible | no disponible |
| Arena-Hard v2.0 creative writing | 51,1 | no disponible (la card indica 2× Qwen3.5-9B) | no disponible |
| Arena-Hard v2.0 hard prompts | 35,3 | no disponible | no disponible |
| WritingBench | 8,59 | no disponible | no disponible |

La model card también reporta que Affine-I-9B agota el presupuesto de pensamiento en solo el 2,4 % de las respuestas de LiveCodeBench (frente al 25,5 % de Qwen3.5-9B y el 28,0 % de MiMo-V2.6-Distill-Qwen-9B) y que en RULER se mantiene por debajo del 0,4 % en todas las longitudes, mientras los modelos base suben hasta el 21 % y el 14 % a 128K.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 18,8 GB (probablemente bf16/fp16), se necesitan aproximadamente 19–22 GB de VRAM para cargar el modelo completo sin cuantizar, más el espacio para la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para contexto completo de 128K. En GPUs de consumo, una RTX 4090 (24 GB) permite cargar el modelo en bf16 con contexto moderado, y una RTX 3090 (24 GB) es similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización o contexto reducido; con cuantizaciones de 8 bits o 4 bits (no publicadas en el repo) cabría en GPUs de 16 GB como la RTX 4080.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Terminal-Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Affine-I-9B | 9,41B | 128K | 70,1 | 60,2 | MIT |
| Qwen3.5-9B | ~9B (no confirmado) | no disponible | 50,5 | 26,1 | no disponible |
| MiMo-V2.6-Distill-Qwen-9B | ~9B (no confirmado) | no disponible | 40,7 | 38,7 | no disponible |

Affine-I-9B supera a sus dos comparables directos en todos los benchmarks publicados de programación y agentes, con una ventaja de +19,6 puntos en SWE-bench Verified sobre Qwen3.5-9B y +29,1 sobre su propio modelo base. En matemáticas de competición, la media de los cuatro sets es 74,6 frente a 71,5 de Qwen3.5-9B y 45,5 de MiMo-V2.6-Distill-Qwen-9B. No se dispone de datos de contexto ni de licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado mediante competición abierta en Bittensor, no hay información sobre la composición del dataset ni sobre sesgos demográficos o culturales.
- Riesgo de alucinación: no se reportan tasas de alucinación; como modelo de 9B, cabe esperar alucinaciones en tareas de conocimiento factual, aunque los benchmarks de razonamiento y código son sólidos.
- Limitaciones de contexto o idioma: la ventana de 128K está respaldada por RULER, pero no se especifican los idiomas soportados; la model card está en inglés y no hay evidencia de rendimiento en castellano.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, modificación y redistribución, con la obligación de incluir el aviso de copyright.
- Caveats para producción: los benchmarks se midieron "con los mismos agentes y límites" que los modelos comparados, pero no se detalla la configuración exacta; el repo no incluye cuantizaciones oficiales, por lo que habrá que generarlas; el modelo es un finetune de un modelo base de terceros (XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B), cuyas condiciones de licencia conviene verificar; el número de descargas (157) y likes (6) es bajo, lo que implica poca validación comunitaria independiente.
- Capacidad multimodal: el pipeline declarado es image-text-to-text, pero la model card no publica benchmarks de visión, por lo que el rendimiento en tareas de imagen es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/affine-sn120/Affine-I-9B
- Affine (proyecto): https://affine.io/
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Bittensor Subnet 120: no disponible (no se proporciona enlace directo en la información)
- Resultados de búsqueda web: los enlaces encontrados corresponden a AFFiNE (affine.pro, github.com/toeverything/AFFiNE) y a la entrada "Affine" de Wikipedia, que no guardan relación con este modelo y no se incluyen como referencias del mismo.
