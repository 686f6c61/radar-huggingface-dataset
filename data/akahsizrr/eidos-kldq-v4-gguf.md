# Akahsizrr/Eidos-KLDQ-v4-GGUF

## Resumen

Eidos-KLDQ-v4-GGUF es una coleccion de cuantizaciones GGUF nativas del modelo Akahsizrr/Eidos, un transformer con bucles recurrentes de 4.169.800.704 parametros (4,17B) construido sobre Nanbeige4.3-3B, con 22 capas fisicas que se ejecutan dos veces para dar 44 capas logicas. Lo publica el usuario Akahsizrr en Hugging Face bajo licencia Apache 2.0, con el foco puesto en reducir la divergencia KL respecto a BF16 en el mismo presupuesto de bytes que las cuantizaciones estandar de llama.cpp con imatrix.

La propuesta tecnica es una metodologia propia llamada KLDQ-v4: recoge activaciones BF16 de 131.072 tokens de calibracion multi-dominio, estima una Hessiana de activaciones de rango completo con shrinkage de Ledoit-Wolf que tiene en cuenta los dos pases recurrentes, optimiza los super-bloques GGUF de 256 elementos con kernels CUDA C++ especificos para sm_80 y reparte los formatos por tensor resolviendo un problema de mochila multiple (MCKP) con sensibilidad Fisher calculada por KLD de salida.

El resultado son cuatro niveles (Q8_0, Q4_K_M, IQ2_M e IQ1_M) que, segun el autor, mejoran entre un 20,5 % y un 27,6 % la KLD media frente a llama-quantize + imatrix y suben la coincidencia Top-1 entre un 0,92 y un 7,38 puntos porcentuales, siempre dentro o por debajo del tamano de fichero de referencia. Es relevante para quien despliegue modelos en llama.cpp con restricciones severas de memoria y necesite cuantizaciones de baja perdida, en especial en arquitecturas con pesos compartidos entre pases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (looped transformer), 22 capas fisicas x 2 pases = 44 capas logicas, base Nanbeige4.3-3B |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: BF16 (referencia), Q8_0, Q6_K, Q5_K, Q4_K, Q4_K_M, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ2_M, IQ1_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (201 tensores, mismos nombres y formas que el GGUF BF16) |

Tamanos de fichero por nivel: Q8_0 4,43 GB (8,51 BPW), Q4_K_M 2,57 GB (4,94 BPW), IQ2_M 1,66 GB (3,19 BPW) e IQ1_M 1,27 GB (2,44 BPW). El repositorio ocupa 9,9 GB en total.

## Arquitectura y entrenamiento

El modelo base Eidos emplea un transformer con pesos compartidos entre pases: 22 capas fisicas que se recorren dos veces, de modo que cada capa lineal fisica procesa activaciones de ambos pases recurrentes. Esta caracteristica condiciona la cuantizacion, porque la Hessiana de activaciones de una capa fisica debe agregar las contribuciones de los dos pases; el autor lo resuelve registrando 32.768 invocaciones de hooks que confirman ambos pases.

La calibracion de KLDQ-v4 usa 131.072 tokens (64 x 2048) de cuatro dominios: entrenamiento de WikiText-2, validacion de WikiText-2, codigo de kernels CUDA/Triton y entrenamiento de GSM8K, disjuntos del split de test de WikiText-2. Sobre esos datos se calcula la matriz de Gram TF32 a FP32 de las 89 espacios de entrada unicos (25,0 GB de VRAM pico, 74,6 s) y se amortigua con H_damped = 0,75 H_fp + 0,25 diag(H_fp) + 0,05 h_bar I.

La optimizacion de cada super-bloque GGUF de 256 elementos se hace con kernels CUDA C++ para sm_80 en memoria compartida, con descenso por coordenadas multipaso y refinado de las ecuaciones normales en FP16 para los parametros (d, dmin); la propagacion de residuos entre bloques usa un unico GEMM con complemento de Schur en Tensor Cores (max_diff = 8,345e-07) y los formatos IQ se refinan con OpenMP. La paridad de dequantizacion con la referencia C de ggml es exacta (0,0e+00) en los seis formatos refinados en CUDA. La asignacion de formatos por tensor se resuelve con un solver MCKP (busqueda binaria del dual lagrangiano, reparacion voraz y refinado 1-opt, menos de 65 ms) a partir de la sensibilidad Fisher por fila medida con un pase hacia atras de logits de profesor congelado; el autor reporta una heterogeneidad por fila de 12.630x entre tensores.

No hay informacion disponible sobre el dataset de preentrenamiento del modelo base, el numero de tokens vistos, ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional: el repo esta etiquetado como "conversational" y el autor reporta comprobaciones de generacion coherente de extremo a extremo en los cuatro niveles.
- Inferencia en llama.cpp con backend CUDA; los kernels de cuantizacion son de sm_80, pero los GGUF generados son formatos estandar de llama.cpp.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad de razonamiento y matematicas: inferida del uso de GSM8K en la calibracion, sin evaluacion publicada de capacidades.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue en servidores con VRAM limitada: el nivel IQ2_M (1,66 GB) o IQ1_M (1,27 GB) permite servir el modelo en GPUs de 4-8 GB o en CPU con llama.cpp, manteniendo la mayor parte de la fidelidad del BF16 segun las metricas de KLD del autor.
- Servicio de chat conversacional en produccion: el nivel Q4_K_M (2,57 GB, 4,94 BPW) ofrece un compromiso de tamano y calidad (PPL relativo 1,032 frente a 1,027 del stock) adecuado para endpoints de atencion al cliente o asistentes internos.
- Evaluacion de calidad de cuantizaciones: el repositorio sirve como referencia reproducible para comparar metodologias de cuantizacion con llama-perplexity y la metrica de divergencia KL frente a BF16.
- Investigacion sobre transformers con bucles: los scripts y resultados de calibracion consciente de bucles permiten estudiar como la sensibilidad por tensor cambia entre capas fisicas y pases recurrentes.
- Generacion de codigo asistida en entornos con restricciones de memoria: el modelo se calibro con codigo CUDA/Triton, aunque no hay benchmarks publicados de HumanEval u similares que confirmen el rendimiento en esta tarea.
- Prototipado en portatiles con GPU consumer: el nivel IQ1_M (1,27 GB) cabe en cualquier GPU con 4 GB o mas y permite iterar sobre prompts y plantillas antes de pasar a un nivel superior.

