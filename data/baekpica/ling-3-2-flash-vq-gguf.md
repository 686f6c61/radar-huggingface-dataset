# Baekpica/Ling-3.2-flash-VQ-GGUF

## Resumen

Ling-3.2-flash VQ GGUF es una cuantización experimental de bajos bits del modelo inclusionAI/Ling-3.2-flash (560B-A25B), un transformer de mezcla de expertos (MoE) multimodal desarrollado por inclusionAI. El trabajo lo firma el usuario Baekpica, que publica el diseño y la receta de conversión antes de que los pesos estén listos: la model card advierte explícitamente de que las partes GGUF y las mediciones aún no se han añadido al repositorio y de que el soporte en tiempo de ejecución está pendiente de escribir.

La propuesta técnica es radical: los expertos enrutados, que concentran el 96% de los pesos, se almacenan a 1,5 bits por peso mediante cuantización vectorial de 8 dimensiones con codebooks de 12 bits por capa y realimentación de error al estilo GPTQ (receta hVQ). El cuerpo del modelo va en Q4_K, la torre de visión se mantiene en BF16 de origen y se planifica un contexto de 1.048.576 tokens con decodificación especulativa MTP, todo dimensionado para caber en una única DGX Spark de 128 GB.

Es relevante porque explora el límite práctico de compresión para modelos MoE de gran tamaño en hardware de consumo profesional, a costa de asumir fallos que el modelo original rara vez muestra. El modelo base es multimodal (texto, imagen y vídeo), soporta inglés, chino y coreano, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 72 capas (63 KDA recurrentes + 9 MLA con atención completa sobre latente de 512 d), FFN densa en capas 0-3, MoE en 4-71, capa MTP 72, torre de visión tipo Qwen3-VL ViT |
| Parametros totales | 572,6B (incluyendo MTP y visión; fuente FP8 de 574,7 GB en 54 shards) |
| Parametros activos | 25B (aproximado, según nomenclatura 560B-A25B del modelo base) |
| Longitud de contexto | 262.144 tokens nativo; 1.048.576 con receta YaRN (factor 4, θ = 6.000.000) |
| Tipos de cuantizacion | Expertos enrutados: VQ 8-dim, 12 bits (K = 4.096) por capa, 1,5 bits/peso; cuerpo Q4_K; visión BF16; embeddings BF16; caché MLA FP8 hasta 262K y NVFP4 a 1M (planificado) |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (73 partes planificadas) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura híbrida poco habitual: de sus 72 capas, 63 son KDA (Kimi Delta Attention, recurrente) y solo 9 son MLA (Multi-head Latent Attention) con atención completa sobre un latente de 512 dimensiones. Esta proporción hace que el coste de memoria por token sea muy bajo: el estado recurrente de las capas KDA ocupa 276 MiB por secuencia independientemente del contexto, y solo las 9 capas MLA guardan una fila por token. La FFN es densa en las capas 0-3 y MoE en las capas 4-71, con 512 expertos enrutados (top-8 en 4 de 8 grupos, router sigmoide con sesgo por experto) más 1 compartido, hidden de 4.096 y FFN de experto de 1.280. La capa 72 es una cabeza MTP (Multi-Token Prediction) con MLA y sus propios 512 expertos, pensada para decodificación especulativa. La torre de visión es un ViT de 27 bloques, hidden 1.152, patch 16, patch temporal 2 y merge 2×2, con proyector de dos capas a 4.096; usa M-RoPE [8, 12, 12].

La innovación del release de Baekpica está en la receta de cuantización hVQ: codebooks Lloyd ponderados por importancia, asignación de índices mediante realimentación de error por bloques de 8 columnas a través del segundo momento de entrada de cada experto, y ganancias por fila resueltas por mínimos cuadrados bajo la misma métrica. Cada capa MoE comparte un único codebook E4M3 entre todos sus expertos y sus tres matrices (gate, up, down), con una ganancia F16 por fila. El cuerpo Q4_K usa importancia de columna derivada de calibración; routers, sesgos de experto, normas, controles de recurrencia KDA, convoluciones, `kv_b` y puertas de cabeza MLA se conservan a precisión de origen. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multilingüe en inglés, chino y coreano.
- Entrada multimodal: imagen y vídeo (pipeline image-text-to-text), con torre ViT y proyector a precisión BF16 de origen.
- Contexto largo de hasta 1.048.576 tokens con YaRN, adecuado para documentos extensos o vídeo de larga duración.
- Decodificación especulativa mediante la capa MTP (opcional; si se desactiva no se carga ninguna de sus partes).
- Razonamiento multi-paso y agentes: la arquitectura MoE con 25B activos y el soporte de contexto largo permiten cadenas de razonamiento prolongadas.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.
- Cuantización extrema de expertos (1,5 bits/peso) con cuerpo Q4_K, orientada a despliegue en una sola DGX Spark de 128 GB.
- Gestión de memoria por partes: embeddings leídos por filas desde SSD (8.192 B por token), visión residente solo durante la codificación, checkpoints de caché en SSD.

