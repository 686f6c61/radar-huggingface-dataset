# loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.6-35B-A3B-MTP-GGUF` como programas `.loom` junto a una tarjeta `model.json`, generados con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) contra ROCm/hrx-system.

El modelo subyacente es un Qwen3.6 de 35.000 millones de parametros totales y 3.000 millones activos (A3B), es decir, una arquitectura de mezcla de expertos (MoE) con decodificacion multi-token (MTP). El paquete esta orientado a hardware AMD Strix Halo y expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade.

Su relevancia es acotada pero especifica: demuestra la ejecucion de un MoE de 35B en cuantizacion Q4_K_XL sobre GPU integrada AMD con un rendimiento de decodificacion de 57,6 tokens/s en prompt corto, comparable o ligeramente superior a llama.cpp ROCm en prefill (hasta +12 % en documentos de 2k tokens). Es un artefacto en estado de borrador (draft runtime), con 70 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); el nombre indica decodificacion multi-token (MTP) en el modelo base, aunque el GGUF empaquetado no incluye cabecera MTP |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.6-35B-A3B de la familia Qwen, con arquitectura MoE: 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por token frente a un denso equivalente. El sufijo MTP hace referencia a decodificacion multi-token (multi-token prediction), una tecnica de entrenamiento que predice varios tokens futuros para acelerar la decodificacion especulativa. No obstante, la model card del paquete indica explicitamente que el GGUF empaquetado no incluye cabecera MTP y que no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible en este despliegue.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El paquete Loom en si no implica entrenamiento: es una compilacion de kernels y programas generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), con backports de runtime. La innovacion tecnica destacable es el propio runtime Loom sobre AMD Strix Halo, con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable (sin cabecera MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, adecuado para prototipos de chat con contexto de hasta 40.960 tokens.
- Procesamiento de documentos largos en local: el prefill medido alcanza 1.570 tokens/s en documentos de 8k y 1.143 tokens/s en 32k, lo que permite resumir o extraer informacion de documentos extensos sin salir del equipo.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con metodologia reproducible (mediana de 3 sesiones).
- Prototipado de agentes con contexto largo: la ventana de 40.960 tokens permite mantener historiales extensos, aunque la concurrencia de 1 peticion limita escenarios multiusuario.
- Desarrollo de kernels y compiladores para AMD: los programas `.loom` generados por `loom-port` son material de referencia para quien trabaje en el ecosistema hrx-loom.
- Inferencia de un MoE de 35B en GPU integrada: con cuantizacion Q4_K_XL y 57,6 tokens/s de decodificacion, es viable para uso interactivo individual en un equipo con Strix Halo a 85 W.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 57,6 | +0 % |
| Decode tok/s, contexto 2k | 55,9 | -1 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.329,4 | +3 % |
| Prefill tok/s, documento 2k | 1.564,8 | +12 % |
| Prefill tok/s, documento 8k | 1.570,3 | +8 % |
| Prefill tok/s, documento 16k | 1.380,1 | +3 % |
| Prefill tok/s, documento 32k | 1.143,8 | -1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Un margen dentro de +/-3 % se considera empate segun la metodologia del autor. El techo roofline no se calculo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_XL de un modelo de 35B, lo que en la practica requiere del orden de 20 GB o mas, aunque la model card no lo confirma.
- GPU objetivo: AMD Strix Halo (GPU integrada), medido en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado especificamente para el runtime Loom sobre ROCm/hrx-system.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom`) o `loom-serve` desde `hrx-loom[hf]==0.3.0`. La model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput: 57,6 tokens/s de decodificacion en prompt corto y hasta 1.570 tokens/s de prefill en documentos de 8k, con espera activa de GPU y pool de memoria fijo.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (GGUF de unsloth) | 35B totales / 3B activos | no disponible en la informacion | MIT | Hugging Face, GGUF |
| `loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom` | 35B totales / 3B activos | 40.960 tokens (preset Loom) | MIT | Hugging Face, paquete `.loom` |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 35B totales / 3B activos | configurable (`-c 65536` en el benchmark) | MIT (runtime) | GitHub, compilacion local |

La comparativa de rendimiento frente a llama.cpp ROCm se detalla en la seccion de benchmarks. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada frente a la implementacion de referencia.
- Sin cabecera MTP en el GGUF ni drafter publicado: la decodificacion especulativa no esta disponible pese al sufijo MTP del nombre.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la soporta.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por peticion.
- Tool calling y modo de razonamiento sin determinar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el paquete depende de componentes (ROCm, hrx-loom) con sus propias condiciones.
- Hardware muy especifico: las mediciones son sobre AMD Strix Halo a 85 W y no son extrapolables a otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50680479629
- `info.json` del paquete: incluido en el repositorio de Hugging Face
