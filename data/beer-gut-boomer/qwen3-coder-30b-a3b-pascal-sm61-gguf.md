# Beer-Gut-Boomer/Qwen3-Coder-30B-A3B-Pascal-sm61-GGUF

## Resumen

Qwen3-Coder-30B-A3B-Pascal-sm61-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El modelo base es un transformer de tipo MoE (arquitectura `qwen3moe`) orientado a generacion de codigo y razonamiento, con 30.532.122.624 parametros totales segun los metadatos del Hub. Esta variante esta reempaquetada exclusivamente para GPU NVIDIA Pascal (`sm_61`), evitando formatos que ese hardware no ejecuta bien (`BF16`, `F16`, tipos `IQ*`, `Q3_K`, `Q5_K`).

El problema que resuelve es la ejecucion de un modelo de 30B en GPUs Pascal de gama consumer y workstation (por ejemplo GTX 10xx, Tesla P40, P100), donde las cuantizaciones modernas de llama.cpp usan formatos no soportados o poco eficientes. La cuantizacion se ha generado con un pipeline de calibracion `imatrix` acumulado en `FP64` y ajuste con QDoRA en 250 pasos, fusionado en `FP64` antes del requantizado a formatos compatibles con Pascal (`Q4_K`, `Q4_1`, `Q6_K`, `Q8_0` y `F32` para normas y routers).

