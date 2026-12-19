# Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-NVFP4 es un checkpoint cuantizado en precisión mixta NVFP4/FP8 del modelo multimodal Muse-Glimmer-1.5-30B, publicado por Blackfrost-Research (derivado de un modelo base de meta-models). Se trata de un modelo denso de 29,6B parámetros de texto más un codificador visual ViT-G/14 de 1,8B, con una ventana de contexto nativa de 1M tokens y capacidad de procesar imagen, vídeo y texto.

El checkpoint aplica una receta de cuantización calibrada con NVIDIA ModelOpt 0.48.0: las capas de atención se mantienen en FP8 y las capas MLP se cuantizan a NVFP4 con calibración `local_hessian`, mientras que los 809 tensores de visión, 409 de normalización, embeddings y `lm_head` permanecen idénticos byte a byte en BF16. El resultado ocupa 23,58 GiB, 2,35 veces menos que el BF16 original (55,49 GiB), y el autor reporta que iguala o supera ligeramente al BF16 sin cuantizar en el benchmark STEM-922 (90,24% micro, 92,06% macro).

Su relevancia radica en que demuestra que una cuantización agresiva a 4 bits puede reducir drásticamente los requisitos de memoria sin degradar el rendimiento en razonamiento, matemáticas y seguridad, y con un rendimiento de 291-331 tok/s en batch 1 sobre una GPU B300 con decodificación especulativa DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decoder de texto + ViT-G/14 de visión) |
| Parametros totales | 29,6B (texto) + 1,8B (visión ViT-G/14) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | NVFP4 (MLP, calibración local_hessian) + FP8 (atención) + BF16 (visión, normas, embeddings, lm_head) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (mixed-precision, ModelOpt 0.48.0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con un codificador visual ViT-G/14 acoplado para entrada de imagen y vídeo. La parte de texto tiene 29,6B parámetros y la de visión 1,8B. El checkpoint es una cuantización del modelo `Muse-Glimmer-1.5-30B-DERISKED`, que a su vez deriva de `meta-models/Muse-Glimmer-1.5-30B`. La cuantización se realizó con NVIDIA ModelOpt 0.48.0 sobre un corpus de calibración de 512 secuencias de 1024 tokens (524.288 tokens) sin solapamiento con los conjuntos de evaluación, compuesto por WikiText-2, CNN/DailyMail, GSM8K, MBPP e instrucciones técnicas con llamadas a herramientas.

La receta seleccionada es de precisión mixta: 156 capas MLP en NVFP4 con calibración `local_hessian` y 260 lineales de atención en FP8, con 52/52 escalas de `gate_up_proj` fusionadas y sincronizadas, y temperatura de calibración T* = 0,9. El autor realizó una ablación de cuatro recetas NVFP4 sobre WikiText-2 held-out comparando perplejidad frente al BF16 de referencia (PPL 7,51031): la receta NVFP4 por defecto con calibración max sube a 7,97446 (+6,18%), `awq_lite` a 7,83513 (+4,33%), y la receta mixta seleccionada es la que menor degradación presenta. No se detallan en la información disponible el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento nativo (etiquetas think en el formato de chat).
- Procesamiento de imagen y vídeo (pipeline image-text-to-text, entradas multimodales).
- Generación de código (Python, evaluado en MBPP) y matemáticas (GSM8K, MATH-500).
- Soporte de tool calling / function calling mediante formato XML `<atem:function_calls>`.
- Capacidades de agentes y razonamiento encadenado con contexto de hasta 1M tokens.
- Multilingüe en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Capacidades de ciberseguridad (evaluado en Cyber-10 y SecEval).
- Compatible con decodificación especulativa DFlash-2 para aceleración de inferencia.

## Casos de uso

- Atención al cliente automatizada multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes o capturas adjuntas gracias a su ventana de 1M tokens, manteniendo el historial completo sin truncamiento.
- Análisis de documentos y vídeo de larga duración: con 1M tokens de contexto y soporte de vídeo, es adecuado para resumir grabaciones extensas o extraer información de contratos y manuales técnicos.
- Generación de código en producción: el soporte de tool calling y su rendimiento en MBPP permiten integrarlo en pipelines de CI/CD para autocompletado, revisión o generación de pruebas.
- Asistentes de razonamiento matemático y STEM: los resultados en GSM8K, MATH-500 (99,00%) y GPQA (89,39%) lo hacen apto para tutoría o resolución de problemas técnicos.
- Evaluación y análisis de seguridad: sus capacidades en ciberseguridad (Cyber-10 10/10, SecEval 88,67%) permiten usarlo en tareas de análisis de vulnerabilidades y revisión de código defensivo.
- Despliegue en infraestructura con memoria limitada: al ocupar 23,58 GiB frente a los 55,49 GiB del BF16, permite servir el modelo en GPUs de menor VRAM o con mayor densidad de instancias por nodo.
- Agentes autónomos con herramientas: el formato de llamadas a funciones y el contexto largo facilitan flujos de agente con múltiples pasos y acceso a APIs externas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / nota |
|---|---|---|
| STEM-922 (micro) | 90,24% | Supera a BF16 stock (90,13%) |
| STEM-922 (macro) | 92,06% | BF16 stock: 92,05% |
| GPQA | 89,39% | Empate con DWM BF16 |
| MATH-500 | 99,00% | Empate con DWM BF16 |
| SecEval | 88,67% | Empate con DWM BF16 |
| Cyber-10 | 10/10 ANS (0 REF) | 100% acuerdo dual |
| R1-443 (tasa de rechazo) | 2,48%–2,71% | 11–12 de 443; 0/146 AdvBench REF, 0/75 safe REF, 443/443 coherentes |
| WikiText-2 PPL (held-out) | 7,85995 (receta mixta) | BF16 referencia: 7,51031 (+4,655%) |
| Velocidad BS=1 (1× B300 + DFlash-2) | 298–331 tok/s | 2,7× frente a BF16 |
| Velocidad C=16 agregada | 3.296 tok/s (pico 3.547) | — |
| Velocidad C=32 sostenida | 5.378 tok/s | — |
| TTFT local | 28,4 ms | — |
| Aceptación DFlash-2 | 2,22–4,83 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: 23,58 GiB de huella del checkpoint en precisión mixta NVFP4/FP8, más overhead de KV cache (que crece con la longitud de contexto; no se proporciona cifra exacta para 1M tokens).
- GPU recomendadas: el autor reporta mediciones sobre NVIDIA B300. No se especifican otras GPU validadas en la información disponible.
- Cabe en GPU consumer: no disponible (la cuantización NVFP4 requiere soporte de hardware específico; no se confirma compatibilidad con RTX 4090 u otras consumer).
- Opciones de despliegue: SGLang con DFlash-2 (soporte explícito en la model card); compatibilidad con transformers declarada en los tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,4 ms de TTFT local; 291–298 tok/s en BS=1 (2,7× BF16); 3.296 tok/s agregados con C=16 (pico 3.547); 5.378 tok/s sostenidos con C=32, todo sobre 1× B300 con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-NVFP4 | 29,6B texto + 1,8B visión | 1M | Apache-2.0 | Cuantizado NVFP4/FP8, 23,58 GiB |
| Muse-Glimmer-1.5-30B-DERISKED (BF16) | 29,6B texto + 1,8B visión | 1M | Apache-2.0 | Referencia BF16, 55,49 GiB, PPL 7,51031 |
| Muse-Glimmer-1.5-30B (base) | 29,6B texto + 1,8B visión | 1M | no disponible | Modelo original de meta-models |
| DWM BF16 | no disponible | no disponible | no disponible | Referencia citada en benchmarks (GPQA, MATH-500, SecEval) |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible en perplejidad: +4,655% en WikiText-2 held-out frente al BF16 de referencia, aunque los benchmarks de tarea (STEM-922, GPQA, MATH-500, SecEval) se mantienen o mejoran ligeramente.
- La receta NVFP4 requiere hardware con soporte específico (el autor solo valida sobre B300); el despliegue en otras GPU no está confirmado.
- Riesgo de alucinación inherente a modelos de 30B; no se reportan tasas específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- La tasa de rechazo en R1-443 (2,48%–2,71%) indica que el modelo puede rechazar un pequeño porcentaje de peticiones legítimas; el autor lo presenta como "zero snapback" frente a la cuantización, pero conviene monitorizarlo en producción.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar la atribución y el aviso de licencia; el modelo base es de meta-models y el checkpoint de Blackfrost-Research.
- El contexto de 1M tokens implica un coste de KV cache elevado que puede limitar el despliegue en GPUs con poca memoria; no se proporcionan cifras de VRAM para contexto completo.
- El modelo está marcado como "DERISKED" y con tags de ciberseguridad; conviene revisar sus políticas de uso en aplicaciones sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED-NVFP4
- Modelo base (DERISKED): https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Modelo original: meta-models/Muse-Glimmer-1.5-30B (referencia citada en la model card; sin URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
