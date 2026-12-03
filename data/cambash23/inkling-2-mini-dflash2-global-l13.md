# cambash23/Inkling-2-Mini-DFlash2-Global-L13

## Resumen

Inkling-2-Mini-DFlash2-Global (L13) es un modelo borrador (draft model) de decodificación especulativa publicado por el usuario cambash23, derivado de incoai/Inkling-2-Mini-DFlash2 y diseñado para acelerar la inferencia de thinkingmachines/Inkling-2-Mini. No es un modelo de lenguaje autónomo: se ejecuta dentro de un motor de decodificación especulativa (inkling-cmp-engine v1.3.0 o superior) y propone bloques paralelos de tokens que el modelo objetivo verifica de forma sin pérdida. Su innovación principal es la extensión del contexto de borrador hasta 262.144 tokens mediante atención global híbrida.

El modelo parte de un borrador de 5 capas con ventana deslizante de 2.048 tokens y convierte las capas 1 y 3 en atención global completa (global_rope_theta = 1.000.000), manteniendo atención deslizante en las capas 0, 2 y 4. Con 494.983.424 parámetros y un repositorio de 1,0 GB en safetensors, emplea difusión de bloques paralela con block_size = 8 y un selector de candidatos bilineal de rango 256 calibrado mediante destilación de contexto largo anclada al modelo original.

La relevancia actual reside en que permite decodificación especulativa sin pérdida sobre ventanas de contexto muy largas, un escenario donde los borradores tradicionales de ventana deslizante pierden eficacia. Está optimizado para hardware NVIDIA CMP 170HX (sm_80) y su licencia Apache 2.0 facilita su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de difusión de bloques paralela (draft model); 5 capas con mapa sliding/full/sliding/full/sliding |
| Parametros totales | 494.983.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | KV de borrador en FP8 (E4M3); pesos en safetensors (BF16 presumiblemente); no se detallan otras cuantizaciones de pesos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de difusión de bloques (block diffusion) de 5 capas con hidden_size = 2304, 32 cabezas Q y 8 cabezas KV (head_dim = 128), convoluciones agrupadas dinámicas de 2 taps y un selector de candidatos bilineal de rango 256. El mapa de capas es [sliding_attention, full_attention, sliding_attention, full_attention, sliding_attention], con sliding_window = 2048 y global_rope_theta = 1.000.000 en las capas globales (1 y 3). Los taps objetivo son las capas [5, 23, 41, 48] del modelo objetivo.

El entrenamiento parte de incoai/Inkling-2-Mini-DFlash2 y aplica destilación de contexto largo anclada al modelo original (stock-anchored long-context distillation) para calibrar el selector de candidatos y extender el contexto efectivo del borrador más allá de los 2.048 tokens de la variante original. La verificación es 100 % sin pérdida: argmax codicioso exacto y muestreo de rechazo/residual de Leviathan exacto, preservando idénticamente la distribución de salida de thinkingmachines/Inkling-2-Mini. No se detallan en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa paralela por bloques (block_size = 8).
- Verificación sin pérdida frente al modelo objetivo, con preservación exacta de la distribución (greedy y muestreo residual).
- Soporte de contexto largo de hasta 262.144 tokens mediante atención global híbrida.
- Gestión de KV paginada con tabla de páginas global de 1.024 tokens compartida de forma perezosa.
- Ejecución en el motor inkling-cmp-engine v1.3.0+ con API de servidor (ink-server).
- No es un modelo de chat ni de instrucciones por sí mismo: no genera respuestas finales de forma autónoma.
- Capacidades multilingües: no disponible.

## Casos de uso

- Aceleración de inferencia en producción: se usa como borrador dentro de inkling-cmp-engine para multiplicar el throughput de thinkingmachines/Inkling-2-Mini; en la matriz de decodificación alcanza hasta 1.559,5 tok/s agregados con 8 usuarios en cargas de listas.
- Agentes de contexto largo: con 262.144 tokens de contexto de borrador permite decodificación especulativa en sesiones de agente con prompts de decenas de miles de tokens, donde los borradores de ventana deslizante pierden eficacia.
- Procesamiento de documentos extensos: un prompt frío de 246.393 tokens más 256 tokens de decodificación logra 4.723 tok/s de prefill y 135,5 tok/s de decodificación especulativa (2,0× frente a no especulativo).
- Replay multi-turno de agentes: en una prueba de 343 peticiones con contexto mediano de ~45K tokens y 960 páginas BF16 se obtuvieron 385,4 tok/s (N=4, T=0) y 384,7 tok/s (N=8, T=1,0) sin errores.
- Despliegue en hardware de coste contenido: optimizado para una única NVIDIA CMP 170HX de 64 GB (sm_80), con footprint de KV de borrador de 3,97 GiB (504 páginas) a 5,81 GiB (960 páginas) en FP8.
- Servicio multi-sesión: la tabla de páginas global compartida permite atender hasta 8 sesiones concurrentes dejando 996 páginas BF16 de KV objetivo (1,02M tokens) o 1.789 páginas FP8 (1,83M tokens) en una CMP 170HX de 64 GB.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar atención global híbrida en borradores y verificación sin pérdida.

## Benchmarks y rendimiento

