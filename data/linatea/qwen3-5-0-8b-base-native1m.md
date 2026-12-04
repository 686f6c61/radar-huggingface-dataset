# LinaTea/Qwen3.5-0.8B-Base-Native1M

## Resumen

Qwen3.5-0.8B-Base-Native1M es un checkpoint de investigación publicado por el usuario LinaTea sobre el modelo base Qwen/Qwen3.5-0.8B de Alibaba. No se trata de un modelo afinado para instrucciones ni de un producto listo para producción, sino de una prueba de viabilidad técnica: explorar si un modelo de menos de mil millones de parámetros puede sostener ventanas de contexto nativas de 1.048.576 tokens mediante entrenamiento continuado de precisión mixta y entrenamiento consciente de cuantización (QAT).

La intervención combina dos ideas. Por un lado, una cirugía sobre las proyecciones QKV que recorta las filas con norma L2 anómala (hasta 7,08 veces la mediana del tensor) para estabilizar el entrenamiento a contextos extremos. Por otro, un entrenamiento continuado de solo 83 millones de parámetros (las últimas cuatro capas del decodificador más la norma final) con ventanas completas de 1M tokens, caché troceada y Adafactor a una tasa de aprendizaje de 5e-6.

El resultado es un modelo de 752 millones de parámetros con licencia Apache 2.0 que alcanza perplejidad de 12,44 en 1M tokens sobre WikiText-103, aunque por detrás del base original en ventanas cortas (15,65 frente a 14,54 en 8K). Su interés es metodológico: demuestra que es posible llevar un transformer pequeño a contexto de un millón de tokens con recursos modestos, a costa de una pérdida de calidad de aproximadamente el 8 % y de una explotación efectiva del contexto largo todavía incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención lineal híbrida (familia qwen3_5_text), RoPE nativo con partial_rotary_factor=0.25 |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings nativo, rope_theta=1e7) |
| Tipos de cuantizacion | W4A8 en entrenamiento (pesos Q4_0, activaciones Q8_0, bloque 32) y caché KV q4_0 simulada; pesos guardados en bf16 |
| Idiomas soportados | No disponible (hereda el tokenizador del base Qwen3.5-0.8B, sin datos declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Parametros entrenables | 83 millones (últimas 4 capas + norma final) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia qwen3_5_text que combina capas de atención completa con capas de atención lineal (de ahí la proyección `in_proj_qkv` mencionada en la model card). La modificación principal es una cirugía sobre `q_proj`, `k_proj`, `v_proj` e `in_proj_qkv`: cualquier fila cuya norma L2 supere tres veces la mediana del tensor se reescala hasta ese umbral. El grupo más extremo pasa de 7,08 a 3,01 veces la mediana, y `q_proj` de 6,28 a 3,01. Esta normalización busca evitar explosiones de activación al procesar ventanas de un millón de tokens.

El entrenamiento continuado congela todo el modelo salvo las últimas cuatro capas del decodificador y la norma final (83M parámetros). Se usan ventanas completas de 1M tokens con entrenamiento de caché troceada, optimizador Adafactor y tasa de aprendizaje 5e-6. Los datos son exclusivamente el split de entrenamiento de WikiText-103 (flujo de 20M tokens, con 2M reservados para validación del mismo split); no se empleó ningún split de test de benchmarks. Además se aplica QAT con rejilla W4A8 (Q4_0 en pesos, Q8_0 en activaciones, bloque 32) y simulación de caché KV q4_0, aunque la rejilla no queda horneada en el checkpoint: los pesos publicados son bf16 y la cuantización debe aplicarse en despliegue.

## Capacidades

- Generación de texto autoregresiva como modelo base: no está alineado para chat ni instrucciones.
- Modelado de lenguaje a contexto largo nativo de hasta 1.048.576 tokens sin técnicas de extrapolación externas.
- Procesamiento de documentos extensos en una sola ventana (libros, expedientes, repositorios de texto).
- Inferencia con cuantización W4A8 y caché KV q4_0, lo que reduce el coste de memoria del contexto largo.
- Soporte de tool calling: no disponible (modelo base sin alineación).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base sin alineación).
- Capacidades multilingües: no disponibles como dato declarado; dependen del tokenizador heredado de Qwen3.5-0.8B.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre contexto largo en modelos pequeños: sirve como referencia reproducible para estudiar cómo se degrada la perplejidad al escalar de 262K a 1M tokens en un modelo de 752M parámetros.
- Experimentos de QAT y cuantización de caché KV: el checkpoint permite validar recetas W4A8 con caché q4_0 sobre ventanas de un millón de tokens con hardware modesto.
- Evaluación de cirugías QKV: útil para medir el impacto de recortar normas anómalas en proyecciones de atención sobre la estabilidad del entrenamiento a contextos extremos.
- Punto de partida para fine-tuning posterior: al ser un base model con licencia Apache 2.0, se puede afinar para tareas concretas (clasificación de documentos largos, resumen extractivo) sin restricciones comerciales.
- Análisis de corpus extensos en local: con cuantización Q4_0 cabe en GPUs de consumo y permite calcular perplejidad o puntuaciones de verosimilitud sobre documentos de cientos de miles de tokens.
- Docencia y divulgación: ejemplo práctico de entrenamiento continuado con ventanas completas de 1M tokens, caché troceada y Adafactor sobre un dataset público pequeño.
- Baseline para comparativas de eficiencia: referencia para medir coste de memoria y latencia de la atención a 1M tokens frente a alternativas densas de mayor tamaño.

