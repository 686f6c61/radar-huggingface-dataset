# ahrazzle/Silqing-2.0

## Resumen

Silqing 2.0 (publicado también como SilInkling 2.0) es una release de inferencia cuantizada del modelo `thinkingmachines/Inkling-2-Mini`, desarrollada por Moissanite Labs / Foundation-0 bajo el identificador `ahrazzle`. No se trata de un modelo entrenado desde cero, sino de una pila de cuantización e inferencia bare-metal para CUDA `sm_86` e Intel AVX-512 que reutiliza los pesos del modelo base en un archivo `.slqi` de 12,07 GB. El modelo base es un MoE de 26,39B parámetros totales (26,07B de texto, 5,35B activos con K=3), 24 capas físicas con un núcleo recurrente de 12 capas (L6..17) y 128 expertos enrutados por capa con top-8.

La aportación principal de esta release es una KV cache cuantizada con rotación Hadamard (`H_8 x Had.16.3`) sobre `head_dim = 128`, con perfiles `3bK/3bV` (3,0625 bpw) y `3bK/2bV` (2,5625 bpw), que comprimen la caché de 32K tokens a 226,62 MiB y 189,62 MiB respectivamente frente a 1.184 MiB en BF16. Además corrige el error de paridad en split-KV (de 1,055e-3 a 3,529e-05, factor 29,9x) mediante una descomposición de mantisa en tres términos para la proyección `W_o` del núcleo recurrente y merging en FP64 del online-softmax.

