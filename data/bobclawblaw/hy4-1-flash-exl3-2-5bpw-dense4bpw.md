# BobClawblaw/Hy4.1-flash-EXL3-2.5bpw-dense4bpw

## Resumen

Hy4.1-flash-EXL3-2.5bpw-dense4bpw es una cuantizacion comunitaria del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario BobClawblaw el 30 de diciembre de 2026. Se trata de un checkpoint de 86,75 GiB obtenido a partir del modelo oficial (220,26B parametros totales) que combina expertos MoE ruteados en EXL3 a 2,5 bits por peso con una columna vertebral densa en 4 bits (MLX affine) para las capas densas, atencion MLA dispersa, expertos compartidos, embeddings y el borrador especulativo integrado DFly2.1. Las tablas Engram (36,88 GiB) tambien van en 4 bits, mientras que la torre de vision SigLIP2 de 27 capas se conserva en BF16 sin perdida.

El objetivo de esta cuantizacion es hacer viable el modelo base en hardware de un solo nodo o de consumo profesional: cabe en un Apple M5 Ultra de 256 GB (54,9 GiB cableados con Metal) y en un unico NVIDIA DGX Spark de 128 GB (62,15 GiB de modelo mas 36,88 GiB de Engram residente en VRAM), manteniendo una ventana de contexto de 131.072 tokens y decodificacion especulativa. Es relevante ahora porque permite ejecutar un modelo MoE multimodal de mas de 200B parametros en estaciones de trabajo y mini-nodos de 128 GB, algo que en BF16 exige 4x DGX Spark o un M5 Ultra de 512 GB.

La arquitectura declarada es un transformer hibrido de 42 capas con atencion MLA deslizante/dispersa, LatentMoE de 512 expertos con top-16, cuatro tablas Engram y una torre de vision SigLIP2. El pipeline es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 42 capas: MLA deslizante/dispersa + LatentMoE (512 expertos, top-16) + 4 capas/tablas Engram + torre de vision SigLIP2 (27 capas) + borrador especulativo DFly2.1 de 5 capas |
| Parametros totales | 220,26B (modelo base); el recuento del checkpoint cuantizado no esta verificado |
| Parametros activos | no disponible (top-16 sobre 512 expertos por capa, sin cifra oficial de activos) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | EXL3 2,5 bpw (`mul1` trellis) en los 41 capas MoE; MLX affine 4-bit `group_size=64` en backbone denso, MLA, expertos compartidos, `embed_tokens`, `lm_head` y drafter DFly2.1; MLX affine 4-bit `group_size=32` en las 4 tablas Engram; BF16 sin perdida en la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Safetensors (EXL3 / MLX affine), 86,75 GiB, revision fijada `e3833e41a665b1927ceb7faa0ec89b44a706b865` |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo oficial `tencent/Hy4.1-flash` @ `e08355106a42`, de 220,26B parametros y 42 capas. Combina atencion MLA deslizante/dispersa con capas MoE "LatentMoE" de 512 expertos y routing top-16 en 41 capas, a las que se anaden cuatro tablas Engram (memoria estructural) y una torre de vision SigLIP2 de 27 capas para entrada imagen-texto. Incluye ademas un borrador especulativo integrado DFly2.1 de 5 capas que permite decodificacion especulativa sin modelo auxiliar externo.

No se dispone de datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni los idiomas de entrenamiento en la informacion disponible. La cuantizacion no ha sido entrenada de nuevo: es un proceso post-entrenamiento que asigna EXL3 2,5 bpw a los expertos ruteados y 4-bit affine al resto de componentes densos, evaluada mediante "recetas" reproducibles (repos en GitHub y dossiers en `recipes.c21r.com`) en M5 Ultra, 1x DGX Spark y 2x DGX Spark TP=2 RoCE.

## Capacidades

