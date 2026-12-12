# Beached89/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es la conversión no oficial al formato GGUF de llama.cpp del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino orientado a eficiencia de razonamiento sobre Qwen/Qwen4-35B-A3B de Alibaba Cloud. La publica el usuario Beached89 bajo licencia Apache 2.0 y está pensada para su ejecución local en llama.cpp con soporte para la arquitectura qwen4_moe. El modelo conserva la pipeline image-text-to-text del original, por lo que mantiene capacidad de entrada de imagen y texto.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35B parámetros totales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B), lo que permite un throughput alto en hardware de consumo a cambio de una huella de memoria considerable. La ventana de contexto declarada en la configuración de ejemplo alcanza los 262.144 tokens, y el modelo incluye una cabeza MTP (multi-token prediction) para decodificación especulativa.

Su relevancia es doble: por un lado, ofrece una vía práctica de ejecutar un modelo MoE de 35B con capacidades de razonamiento y visión en una sola máquina con suficiente memoria unificada; por otro, el ajuste de UkisAI apunta a reducir el coste de razonamiento manteniendo calidad. Al no haberse publicado benchmarks sobre estos ficheros, la evaluación de calidad queda pendiente de validación por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP para decodificación especulativa |
| Parámetros totales | 35B |
| Parámetros activos | ~3B (MoE) |
| Longitud de contexto | 262.144 tokens (configuración de ejemplo del autor) |
| Tipos de cuantización | Q8_0 y Q4_K_M (tabla de embeddings por capa en IQ4_NL para Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamaño. La conversión GGUF conserva la cabeza MTP (multi-token prediction) integrada en ambos ficheros, lo que habilita decodificación especulativa con borradores MTP en llama.cpp. Incluye además un proyector de visión opcional (mmproj) en BF16 de 0,84 GiB que restaura la capacidad image-text-to-text.

El proceso de conversión partió de la revisión f9d1e358b5d02a77128257b3d73753c21ebcae01 de ukisai/Swift-Qwen4-35B-A3B, con verificación sha256 de todos los ficheros. Se usó convert_hf_to_gguf.py en outtype bf16 desde llama.cpp b13171 y después llama-quantize para generar Q8_0 y Q4_K_M (con --tensor-type per_layer_token_embd=iq4_nl). No se empleó imatrix. No se dispone de información sobre el dataset de ajuste fino, el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo de UkisAI; la model card original no se incluye en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante el parámetro reasoning-effort (el autor cita xhigh).
- Entrada de imagen y texto (pipeline image-text-to-text) gracias al proyector mmproj en BF16.
- Generación de código, con pruebas de velocidad sobre un prompt de código en hardware AMD.
- Decodificación especulativa mediante cabeza MTP (spec-type draft-mtp, profundidad máxima 3 en el ejemplo).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita más allá del modo de razonamiento.
- Modo thinking: la model card menciona etiquetas think como parte del comportamiento de razonamiento del modelo original.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en un servidor llama-server y atender peticiones de autocompletado o generación de funciones con una ventana de contexto de hasta 262.144 tokens, útil para repositorios grandes o ficheros extensos. El autor reporta unos 80 tok/s en un prompt de código en hardware AMD.
- Análisis de documentos largos con imagen: al conservar la capacidad image-text-to-text vía mmproj, permite procesar capturas, diagramas o páginas escaneadas junto con texto en la misma conversación.
- Razonamiento asistido con coste controlado: el ajuste de UkisAI está orientado a eficiencia de razonamiento, por lo que encaja en tareas de análisis, planificación o resolución de problemas donde interesa reducir tokens de pensamiento sin perder calidad.
- Despliegue en estación de trabajo única: con 128 GB de memoria unificada (por ejemplo, Ryzen AI Max+ 395) se puede ejecutar Q8_0 con -ngl all y offload de la tabla de embeddings a CPU, lo que permite prototipado sin clúster.
- Generación aumentada por recuperación (RAG) con contexto amplio: la ventana de 262.144 tokens permite incluir muchos fragmentos recuperados en una sola pasada, reduciendo la necesidad de reordenar o truncar.
- Investigación y evaluación de modelos MoE: al ser una conversión GGUF verificada por sha256, sirve como base reproducible para comparar cuantizaciones Q8_0 frente a Q4_K_M en tareas de razonamiento y visión.
- Inferencia con decodificación especulativa: la cabeza MTP incluida permite experimentar con draft-mtp en llama.cpp para medir ganancias de throughput en distintos hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente que no se ejecutaron benchmarks de calidad sobre estos ficheros.

| Métrica | Valor | Contexto |
|---|---|---|
| Throughput (Q8_0) | ~80 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S, 128 GB), llama.cpp ROCm, prompt de código, MTP depth 3 |
| Calidad (MMLU, HumanEval, GSM8K, etc.) | no disponible | No se ejecutaron benchmarks de calidad |

