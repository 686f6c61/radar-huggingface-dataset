# loom-fun/ggml-org-LFM2.5-24B-A2B-loom

## Resumen

LFM2.5-24B-A2B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Liquid AI, distribuido originalmente en formato GGUF por el repositorio ggml-org. La ficha que nos ocupa, loom-fun/ggml-org-LFM2.5-24B-A2B-loom, no es un modelo nuevo ni un fine-tune de pesos: es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF sin modificar `LFM2.5-24B-A2B-Q4_K_M.gguf`. El autor del paquete es loom-fun, dentro del ecosistema Loom de ROCm.

El interes de esta publicacion es de infraestructura mas que de modelado: proporciona un artefacto listo para ejecutar el modelo en GPUs AMD concretas, la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), con un servidor compatible con la API de chat completions de OpenAI. El modelo subyacente es un MoE de 24B parametros totales con 2B activos por token, cuantizado en Q4_K_M, lo que lo hace viable en hardware de consumo de gama alta con memoria unificada.

La relevancia actual radica en que ofrece una alternativa medida frente a llama.cpp sobre ROCm y Vulkan en el mismo hardware, con cifras de throughput publicadas y metodologia reproducible mediante los runners de DevLab. La licencia del paquete es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el nombre del modelo base; detalles internos no disponibles |
| Parametros totales | 24B (segun denominacion del modelo base) |
| Parametros activos | 2B (segun denominacion del modelo base) |
| Longitud de contexto | Hasta 65536 tokens en la configuracion de llama.cpp ROCm del benchmark; contexto nativo del modelo no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye solo esa cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente, LFM2.5-24B-A2B, es un transformer con arquitectura de mezcla de expertos: 24B parametros totales y aproximadamente 2B activos por token, lo que reduce el coste computacional de decodificacion a cambio de requerir la memoria completa del checkpoint. El paquete Loom no modifica los pesos: sirve el GGUF original tal cual, con un preset de memoria y opciones de dispositivo especificas para las GPUs AMD objetivo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de datos ni si hubo fases de RLHF o DPO. La model card del paquete se limita al despliegue y a las mediciones de rendimiento; no documenta el entrenamiento del modelo base. Tampoco se menciona ninguna innovacion tecnica de inferencia en el propio modelo: el benchmark indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

La innovacion del paquete es de ejecucion: `loom-serve` con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`) para evitar el crecimiento elastico del backing durante la inferencia.

## Capacidades

- Generacion de texto conversacional mediante API compatible con `/v1/chat/completions`.
- Razonamiento y generacion de codigo: capacidades propias del modelo base LFM2.5, no documentadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Servicio multi-stream: el benchmark valida 4 peticiones concurrentes con decodificacion agregada.

## Casos de uso

- Despliegue local en Strix Halo: un equipo con Ryzen AI Max+ 395 puede servir el modelo con `loom-serve` y obtener unos 107 tok/s de decodificacion en prompts cortos, suficiente para asistentes interactivos en estacion de trabajo sin GPU dedicada.
- Servicio de chat en Radeon AI PRO R9700: con 32 GB de VRAM, la tarjeta aloja el checkpoint Q4_K_M y expone la API de chat completions para integrarse en aplicaciones internas.
- Procesamiento de documentos largos: con contexto de hasta 65536 tokens y prefill de unos 2847 tok/s a 32k en Strix Halo, es adecuado para resumir o extraer informacion de documentos extensos en una sola pasada.
- Atencion al cliente automatizada: la ventana de contexto larga permite conversaciones multi-turno con historial amplio; el throughput de decodificacion sostenido (76 tok/s a 32k de contexto) mantiene la latencia aceptable.
- Evaluacion de modelos MoE en hardware AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.
- Servicio concurrente ligero: con 4 streams y 214 tok/s agregados en Strix Halo, puede atender varias sesiones simultaneas en un unico nodo para prototipos y entornos de desarrollo.
- Integracion con Lemonade: `lemonade pull` permite incorporar el modelo a un stack de inferencia local gestionado, util para equipos que ya usan ese servidor.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 107.3 | +2 % | 76 % |
| Decode tok/s, contexto 2k | 102.3 | +0 % | 75 % |
| Decode tok/s, contexto 32k | 76.3 | +2 % | 78 % |
| Prefill tok/s, documento 1k | 2938.1 | +37 % | 22 % |
| Prefill tok/s, documento 2k | 3226.4 | +45 % | 24 % |
| Prefill tok/s, documento 8k | 3310.2 | +45 % | 26 % |
| Prefill tok/s, documento 16k | 3192.3 | +48 % | 27 % |
| Prefill tok/s, documento 32k | 2847.8 | +49 % | 27 % |
| 4 streams, decode agregado tok/s | 214.2 | +32 % | 39 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

La tabla correspondiente a Radeon AI PRO R9700 (gfx1201) aparece truncada en la informacion disponible, por lo que no se reproducen sus cifras. La roofline se calcula para Strix Halo a 216 GB/s y 59 TFLOP/s; el techo de 4 streams asume que las cuatro secuencias enrutan a los mismos expertos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint Q4_K_M de un MoE de 24B requiere aproximadamente 13-15 GB solo para pesos; el contexto de 65536 tokens anade cache KV y el pool fijo reserva memoria por adelantado. En Strix Halo se usa memoria unificada.
- GPUs validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para RTX 4090 ni otras GPUs NVIDIA en este paquete; el artefacto esta orientado a AMD.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`), `loom-fetch` para descarga, y Lemonade mediante `lemonade pull`. No se menciona soporte de vLLM, TGI, Ollama o llama.cpp para este paquete concreto, aunque el GGUF subyacente es compatible con llama.cpp.
- Latencia y throughput: ver tabla de benchmarks; en Strix Halo, 107.3 tok/s de decodificacion en prompt corto y 214.2 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LFM2.5-24B-A2B (este paquete) | 24B | 2B | hasta 65536 en la config del benchmark | MIT | GGUF Q4_K_M + Loom | Optimizado para GPUs AMD via Loom |
| LFM2.5-24B-A2B (ggml-org, base) | 24B | 2B | no disponible | MIT (heredada) | GGUF | Checkpoint original sin empaquetar |
| llama.cpp ROCm / Vulkan (motor) | n/a | n/a | 65536 / 36864-147456 segun backend | MIT | n/a | Referencia de rendimiento en el mismo hardware |

No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado a hardware AMD especifico (gfx1151 y gfx1201); no hay garantia de funcionamiento en otras GPUs.
- No hay decodificacion especulativa: no existe cabeza MTP en el GGUF ni drafter publicado, lo que limita el throughput maximo alcanzable.
- El rendimiento de prefill queda lejos de la roofline (22-27 %), por lo que prompts muy largos siguen siendo costosos pese a la mejora frente a llama.cpp.
- Las mediciones de llama.cpp se tomaron en una fecha distinta (2026-11-13) y en jobs diferentes a los de Loom (2026-11-30); no es una comparacion en la misma sesion.
- El margen de ruido del mismo runner es de +-3 %, por lo que las diferencias de +0 % y +2 % en decodificacion deben considerarse empates.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- La licencia MIT del paquete permite uso comercial, pero conviene verificar las condiciones del modelo base LFM2.5 de Liquid AI por si imponen restricciones adicionales.
- El contexto nativo del modelo no esta documentado; los 65536 tokens corresponden a la configuracion del servidor en el benchmark, no necesariamente al maximo entrenado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/ggml-org-LFM2.5-24B-A2B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/LFM2.5-24B-A2B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46493551846
- Run de benchmark llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300381
