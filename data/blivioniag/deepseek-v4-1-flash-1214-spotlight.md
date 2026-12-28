# BlivionIaG/DeepSeek-V4.1-Flash-1214-Spotlight

## Resumen

BlivionIaG/DeepSeek-V4.1-Flash-1214-Spotlight es un adaptador auxiliar (sidecar head) de 20,5 KiB diseñado para acompañar al modelo base deepseek-ai/DeepSeek-V4.1-Flash servido mediante el runtime hix2. No es un modelo generativo completo, sino una cabeza lineal calibrada que mapea las puntuaciones de atención de las 40 capas globales y 64 cabezas de query (2.560 cabezas en total) a probabilidades de relevancia por línea en el rango [0, 1], con cero tokens de decodificación adicionales.

Su función principal es el pruning de contexto: permite descartar líneas irrelevantes del prompt antes de la generación, reduciendo el coste computacional en ventanas de hasta 262.144 tokens. Emplea un MLP con hidden=0 (solo pesos lineales de 2.560 cabezas más calibración de Platt), lo que evita el límite de buffer de 16 MiB de hix2 y permite la reducción de cabezas directamente en GPU.

El adaptador se distribuye bajo licencia MIT, con un conjunto de entrenamiento de 122 ejemplos y una partición de calibración de 24. Su relevancia radica en que mejora sustancialmente las métricas de recuperación de líneas relevantes respecto al modelo base, con un ahorro adicional de tokens del 7,68 pp a 95% de recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal sidecar sobre atención MLA del modelo base (40 capas globales x 64 cabezas de query) |
| Parametros totales | 2.560 pesos lineales + calibración de Platt (20,5 KiB en F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (soportado por el runtime hix2) |
| Tipos de cuantizacion | F32 (pesos del sidecar); el modelo base admite FP8, BF16, HI2 v6.1 (2,8 bpw) y FITQ2 (2,60 bpw) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (spotlight_head.safetensors) |

## Arquitectura y entrenamiento

El adaptador es una cabeza lineal que opera sobre las puntuaciones de atención del modelo base. Concretamente, mapea un tensor de forma [n_global_layers=40, n_q_heads=64] (2.560 cabezas) a probabilidades calibradas de relevancia por línea en [0, 1]. La configuración mlp_hidden=0 implica que no hay capa oculta: solo pesos lineales de 2.560 cabezas más una calibración de Platt por cabeza (per_head_calibrated=True). Esta decisión de diseño evita el límite de buffer cosido de 16 MiB de hix2 y permite que la reducción de cabezas se ejecute en GPU, habilitando el contexto completo de 262.144 tokens.

El entrenamiento se realizó con 122 ejemplos y una partición de calibración de 24, evaluados sobre 100 commits futuros estrictamente reservados (sin solapamiento con entrenamiento ni calibración) en los entornos hix2, hi2, opengfx1030_vllm-rdna y xgrammar-0.2.8. No se especifica el número de tokens de entrenamiento ni la composición del dataset. Se verificó la conformidad de cableado (GET 204, CORS en OPTIONS, identity 1q/32q, zstd, chat concurrente) con resultado PASS, y el delta de KFD evicted fue 0 tanto en base como en adaptador.

## Capacidades

- Pruning de contexto basado en relevancia por línea: asigna probabilidades calibradas [0, 1] a cada línea del prompt para descartar contenido irrelevante antes de la generación.
- Reducción de cabezas de atención en GPU sin buffer intermedio, compatible con contexto de 262.144 tokens.
- Cero tokens de decodificación adicionales: la inferencia del sidecar no consume presupuesto de generación.
- Calibración por cabeza (Platt scaling) para mejorar la fiabilidad de las probabilidades (ECE reducido de 0,1971 a 0,0296).
- Compatibilidad con múltiples cuantizaciones del modelo base: HI2 v6.1 (2,8 bpw), FITQ2 (2,60 bpw), FP8 y BF16.
- Integración con el runtime hix2 mediante el endpoint POST /v1/spotlight.
- No dispone de capacidades generativas propias, tool calling, agentes ni multilingüismo: esas capacidades residen en el modelo base.

## Casos de uso

- Atención al cliente con historiales largos: el sidecar identifica y descarta líneas irrelevantes de conversaciones multi-turno de hasta 262.144 tokens, reduciendo el coste de atención del modelo base sin perder información crítica.
- Procesamiento de repositorios de código en pipelines de CI/CD: al evaluar commits (el adaptador se entrenó y evaluó sobre commits SWE), permite priorizar las líneas de diff relevantes antes de la generación, con un Hit@5 del 72% frente al 16% del base.
- Análisis de documentos extensos (contratos, informes): el pruning de contexto ahorra un 31,92% de tokens a 95% de recall, lo que reduce el coste por consulta en despliegues con ventanas muy largas.
- Recuperación aumentada (RAG) sobre corpus masivos: la cabeza calibrada puntúa líneas candidatas y permite filtrar contexto antes de pasarlo al modelo generativo, mejorando la precisión de la recuperación (MRR@10 de 0,4897 frente a 0,1336 del base).
- Servidores de inferencia de alta concurrencia: al reducir el contexto efectivo, disminuye la latencia p50 (de 1014,7 ms a 946,4 ms en la evaluación) y libera VRAM en despliegues multi-GPU con TP=8.
- Evaluación de needles en contexto largo (NIAH): el adaptador mantiene un 100% de Needle Rank #1 en contextos de 4.096 a 106.000 tokens, útil para validar sistemas de memoria a largo plazo.
- Filtrado previo en asistentes de código: integrado en el endpoint /v1/spotlight de hix2, permite que el modelo base reciba solo las líneas relevantes de un fichero o diff, acelerando la generación en tareas de autocompletado.

## Benchmarks y rendimiento

Evaluación sobre 100 commits futuros reservados (SWE), base frente a adaptador:

| Metrica | Base | Adapter | Delta |
|---|---:|---:|---:|
| Hit@1 | 0.0500 | 0.3400 | +0.2900 |
| Hit@3 | 0.1200 | 0.5600 | +0.4400 |
| Hit@5 | 0.1600 | 0.7200 | +0.5600 |
| MRR@10 | 0.1336 | 0.4897 | +0.3561 |
| nDCG@10 | 0.1193 | 0.3755 | +0.2563 |
| Macro AUROC | 0.5447 | 0.6549 | +0.1102 |
| BCE | 1.0995 | 0.5072 | -0.5923 |
| ECE | 0.1971 | 0.0296 | -0.1675 |
| Tokens Saved @ 95% Recall | 24.24% | 31.92% | +7.68 pp |
| Latency p50 (ms) | 1014.7 | 946.4 | -68.3 |

NIAH multi-profundidad (adaptador):

| Longitud de contexto | Needle Rank #1 | Needle / p95 Contrast | Score Margin | Throughput (tok/s) |
|---:|---:|---:|---:|---:|
| 4096 | 100.00% | 4.76 | 0.6898 | 1930.0 |
| 16384 | 100.00% | 5.18 | 0.7045 | 2102.4 |
| 53000 | 100.00% | 5.44 | 0.7410 | 2106.9 |
| 106000 | 100.00% | 5.30 | 0.7174 | 2098.6 |

## Requisitos de hardware

- VRAM del sidecar: 20,5 KiB en F32, despreciable frente al modelo base.
- VRAM del modelo base: no disponible en la información proporcionada; depende de la cuantización (HI2 v6.1 a 2,8 bpw o FITQ2 a 2,60 bpw reducen sustancialmente el requisito frente a FP8/BF16).
- GPU recomendadas: el despliegue de referencia usa 8 GPU con TP=8 (--gpus 0,1,2,3,4,5,6,7). No se especifica el modelo concreto de GPU.
- Compatibilidad con consumer GPU: no disponible; el entrenamiento y evaluación mencionan opengfx1030_vllm-rdna, lo que sugiere compatibilidad con GPUs AMD RDNA, pero no se detalla.
- Opciones de despliegue: runtime hix2 (comando hix2 serve con --spotlight-head), con endpoint POST /v1/spotlight. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: p50 de 946,4 ms con adaptador frente a 1014,7 ms sin él; throughput NIAH entre 1930 y 2106,9 tok/s según longitud de contexto.

## Comparativa con modelos similares

No se han identificado adaptadores sidecar comparables en la información disponible. La comparativa se establece frente al modelo base sin adaptador y frente a cuantizaciones alternativas del mismo modelo:

| Modelo / variante | Rol | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| BlivionIaG/DeepSeek-V4.1-Flash-1214-Spotlight | Sidecar de pruning | 2.560 pesos (20,5 KiB) | 262.144 tokens (via hix2) | MIT | safetensors F32 |
| BlivionIaG/DeepSeek-V4.1-Flash-1214-HI2-2.8bpw | Modelo base cuantizado | No disponible | 262.144 tokens | No disponible | HI2 v6.1 (2,8 bpw) |
| Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw | Modelo base cuantizado | No disponible | 262.144 tokens | No disponible | FITQ2 (2,60 bpw) |
| deepseek-ai/DeepSeek-V4.1-Flash | Modelo base | No disponible | 262.144 tokens | No disponible | FP8 / BF16 |

## Limitaciones y advertencias

- El adaptador no es un modelo generativo: requiere el modelo base deepseek-ai/DeepSeek-V4.1-Flash y el runtime hix2 para funcionar.
- Solo es compatible con arquitecturas que compartan la forma 40x64 de capas MLA; no se garantiza su uso con otras variantes.
- El conjunto de entrenamiento es pequeño (122 ejemplos) y la calibración usa 24; el rendimiento fuera del dominio SWE no está validado.
- No se especifican los idiomas soportados; el pruning podría degradarse en idiomas distintos de los usados en entrenamiento.
- Riesgo de alucinación del modelo base no mitigado por el adaptador: el sidecar solo filtra contexto, no corrige errores generativos.
- El pruning puede descartar líneas relevantes en dominios distintos al evaluado; el recall del 95% implica que un 5% de líneas relevantes puede perderse.
- La licencia MIT aplica al adaptador; la licencia del modelo base no se detalla en la información proporcionada y debe verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-28: se trata de un artefacto muy reciente y sin validación comunitaria.
- El tamaño del repo es 0,0 GB, coherente con los 20,5 KiB del sidecar, pero no incluye los pesos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/DeepSeek-V4.1-Flash-1214-Spotlight
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Cuantización HI2 v6.1: https://huggingface.co/BlivionIaG/DeepSeek-V4.1-Flash-1214-HI2-2.8bpw
- Cuantización FITQ2: https://huggingface.co/Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw
