# Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen

Lottolabs publica este paquete de pesos cuantizados de Qwen4-35B-A3B adaptado para ejecutarse en un acelerador Tenstorrent Blackhole P150 con 32 GiB de DRAM, con el perfil de cuantización mixta BFP4/BFP8 identificado como P150 en la nomenclatura del autor. El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, según la denominación A3B. El repositorio ocupa 15,7 GB y se distribuye bajo licencia Apache 2.0.

El paquete está diseñado para servirse mediante un servidor compatible con la API de OpenAI sobre una única tarjeta Blackhole P150, e incluye perfiles de ejecución diferenciados (single, multi, mmap, vision, video, 262k y 524k) que ajustan el uso de memoria y la estrategia de atención según el caso.

La relevancia de esta ficha radica en que documenta el rendimiento real medido del release r8.1 sobre hardware Tenstorrent, con datos de latencia de prefill y velocidad de decodificación para prompts de 2K a 125K tokens, además de correcciones importantes en la gestión del estado recurrente de Gated DeltaNet que afectaban a la fidelidad de prompts largos en versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención recurrente Gated DeltaNet y atención por sparse attention en contextos largos (según model card) |
| Parametros totales | 35.000 millones (35B, modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (3B, modelo base Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 524.000 tokens en perfiles long-context (single-524k); 125K y 262K documentados en benchmarks y perfiles |
| Tipos de cuantizacion | Mixta BFP4/BFP8 (formato nativo Tenstorrent BFP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato de paquete Tenstorrent tt-model (no GGUF ni safetensors estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card del paquete hace referencia explícita a un estado recurrente de Gated DeltaNet que se actualiza cada 32 tokens, lo que indica un componente híbrido entre atención estándar y atención lineal recurrente. Para prompts largos activa sparse attention, según se indica en las notas de rendimiento del release r8.1.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor tampoco documenta innovaciones de entrenamiento propias; las innovaciones descritas corresponden a la implementación de inferencia en Tenstorrent (paso hyper-connection fusionado adaptado de olofj/tt-metal, kernel de estado recurrente con salida bit-idéntica, y sparse attention tras prompts de 73.728 tokens).

## Capacidades

- Generación de texto autoregresiva mediante servidor compatible con la API de OpenAI.
- Razonamiento y código: los benchmarks de rendimiento se midieron con texto de prosa, código y RFC.
- Capacidad multimodal: el paquete declara el tag multimodal y dispone de perfiles single-vision, multi-vision, single-video y multi-video.
- Soporte de contextos muy largos: hasta 524K tokens en perfiles dedicados, con sparse attention a partir de prompts de 73.728 tokens (98.304 en single-no-mtp).
- Decodificación especulativa: presente en el perfil por defecto (existe perfil single-no-mtp sin MTP).
- Modo thinking: el benchmark se realizó con thinking off; el modelo base soporta este modo.
- Multi-usuario concurrente: el perfil multi atiende hasta cuatro usuarios con longitudes diferentes simultáneamente.
- Capacidad de agentes y tool calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con conversaciones largas: el perfil multi atiende hasta cuatro usuarios concurrentes con prompts de hasta 120K y follow-ups con primer token en 0,17 s (2K) a 0,59 s (125K), adecuado para sesiones multi-turno de soporte.
- Análisis de documentos extensos en un solo paso: el perfil single procesa prompts de 125K tokens con primer token en 19,9 s y decodifica a 85 tok/s, útil para resumir contratos o informes sin trocear.
- Generación de código en entornos con hardware Tenstorrent: los 136 tok/s en código (bench script público) permiten integrar el modelo en pipelines de revisión o generación asistida en infraestructura Blackhole.
- Evaluación de viabilidad de modelos MoE en P150: el paquete incluye scripts y perfiles documentados que permiten medir latencia y throughput antes de desplegar producción.
- Procesamiento de vídeo o imagen seguido de razonamiento textual: los perfiles single-video y multi-video soportan flujos multimodales en hardware edge dedicado.
- Despliegue multi-tenant con SLO definidos: el perfil multi ofrece 165-168 tok/s agregados con cuatro usuarios (prompts de 1K) o 79-81 tok/s (8K), permitiendo dimensionar capacidad por inquilino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican datos de rendimiento de inferencia sobre Blackhole P150, medidos con greedy, thinking off, respuestas de 300 tokens y follow-ups de 100:

| Prompt | Primer token r8.0.1 | Primer token r8.1 | Escritura r8.0.1 | Escritura r8.1 |
|---|---:|---:|---:|---:|
| 2K | 0,98 s | 0,28 s | 100 tok/s | 115 tok/s |
| 8K | 4,02 s | 1,14 s | 98 tok/s | 113 tok/s |
| 16K | 7,90 s | 2,27 s | 92 tok/s | 107 tok/s |
| 32K | 15,7 s | 4,64 s | 85 tok/s | 100 tok/s |
| 64K | 33,2 s | 10,0 s | 76 tok/s | 89 tok/s |
| 98K | 52,5 s | 15,8 s | 69 tok/s | 94 tok/s |
| 125K | 66,6 s | 19,9 s | 65 tok/s | 85 tok/s |

| Test (scripts/bench.py) | r8.0.1 | r8.1 |
|---|---:|---:|
| Prosa, una petición | 104 tok/s | 127 tok/s |
| Código, una petición | 111 tok/s | 136 tok/s |
| Prompt 4K, primer token | 2,20 s | 0,67 s |
| Prompt 16K, primer token | 8,78 s | 2,52 s |
| 4 peticiones concurrentes, single | 94 tok/s | 120 tok/s |
| 4 peticiones concurrentes, multi | 131 tok/s | 165 tok/s |

## Requisitos de hardware

- Una única tarjeta Tenstorrent Blackhole P150 con 32 GiB de DRAM (requisito principal documentado).
- No se indican requisitos para GPUs NVIDIA/AMD; el paquete es específico para el formato BFP de Tenstorrent.
- No se documenta compatibilidad con GPU de consumo; no disponible.
- Opciones de despliegue: servidor compatible con OpenAI incluido en el paquete Tenstorrent (tt-model-catalog); vLLM aparece como tag pero no se detalla la integración.
- Perfiles disponibles: single, single-no-mtp, single-mmap, multi-mmap, single-vision, multi-vision, single-video, multi-video, single-262k, single-262k-video y single-524k.
- Latencia y throughput: primer token de 0,28 s (2K) a 19,9 s (125K) en single; decodificación de 85 a 115 tok/s (single) o 79-168 tok/s agregados (multi, 1-4 usuarios).
- Perfil single-mmap lee su tabla desde SSD: cuando los datos no están en memoria, un prompt de 32K tarda 13 s frente a la alternativa en memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Rendimiento documentado |
|---|---|---|---|---|---|
| Lottolabs Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 (este) | 35B totales, 3B activos | hasta 524K | Apache 2.0 | Tenstorrent Blackhole P150 (32 GiB) | 85-136 tok/s según perfil; primer token 0,28-19,9 s |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | GPU estándar | no disponible |
| MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark | 35B totales, 3B activos | no disponible | no disponible | NVIDIA DGX Spark | Scripts de benchmark públicos; cifras no incluidas |

No se dispone de datos comparativos de calidad ni de cifras de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- En versiones anteriores del paquete (r8.0.1 y anteriores), el estado recurrente Gated DeltaNet se actualizaba cada 32 tokens con ~10 bits significativos, perdiendo hasta un 41 % de fidelidad tras 94K tokens de prompt; r8.1 corrige este comportamiento, pero el paquete exige actualización desde cualquier release anterior.
- Un caso concreto es más lento en r8.1: dos usuarios con prompts de 120K y dos con 1K simultáneamente rinden 3,2 % menos por paso con sparse attention frente a dense attention (28,9 vs 29,8 ms).
- El perfil single-mmap depende del estado de la caché SSD; sin datos en memoria, la latencia de prompt puede multiplicarse por más de 2,5.
- El paquete está fuertemente ligado a hardware Tenstorrent; no es directamente portable a GPUs convencionales por el formato BFP y la integración tt-model.
- No se documentan idiomas soportados; la evaluación solo cubre textos en inglés (prosa, código, RFC).
- Licencia Apache 2.0: uso comercial permitido con atribución, pero conviene revisar el NOTICE del paquete respecto a contribuciones de terceros (olofj/tt-metal).
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados en la información disponible.
- Descargas del repositorio: 0 en el momento de la consulta; verificabilidad en producción limitada por falta de adopción documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Scripts de benchmark público (MiaAI-Lab): https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Fork de referencia tt-metal (olofj): https://github.com/olofj/tt-metal (commit dcc2c0c43584, Apache-2.0)