- Generacion de texto, razonamiento y matematicas (se referencia una "logic gate" de 10 preguntas en las evaluaciones del autor).
- Procesamiento multimodal imagen-texto mediante la torre ViT SigLIP2.
- Decodificacion especulativa con drafter DFly2.1 integrado (5 capas), que acelera la generacion en Metal y CUDA.
- Capacidad de servirse con 128K tokens de contexto en los entornos probados (M5 Ultra y DGX Spark).
- Soporte de gramatica de herramientas: el autor referencia una PR de "Hy4 Tool Grammar" en TensorFold (PR #12519), orientada a tool calling.
- Capacidad de ejecucion en Apple Silicon (Metal 4 NAX) y NVIDIA CUDA (SM12.1), incluyendo TP=2 sobre RoCE.
- Conversacional multi-turno (pipeline `conversational`, `image-text-to-text`).
- Modo de razonamiento o "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en estacion de trabajo: ejecutar un modelo de 220B con vision y 128K de contexto en un Apple M5 Ultra de 256 GB, con 61,4 GiB de margen para cache de prompt, para analisis de documentos e imagenes sin salida a la nube.
- Despliegue en edge AI con DGX Spark: servir el modelo en un mini-nodo NVIDIA de 128 GB con cero swap (62,15 GiB de modelo + 36,88 GiB de Engram residente), util para laboratorios que quieren capacidad de razonamiento alto sin cluster.
- Escalado horizontal en 2x DGX Spark TP=2 sobre RoCE: distribuir el modelo entre dos nodos (34,51 GiB de pesos + 18,44 GiB de Engram por rank) para aumentar throughput en produccion interna.
- Agentes con tool calling: usar la gramatica de herramientas propuesta (PR #12519) para forzar llamadas a funciones en flujos de automatizacion, aprovechando el contexto de 128K para mantener estado de tareas largas.
- Evaluacion comparativa de cuantizaciones: comparar el 2,5 bpw EXL3 contra el BF16 sin perdida (dossiers publicos) y el formato FITQ 2.0 equivalente, para medir perdida de calidad en razonamiento antes de adoptar un checkpoint cuantizado en produccion.
- Procesamiento de documentos con imagenes y texto largo: analizar PDFs escaneados, facturas o informes extensos combinando la torre ViT y una ventana de 128K tokens.
- Generacion especulativa en entornos con presupuesto de GPU: usar el drafter DFly2.1 incorporado para reducir latencia por token sin cargar un modelo borrador adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de tipo rendimiento y memoria, procedentes de las recetas del autor:

| Metrica | 1x M5 Ultra 256 GB (EXL3 2,5 bpw + DFly2.1) | 1x DGX Spark 128 GB (CUDA, TP=1 + DFly2.1) | 2x DGX Spark 128 GB (TP=2 RoCE + DFly2.1) | BF16 4x DGX Spark TP=4 RoCE |
|---|---|---|---|---|
| Memoria modelo | 54,9 GiB wired | 62,15 GiB | 34,51 GiB/rank | no disponible |
| Engram residente | no disponible | 36,88 GiB | 18,44 GiB/rank | no disponible |
| KV cache 131K | 61,4 GiB de margen de cache | 1,78 GiB | no disponible | no disponible |
| Contexto | 131.072 | 131.072 | 131.072 | no disponible |
| Tiempo de carga | 49,9 s | no disponible | no disponible | no disponible |
| Throughput | no disponible | no disponible | no disponible | 24,1 tok/s especulativo; 2.007 tok/s prefill |
| Puntuacion "logic" | no disponible | no disponible | no disponible | 30,4/30,6 |

## Requisitos de hardware

- VRAM/RAM estimada: 86,75 GiB de descarga total; 54,9 GiB cableados en Apple Silicon (M5 Ultra 256 GB), 62,15 GiB de modelo mas 36,88 GiB de Engram residente y 1,78 GiB de KV para 131K en 1x DGX Spark 128 GB (14 GiB libres, sin swap).
- GPU recomendadas: Apple M5 Ultra de 256 GB o 512 GB (Metal 4 NAX); NVIDIA DGX Spark de 128 GB (CUDA SM12.1); 2x DGX Spark en TP=2 sobre RoCE; para BF16 sin perdida, 4x DGX Spark TP=4 o un M5 Ultra de 512 GB.
- Compatibilidad con GPU de consumo: no cabe en RTX 4090 ni en GPUs consumer de 24-48 GB segun los datos disponibles; el minimo documentado es un nodo de 128 GB.
- Motores de despliegue: TensorFold (repositorio `cantkow/TensorFold`, ramas `feat/hy41-quant-3bpw-dense6bpw`) con soporte Metal y CUDA, MLX affine, DFly2.1 para decodificacion especulativa, RoCE para TP multi-nodo. vLLM, llama.cpp, Ollama y TGI: no disponible (el formato EXL3 no es GGUF).
- Latencia y throughput: no se han publicado cifras para el checkpoint cuantizado; solo para el BF16 de referencia en 4x DGX Spark (24,1 tok/s especulativo, 2.007 tok/s de prefill). Tiempo de carga en M5 Ultra: 49,9 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash EXL3 2,5 bpw dense4bpw (este) | 220,26B (base) | 131.072 | EXL3 + MLX affine 4-bit, 86,75 GiB | tencent-hy-1.0 | 43 descargas, 1 like |
| Hy4.1-flash FITQ2 2,5 bpw dense4bpw (`BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw`) | 220,26B (base) | no disponible | FITQ 2,0 2,5 bpw, mismo backbone dense4bpw | tencent-hy-1.0 | sibling del mismo autor; sin metricas |
| tencent/Hy4.1-flash official BF16 | 220,26B | no disponible | BF16 sin perdida | tencent-hy-1.0 | oficial, requiere 4x DGX Spark o M5 Ultra 512 GB |
| tencent/Hy4.1-flash official en uso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros fabricantes en la documentacion consultada, por lo que no se incluyen cifras de rendimiento comparativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; para aplicaciones criticas debe verificarse frente al BF16 de referencia.
- Limitaciones de contexto e idioma: la longitud de contexto documentada es de 131.072 tokens, pero los idiomas soportados no estan disponibles; no se recomienda asumir cobertura multilingue sin validacion propia.
- Restriccion de licencia: `tencent-hy-1.0` (etiquetada `other`); no se detallan condiciones de uso comercial en la ficha. Debe revisarse el archivo LICENSE antes de desplegar en produccion.
- Cuantizacion agresiva: 2,5 bpw en 41 capas MoE puede introducir perdida de calidad frente al BF16; las evaluaciones del autor se limitan a dossiers y pruebas de logica, no a benchmarks estandar.
- Recuento de parametros no verificado: la ficha advierte explicitamente de que el conteo de parametros del checkpoint no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- Sin datos de benchmark publicos (MMLU, HumanEval, GSM8K): no apto para decisiones de adopcion en produccion sin evaluacion propia.
- Compatibilidad: el formato EXL3/MLX affine requiere TensorFold; no es directamente desplegable con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- Hardware minimo: el checkpoint de 86,75 GiB no cabe en GPUs consumer; el minimo documentado es DGX Spark 128 GB o M5 Ultra 256 GB.
- Fecha de publicacion reciente (30 de diciembre de 2026) y bajo numero de descargas (43): ecosistema de recetas y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Hy4.1-flash-EXL3-2.5bpw-dense4bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Sibling FITQ 2.0: https://huggingface.co/BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw
- Live dossier M5 Ultra 256 GB: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256/20261230-020515-logic/
-Logic gate M5 Ultra: https://recipes.c21r.com/logic/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256/
- Dossier M5 Ultra 512 GB: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512/20261229-223202-logic/
- Receta GitHub M5 Ultra: https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra
- Dossier 1x DGX Spark: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark/20261229-224853-logic/
- Dossier 2x DGX Spark RoCE: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce/20261229-232046-logic/
- Receta GitHub DGX Spark: https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark
- Informe oficial BF16 en M5 Ultra 512 GB: https://recipes.c21r.com/target/hy41-flash-bf16-m5-ultra-512/
- Informe oficial BF16 en 4x DGX Spark: https://recipes.c21r.com/target/hy41-flash-bf16-4x-dgx-spark-roce/20261230-095049-logic/
- Motor TensorFold (rama cuantizacion): https://github.com/cantkow/TensorFold/tree/feat/hy41-quant-3bpw-dense6bpw
- PR TensorFold #12519 (Hy4 Tool Grammar): https://github.com/ashhart/TensorFold/pull/12519
- PR TensorFold #12520 (Lossless BF16 Metal): https://github.com/ashhart/TensorFold/pull/12520
- PR TensorFold #12521 (Lossless BF16 CUDA): https://github.com/ashhart/TensorFold/pull/12521
- PR TensorFold #12645 (CUDA DFly2.1): https://github.com/ashhart/TensorFold/pull/12645
- PR TensorFold #12646 (Metal Quant): https://github.com/ashhart/TensorFold/pull/12646
- PR TensorFold #12647 (CUDA Quant): https://github.com/ashhart/TensorFold/pull/12647
