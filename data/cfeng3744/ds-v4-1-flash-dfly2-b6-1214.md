# cfeng3744/DS-V4.1-Flash-DFly2-B6-1214

## Resumen

DS-V4.1-Flash-DFly2-B6-1214 es un borrador (drafter) de decodificación especulativa en bloque, paralelo y con tamaño de bloque 6 (1 token ancla más 5 tokens de borrador), entrenado para el modelo objetivo `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` y derivado de `AngelSlim/DS-V4.1-Flash-DFly2-B6`. Lo publica el usuario de Hugging Face `cfeng3744` bajo licencia Apache 2.0.

No es un modelo de generación autónomo, sino un componente de aceleración de inferencia: propone secuencias candidatas que el modelo objetivo verifica, reduciendo el coste por token generado en contextos largos. La versión v2 combinada de dos etapas de entrenamiento (alineamiento de distribución continua sobre 60.000 secuencias a 32K y alineamiento on-policy con 974.488 anclas de hasta 128K+) mejora la tasa de aceptación frente a la versión base en todo el rango de longitud de contexto.

Su relevancia actual radica en que aborda el problema de la degradación del borrador con contextos muy largos (128K–621K), un escenario típico en despliegues de producción con ventanas de contexto extendidas donde los borradores entrenados a 32K pierden eficacia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa en bloque (DFly2, block-parallel, block size 6: 1 ancla + 5 tokens de borrador) sobre `DFlyDeepseekV41DraftModel` |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; entrenado sobre anclas de 32K (etapa 1) y hasta 128K+ (etapa 2) |
| Tipos de cuantización | MXFP4 en expertos enrutados con escalas UE8M0; BF16 en atención y capas densas; etiquetas 8-bit y fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo `DFlyDeepseekV41DraftModel`, 2.392 tensores, 8,24 GiB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFly2 de bloque paralelo, con tamaño de bloque 6: un token ancla más cinco tokens de borrador por paso. Los expertos enrutados se almacenan en MXFP4 con escalas UE8M0, mientras que la atención y las capas densas permanecen en BF16. El repositorio ocupa 17,7 GB e incluye el checkpoint de servicio (8,24 GiB) junto con código de entrenamiento y evaluación.

El entrenamiento v2 consta de dos etapas ejecutadas en un nodo de 8× H20 (141 GB). La etapa 1 consistió en alineamiento de distribución continua sobre 60.000 secuencias a 32K de contexto, con un profesor vLLM TP4 en 4 GPU, un anillo de memoria Mooncake y un estudiante FSDP2 DP4 en 4 GPU, durante 6 rondas continuas con D-PACE, Hybrid LK y TV end-to-end de 6 pasos. La etapa 2 aplicó alineamiento on-policy directo dentro de la propia inferencia sin profesor, sobre 974.488 anclas reales de hasta 128K+ de contexto (el 72,2 % en el rango 64K–128K+ con posiciones YaRN RoPE reales), usando FSDP2 DP8 y Muon coalescido, completando el entrenamiento en 19,99 minutos a ~930–1.025 anclas/s. Esta segunda etapa elimina el truncamiento de contexto a 32K del profesor.

## Capacidades

- Decodificación especulativa en bloque de tamaño 6 (1 ancla + 5 tokens de borrador) para el modelo objetivo DeepSeek-V4.1-Flash.
- Aceleración de inferencia con contextos muy largos (hasta 128K+ y en servicio real hasta 128K–621K).
- Integración con SGLang mediante `TP8 + Interleave CP8`, `FlashMLA Sparse Q8`, `Humming W4A8` y operaciones DFly2 fusionadas en Triton.
- Verificación autoregresiva con `TreeFlash` y `DSV41AttentiveCorrection` sin fuga de teacher-forcing.
- Soporte de anclas on-policy con `KVLayout.V4` (grafo CUDA seguro, 131 µs/paso).
- Capacidades de tool calling y agentes multi-turno heredadas del escenario de evaluación del modelo objetivo (benchmarks `eval_tool_use`, `eval_structured_output`).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Aceleración de inferencia en producción con modelos DeepSeek-V4.1-Flash: el borrador se despliega junto al modelo objetivo en SGLang y reduce el coste por token aceptado en contextos de 32K a 128K+, con mejoras de hasta el 43 % en throughput de decodificación puro.
- Servicio de chat con contexto largo: con ventanas de 64K–128K+ y flujos multi-turno, el borrador mantiene tasas de aceptación (τ greedy de 3,34 en 64K–128K y 2,88 en 128K+) que reducen la latencia percibida del usuario.
- Agentes multi-paso con tool calling: el modelo fue evaluado en tareas de uso de herramientas de múltiples turnos a ≤ 32K, apropiado para agentes que encadenan llamadas a funciones dentro de una ventana gestionable.
- Generación estructurada JSON y texto restringido: evaluado en 128 muestras de generación estructurada con `thinking=False`, adecuado para pipelines que requieren salida constreñida con baja varianza.
- Análisis de documentos extensos (128K–621K tokens): en despliegues con 8× H20 y SGLang TP8, la latencia TTFT P50 baja un 9,6 % y el throughput de batch de decodificación sube un 23,1 % en media y un 53,8 % en pico.
- Investigación sobre decodificación especulativa: el repositorio incluye el pipeline completo (grabador en vivo, instalador de SGLang, entrenador FSDP2+Muon) para reproducir y auditar el alineamiento on-policy.

## Benchmarks y rendimiento

Evaluación de rollout autoregresivo de 5 pasos sobre 4.096 anclas on-policy disjuntas:

| Checkpoint | τ greedy global | τ TV global | LK Loss holdout | τ < 32K | τ 32K–64K | τ 64K–128K | τ 128K+ |
|---|---|---|---|---|---|---|---|
| Base `AngelSlim/DS-V4.1-Flash-DFly2-B6` | 3,1316 | 2,9858 | 4,7849 | 3,1399 | 3,4259 | 3,0297 | 2,6757 |
| Etapa 1 (`60K` offline 32K) | 3,3850 | 3,2596 | 4,6410 | 3,3161 | 3,6601 | 3,3075 | 2,7297 |
| Etapa 2 (`v2`, `974K` on-policy) | 3,4294 | 3,2962 | 4,3278 | 3,3731 | 3,7273 | 3,3384 | 2,8784 |
| Ganancia neta (v2 vs base) | +0,2978 (+9,5 %) | +0,3104 | −0,4571 | +0,2332 | +0,3014 | +0,3087 | +0,2027 |

Tasa de coincidencia greedy por slot (4.096 anclas holdout):

| Checkpoint | Slot 1 | Slot 2 | Slot 3 | Slot 4 | Slot 5 |
|---|---|---|---|---|---|
| Base | 75,39 % | 56,32 % | 43,38 % | 33,74 % | 26,39 % |
| Etapa 1 | 80,74 % | 61,33 % | 48,61 % | 37,70 % | 32,01 % |
| Etapa 2 (v2) | 81,23 % | 62,35 % | 49,44 % | 38,79 % | 33,33 % |

Servicio real 128K–621K con SGLang TP8 + Interleave CP8 (8× H20, 256 peticiones):

| Métrica | Etapa 1 (v1) | Etapa 2 (v2) | Mejora |
|---|---|---|---|
| Longitud aceptada c=1 (media 137,6K) | 2,37 (máx. 3,30) | 3,16 (máx. 4,35) | +33,4 % |
| Throughput decodificación puro c=1 | 272,2 tok/s (P50 296,2) | 389,1 tok/s (P50 410,7) | +43,0 % |
| Throughput decodificación equiv. c=64 | 397,6 tok/s | 414,7 tok/s | +4,3 % |
| Decodificación por petición c=64 (256K–621K) | 5,33 tok/s | 5,82 tok/s | +9,2 % |
| Batch de decodificación medio/pico c=64 | 459,5 / 3.021,6 tok/s | 565,5 / 4.648,5 tok/s | +23,1 % / +53,8 % |
| TTFT P50 c=64 | 5.174,1 ms | 4.679,7 ms | −9,6 % |

## Requisitos de hardware

- El checkpoint de servicio ocupa 8,24 GiB (2.392 tensores); el repositorio completo ocupa 17,7 GB.
- Entrenamiento y evaluación se ejecutaron en un nodo de 8× H20 (141 GB): 4 GPU para el profesor vLLM TP4 + 4 GPU para el estudiante FSDP2 DP4 en la etapa 1; 8 GPU FSDP2 DP8 en la etapa 2.
- Servicio real medido con SGLang `TP8 + Interleave CP8` en 8× H20; no se informa soporte en GPU de consumo.
- Opciones de despliegue documentadas: SGLang con `FlashMLA Sparse Q8`, `Humming W4A8` y operaciones DFly2 fusionadas en Triton. No se mencionan llama.cpp, Ollama ni TGI.
- La compatibilidad con vLLM se documenta en la etapa 1 (profesor TP4), no como servidor de inferencia en producción.
- Latencia y throughput medidos en el rango 128K–621K (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `cfeng3744/DS-V4.1-Flash-DFly2-B6-1214` (este) | Borrador DFly2 bloque 6 | no disponible | entrenado hasta 128K+ | τ greedy 3,4294 (v2) / 3,1316 (base) | Apache 2.0 |
| `AngelSlim/DS-V4.1-Flash-DFly2-B6` | Borrador DFly2 bloque 6 | no disponible | 32K | τ greedy 3,1316 | no disponible |
| `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` | Objetivo (no es borrador) | no disponible | hasta 128K+ | no disponible | no disponible |

No hay datos de benchmarks cruzados frente a borradores de otras familias (por ejemplo, borradores EAGLE) en la información disponible.

## Limitaciones y advertencias

- Es un borrador: no puede generar texto de forma fiable de manera independiente; su rendimiento depende del modelo objetivo `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` y de la verificación compatible (SGLang con DFly2, `TreeFlash`, `DSV41AttentiveCorrection`).
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- El entrenamiento se realizó con posiciones YaRN RoPE reales hasta 128K+; no se documenta comportamiento más allá de 128K para el propio borrador.
- La licencia Apache 2.0 del borrador es independiente de la del modelo objetivo y del modelo base; el uso comercial debe verificar la licencia de las dependencias.
- En el rango 32K–64K la τ greedy mejora menos (3,7273 frente a 3,6601 en la etapa 1) que en rangos mayores; el beneficio de la etapa 2 es más significativo por encima de 64K.
- Los números de servicio corresponden a un entorno concreto (8× H20, SGLang TP8 + Interleave CP8, FlashMLA Sparse Q8, Humming W4A8); en otras configuraciones las ganancias pueden variar.
- No se documentan idiomas soportados ni sesgos conocidos; la evaluación se limitó a tres benchmarks de ≤ 32K y a holdouts on-policy.
- La model card está posiblemente truncada: la descripción de `eval_structured_output` no finaliza en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cfeng3744/DS-V4.1-Flash-DFly2-B6-1214
- Modelo objetivo: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Modelo base del borrador: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- Pipeline de entrenamiento y evaluación (incluido en el repo): directorios `evaluation/` y `training/`