Es relevante para quienes necesitan desplegar un MoE de ~26B en hardware de consumo (RTX 3080 Laptop de 8 GiB) con contexto de 32K, manteniendo verificación de paridad numérica frente a FP32 y sin asignación dinámica de VRAM durante la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (12 capas L6..17), 24 capas físicas, 128 expertos enrutados por capa top-8 |
| Parametros totales | 26,39B (26,07B de texto) |
| Parametros activos | 5,35B con K=3 |
| Longitud de contexto | 32.768 tokens verificados (K=3); KV de 128K cabe en 681,62 MiB con perfil `3bK/2bV` |
| Tipos de cuantizacion | KV: `3bK/3bV` (3,0625 bpw) y `3bK/2bV` (2,5625 bpw) con centroides Lloyd-Max simétricos; pesos en archivo `.slqi` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.slqi` (archivo propietario de 12.067.738.528 B); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con 24 capas físicas, de las cuales las capas L6 a L17 forman un núcleo recurrente de 12 capas que se ejecuta en bucle. Cada capa contiene 128 expertos enrutados con activación top-8, `head_dim = 128` y `use_value_norm_no_gamma = true`, sin tensores `k_bias` de texto. Silqing 2.0 no entrena pesos nuevos: aplica una pila de cuantización e inferencia sobre el checkpoint original.

Las innovaciones técnicas de esta release son de sistemas y matemáticas numéricas. La KV cache cuantizada aplica la transformación ortogonal `R = 1/sqrt(128) (H_8 ⊗ I_16) diag(s) (I_8 ⊗ Had.16.3) diag(d)` a cada vector clave y valor, con centroides Lloyd-Max calibrados exclusivamente sobre `wikitext-2-raw-v1/validation` sin acceso al conjunto de evaluación. Para corregir el error de split-KV, la proyección `W_o` del núcleo recurrente se descompone en tres términos BF16 (`a_hi + a_mid + a_lo`) que reconstruyen precisión FP32 de 24 bits sin cargas adicionales de pesos, combinado con merging en FP64 de las particiones del online-softmax y enmascaramiento exacto del relative-bias de ventana deslizante para distancias mayores o iguales a 1024. El pool de expertos fríos en CPU usa transposición AVX2 16x16 y protección de saturación `VPMADDUBSW` con fallo cerrado para `u <= 128`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con contexto largo verificado de hasta 32.768 tokens.
- Razonamiento multi-paso mediante el núcleo recurrente de 12 capas.
- Recuperación de información en contexto largo: 100% (40/40) en Passkey Needle a longitudes de 1024 y 2048 con 5 profundidades.
- Verificación numérica de paridad frente a FP32 en inferencia (B=1, B=2, B=16).
- Soporte de decodificación por lotes (B=16 medido a 134,07 tok/s).
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Despliegue de un MoE de ~26B en GPU de consumo: con 6,122 GiB de VRAM estática para el arena de 32K tokens, el modelo cabe en una RTX 3080 Laptop de 8 GiB, lo que permite ejecutar un modelo de esta escala en hardware no profesional.
- Procesamiento de documentos largos en inglés: la ventana de 32K tokens verificada y la KV cuantizada de 226,62 MiB permiten analizar contratos, informes o artículos completos sin truncamiento, con recuperación fiable de pasajes (Passkey 40/40).
- Servicio de generación de texto por lotes: con B=16 a 134,07 tok/s en `sm_86`, es adecuado para pipelines de resumen o clasificación donde el throughput agregado importa más que la latencia individual.
- Investigación en cuantización de KV cache: los perfiles `3bK/3bV` y `3bK/2bV` con verificación de paridad FP32 sirven como banco de pruebas reproducible para estudiar el impacto de la cuantización en la calidad.
- Inferencia con restricciones estrictas de memoria: la ausencia de asignación dinámica durante 1.000 pasos de decodificación (`0 B` dynamic alloc) lo hace apto para entornos donde la fragmentación de memoria es crítica.
- Validación numérica de kernels CUDA: los mecanismos SECDED, IRIS y la verificación Freivalds `GF(2^61 - 1)` (64/64 exactos) permiten usar el modelo como referencia para comprobar la corrección de implementaciones propias.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Passkey Needle (L=1024/2048, 5 profundidades) | 100% (40/40) en ambos perfiles KV | — |
| Paridad FP32, B=1 | 1,371e-05 | — |
| Paridad FP32, B=2 (pos=0..259) | 3,529e-05 | 1,055e-3 previo (29,9x mejor) |
| Paridad FP32, B=1 (pos=0..1030, dist>=1024) | 8,392e-05 | — |
| Paridad FP32, B=16 | 2,131e-04 (16/16 top-1) | — |
| WT2 (delta nats) | +0,0124 | objetivo superado |
| Countdown (delta nats) | +0,0009 | objetivo superado |
| GSM8K (delta nats, `3bK/3bV` vs FP32 KV) | +0,0258 | 0,0058 por encima del objetivo de +0,02 |
| Throughput B=1 K=3 | 36,47 tok/s (KV cuantizada) | 39,34 tok/s (KV FP32) |
| Throughput B=16 K=3 | 134,07 tok/s (+11,0%) | 120,74 tok/s (KV FP32); objetivo 155 tok/s no alcanzado |

## Requisitos de hardware

- VRAM estática para arena de 32K tokens: 6,122 GiB (sin asignación dinámica en decodificación).
- GPU de referencia medida: NVIDIA GeForce RTX 3080 Laptop GPU (8 GiB, `sm_86`), con CPU Intel Core i9-11900H para el pool de expertos fríos.
- Requiere arquitectura CUDA `sm_86` o superior y CPU con AVX-512 o AVX2.
- Cabe en GPU de consumo de 8 GiB; no se documenta comportamiento en GPUs de mayor VRAM ni en A100/H100.
- Despliegue mediante la librería `custom-cuda` del autor (repositorio GitHub `Moissanite-Labs/silqing`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 36,47 tok/s con B=1 y 134,07 tok/s con B=16, ambos con K=3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Silqing 2.0 | 26,39B totales / 5,35B activos | 32.768 verificado | Apache 2.0 | `.slqi` | KV cuantizada, paridad FP32 verificada |
| Inkling-2-Mini (base) | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 | no disponible | Checkpoint original sin cuantizar |
| SilInkling-1.0 | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 | `.slqi` | Release previa, sin KV cuantizada ni cura de split-KV |

No se dispone de datos de benchmarks del modelo base ni de SilInkling-1.0 en la información proporcionada para comparar rendimiento de calidad.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El delta de calidad en GSM8K con KV cuantizada (`3bK/3bV`) es de +0,0258 nats, 0,0058 por encima del objetivo fijado por el autor, lo que indica una degradación medible en razonamiento matemático.
- El throughput B=1 con KV cuantizada (36,47 tok/s) es inferior al de KV en FP32 (39,34 tok/s), con un `cold_stall` de 0,3439; la cuantización no siempre mejora la latencia.
- El objetivo de 155 tok/s para B=16 en portátil no se alcanza (134,07 tok/s).
- El formato `.slqi` y la librería `custom-cuda` son propietarios del autor; no hay conversión documentada a safetensors, GGUF ni integración con ecosistemas estándar.
- Requiere hardware específico (`sm_86` y AVX-512/AVX2); no se garantiza funcionamiento en otras arquitecturas.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar los términos del repositorio original para uso comercial.
- El modelo tiene 274 descargas y 0 likes en el momento de la consulta, con verificación limitada a un único entorno de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Silqing-2.0
- Repositorio GitHub: https://github.com/Moissanite-Labs/silqing
- Colección del autor: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Release previa: https://huggingface.co/ahrazzle/SilInkling-1.0
