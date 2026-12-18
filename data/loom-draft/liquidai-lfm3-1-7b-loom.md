# loom-draft/LiquidAI-LFM3-1.7B-loom

## Resumen

`loom-draft/LiquidAI-LFM3-1.7B-loom` es un paquete de despliegue para el runtime Loom de AMD, no un modelo entrenado desde cero. Se genera a partir del checkpoint GGUF original `LiquidAI/LFM3-1.7B-GGUF` (concretamente la variante `LFM3-1.7B-Q4_K_M.gguf`) mediante la herramienta `loom-port`, que produce programas `.loom` y una tarjeta `model.json` sin modificar los pesos. El modelo base es LFM3-1.7B de Liquid AI, un transformer de 1.700 millones de parametros con licencia MIT.

Su relevancia es de infraestructura: permite ejecutar un GGUF de 1.7B sobre GPUs AMD Strix Halo (APU con memoria unificada) a traves de `loom-serve` o Lemonade, con un rendimiento de decodificacion que el autor situa entre un 6 % y un 15 % por encima de llama.cpp ROCm en contextos cortos y medios, aunque por debajo en prefill de documentos largos (hasta -73 % a 32k tokens). Es un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de `loom-port` y no funciona con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin esa compilacion.

El repositorio tiene un tamano de 0,0 GB, 68 descargas y 0 likes en el momento de la consulta. No se proporciona informacion sobre el pipeline, los idiomas soportados ni resultados de benchmarks de calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI LFM3; detalles de arquitectura no disponibles) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el GGUF `LFM3-1.7B-Q4_K_M.gguf` de Liquid AI en un formato de ejecucion propio de Loom. La arquitectura subyacente es la del LFM3-1.7B de Liquid AI, un transformer de 1.7B parametros; la model card no detalla capas, atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica del modelo base en la informacion disponible.

La innovacion del paquete esta en el runtime: `loom-port` (commit `c78994a957`) genera kernels y programas `.loom` compilados contra ROCm/hrx-system (`4804a0259e`), con soporte para espera activa de completaciones en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete expone una API compatible con OpenAI en `/v1/chat/completions`, con un maximo de 1 peticion concurrente y 4.096 tokens de salida por defecto (`max_tokens` del preset). La decodificacion especulativa no esta disponible: el GGUF no incluye cabecera MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por defecto (configurable en el preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete permite servir un chat con API OpenAI sobre memoria unificada, sin GPU dedicada, usando `loom-serve` o Lemonade con el comando `lemonade pull loom-draft/LiquidAI-LFM3-1.7B-loom`.
- Procesamiento de documentos de hasta 40k tokens en un solo paso: el contexto de 40.960 tokens permite resumir o extraer informacion de documentos largos, aunque el rendimiento de prefill cae a 1.062 tok/s a 32k frente a llama.cpp, por lo que es mas adecuado para cargas interactivas que para ingesta masiva.
- Evaluacion de rendimiento de runtimes en AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm b1411 en runners DevLab Dispatch, util para comparar motores de inferencia sobre Strix Halo.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente compatible con OpenAI (SDKs, frameworks de agentes) apuntando a `http://127.0.0.1:8080`.
- Integracion en Lemonade: el flujo `lemonade pull` simplifica el despliegue en entornos de desarrollo sobre hardware AMD.
- Pruebas de regresion de kernels y runtime: el paquete documenta gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) que sirven como base para validar futuras versiones de `loom-serve`, aunque en la informacion disponible figuran sin evidencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts (mediana de 6 sesiones; ruido de +-3 %):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 150,3 | +6 % |
| Decode tok/s, contexto 2k | 145,2 | +15 % |
| Decode tok/s, contexto 32k | 115,7 | +14 % |
| Prefill tok/s, documento 1k | 5.627,5 | +6 % |
| Prefill tok/s, documento 2k | 4.932,4 | -1 % |
| Prefill tok/s, documento 8k | 3.097,5 | -36 % |
| Prefill tok/s, documento 16k | 1.915,3 | -57 % |
| Prefill tok/s, documento 32k | 1.062,3 | -73 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la model card.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch (X2-LA03-S04-D06) a 85 W.
- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M de 1.7B ocupa del orden de 1 GB, pero la model card no publica el consumo de memoria del pool de Loom.
- GPUs recomendadas: Strix Halo; no se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`). La version publicada de hrx-loom 0.3.0 no puede servir estos programas.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed`.
- Latencia y throughput: 150,3 tok/s de decode en prompt corto y 5.627,5 tok/s de prefill a 1k; 115,7 tok/s de decode a 32k y 1.062,3 tok/s de prefill a 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/LiquidAI-LFM3-1.7B-loom` | 1.7B | 40.960 tokens | 150,3 tok/s decode (Strix Halo, Loom) | MIT | HF, runtime Loom en borrador |
| `LiquidAI/LFM3-1.7B-GGUF` (modelo base) | 1.7B | no disponible | mismo GGUF; llama.cpp ROCm ~141,8 tok/s decode en prompt corto (derivado del margen +6 %) | MIT (segun el paquete) | HF |
| llama.cpp ROCm b1411 (motor, no modelo) | n/a | 65.536 configurado (`-c 65536`) | referencia de la comparativa | MIT (llama.cpp) | GitHub |

No se dispone de datos de otros modelos comparables de 1.7B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `c78994a957`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, por lo que no hay validacion publicada frente a la referencia de llama.cpp.
- Rendimiento inferior en prefill largo: hasta -73 % frente a llama.cpp a 32k tokens, lo que desaconseja su uso para ingesta de documentos extensos.
- Concurrencia limitada a 1 peticion simultanea.
- Decodificacion especulativa no disponible (sin cabecera MTP ni drafter para este modelo).
- Capacidades de tool calling, razonamiento y muestreo no determinadas.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- Licencia MIT del paquete; las condiciones del modelo base deben verificarse en `LiquidAI/LFM3-1.7B-GGUF`.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, lo que puede afectar a despliegues con otros procesos en la misma maquina.
- Tamano del repositorio reportado como 0,0 GB, lo que sugiere que los pesos no estan alojados directamente en el repo (se descargan via `loom-fetch`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM3-1.7B-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50134483296
- `info.json` con datos brutos de rendimiento: https://huggingface.co/loom-draft/LiquidAI-LFM3-1.7B-loom/blob/main/info.json
