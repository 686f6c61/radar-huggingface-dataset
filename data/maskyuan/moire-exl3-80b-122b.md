# MaskYuan/Moire-EXL3-80B-122B

## Resumen

QuantFirefly (流萤) es un paquete de cuatro checkpoints cuantizados en formato EXL3 para ExLlamaV3, publicado por MaskYuan bajo la marca Intrinsic Bits Research (IBR). Los checkpoints derivan de dos familias base de Qwen con arquitectura Mixture-of-Experts: la serie Qwen3-Next-80B-A3B (variantes Instruct y Thinking) y Qwen3.5-122B-A10B. Se denominan Q80, Q122, Q80T y Q122T, donde "T" indica variante de razonamiento (Thinking) y la cifra corresponde al tamaño nominal de la familia base.

El problema que resuelve es el almacenamiento de todos los expertos enrutados en una sola GPU: en una capa de 80B, cada token activa 10 de 512 expertos, y almacenar el conjunto completo en BF16 a lo largo de 48 capas ocupa 154,62 GB. Q80 lo reduce a 19,71 GB y Q80T a 20,51 GB mediante codificación trellis EXL3, con ratios de compresión de expertos entre 6,35x y 7,85x. Las variantes Q80 y Q122 priorizan contextos largos extremos (hasta 851.944 y 1.572.352 tokens de entrada, respectivamente, mediante YaRN) y Q80T/Q122T ofrecen decodificación con razonamiento a 262.144 tokens de contexto.

Es relevante porque permite ejecutar modelos MoE de 80B y 122B en tarjetas consumer de 48 GB (RTX 4090 modded) con ventanas de contexto de cientos de miles de tokens y throughputs de 400-660 tok/s agregados, algo impracticable en BF16 sin sharding multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) cuantizado en EXL3 sobre Qwen3-Next y Qwen3.5 |
| Parametros totales | 80B (Q80/Q80T) y 122B (Q122/Q122T) |
| Parametros activos | Por token enruta 10 de 512 expertos en la familia 80B (dato concreto de activos totales: no disponible) |
| Longitud de contexto | Q80: 262.144 tokens base con escala YaRN 3,25x; Q122: 262.144 tokens base con escala YaRN 6x; Q80T/Q122T: 262.144 tokens |
| Tipos de cuantizacion | EXL3 trellis: 2 bits/weight (Q80, Q122 capas 5+), 3 bits (Q122 capas 2-4), 4 bits (Q122 capa 1), 2,5 bits (Q80T capas 1 y 44-47; Q122T todas las capas); KV cache de 2 o 3 bits en Q80/Q122 y 4 bits en Q80T/Q122T |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (ExLlamaV3); Q80T incluye adaptador de salida rank-16 en `head/` |

## Arquitectura y entrenamiento

Los checkpoints son cuantizaciones posteriores al entrenamiento (no hay entrenamiento propio documentado): se aplican códigos trellis EXL3 a las proyecciones gate, up y down de cada experto enrutado antes de la inferencia, de modo que la GPU lee los expertos seleccionados de su propia memoria cuando cambia la ruta. La distribución de bits por capa es deliberada: Q80 usa 2 bits en todos los expertos enrutados; Q122 usa 4 bits en la primera capa, 3 en las tres siguientes y 2 en adelante; Q80T usa 2,5 bits en las primeras y últimas cuatro capas y 2 en las 40 centrales; Q122T usa 2,5 bits en todas las capas. El modelo base es el resultado de combinar variantes Qwen3-Next-80B-A3B-Instruct, Qwen3-Next-80B-A3B-Thinking y Qwen3.5-122B-A10B.

Para contexto largo, Q80 y Q122 combinan cachés KV de 2 o 3 bits con escalado YaRN sobre la ventana base de 262.144 tokens (factor 3,25x y 6x respectivamente), con ajustes de runtime publicados en el repositorio. Q80T y Q122T son previsualizaciones de razonamiento con caché KV de 4 bits y 262.144 tokens; Q80T requiere el adaptador de salida rank-16 de `head/` y Q122T lleva el adaptador ya fusionado en sus seis shards. No se documentan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de gran número de expertos.
- Modo de razonamiento (variantes T): la model card describe el soporte de etiquetas think en las variantes Thinking de la familia base.
- Contexto largo extremo: recuperación de un objetivo único has testeada a 851.944 tokens (Q80) y 1.572.352 tokens (Q122).
- Evaluación en tareas RULER de 13 tareas a 512K tokens.
- Resolución de problemas de código y matemáticas dentro de los conjuntos de evaluación de razonamiento (1.441 preguntas con límite de salida de 32K).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y capacidades de agente: no documentadas en la información disponible.

