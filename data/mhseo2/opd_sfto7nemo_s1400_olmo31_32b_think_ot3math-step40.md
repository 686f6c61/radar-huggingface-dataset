# mhseo2/opd_sfto7nemo_s1400_olmo31_32b_think_ot3math-step40

## Resumen
El modelo `opd_sfto7nemo_s1400_olmo31_32b_think_ot3math-step40` es un checkpoint intermedio de destilación on-policy (OPD) desarrollado por el usuario mhseo2. Parte de un modelo estudiante de la familia OLMo 3 (7.298 millones de parámetros, aproximadamente 7,3B) previamente afinado con Nemotron-Math-v2, y se destila hacia el profesor `allenai/Olmo-3.1-32B-Think` para transferir capacidades de razonamiento matemático con modo thinking. El resultado es un modelo de 7,3B especializado en matemáticas que hereda parte del comportamiento del profesor de 32B.

El checkpoint corresponde al paso 40 de un proceso de destilación on-policy, no a un modelo final pulido. Esto es relevante porque se publica como artefacto de investigación reproducible: incluye la receta completa (prompts, función de pérdida, hiperparámetros e infraestructura) y resultados de evaluación en tres benchmarks matemáticos. Su interés práctico radica en que ofrece un modelo de tamaño medio (7B) con capacidad de razonamiento matemático extendido y ventana de contexto amplia, bajo licencia Apache 2.0.

