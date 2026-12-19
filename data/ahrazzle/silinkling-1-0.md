# ahrazzle/SilInkling-1.0

## Resumen

SilInkling 1.0 es un motor de inferencia bare-metal y archivo de pesos cuantizados para el modelo de texto Inkling-2-Mini, desarrollado por Moissanite Labs / Foundation-0 (usuario `ahrazzle` en Hugging Face). No es un modelo entrenado desde cero, sino una redistribución cuantizada y optimizada del modelo base `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE de 26,39B parámetros totales con 5,35B activos a K=3, 24 capas físicas con un núcleo recurrente de 12 capas (L6..17) y 128 expertos enrutados por capa con top-8.

El proyecto resuelve un problema concreto: ejecutar un modelo MoE de gran tamaño en un portátil con una GPU de 8 GiB de VRAM. Para ello combina un archivo `.slqi` de 11,239 GiB con cuantización de celosía (lattice quantization) a 3,125 bits por peso en los expertos L0..19 y 4,5 bpw en los expertos de salida L20..23, junto con un motor CUDA `sm_86` + AVX-512 que mantiene el modelo en 6,179 GiB de VRAM estática y transmite expertos fríos desde la RAM del host. Su relevancia actual radica en demostrar que es viable servir un MoE de 26B en hardware de consumo mediante cuantización agresiva, caché de expertos con política ClassLRU y kernels sin derrames de registros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con núcleo recurrente de 12 capas (L6..17) sobre 24 capas físicas; 128 expertos enrutados por capa, top-8 |
| Parametros totales | 26,39B (26,07B de texto) |
| Parametros activos | 5,35B a K=3 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Lattice quantization: 3,125 bpw (SoA, g=128) en expertos L0..19; 4,5 bpw (g=32) en expertos de salida L20..23, 132 lineales de atención y `lm_head`; 168 tensores del núcleo recurrente en BF16 sin cuantizar |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (heredada de Inkling-2-Mini) |
| Formato de pesos | Archivo `.slqi` binario propietario (12.067.738.528 B / 11,239 GiB); motor `custom-cuda` |
| Tamano del repo | 12,1 GB |
| Paridad numerica | Error máximo de logit de 9,06e-6 a B=1 frente a FP32 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Mixture-of-Experts con 24 capas físicas, de las cuales las capas L6..17 forman un núcleo recurrente de 12 capas que se ejecuta en bucle. Cada capa dispone de 128 expertos enrutados con selección top-8, y los 168 tensores del núcleo recurrente se conservan sin cuantizar en BF16 para preservar la estabilidad numérica de la recurrencia. SilInkling 1.0 no aporta datos de entrenamiento propios: hereda los pesos de Inkling-2-Mini y no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Las innovaciones técnicas de esta release son de inferencia y compresión. Destacan un archivo sin tablas de desbordamiento dispersas, donde los pesos se empaquetan en bitplanes limpios a 3,125 bpw; una contracción de doble Gram-Schmidt que ortogonaliza la actualización del bucle recurrente para evitar oscilaciones; un outlier guard que enmascara un canal que alcanza 38,34 veces su RMS antes de la extrapolación del bucle; una caché ClassLRU con puntuación exponencial y vida media de 128 pasos; y 39 kernels principales que se mantienen dentro de 48 registros sin derrames a memoria local. El motor reparte el trabajo entre la GPU (expertos calientes) y la CPU vía AVX-512 (expertos fríos).

## Capacidades

- Generación de texto en inglés con paridad numérica frente a FP32 (error máximo de logit de 9,06e-6 a B=1).
- Razonamiento y procesamiento de lenguaje natural heredados del modelo base Inkling-2-Mini.
- Ejecución de un MoE de 26,39B parámetros en GPU de 8 GiB mediante streaming de expertos desde RAM del host.
- Decodificación con distintos valores de K (K=1, K=3, K=4/5) y modo Adaptive, con rendimiento medido para cada configuración.
- Procesamiento por lotes (B=1, B=2, B=16) con métricas de throughput y energía publicadas.
- Inferencia sin Python ni PyTorch: motor bare-metal en CUDA `sm_86` con ruta AVX-512 para CPU.
- No soporta visión, audio ni entrenamiento; el pipeline declarado es únicamente `text-generation`.

## Casos de uso

- Inferencia local en portátil con GPU de 8 GiB: el caso de uso principal declarado por el autor. El motor mantiene 6,179 GiB de VRAM estática y transmite expertos fríos desde la RAM, permitiendo ejecutar un MoE de 26,39B en un RTX 3080 Laptop con i9-11900H a 46,38 tok/s (B=1 K=3).
- Servicio de generación de texto en un único equipo de consumo: con B=16 K=3 alcanza 144,13 tok/s y 0,514 J/tok, adecuado para cargas por lotes pequeñas en entornos sin GPU de datacenter.
- Evaluación e investigación de cuantización de celosía: el archivo `.slqi` y el código de Moissanite-Labs/silqing permiten reproducir y auditar técnicas de compresión a 3,125 bpw con paridad FP32 verificada.
- Despliegue embebido o de borde con restricciones de memoria: la asignación estática de 6,179 GiB con 0 B de asignación dinámica simplifica la planificación de memoria en sistemas con VRAM limitada.
- Prototipado de inferencia heterogénea GPU+CPU: el reparto de expertos calientes en GPU y fríos en CPU con caché ClassLRU (95,07% de aciertos, 96,22% de reducción de intercambios) sirve como referencia para diseñar motores similares.
- Benchmarking de eficiencia energética: las métricas publicadas (1,653 J/tok a B=1 K=3 y 0,514 J/tok a B=16 K=3) permiten comparar coste energético por token en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Resultado | Condicion |
|---|---|---|
| Throughput | 46,38 tok/s | B=1, K=3 |
| Throughput | 60,93 tok/s | B=1, Adaptive |
| Throughput | 85,60 tok/s | B=1, K=1 |
| Throughput | 144,13 tok/s | B=16, K=3 |
| Energia | 1,653 J/tok | B=1, K=3 |
| Energia | 0,514 J/tok (1,947 tok/J) | B=16, K=3 |
| Paridad FP32 | 9,06e-6 error max. de logit | B=1 |
| Paridad FP32 | 2,35e-4 | B=16, seq_pos=0 |
| Paridad FP32 | 3,81e-5 (16/16 top-1) | B=16, seq_pos=0..7 |
| Cache | 95,07% hit rate | ClassLRU |
| Cache | 96,22% reduccion de swaps (720 vs 19.030) | frente a LRU filtrada |
| Prefetch | 89,67% recall | - |
| Cold stall | 31,65% (objetivo <= 35%) | RTX 3080 Laptop + i9-11900H |

El autor declara explicitamente varios objetivos pre-registrados no alcanzados: 144,13 frente a 220 tok/s a B=16, 85,60 frente a 100 a B=1 K=1, y 60,93 frente a 65 tok/s en decodificacion Adaptive. Tampoco pasan las verificaciones en vivo de `collapse_kv_1pass` A/B (1,61e-4 frente a umbral de 1e-5), split-KV a B=2 con seq_pos=0..259 (1,06e-3 frente a 1e-3, cos_min 0,99999994), NLL de GSM8K a K=4 (1,3874 frente a 1,2832 de la linea base Form A) y deriva adaptativa WT2 (+0,7237 con mean_k=2,011). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,179 GiB estaticos con 0 B de asignacion dinamica; el archivo de pesos ocupa 11,239 GiB (12.067.738.528 B) y los expertos frios se transmiten desde RAM del host.
- GPU recomendadas: el autor valida en NVIDIA RTX 3080 Laptop GPU (sm_86, Ampere). El motor esta escrito para CUDA `sm_86`, por lo que se orienta a GPU Ampere; no se proporcionan datos para A100, H100 ni otras arquitecturas.
- GPU de consumo: si, cabe en una GPU de 8 GiB, validado en RTX 3080 Laptop.
- CPU: ruta AVX-512 validada en Intel Core i9-11900H.
- Opciones de despliegue: motor propio `custom-cuda` (Moissanite-Labs/silqing); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,38 tok/s (B=1 K=3), 60,93 tok/s (B=1 Adaptive), 85,60 tok/s (B=1 K=1) y 144,13 tok/s (B=16 K=3) en el equipo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SilInkling 1.0 | 26,39B totales / 5,35B activos (K=3) | no disponible | Apache 2.0 | Hugging Face, repo 12,1 GB, motor `custom-cuda` |
| Inkling-2-Mini (base) | 26,39B totales / 5,35B activos (K=3) | no disponible | Apache 2.0 | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion disponible es frente a su propio modelo base Inkling-2-Mini y frente a la version anterior del motor (mejora de 2,17x en throughput a B=1 K=3). No se dispone de datos de otros modelos MoE comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No soporta vision, audio ni entrenamiento; es exclusivamente un modelo de generacion de texto.
- La licencia Apache 2.0 se hereda de Inkling-2-Mini; el uso comercial esta permitido, pero conviene revisar la licencia original enlazada.
- El motor esta escrito para CUDA `sm_86` (Ampere) y AVX-512; no hay validacion publicada para otras arquitecturas de GPU ni CPU sin AVX-512.
- Varias verificaciones en vivo no alcanzan los umbrales pre-registrados: `collapse_kv_1pass` A/B, split-KV a B=2, NLL de GSM8K a K=4 y deriva adaptativa WT2. El autor lo declara como disclosure.
- El cold stall del 31,65% implica que cerca de un tercio del tiempo de inferencia se pierde esperando expertos frios desde RAM del host.
- El formato de pesos `.slqi` es propietario y requiere el motor `custom-cuda` de Moissanite-Labs/silqing; no es compatible con herramientas estandar como llama.cpp o vLLM.
- Riesgo de alucinacion y sesgos: no hay informacion disponible especifica sobre sesgos o tasas de alucinacion en la documentacion proporcionada.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SilInkling-1.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia heredada: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Repositorio del motor: https://github.com/Moissanite-Labs/silqing
- Coleccion Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