## Benchmarks y rendimiento

Evaluación con perplejidad (PPL) ponderada por tokens sobre el split de entrenamiento reservado de WikiText-103:

| Modelo | 8K | 262K | 1M |
|---|---|---|---|
| Base original (bf16) | 14,54 | 10,62 | No nativo |
| Este checkpoint (W4A8 + KV q4) | 15,65 | 11,49 | 12,44 |

La perplejidad sube de 11,49 en 262K a 12,44 en 1M: el modelo puede ejecutarse a un millón de tokens pero todavía no explota esa ventana. En 8K y 262K queda aproximadamente un 8 % por detrás del base original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para pesos en bf16: aproximadamente 1,5 GB; con cuantización Q4_0 baja a unos 0,4-0,5 GB.
- VRAM para caché KV a 1M tokens: el factor dominante. Con caché q4_0 y la arquitectura híbrida del modelo base, la estimación depende de las capas de atención completa; la model card recomienda explícitamente usar q4_0 para el KV en despliegue.
- GPU recomendadas: A100 40/80 GB o H100 para ventanas completas de 1M sin trocear; RTX 4090 (24 GB) viable con cuantización y caché q4_0 para contextos largos; GPUs de 8-16 GB solo para contextos moderados.
- Cabe en GPU de consumo: sí, al menos los pesos; el contexto de 1M exige gestión cuidadosa de la caché KV.
- Opciones de despliegue: llama.cpp y Ollama para cuantización GGUF/Q4_0; vLLM o TGI para servir con mayor throughput si se añade soporte para la arquitectura qwen3_5_text.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-0.8B-Base-Native1M | 752M | 1.048.576 | Apache 2.0 | Base con entrenamiento continuado a 1M; PPL 15,65 en 8K, 12,44 en 1M |
| Qwen3.5-0.8B-Base (original) | 752M | No disponible en la información | Apache 2.0 (presumible, no confirmado) | Referencia de calidad: PPL 14,54 en 8K, 10,62 en 262K |
| Alternativas de contexto largo de tamaño similar | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base sin alineación: no responde bien a instrucciones ni mantiene formato de chat sin fine-tuning adicional.
- La calidad a 1M tokens no supera la del base a 262K; la ventana larga es viable pero no plenamente aprovechada.
- Pérdida de aproximadamente el 8 % de perplejidad frente al base original en 8K y 262K, atribuible al entrenamiento continuado y a la rejilla QAT.
- Entrenado solo con WikiText-103 (20M tokens): dominio y distribución muy limitados; el rendimiento fuera de ese registro puede degradarse.
- Los pesos se publican en bf16 y la rejilla de cuantización no está incluida: es responsabilidad del usuario cuantizar a Q4_0 y configurar la caché KV q4_0 para reproducir las condiciones evaluadas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un base model entrenado con un corpus enciclopédico, hereda los sesgos de dicho corpus.
- Idiomas soportados no declarados; el comportamiento multilingüe depende del tokenizador heredado y no está validado.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la falta de benchmarks estándar desaconsejan su uso en producción sin evaluación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LinaTea/Qwen3.5-0.8B-Base-Native1M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Paper de referencia de WikiText: https://arxiv.org/abs/1609.07843