## Casos de uso

- Atención al cliente con historial extenso: con ventanas de 262.144 tokens en Q80T/Q122T y hasta 1,5M en Q122, el modelo puede mantener conversaciones multi-turno o ingerir historiales completos sin truncamiento agresivo, reduciendo la pérdida de contexto en reclamaciones con muchos adjuntos.
- Búsqueda y recuperación en documentos largos: los resultados de RULER (79,74% de Q122 frente a 81,15% de BF16 en 512K) lo sitúan como opción para pipelines de needle-in-a-haystack y recuperación multillave sobre corpus extensos sin sharding multi-GPU.
- Razonamiento sobre repositorios de código completos: el límite de salida de 32K-64K permite resolver problemas de programación en evaluación (1.212 preguntas resueltas por Q122T) y la ventana de 262K permite analizar ficheros de proyecto enteros.
- Despliegue en hardware limitado: en una RTX 4090 de 48 GB, Q80 alcanza 588,75 tok/s end-to-end con 24 peticiones concurrentes, lo que habilita servir un MoE de 80B en una sola tarjeta consumer para aplicaciones internas.
- Generación de código en producción con contexto de proyecto: Q122T resuelve 1.212 de 1.441 preguntas y mejora en 2 problemas de código a 64K; adecuado para asistencia en IDE con ficheros de contexto grandes.
- Experimentación en investigación sobre cuantización: los cuatro checkpoints (2, 2,5, 3 y 4 bits distribuidos por capa) permiten estudiar el impacto de la tasa de bits por bloque en recuperación de contexto largo y razonamiento.
- Servicios de análisis de documentos regulatorios o técnicos: la combinación de 262K-1,5M tokens de entrada y caché KV de 2-4 bits facilita ingerir expedientes completos en una sola pasada en una L40S o 4090 de 48 GB.
- Inferencia en servidor con baja huella de memoria: reducir los expertos de 154,62 GB a 19,71 GB en BF16 permite agrupar varios modelos o reservar memoria para caché en GPUs de 80-141 GB.

## Benchmarks y rendimiento

| Prueba | Q80 | Q122 | Q80T | Q122T | BF16 (referencia) |
|---|---:|---:|---:|---:|---:|
| Recuperación de objetivo único (tokens de entrada) | 851.944 | 1.572.352 | no disponible | no disponible | no disponible |
| RULER 13 tareas a 512K | no disponible | 79,74% | no disponible | no disponible | 81,15% |
| Preguntas resueltas, límite salida 32.768 | no disponible | no disponible | 1.094/1.441 (75,92%) | 1.212 (84,11%) | 1.133 y 1.220 |

| Configuración | GPU | KV · concurrencia · max_rq_tokens | Wall (tok/s) | Decode (tok/s) | Span (tok/s) |
|---|---|---|---:|---:|---:|
| Q80 | RTX 4090 48 GB | 2 bits · 24 · — | 588,75 | — | 1.066,65 |
| Q80T | RTX 4090 48 GB | 2 bits · 24 · — | 573,19 | — | 1.028,15 |
| Q122 | RTX 4090 48 GB | 2 bits · 64 · 2.048 | 407,41 | 487,58 | — |
| Q122 | RTX 4090 48 GB | 2 bits · 64 · 4.096 | 407,53 | 484,43 | — |
| Q122T | RTX 4090 48 GB | 2 bits · 48 · 2.048 | 365,90 | 433,07 | — |
| Q122 | L40S 45 GB | 2 bits · 48 · 4.096 | 365,50 | 428,00 | — |
| Q122T | L40S 45 GB | 3 bits · 32 · 4.096 | 321,15 | 371,58 | — |

Condiciones: entrada de 1.024 tokens, salida de 256, ExLlamaV3 1.7.0, 2026-12-19. "Wall" incluye prefill; "Decode" es la generación agregada de 122B con MTP desactivado; "Span" es la generación de 80B durante la ventana de decodificación concurrente. Cada fila es una ejecución única.

## Requisitos de hardware