Matriz de decodificación MiaAI-Lab (T=0, 400 tok/usuario, reasoning_effort=none, CHUNK=12288, 928 páginas BF16 = 950K KV), en dos tarjetas CMP 170HX:

| Carga | 6D agg (dec) tok/s | 67 agg (dec) tok/s | TTFT mediana (6D / 67) |
|---|---:|---:|---:|
| 1u lists | 396,0 (418,8) | 376,8 (397,6) | 56 ms / 60 ms |
| 1u code | 250,0 (259,9) | 246,7 (256,4) | 62 ms / 64 ms |
| 1u prose | 214,7 (221,2) | 203,2 (209,2) | 58 ms / 59 ms |
| 2u lists | 637,6 (714,5) | 630,6 (704,1) | 108 ms / 108 ms |
| 2u code | 385,9 (454,1) | 405,8 (462,1) | 118 ms / 118 ms |
| 2u prose | 358,9 (380,1) | 325,0 (370,4) | 114 ms / 116 ms |
| 4u lists | 1.081,8 (1.231,0) | 1.031,9 (1.165,0) | 132 ms / 134 ms |
| 4u code | 608,2 (697,7) | 561,8 (680,1) | 154 ms / 156 ms |
| 4u prose | 577,6 (632,7) | 528,6 (581,9) | 142 ms / 144 ms |
| 8u lists | 1.559,5 (1.800,9) | 1.575,3 (1.823,1) | 169 ms / 171 ms |
| 8u code | 852,9 (1.086,0) | 822,3 (1.041,0) | 203 ms / 204 ms |
| 8u prose | 835,7 (938,8) | 834,9 (919,7) | 186 ms / 187 ms |

Resultados adicionales de contexto largo y agentes:

| Escenario | Resultado |
|---|---|
| Prompt frío de 246.393 tokens + 256 tok decode (180 W, 6D) | 4.723 tok/s prefill; 135,5 tok/s decode especulativo (2,0× vs 68,0 tok/s no especulativo) |
| Benchmark de agente 4×45K batched (140 W, 67) | 532,89 tok/s (5,592 tok/rd); +28,3 % vs DSpark (415,32 tok/s); +13,5 % vs DFlash2 stock solo SWA |
| Replay multi-turno (140 W, 343 reqs, ~45K ctx mediano, 960 páginas BF16) | 6D N=4 T=0: 385,4 tok/s (p99 TTFT 2,95 s); N=8 T=1,0: 384,7 tok/s (p99 TTFT 4,26 s) |

## Requisitos de hardware

- VRAM estimada: el borrador ocupa un arena de KV FP8 (E4M3) de 3,97 GiB con 504 páginas o 5,81 GiB con 960 páginas en 8 sesiones; el repositorio de pesos es de 1,0 GB.
- GPU recomendada: NVIDIA CMP 170HX de 64 GB (sm_80), validada en variantes 6D (1.728 MHz HBM) y 67 (1.458 MHz HBM).
- Cabe en GPU de consumo: no disponible; la información solo documenta despliegue en CMP 170HX.
- Opciones de despliegue: inkling-cmp-engine v1.3.0+ mediante ./start.sh o el binario ink-server con flags --draft-dflash2, --draft-ctx 262144, --kv-pages 960, --prefill-chunk 8192 y --lookup 8. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT mediana entre 56 ms y 204 ms según carga y tarjeta; decodificación agregada de 214,7 a 1.559,5 tok/s en la matriz de 1 a 8 usuarios.
- Presupuesto de KV objetivo por tarjeta de 64 GB: 996 páginas BF16 (1,02M tokens) o 1.789 páginas FP8 (1,83M tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de borrador | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2-Global (L13) | 494,98M | 262.144 | referencia (532,89 tok/s en agente 4×45K) | apache-2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (stock) | no disponible | 2.048 (5 capas SWA) | −13,5 % en agente 4×45K | no disponible | Hugging Face |
| DSpark | no disponible | no disponible | −28,3 % en agente 4×45K (415,32 tok/s) | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere un motor de decodificación especulativa compatible (inkling-cmp-engine v1.3.0+) y el modelo objetivo thinkingmachines/Inkling-2-Mini.
- La model card marca inference: false; el uso directo con transformers no está soportado.
- Solo se documenta validación en NVIDIA CMP 170HX (sm_80); el rendimiento en otras GPU no está disponible.
- Los benchmarks se han medido con configuraciones concretas (T=0, reasoning_effort=none, CHUNK=12288, páginas KV específicas); extrapolar a otras cargas puede no ser representativo.
- Idiomas soportados no disponibles; la calidad multilingüe depende del modelo objetivo.
- Riesgo de alucinación y sesgos: no aplica de forma directa al ser un borrador verificado sin pérdida, pero la salida final hereda los sesgos y alucinaciones del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo objetivo y del motor para el despliegue completo.
- El rendimiento depende de la calibración del selector de candidatos y de la configuración de páginas KV; una configuración incorrecta puede degradar la tasa de aceptación.

## Enlaces

- Hugging Face: https://huggingface.co/cambash23/Inkling-2-Mini-DFlash2-Global-L13
- Modelo base (borrador): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor: https://github.com/shanedertrain/inkling-cmp-engine/releases/tag/v1.3.0