## Requisitos de hardware

- VRAM/memoria estimada: el fichero Q8_0 ocupa 55,9 GiB; el Q4_K_M tiene un tamaño menor (consultar la lista de ficheros del repositorio). El proyector de visión añade 0,84 GiB en BF16.
- GPU recomendadas: el autor probó en AMD Ryzen AI Max+ 395 con Radeon 8060S y 128 GB de memoria unificada. Para GPUs discretas se requiere un total de memoria igual o superior al tamaño del fichero más overhead; una A100 de 80 GB o H100 de 80 GB pueden alojar Q8_0, mientras que Q4_K_M abre la puerta a GPUs de 48 GB o configuraciones con offload parcial.
- ¿Cabe en GPU de consumo? Q8_0 no cabe en una RTX 4090 de 24 GB; Q4_K_M tampoco de forma íntegra en 24 GB, por lo que requiere offload a CPU o memoria unificada. En equipos con memoria unificada grande (por ejemplo, 128 GB) sí es viable.
- Opciones de despliegue: llama.cpp (build b13171 o superior con soporte qwen4_moe), llama-server con parámetros -ngl all, -fa on, --load-mode mmap, --lazy-mode on y -ot per_layer_token_embd=CPU. No se mencionan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: ~80 tok/s en Q8_0 sobre el hardware AMD citado, con MTP depth 3. No hay datos de latencia ni de Q4_K_M.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, el modelo se sitúa en la categoría de MoE de ~35B totales y ~3B activos, con capacidades multimodales y contexto de 262.144 tokens, bajo licencia Apache 2.0. Cualquier comparación con alternativas de la misma categoría requeriría datos de rendimiento que no se han publicado para estos ficheros.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (GGUF) | 35B totales / ~3B activos | 262.144 | Apache 2.0 | GGUF en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: el repositorio no está afiliado a UkisAI ni a Qwen, y el autor declina responsabilidad sobre la calidad del ajuste original.
- Sin benchmarks de calidad: no se han ejecutado evaluaciones sobre estos ficheros GGUF, por lo que el rendimiento real en tareas concretas es desconocido.
- Idiomas soportados no documentados: no se especifica la cobertura multilingüe del modelo base ni del ajuste.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos de mitigación en la información disponible.
- Sesgos: no documentados en la información proporcionada.
- Requisitos de memoria elevados: Q8_0 ocupa 55,9 GiB y requiere hardware con memoria suficiente; en GPUs de consumo es necesario offload.
- Dependencia de versión de llama.cpp: requiere un build con soporte qwen4_moe (b13171 o superior); versiones anteriores no cargarán el modelo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es derivado de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud), por lo que conviene conservar los avisos de atribución correspondientes.
- Parámetros de muestreo específicos: el autor recomienda temp 1.0, top-p 0.95, top-k 20, min-p 0.0, presence-penalty 0.0 y repeat-penalty 1.0; desviarse puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beached89/Swift-Qwen4-35B-A3B-GGUF
- Modelo base del ajuste: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (build b13171 o superior): no disponible en la información proporcionada como enlace directo; se cita la versión b13171.
