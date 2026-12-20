# loom-draft/mfielding92-UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-loom

## Resumen

`loom-draft/mfielding92-UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-loom` es un paquete de ejecucion para el runtime Loom de AMD, publicado por el usuario `loom-draft`. No es un modelo nuevo: contiene los programas `.loom` y la tarjeta `model.json` necesarios para servir en GPUs AMD (concretamente Strix Halo) el checkpoint GGUF sin modificar `mfielding92/UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF`, en su variante `UD-Q4_K_XL`. Los programas se generaron con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso.

El modelo subyacente, segun su nombre, es una variante de Qwen3.6 de 35B de parametros totales con 3B activos (arquitectura MoE) afinada con destilacion de razonamiento a partir de Claude 4.6 Opus. El paquete es relevante porque demuestra la viabilidad de servir modelos MoE grandes en hardware AMD de consumo profesional (Strix Halo, 85 W) con un rendimiento comparable a llama.cpp ROCm: 57,2 tok/s en decodificacion de prompt corto y hasta 1563,1 tok/s en prefill de 2k tokens.

Se trata, sin embargo, de un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y el autor indica que hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivada de Qwen3.6; detalles internos no disponibles) |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura interna del modelo base; solo indica que el checkpoint subyacente es `Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled` en cuantizacion `UD-Q4_K_XL`. Por el nombre se deduce una arquitectura MoE con 35B de parametros totales y 3B activos, afinada mediante destilacion de razonamiento a partir de Claude 4.6 Opus. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` especificos para el GGUF y el dispositivo AMD objetivo, que `loom-serve` ejecuta con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`). El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y razonamiento: el checkpoint base esta destilado para razonamiento (etiquetas think), aunque la tarjeta del paquete marca `reasoning / thinking` como "not determined".
- Tool calling / function calling: estado "not determined" en la tarjeta.
- Agentes y razonamiento multi-paso: no determinado; el limite de concurrencia es de 1 peticion simultanea.
- Capacidades multilingues: no disponibles.
- Vision: el modelo upstream la soporta, pero Loom no la soporta en este paquete (imagen de entrada marcada como no soportada).
- Audio: no aplica.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Limite de salida: 4096 tokens (`max_tokens` del preset).
- Muestreo: no determinado.

## Casos de uso

- Servicio local de chat en Strix Halo: desplegar el modelo como endpoint OpenAI-compatible en un equipo AMD con GPU integrada Strix Halo, con 40.960 tokens de contexto por peticion y 57,2 tok/s de decodificacion, adecuado para asistencia interactiva de un solo usuario.
- Procesamiento de documentos largos: el prefill de 1112,2 tok/s a 32k tokens y 1551,6 tok/s a 8k permite resumir o extraer informacion de documentos extensos en un unico pase, dentro del limite de 40.960 tokens.
- Evaluacion de runtimes alternativos a llama.cpp en ROCm: el paquete incluye metodologia reproducible (mismos prompts, mismo runner, medianas de 3 sesiones) para comparar Loom frente a `llamacpp-rocm/b1412` en tareas de decodificacion y prefill.
- Prototipado de razonamiento destilado en local: probar el comportamiento del checkpoint destilado de Claude 4.6 Opus sin salir de hardware AMD, aunque sin garantia de tool calling ni modo de razonamiento verificado.
- Integracion en Lemonade: una vez que una version de `hrx-loom` incluya el commit requerido, el paquete se instala con `lemonade pull` y se sirve como cualquier otro modelo de Lemonade.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: medir el impacto de la cuantizacion en calidad y velocidad sobre un MoE de 35B/3B activos en un unico dispositivo.

## Benchmarks y rendimiento

Medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (medianas de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 57,2 | +1 % |
| Decode tok/s, contexto 2k | 55,6 | -1 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1338,5 | -1 % |
| Prefill tok/s, documento 2k | 1563,1 | +11 % |
| Prefill tok/s, documento 8k | 1551,6 | +6 % |
| Prefill tok/s, documento 16k | 1352,9 | +1 % |
| Prefill tok/s, documento 32k | 1112,2 | -4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Un margen dentro de +-3 % se considera empate (ruido del mismo runner). No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correccion `kernel_tests` y `golden` figuran como "no evidence".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un MoE de 35B en Q4_K_XL, lo que en la practica requiere un dispositivo con memoria unificada amplia (el paquete esta orientado a Strix Halo).
- GPU objetivo: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S01-D04), limite de potencia de 85 W.
- GPU consumer: no se indica compatibilidad con RTX 4090 ni otras GPUs; el runtime es especifico de AMD (`amdgpu://`).
- Despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d`) o Lemonade una vez disponible la version de `hrx-loom` con ese commit; `hrx-loom` 0.3.0 publicado no puede servirlo.
- Latencia y throughput: 57,2 tok/s de decodificacion en prompt corto; prefill entre 1112,2 y 1563,1 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.6-35B-A3B destilado, Q4_K_XL) | 35B totales / 3B activos | 40.960 tokens (preset Loom) | 57,2 tok/s decode; 1563,1 tok/s prefill 2k en Strix Halo | MIT | Paquete `.loom` en HF; runtime en borrador |
| Mismo GGUF en llama.cpp ROCm b1412 | 35B / 3B | 65.536 tokens (`-c 65536`) | Referencia de la comparativa (margenes de -4 % a +11 % frente a Loom) | MIT | Disponible |
| Checkpoint base `mfielding92/UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF` | 35B / 3B | no disponible | no disponible | MIT | Disponible en HF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests` y `golden` no tienen evidencia registrada, por lo que no hay garantia de que las salidas coincidan con la referencia de llama.cpp.
- Tool calling, modo de razonamiento y muestreo marcados como "not determined".
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la soporte.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4096 tokens.
- El limite de contexto efectivo del preset es 40.960 tokens, inferior a los 65.536 usados en la comparativa con llama.cpp.
- No hay informacion sobre sesgos, idiomas soportados ni calidad del checkpoint destilado; el riesgo de alucinacion no esta evaluado.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el estado de borrador del runtime desaconseja su uso en produccion sin validacion previa.
- Los resultados de rendimiento se midieron en un unico tipo de dispositivo (Strix Halo a 85 W) y los runners varian entre sesiones.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mfielding92-UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-loom
- Checkpoint GGUF base: https://huggingface.co/mfielding92/UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50590048904