Es relevante por su caracter experimental: es una release temprana de comunidad ("HOT OFF THE PRESS") sin suite de benchmark completa (`N=200`) ejecutada todavia, publicada para que testers con hardware `sm_61` validen resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3moe` segun auditoria del repo) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (18,35 GiB) y Q8_0 (30,25 GiB); tensores en disco: `Q4_K`, `Q4_1`, `Q6_K`, `Q8_0` y `F32` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-Coder-30B-A3B-Instruct, un Mixture-of-Experts de la familia Qwen3-Coder con 30.532.122.624 parametros totales. La auditoria del repositorio reporta la arquitectura `qwen3moe` con `n=579` tensores y `issues=0`. No se dispone en la informacion proporcionada del numero de expertos, parametros activos, longitud de contexto nativa, volumen de tokens de entrenamientos ni del proceso de alineamiento (RLHF/DPO) del modelo original.

La innovacion de esta release es el pipeline de cuantizacion "Pascal Factory" (Tier-3): calibracion `imatrix` acumulada en `FP64` sobre pesos de alta precision, ajuste con QDoRA de 250 pasos, fusion del adaptador en `FP64` mediante CUDA FP64 y requantizado de una sola pasada a formatos lineales compatibles con `sm_61` (instrucciones DP4A). El requisito de pureza es estricto: cero tensores `BF16`, `F16`, `F64` en disco, cero `IQ*`, `Q3_K` y `Q5_K`. Los ficheros incluyen manifiesto `SHA256SUMS.txt` y ficheros `.audit.json` para verificacion.

## Capacidades

- Generacion de codigo y razonamiento sobre codigo (herencia de Qwen3-Coder-30B-A3B-Instruct).
- Razonamiento multi-paso y modo conversacional (etiqueta `conversational` en el Hub; modo "thinking" habitual en Qwen3, sin detalle en la model card).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en hardware NVIDIA Pascal `sm_61` mediante `llama.cpp` y derivados.
- Capacidades de tool calling / function calling: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en GPUs Pascal antiguas: desplegar un MoE de 30B en GTX 1080 Ti, Tesla P40 o P100 usando la variante Q4_K_M (18,35 GiB), que evita los tipos `IQ*` y el `BF16` no soportados por `sm_61`.
- Autocompletado y generacion de codigo local en estaciones de trabajo con GPU Pascal: usar Q4_K_M con `llama.cpp` u Ollama (auto-detectado por el sufijo `-Q4_K_M`) para asistencia de codigo sin depender de la nube.
- Integracion en pipelines de CI/CD con hardware legado: servir el GGUF Q8_0 (30,25 GiB) mediante un servidor compatible con API de chat para revisiones de codigo o generacion de tests.
- Evaluacion comparativa de cuantizaciones: el repo esta pensado para que la comunidad ejecute GSM8K, ARC-C, MMLU-Pro y HumanEval y compare Q4_K_M frente a Q8_0 en el mismo hardware.
- Investigacion sobre requantizado para arquitecturas antiguas: reproducir el pipeline Tier-3 (`FP64` imatrix + QDoRA + merge `FP64`) y auditar la pureza de formatos con `SHA256SUMS.txt` y `.audit.json`.
- Chat conversacional sobre codigo en entornos aislados o sin conexion: el tag `conversational` y el formato GGUF permiten ejecucion offline en una sola maquina con GPU Pascal de 24 GB o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se ha ejecutado la suite completa `N=200` sobre estos pesos y que la release se publica para que la comunidad ejecute GSM8K, ARC-C, MMLU-Pro y HumanEval.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 18,35 GiB en disco; Q8_0 ocupa 30,25 GiB. Hay que anadir overhead de contexto KV cache, no cuantificado en la informacion disponible.
- Q4_K_M cabe en GPUs de 24 GB (GTX 1080 Ti/Titan Xp, Tesla P40, P100 16 GB queda justa y podria requerir offload parcial).
- Q8_0 (30,25 GiB) no cabe en Pascal consumer de 24 GB; requiere 32 GB o mas (por ejemplo, sistemas multi-GPU o Tesla P40 de 24 GB con offload a CPU).
- GPU objetivo: cualquier NVIDIA con compute capability `sm_61` (Pascal), con aceleracion DP4A.
- Opciones de despliegue: `llama.cpp` (formato GGUF v3 nativo), Ollama (auto-deteccion por el nombre `-Q4_K_M.gguf`) y servidores compatibles con la API de `llama.cpp`. vLLM y TGI no estan indicados en la informacion proporcionada para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmark de esta release, por lo que la comparativa se limita a especificaciones y disponibilidad.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Comentario |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Pascal-sm61-GGUF (este) | 30.532.122.624 | no disponible | Q4_K_M, Q8_0 (pure Pascal `sm_61`) | Apache 2.0 | Solo hardware `sm_61`, sin benchmarks publicados |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30.532.122.624 | no disponible | Safetensors oficial | Apache 2.0 | Modelo base, sin adaptacion a Pascal |
| Otras cuantizaciones GGUF de Qwen3-Coder-30B-A3B | no disponible | no disponible | Formatos mixtos (incluyen `IQ*`, `Q5_K`) | Apache 2.0 | Pueden no funcionar o rendir peor en `sm_61` |

## Limitaciones y advertencias

- Release experimental sin validacion de calidad: no hay suite de benchmarks `N=200` ejecutada sobre estos pesos; el rendimiento frente al modelo original no esta medido.
- Restriccion de hardware: el pipeline asume NVIDIA Pascal `sm_61`; no se ha probado (segun la informacion disponible) en arquitecturas Ampere, Ada, Hopper o ROCm/Apple Silicon.
- El ajuste con QDoRA de 250 pasos puede introducir divergencias respecto al modelo base; no se documenta la magnitud de los cambios.
- Cuantizacion Q4_K_M con mezcla de tipos (`Q4_K`, `Q4_1`, `Q6_K`, `Q8_0`, `F32`): aunque el fichero se llama `-Q4_K_M`, no es un `Q4_K_M` convencional; herramientas que asuman el reparto estandar pueden reportar tamanos inesperados.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada, pero aplican los habituales en generacion de codigo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantia alguna sobre los pesos cuantizados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad todavia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-Coder-30B-A3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Coleccion Pascal Factory: https://huggingface.co/Beer-Gut-Boomer/pascal-sm-61-tuned-llm-and-engine-suite-6b201cb3437f5c528d392120
- Guia visual de arquitectura `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
