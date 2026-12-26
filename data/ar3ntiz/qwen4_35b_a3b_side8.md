# Ar3ntiz/qwen4_35b_a3b_side8

## Resumen
`Ar3ntiz/qwen4_35b_a3b_side8` es una version cuantizada del modelo MoE `Qwen/Qwen4-35B-A3B` (revision `c93e56b8`) generada con SUC (Semantic Universal Compression), un formato de compresion orientado a vector-quantization y ejecutado mediante un runtime propio en C++ y Metal para Apple Silicon. El autor es Ar3ntiz y el resultado es un unico fichero `SUC1` de 31,49 GB a 4,54 bits por parametro, unas 3,5 veces mas pequeno que el original en BF16 (111,04 GB).

El modelo base tiene una arquitectura MoE hibrida con hyper-connections, 30 capas Gated DeltaNet y 10 capas de atencion QSA con 256 expertos (8 activos), mas tablas de embeddings n-gram que elevan el total a 55,5 B de parametros (35 B del modelo y 20 B de embeddings n-gram). La relevancia de esta ficha es que demuestra una ruta alternativa de cuantizacion extremadamente agresiva pero con perdida de calidad medida y acotada (KL 0,061 frente a BF16), pensada para ejecucion local en Macs con 32 GB o mas, sin reconstruccion a FP16 en tiempo de ejecucion.

La informacion disponible procede de la model card del autor. No hay publicados datos de licencia distintos de apache-2.0 ni una lista explicita de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion QSA con compuerta, 256 expertos (8 activos), hyper-connections, embeddings n-gram |
| Parametros totales | 55,5 B (35 B del modelo + 20 B de tablas de embeddings n-gram) |
| Parametros activos | no disponible (8 expertos activos de 256; el historial no desglosa el numero exacto de parametros activos) |
| Longitud de contexto | no disponible (se han ejecutado pruebas con prompts de hasta 32k tokens) |
| Tipos de cuantizacion | SUC1: expertos enrutados en VQ 2-D (G=2, K=256, codebook de 1 KB) + rotacion Hadamard aleatorizada one-sided + residuales INT8 en columnas seleccionadas por activacion; atencion, linear attention, experto compartido, PLE key/value y LM head en 8-bit afin con grupos de 64; token embedding en BF16; tablas n-gram en 4-bit afin por filas; routers, hyper-connection mixers, indexer QSA y normas en BF16. Variante alternativa `tcq22_e8` con trellis-coded quantization a 1,5, 2 o 3 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | SUC1 (fichero `.suc1`, 31,49 GB a 4,54 bpp); variante `qwen4_35b_a3b_tcq22_e8_trained.suc1` de 22,24 GB a 3,20 bpp |

## Arquitectura y entrenamiento
El punto de partida es `Qwen/Qwen4-35B-A3B`, un transformer MoE hibrido que combina capas Gated DeltaNet (atencion lineal recurrente) con capas de atencion QSA con compuerta, 256 expertos enrutados con 8 activos por token, hyper-connections y embeddings n-gram anadidos como componente adicional de memoria. El modelo comprimido es solo texto: no incluye la torre de vision ni la head MTP.

La cuantizacion SUC se aplica bloque a bloque del transformer, comprimiendo directamente desde los pesos originales con datos de calibracion disjuntos respecto a cualquier conjunto de evaluacion. Los expertos enrutados usan cuantizacion vectorial 2-D (G=2, K=256, codebook de 1 KB) con rotacion Hadamard aleatorizada one-sided y residuales INT8 en columnas seleccionadas por activacion; el resto de modulos lineales usa cuantizacion afin de 8 bits en grupos de 64. La variante `tcq22_e8` sustituye los expertos por trellis-coded quantization a 1,5, 2 o 3 bits segun un asignador de sensibilidad por pila de expertos, con escalas por fila entrenadas por destilacion desde el modelo original. No se documenta entrenamiento con RLHF o DPO del modelo base; el proceso descrito es exclusivamente de compresion.