La relevancia actual viene de la línea OLMo 3 de AI2 (modelos totalmente abiertos) y de la técnica de destilación on-policy como alternativa eficiente al RLHF clásico para transferir razonamiento. Al ser un checkpoint intermedio, debe tratarse como material experimental más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3, según tags del repo) |
| Parametros totales | 7.298.011.136 (aproximadamente 7,3B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa respuestas de hasta 32.768 tokens y prompt de 768 tokens en evaluación |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en float; el repo no incluye GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, repo de 14,6 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia OLMo 3, con 7.298 millones de parámetros. Se inicializa desde `mhseo2/sft_olmo3base7b_nemotronmathv2_high_notool_n204800-step1400`, un SFT de OLMo 3 base sobre Nemotron-Math-v2 en el paso 1400. Sobre ese punto de partida se aplica destilación on-policy hacia `allenai/Olmo-3.1-32B-Think` (revisión `97ade57a9cc5`), que actúa como profesor.

El procedimiento de entrenamiento usa 53.105 preguntas matemáticas de OpenThoughts3 sin respuestas. En cada paso se muestrean 60 prompts con 4 rollouts cada uno, a temperatura 1 y con respuestas de hasta 32.768 tokens. La pérdida es una KL inversa por token entre estudiante y profesor sobre los rollouts del propio estudiante (estimador k1, top-32 del profesor), sin recompensa de tarea. Se usa learning rate constante de 5e-6, AdamW y weight decay de 0,01. El entrenamiento se ejecutó en BSC MareNostrum 5 con 2 nodos de 4 H100: estudiante en FSDP con vLLM y profesor en vLLM con TP2. El checkpoint publicado corresponde al paso 40. El código asociado es el árbol `mopdRL` en la revisión `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4` (paquete `bsc-olmo-base-opd-2026-10-26`).

## Capacidades
- Generación de texto con razonamiento matemático extenso, entrenado específicamente sobre preguntas de competición (OpenThoughts3 math).
- Modo thinking: el nombre del checkpoint y el profesor de destino (`Olmo-3.1-32B-Think`) indican comportamiento de razonamiento con etiquetas think; la model card no detalla el formato exacto.
- Resolución de problemas matemáticos de nivel competición (AIME, HMMT) con cadenas de razonamiento largas, hasta 32.768 tokens de respuesta.
- Plantilla de chat propia incluida (`chat_template.jinja`), lo que facilita el uso conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el modo thinking permite cadenas largas, pero no se declara soporte de agentes.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades de visión o audio: no disponibles (no se declaran).

## Casos de uso
- Evaluación de técnicas de destilación on-policy: sirve como checkpoint de referencia para reproducir la receta OPD descrita (prompts OpenThoughts3, KL inversa top-32, lr 5e-6) y comparar pasos intermedios frente al modelo final.
- Investigación en razonamiento matemático con modelos de 7B: permite estudiar cuánto del comportamiento del profesor de 32B se transfiere a un estudiante de 7,3B en tareas tipo AIME, usando la plantilla de chat incluida.
- Generación de soluciones matemáticas largas: con respuestas de hasta 32.768 tokens, es adecuado para problemas que requieren derivaciones extensas, siempre que se acepte su naturaleza experimental.
- Base para posteriores afinados: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir de inicialización para SFT o RL adicional en dominios matemáticos.
- Experimentos de destilación con profesor en vLLM: la receta documentada (estudiante FSDP + profesor vLLM TP2) es replicable en clústeres con H100, útil para grupos que quieran adaptar la metodología a otros dominios.
- Benchmarking interno de modelos pequeños en matemáticas: sus resultados publicados (AIME 2025, AIME 2026, HMMT Feb 2025) permiten situarlo frente a otros modelos de 7B en pipelines de evaluación propios.

## Benchmarks y rendimiento
Resultados publicados en la model card: precisión media@8 (%), temperatura 0,6, top_p 0,95, prompt de 768 tokens y respuesta de 32.768 tokens, scorer `math_verify`, plantilla de chat del estudiante, ejecutado en brewster (NVIDIA H200, float16).

| Benchmark | Resultado (mean@8, %) |
|---|---|
| AIME 2025 | 34,17 |
| AIME 2026 | 37,92 |
| HMMT Feb 2025 | 22,50 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia en float16: aproximadamente 14,6 GB solo para pesos, más caché KV; en la práctica se recomienda al menos 16-24 GB de VRAM para contexto moderado.
- En cuantización de 8 bits: alrededor de 7,3 GB de pesos; en 4 bits: alrededor de 3,7 GB, aunque la model card no publica versiones cuantizadas ni garantiza su calidad.
- GPU recomendadas: H100 o H200 para reproducir la configuración de entrenamiento y evaluación; A100 40/80 GB para inferencia cómoda con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en float16 con contexto limitado, o en GPUs de 16 GB con cuantización de 8 bits; no confirmado por el autor.
- Opciones de despliegue: vLLM (usado en el entrenamiento y compatible con safetensors), así como frameworks estándar de Hugging Face Transformers; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; el entrenamiento usó vLLM con TP2 para el profesor, lo que sugiere que el modelo es desplegable en vLLM, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_sfto7nemo_s1400_olmo31_32b_think_ot3math-step40 | 7,3B | no disponible (entrenamiento con respuestas de 32.768 tokens) | AIME 2025: 34,17; AIME 2026: 37,92; HMMT Feb 2025: 22,50 (mean@8) | Apache 2.0 | Hugging Face, 22 descargas |
| allenai/Olmo-3.1-32B-Think (profesor) | 32B | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |
| mhseo2/sft_olmo3base7b_nemotronmathv2_high_notool_n204800-step1400 (estudiante base) | 7,3B | no disponible | no disponible en la información | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias
- Es un checkpoint intermedio (paso 40), no un modelo final: su rendimiento puede estar por debajo del modelo completamente destilado y no debe tratarse como versión estable.
- Entrenado exclusivamente con preguntas matemáticas de OpenThoughts3; el rendimiento fuera de matemáticas no está evaluado y probablemente sea limitado.
- Riesgo de alucinación en razonamientos matemáticos: aunque el scorer `math_verify` valida respuestas, el modelo puede producir derivaciones plausibles pero incorrectas.
- Idiomas soportados no declarados: no hay garantía de calidad en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no documentada explícitamente en la model card; aunque el entrenamiento usa secuencias de hasta 32.768 tokens, el límite real del modelo no se especifica.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación con evaluación limitada, no se recomienda su uso en producción sin validación adicional.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin trabajo adicional de conversión.
- Solo 22 descargas y 0 likes: comunidad mínima, sin validación independiente conocida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mhseo2/opd_sfto7nemo_s1400_olmo31_32b_think_ot3math-step40
- Modelo base (SFT Nemotron-Math-v2): https://huggingface.co/mhseo2/sft_olmo3base7b_nemotronmathv2_high_notool_n204800-step1400
- Profesor (Olmo-3.1-32B-Think): https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de prompts (OpenThoughts3): https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M (referencia al dataset OpenThoughts3; no se enlaza directamente en la model card)
- Código de entrenamiento: árbol `mopdRL` en revisión `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4` (paquete `bsc-olmo-base-opd-2026-10-26`); no se proporciona URL en la información disponible.
