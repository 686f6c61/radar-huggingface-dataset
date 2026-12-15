# loom-draft/Jackrong-Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF sin modificar `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-GGUF` (concretamente el fichero `Qwen3.5-4B.Q4_K_M.gguf`). El modelo subyacente es un Qwen3.5 de 4.000 millones de parametros afinado por Jackrong con destilacion de razonamiento a partir de salidas de Claude 4.6 Opus, empaquetado para ejecutarse en GPUs AMD mediante el runtime hrx-system/Loom.

El valor del paquete es de infraestructura: permite servir el GGUF en hardware AMD (Strix Halo, gfx1151) con una API compatible con OpenAI (`/v1/chat/completions`), sin recompilar ni modificar los pesos. Es un borrador (draft runtime) generado con el commit `bbb57cca9b` de loom-port contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

La relevancia es acotada: el repo tiene 0 descargas y 0 likes, el tamano del repo es de 0,0 GB, y la propia model card indica que las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir. Debe tratarse como un artefacto experimental de portabilidad, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 4B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas Loom (`program/*.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | hrx-loom / loom-serve (borrador), backend AMD gfx1151 |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni sobre el entrenamiento: la model card solo describe el proceso de empaquetado. Se sabe que el checkpoint de origen es un Qwen3.5 de 4B afinado por Jackrong con destilacion de razonamiento (el nombre indica destilacion desde Claude 4.6 Opus), pero no se documentan en este repositorio el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica del paquete es el propio generador: loom-port (`bbb57cca9b`) compila el GGUF a programas Loom (`.loom`) contra ROCm/hrx-system `4804a0259e`, sin ningun LLM en el bucle. El paquete incluye `model.json` con los ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de las mediciones. Segun la tabla de caracteristicas, la decodificacion especulativa y el "reasoning effort" no son aplicables en esta configuracion, y el soporte de tool calling, modo razonamiento y muestreo figura como "no determinado".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento: el modelo base esta destilado para razonamiento, pero el estado de las etiquetas think en este paquete figura como "no determinado".
- Tool calling / function calling: no determinado (existe una puerta de correccion `agent` para bucles multi-turno, pero sin ejecucion registrada).
- Contexto largo: hasta 40.960 tokens por peticion, con pruebas de correccion previstas en documentos de 1k a 32k tokens.
- Salida limitada a 4.096 tokens por peticion (preset).
- Vision: no soportada en Loom, aunque el modelo upstream si la tiene.
- Audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Servir un asistente conversacional local en un equipo con AMD Ryzen AI Max+ 395 (Strix Halo): el paquete expone una API compatible con OpenAI en `127.0.0.1:8080`, de modo que clientes existentes pueden apuntar al endpoint sin cambios de codigo.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`) disenadas para comparar token a token contra una referencia de llama.cpp sobre el mismo GGUF; es util para validar el runtime antes de adoptarlo.
- Procesado de documentos de hasta 40.960 tokens en local: el preset admite contexto de 40k, adecuado para resumir o extraer informacion de contratos, informes o ficheros tecnicos en un unico turno.
- Prototipado de flujos de razonamiento destilado: al estar basado en un checkpoint afinado con destilacion de razonamiento, sirve para experimentar con respuestas razonadas en un modelo de 4B y Q4_K_M, con huella de memoria reducida.
- Integracion en Lemonade: el paquete se puede traer con `lemonade pull`, lo que facilita incorporarlo a un entorno de servidor local gestionado por Lemonade una vez que el runtime lo soporte.
- Banco de pruebas de portabilidad GGUF a AMD: util para desarrolladores que quieran comprobar como loom-port traduce un GGUF concreto a programas `.loom` y comparar el resultado con llama.cpp en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin ejecucion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- GPU: disenado para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395); no se documenta soporte para otras GPU.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 4B y el preset admite contexto de 40.960 tokens, pero no se publica la huella de memoria medida.
- GPU consumer: el objetivo declarado es un SoC AMD con memoria unificada; no hay datos para RTX 4090 ni otras consumer.
- Despliegue: `loom-serve` (build desde el commit `bbb57cca9b` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 4B | 40.960 tokens | Loom sobre GGUF | MIT | Runtime borrador, solo AMD gfx1151, sin mediciones |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-GGUF | 4B | no disponible | GGUF | no disponible en esta ficha | Checkpoint de origen, sin empaquetar para Loom |
| llama.cpp sobre el mismo GGUF | 4B | no disponible | GGUF | MIT (herramienta) | Referencia usada por las puertas de correccion de Loom |

No hay datos de rendimiento comparativo entre estas opciones en la informacion disponible; la comparativa se limita a formato, runtime y licencia.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `bbb57cca9b` contra hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven. Hay que compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: ninguna de las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene ejecucion registrada en Strix Halo; no hay garantia de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no se han vuelto a medir los resultados frente a llama.cpp en gfx1151.
- Capacidades sin determinar: tool calling, modo razonamiento y muestreo figuran como "no determinado".
- Vision no soportada en Loom aunque el modelo upstream la tenga; audio no aplica.
- Concurrencia limitada a una peticion y salida maxima de 4.096 tokens por peticion.
- Repositorio sin traccion: 0 descargas, 0 likes, tamano de repo 0,0 GB y creado/actualizado el mismo dia (15 de diciembre de 2026), lo que sugiere un artefacto de prueba.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en esta informacion; conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponibles; no hay evaluaciones publicadas para este checkpoint.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/Jackrong-Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-loom
- Checkpoint GGUF de origen: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-GGUF
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