## Capacidades
- Generacion de texto autoregresiva en modo chat y completado, ejecutada desde los codigos SUC sin reconstruccion a FP16.
- Razonamiento en tareas matematicas y de conocimiento: el autor evalua GSM8K, MATH, MMLU-Pro, ARC-C, BBH y preguntas de contexto largo con resultados a nivel de respuesta.
- Manejo de contextos largos: ejecuciones de prefill con hasta 32k tokens y evaluacion especifica en la categoria "Long context".
- Ejecucion en Apple Silicon via runtime C++/Metal (`suc1-generate`, `suc1-server`) y aplicacion de escritorio SUC Studio para macOS.
- Capacidades de tool calling, function calling y agentes: no disponible.
- Capacidades de vision o audio: no disponibles; el paquete es solo texto (sin torre de vision).
- Soporte multilingue: no disponible.

## Casos de uso
- Asistente local en Mac de sobremesa o portatil con 32 GB o mas: el fichero `side8` (31,49 GB) es residente en memoria con 22,22 GB de uso en tiempo de ejecucion, lo que permite ejecutar un MoE de 35 B efectivos en hardware Apple Silicon sin conexion a la nube.
- Desarrollo de aplicaciones con requisitos de memoria estrictos en MacBook Air de 16 GB: usando `tcq22_e8` (22,24 GB de fichero, 12,72 GB en ejecucion) con expertos en streaming desde SSD, con velocidades de 15-17 tok/s y TTFT de 11-20 s para prompts de 2.048 tokens.
- Evaluacion comparativa de metodos de cuantizacion: el autor publica KL, top-1 y PPL frente a BF16 y a un modelo MLX 4-bit, lo que permite usar el repo como referencia para validar metodologias SUC frente a cuantizacion afin o trellis.
- Prototipado de pipelines de RAG y contexto largo: con prefill medido a 589 tok/s y TTFT de 55,6 s para 32k tokens, es adecuado para recuperar y razonar sobre documentos extensos en entornos locales.
- Servicio de inferencia local para desarrolladores: `suc1-server` expone un servidor local que puede integrarse en aplicaciones de escritorio o scripts de investigacion.
- Investigacion sobre codebooks y cuantizacion vectorial: la configuracion es reproducible (`suc compress experiments/configs/compress_qwen4_35b_a3b_side8.yaml`), lo que permite variar G, K, residuales y sensibilidad por experto.

## Benchmarks y rendimiento
Calidad medida contra la referencia BF16 con el runtime C++ (16 prompts de 512 tokens, 8176 posiciones puntuadas):

| Formato | Tamano GB | KL | top-1 | PPL WikiText-2 |
|---|---:|---:|---:|---:|
| SUC1 side8 | 31,49 | 0,061 | 0,910 | 7,54 → 7,59 |
| SUC1 tcq22_e8 | 22,24 | 0,212 | 0,832 | 7,64 → 7,77 (primeras 32 ventanas de 2048 tokens) |
| MLX afin 4-bit | 32,14 | 0,406 | 0,774 | 9,18 |

Evaluacion a nivel de respuesta, 120 preguntas (20 por subconjunto), greedy:

| Sistema | Total | GSM8K | MATH | MMLU-Pro | ARC-C | BBH | Contexto largo |
|---|---:|---:|---:|---:|---:|---:|---:|
| SUC1 side8 (chunk 64) | 105/120 | 18 | 16 | 12 | 19 | 20 | 20 |
| SUC1 tcq22_e8 (chunk 1024) | 98/120 | 18 | 12 | 12 | 19 | 20 | 17 |
| MLX 4-bit (LM Studio) | 102/120 | 17 | 15 | 12 | 20 | 18 | 20 |

Velocidad en Mac Studio M1 Ultra (128 GB), batch 1, greedy, runtime C++ SUC:

| Fichero | Decode tok/s | Prefill tok/s · TTFT corto | Prefill tok/s · TTFT 2k | Prefill tok/s · TTFT 32k |
|---|---:|---:|---:|---:|
| side8 | 53,9 | 91 · 0,16 s | 658 · 3,1 s | 589 · 55,6 s |
| tcq22_e8 | 45,5 | 72 · 0,20 s | 633 · 3,3 s | 570 · 57,5 s |
| MLX 4-bit (LM Studio) | 46,2 | 91 · 0,14 s | 867 · 2,4 s | 901 · 36,4 s |