- VRAM para expertos enrutados: 19,71 GB (Q80) y 20,51 GB (Q80T) en codificación EXL3, frente a 154,62 GB en BF16; con tensores auxiliares la compresión de expertos es de 6,35x a 7,85x.
- Memoria total con contexto largo: la model card indica que a ventana completa de Q80, con códigos de expertos uniformes de 2,5 bits y KV cache de 2 bits, se necesitarían 24,94 GiB; con expertos de 2 bits se ahorran 4,50 GiB a esa longitud.
- GPU validadas en la documentación: RTX 4090 de 48 GB (Q80, Q80T, Q122, Q122T) y L40S de 45 GB (Q122, Q122T). Los resultados de RULER en BF16 se obtuvieron en H100 con sharding.
- Cabida en GPU consumer: sí, en RTX 4090 modificada de 48 GB; no hay datos de ejecución en tarjetas de 24 GB.
- Motor de despliegue: ExLlamaV3 (versión 1.7.0 usada en los benchmarks); el autor no documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Throughput: 588,75 tok/s end-to-end (Q80, 24 peticiones concurrentes); 660,84 tok/s de decode agregado y 604,52 tok/s end-to-end (Q122, 64 peticiones con 256 tokens de entrada y salida).
- Latencia: no disponible (solo se publican cifras agregadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q80 / Q80T | 80B MoE (base Qwen3-Next-80B-A3B) | 262.144 (Q80 hasta 851.944 efectivos probados) | 588,75 tok/s en 4090 48 GB; 1.094 preguntas resueltas a 32K | Apache 2.0 | Hugging Face (MaskYuan) |
| Q122 / Q122T | 122B MoE (base Qwen3.5-122B-A10B) | 262.144 (Q122 hasta 1.572.352 efectivos probados) | 407,53 tok/s en 4090; RULER 79,74% a 512K | Apache 2.0 | Hugging Face (MaskYuan) |
| Qwen3-Next-80B-A3B (BF16) | 80B MoE | equivalente al base | referencia de 1.133 preguntas a 32K | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-122B-A10B (BF16) | 122B MoE | 262.144 | RULER 81,15% a 512K; 1.220 preguntas | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Las puntuaciones de razonamiento de las variantes T son inferiores a las de sus padres BF16: Q80T pierde 2,71 puntos (1.094 frente a 1.133 preguntas) y Q122T pierde 0,56 puntos (1.212 frente a 1.220).
- En Q80T y Q122T los resultados se midieron incluyendo adaptadores de salida e infraestructura de caché; Q80T requiere cargar el adaptador rank-16 de `head/` o el modelo no reproducirá las cifras publicadas.
- La cuantización a 2-4 bits por weight puede degradar tareas de agregación de palabras y seguimiento de variables: en RULER 512K, Q122 cede 1,41 puntos frente a BF16.
- Las pruebas de recuperación de 851.944 y 1.572.352 tokens son sondas de recuperación de un único objetivo, no evaluaciones completas; el contexto efectivo no equivale a 1,5M tokens de razonamiento fiable.
- Requiere ExLlamaV3 y hardware con suficiente VRAM; no hay datos de funcionamiento en GPUs de 24 GB ni en cuantizaciones GGUF alternativas.
- Los idiomas soportados no están documentados; el modelo base Qwen es principalmente multilingüe con énfasis en inglés y chino, pero no hay confirmación en esta ficha.
- Sesgos: no documentados por el autor; hereda los del modelo base Qwen.
- Riesgo de alucinación: no cuantificado en la documentación; el autor solo reporta métricas de razonamiento y recuperación.
- El repositorio es de un tercero (MaskYuan / Intrinsic Bits Research), no del equipo de Qwen; no hay garantía de mantenimiento ni de actualizaciones de seguridad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar los términos de los tres modelos base Qwen referenciados.

## Enlaces

- [Hugging Face: MaskYuan/Moire-EXL3-80B-122B](https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B)
- [Modelo base Qwen3-Next-80B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct)
- [Modelo base Qwen3-Next-80B-A3B-Thinking](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking)
- [Modelo base Qwen3.5-122B-A10B](https://huggingface.co/Qwen/Qwen3.5-122B-A10B)
- [Documentación EXL3 en exllamav3](https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md)
- [Repositorio QuantFirefly (Intrinsic Bits Research)](https://huggingface.co/IntrinsicBitsResearch/QuantFirefly)
- [Informe técnico bilingüe (PDF)](https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219)
- [Gráficas interactivas de benchmarks](https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/?lang=en#bench)
- [README de contexto largo](https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md)
- [README de contexto largo en chino](https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md)
- [Demo de inferencia](https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/release/demo.py)
