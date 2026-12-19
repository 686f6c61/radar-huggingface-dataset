# loom-draft/ggml-org-SmolLM3-3B-loom

## Resumen

SmolLM3-3B para AMD Loom es un paquete de ejecucion (`.loom` y `model.json`) generado por el proyecto loom-port a partir del checkpoint GGUF sin modificar `ggml-org/SmolLM3-3B-GGUF` (concretamente `SmolLM3-Q4_K_M.gguf`). No es un modelo nuevo ni un fine-tuning: es un port del modelo base SmolLM3-3B de HuggingFaceTB al runtime Loom de ROCm/hrx-system, orientado a GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con un contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una concurrencia de 1 peticion. Su relevancia es de nicho: permite ejecutar SmolLM3-3B en hardware AMD con el stack Loom, aunque el propio autor lo marca como runtime en borrador (draft) y la mayoria de las puertas de correctitud y las mediciones de rendimiento no se han vuelto a medir.

El modelo subyacente, SmolLM3-3B, es un transformer de 3.000 millones de parametros de la familia SmolLM3 de HuggingFace, disenado para razonamiento y generacion de codigo en un tamano compacto. La ficha siguiente describe el paquete Loom y, cuando procede, las caracteristicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM3-3B); empaquetado como programas Loom generados |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`SmolLM3-Q4_K_M.gguf`) convertido a `weights.loom` y `program/*.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), via ROCm/hrx-system |
| Version de runtime | hrx-loom 0.3.0 (no sirve el paquete; requiere build desde commit de loom-port) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el checkpoint GGUF `SmolLM3-Q4_K_M.gguf` de `ggml-org/SmolLM3-3B-GGUF` (commit `4965cb6`) y genera, mediante la herramienta loom-port (commit `c78994a957`), un conjunto de programas `.loom` y un fichero `weights.loom` que el runtime Loom ejecuta sobre GPUs AMD. La generacion se hizo "solo con el generador, sin LLM en el bucle", segun la model card.

El modelo base SmolLM3-3B es un transformer denso de 3B parametros. La model card del paquete no detalla datos de entrenamiento, composicion del dataset ni si hubo RLHF/DPO; esa informacion corresponde a la ficha del modelo original y no esta disponible en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas del runtime Loom mas alla de las opciones de ejecucion (`completion_spin_ns` para espera activa de completions en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado).

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: no determinado en la model card del paquete.
- Razonamiento / thinking: no determinado en la model card del paquete.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplica.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete permite levantar un endpoint OpenAI-compatible con `loom-serve` o Lemonade y consumirlo desde aplicaciones existentes sin cambiar el codigo cliente, aprovechando la GPU integrada del Ryzen AI Max+ 395.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o consultar contratos, informes o codigo fuente extensos sin salir del equipo, siempre que la salida quepa en 4.096 tokens.
- Generacion y explicacion de codigo en entornos de desarrollo con hardware AMD: el modelo base SmolLM3-3B esta orientado a codigo y razonamiento; el paquete lo expone via API para integrarlo en editores o scripts, aunque el soporte de tool calling no esta confirmado.
- Prototipado de pipelines de IA en GPU AMD: sirve para validar flujos de inferencia (prompting, streaming, gestion de contexto) sobre el stack Loom antes de migrar a modelos mayores o a produccion.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correctitud (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que evaluan motores de inferencia en AMD.
- Chat de soporte interno de baja concurrencia: con 1 peticion concurrente y 4.096 tokens de salida, encaja en escenarios de un solo usuario o demos internas, no en servicios con trafico simultaneo alto.
- Educacion e investigacion: permite experimentar con un modelo de 3B cuantizado en Q4_K_M en hardware de consumo AMD sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 3B, lo que en la practica ronda los 2 GB de pesos, mas overhead de contexto y runtime (estimacion orientativa, no confirmada en la model card).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system.
- GPU recomendadas: no se documentan otras; el paquete esta generado y probado para el target Strix Halo.
- Compatibilidad con GPU consumer: el hardware objetivo es un APU AMD; no hay datos para NVIDIA ni para GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (build desde el commit `c78994a957` de loom-port con bazel) y Lemonade (`lemonade pull loom-draft/ggml-org-SmolLM3-3B-loom`). La version publicada hrx-loom 0.3.0 no sirve el paquete todavia.
- Latencia y throughput: no disponibles (no re-medidos en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B (Loom, este paquete) | 3B | 40.960 tokens | `.loom` / Loom (AMD) | MIT | Publicado, runtime en borrador |
| ggml-org/SmolLM3-3B-GGUF | 3B | no disponible en la informacion | GGUF / llama.cpp | MIT (segun model card del paquete) | Publicado |
| Otros modelos de 3B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al GGUF original `ggml-org/SmolLM3-3B-GGUF`, del que este paquete es un port; no se han proporcionado datos de rendimiento que permitan comparar ambos en Strix Halo.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte de que los programas provienen de un commit concreto de loom-port y que hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Correctitud no verificada: todas las puertas de correctitud aparecen como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento no medido: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 peticion: no apto para servicios con trafico simultaneo.
- Salida maxima de 4.096 tokens por peticion: puede ser insuficiente para tareas generativas largas.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir soporte de function calling ni de modo thinking.
- Idiomas no disponibles: no se documenta que idiomas soporta el paquete.
- Dependencia de hardware AMD: el paquete esta generado para Strix Halo (gfx1151); no hay garantia de funcionamiento en otras GPUs.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; al tratarse de un modelo de 3B, el riesgo de alucinacion en tareas factuales es relevante y debe validarse en produccion.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime Loom antes de desplegar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-SmolLM3-3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), no relacionados con este paquete; se descartan.