## Requisitos de hardware
- Memoria en ejecucion: 22,22 GB para `side8` (residente en memoria, tablas n-gram leidas fila a fila del fichero); 12,72 GB para `tcq22_e8`.
- Macs con 32 GB o mas para el fichero `side8` (medido solo en Mac Studio de 128 GB); en Macs de 16 GB usar `tcq22_e8` con expertos en streaming desde SSD.
- MacBook Air M3 de 16 GB: `side8` a 9-11 tok/s con 10,1 GB de GPU y 5,6 tok/s con 7,9 GB; `tcq22_e8` a 17 tok/s con 8,9 GB y 15 tok/s con 6,7 GB, con TTFT de 11-20 s para 2.048 tokens.
- GPU dedicadas (NVIDIA/AMD) no soportadas por el runtime SUC actual: no disponible.
- Modelo MLX de referencia: unos 32 GB en memoria (incluye tablas n-gram y torre de vision).
- Despliegue: runtime C++ `suc1-generate` y `suc1-server`, mas SUC Studio para macOS; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Throughput en M1 Ultra de 128 GB: decode de 53,9 tok/s (side8) y prefill de 658 tok/s con 2k de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Contexto | Licencia | Calidad medida (KL) | Notas |
|---|---|---|---|---:|---|---:|---|
| SUC1 side8 (este) | 55,5 B (35 B + 20 B n-gram) | SUC1 | 31,49 GB | no disponible (probado a 32k) | apache-2.0 | 0,061 | Solo texto; runtime C++/Metal para Apple Silicon |
| SUC1 tcq22_e8 | 55,5 B | SUC1 | 22,24 GB | no disponible | apache-2.0 | 0,212 | Variante del mismo repo para Macs de 16 GB |
| Qwen4-35B-A3B BF16 | 55,5 B | safetensors BF16 | 111,04 GB | no disponible | apache-2.0 | referencia | Requiere hardware de mayor capacidad |
| MLX afin 4-bit (lmstudio-community) | 55,5 B | MLX 4-bit | 32,14 GB | no disponible | apache-2.0 | 0,406 | Incluye torre de vision; ejecutable con mlx-llm |

## Limitaciones y advertencias
- Requiere Apple Silicon y el runtime SUC en C++/Metal; no hay soporte documentado para CUDA, ROCm, vLLM, llama.cpp ni Ollama.
- El modelo se entrega solo texto: no incluye la torre de vision ni la head MTP presentes en el modelo base.
- La calidad depende del prefill: el autor advierte que el prefill por lotes no es bit-identico al token a token, con diferencias pequenas pero medidas.
- `tcq22_e8` tiene una perdida notablemente superior (KL 0,212 frente a 0,061); el resultado de PPL de esa variante se calcula sobre solo las 32 primeras ventanas de 2048 tokens y no es comparable con la fila de `side8`.
- La comparacion de KL con MLX 4-bit no es completamente equivalente: el modelo MLX incluye la torre de vision y cuantiza a 4 bits modulos que SUC1 mantiene en BF16; el autor no verifica que eso explique la diferencia.
- Las pruebas de rendimiento se han realizado en Mac Studio M1 Ultra de 128 GB y en un MacBook Air M3 de 16 GB; no hay mediciones publicadas en otros Apple Silicon.
- No hay datos sobre sesgos, idiomas soportados, calidad multilingue ni comportamiento de tool calling.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de fidelidad o de hallucination rate.
- La licencia del repositorio es apache-2.0, pero la licencia del modelo base subyacente (`Qwen/Qwen4-35B-A3B`) debe verificarse antes de uso comercial; no se detalla en la informacion disponible.
- Versiones futuras del runtime SUC pueden cambiar el formato `SUC1`; conviene fijar la version del runtime en produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Ar3ntiz/qwen4_35b_a3b_side8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime SUC-LM (C++/Metal): https://github.com/Ar3ntiz/SUC-LM/
- SUC Studio (app macOS): https://github.com/Ar3ntiz/SUC-LM/tree/main/SUCStudio
- Modelo MLX de referencia: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-MLX-4bit