## Benchmarks y rendimiento

Medidos con llama-perplexity sin modificar (`-ngl 99 -c 512 --chunks 64 --kl-divergence`) sobre 32.768 tokens estrictamente reservados de wikitext-2-raw-v1 test (BF16 PPL = 23,7614 ± 0,6325). Velocidades con llama-bench (`-ngl 99 -p 512 -n 128`) en una NVIDIA A100-SXM4-40GB (sm_80).

| Fichero | Tamano | BPW | KLD media stock | KLD media KLDQ-v4 | Delta KLD | Top-1 stock | Top-1 KLDQ-v4 | PPL(Q)/PPL(BF16) | pp512 (t/s) | tg128 (t/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,34 GB | 16,00 | 0,000000 | 0,000000 | — | 100,00 % | 100,00 % | 1,000 | 10.682,3 | 80,1 |
| Q8_0 | 4,43 GB | 8,51 | 0,008732 | 0,006444 ± 0,000693 | -26,20 % | 95,527 % | 96,446 % (+0,92 pp) | 1,007 (vs 1,010) | 4.903,2 | 110,0 |
| Q4_K_M | 2,57 GB | 4,94 | 0,086238 | 0,066401 ± 0,002053 | -23,00 % | 86,256 % | 88,070 % (+1,81 pp) | 1,032 (vs 1,027) | 4.912,9 | 138,7 |
| IQ2_M | 1,66 GB | 3,19 | 0,538498 | 0,427867 ± 0,005461 | -20,54 % | 65,962 % | 69,657 % (+3,70 pp) | 1,320 (vs 1,414) | 4.489,9 | 140,7 |
| IQ1_M | 1,27 GB | 2,44 | 1,360874 | 0,985245 ± 0,009184 | -27,60 % | 48,664 % | 56,042 % (+7,38 pp) | 2,053 (vs 2,688) | 4.690,1 | 159,8 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para IQ1_M, 2 GB para IQ2_M, 3 GB para Q4_K_M y 5 GB para Q8_0, incluyendo margen para la cache KV y el contexto; la longitud de contexto no esta disponible para calcularla con precision.
- GPU recomendadas: el autor valido en NVIDIA A100-SXM4-40GB (sm_80). Por tamano, cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M; las cuantizaciones IQ1_M e IQ2_M caben en GPUs consumer de 4 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o superiores, y en GPUs integradas o de gama baja con 4 GB para los niveles IQ.
- Opciones de despliegue: llama.cpp (backend CUDA, kernels para sm_80), Ollama y cualquier runtime compatible con GGUF; tambien es compatible con endpoints.
- Latencia y throughput: en A100-SXM4-40GB con llama-bench, pp512 entre 4.489,9 y 4.912,9 t/s y tg128 entre 110,0 y 159,8 t/s segun nivel. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Eidos-KLDQ-v4 (este) | 4,17B | No disponible | Apache 2.0 | GGUF en Hugging Face | Cuantizacion KLDQ-v4 de Eidos; mejora KLD un 20,5-27,6 % sobre llama-quantize + imatrix |
| Eidos (base, BF16) | 4,17B | No disponible | Apache 2.0 | Hugging Face | Referencia BF16; 8,34 GB |
| Eidos cuantizado con llama-quantize + imatrix | 4,17B | No disponible | Apache 2.0 | Generable con llama.cpp | Mismo presupuesto de bytes; KLD media entre un 20,5 % y un 27,6 % peor segun nivel |
| Nanbeige4.3-3B | No disponible | No disponible | No disponible | No disponible | Modelo base de la arquitectura; no hay datos de contexto ni licencia en la informacion |

No hay datos suficientes para comparar con otras familias de modelos de 3-4B (por ejemplo, Qwen o Llama) porque no se proporcionan resultados de benchmarks de capacidades.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las metricas reportadas por el autor.
- Las metricas de calidad se limitan a perplejidad y divergencia KL sobre wikitext-2; no hay evaluaciones de capacidades (razonamiento, codigo, matematicas) ni de seguridad.
- Los niveles IQ2_M e IQ1_M presentan degradaciones notables: PPL relativo de 1,320 y 2,053 respectivamente y coincidencia Top-1 de 69,7 % y 56,0 %, por lo que no son adecuados para tareas que exijan fidelidad alta.
- La longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar el comportamiento en conversaciones largas o en castellano.
- Los kernels de cuantizacion se validaron en sm_80; no hay informacion sobre otras arquitecturas de GPU.
- El modelo base es de terceros (Nanbeige4.3-3B) y no se detalla la composicion de su dataset de entrenamiento, con lo que no se pueden evaluar sesgos heredados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Nanbeige4.3-3B, no disponible en la informacion proporcionada.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 4,17B con cuantizaciones agresivas, se recomienda validacion humana en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Akahsizrr/Eidos-KLDQ-v4-GGUF
- Modelo base: https://huggingface.co/Akahsizrr/Eidos
- Imagen de benchmarks: https://huggingface.co/Akahsizrr/Eidos-KLDQ-v4-GGUF/blob/main/kldq_v4_benchmarks.png
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