## Casos de uso

- Análisis de documentos muy extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código en una sola secuencia, aprovechando que las capas KDA mantienen un estado recurrente constante de 276 MiB.
- Comprensión de vídeo de larga duración: la entrada de vídeo junto con el contexto de 1M tokens permite resumir o indexar grabaciones extensas sin truncar, con la torre ViT cargada solo durante la codificación.
- Asistentes de código en producción: el cuerpo Q4_K y los expertos a 1,5 bits reducen el peso del trunk a 104,56 GiB, lo que permite servir el modelo en una única DGX Spark para generación y revisión de código.
- Atención al cliente multilingüe: soporte de en, zh y ko con conversaciones multi-turno largas, aprovechando el contexto extendido para mantener historial completo.
- Investigación en compresión de modelos: el release sirve como banco de pruebas para evaluar el impacto de la cuantización vectorial a 1,5 bits en la calidad de un MoE de 560B, comparando contra el modelo original.
- Despliegue en hardware de borde profesional: dimensionado para GB10/DGX Spark, útil en entornos con una sola máquina de 128 GB y sin clúster multi-GPU.
- Procesamiento por lotes de imagen y texto: el pipeline image-text-to-text permite tareas de captioning, VQA o extracción de información de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones contra el modelo original se añadirán al repositorio cuando finalice la conversión, y que las cifras de tamaño marcadas como planificadas son recuentos de bytes de los formatos o cifras heredadas del release anterior, no mediciones de este.

## Requisitos de hardware

- VRAM/RAM estimada: trunk residente de 104,56 GiB, MTP 1,56 GiB, visión 0,84 GiB, embeddings 1,20 GiB; total planificado de 116,1 GB en 73 partes GGUF. Sobre una máquina con ~117 GiB disponibles, el margen para contexto es de unos 12 GiB (cifra truncada en la información disponible).
- GPU recomendada: NVIDIA DGX Spark (GB10) con 128 GB; el plan de memoria está dibujado para una sola unidad.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer convencionales; requiere hardware de 128 GB unificado.
- Caché: MLA en FP8 (641 B por token y capa) hasta 262.144 tokens; NVFP4 (416 B) a 1M, planificado y pendiente de medición; estado recurrente KDA de 276 MiB por secuencia; checkpoints en SSD.
- Opciones de despliegue: ds4-dfm-rs (runtime propio del autor) sobre DGX Spark; el binding para esta release (torre de visión, M-RoPE, entrada de vídeo, filas latentes NVFP4) todavía no está escrito. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash VQ GGUF (este) | 572,6B totales / ~25B activos | 1.048.576 (YaRN) | Expertos 1,5 bits VQ + cuerpo Q4_K | MIT | Pesos en conversión; runtime pendiente |
| Ling-3.1-flash-1019 VQ GGUF (release anterior de la misma línea) | No disponible en la información | 1.048.576 solo con MTP off y suelo de 2 GiB | Expertos VQ con iVQ (nearest codewords) | MIT | Publicado |
| inclusionAI/Ling-3.2-flash (modelo base) | 572,6B totales / ~25B activos | 262.144 nativo | FP8 E4M3 con escalas 128×128 | MIT | Publicado |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Release experimental: los expertos a 1,5 bits por peso están muy por debajo de los cuantizados GGUF habituales de 4 bits; deben esperarse fallos que el modelo original rara vez muestra.
- Pesos no disponibles todavía: la model card indica que el diseño se publica primero y que las partes GGUF, las mediciones y la tabla de ficheros se añadirán al terminar la conversión.
- Soporte de runtime pendiente: el binding para esta release (torre de visión, M-RoPE, vídeo, filas latentes NVFP4) no está escrito; solo se reutilizan los bytes y kernels de la familia `ling31_vq` en ds4-dfm-rs.
- Cifras de tamaño marcadas como planificadas, no medidas; la memoria para contexto a 1M depende de la caché NVFP4, aún no validada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base.
- Idiomas limitados a en, zh y ko; no se declara soporte de castellano.
- Licencia MIT permite uso comercial, pero la calidad degradada por la cuantización extrema hace necesaria una evaluación propia antes de producción.
- El modelo base se distribuye en FP8 E4M3 con escalas de bloque; la conversión a GGUF puede introducir divergencias adicionales no cuantificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/Ling-3.2-flash-VQ-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Release anterior de la línea: https://huggingface.co/Baekpica/Ling-3.1-flash-1019-VQ-GGUF
- Runtime: https://github.com/Baekpica/ds4-dfm-rs
