# loom-draft/unsloth-Qwen3-0.6B-loom

## Resumen

`loom-draft/unsloth-Qwen3-0.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-0.6B-GGUF`, concretamente el archivo `Qwen3-0.6B-UD-Q4_K_XL.gguf` con cuantizacion dinámica Q4_K_XL. El autor es `loom-draft` y el paquete se ha producido con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime `ROCm/hrx-system` en el commit `4804a0259e`.

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0.6 mil millones de parametros de la familia Qwen3, empaquetado aqui para ejecutarse sobre GPUs AMD mediante el runtime Loom, con foco en el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La relevancia de este repositorio no esta en el modelo en si (que es un checkpoint ya existente), sino en que demuestra una via de ejecucion alternativa a llama.cpp sobre hardware AMD, con una API compatible con OpenAI (`/v1/chat/completions`).

Se trata de un runtime en estado de borrador: los programas se generaron contra una revision de `ROCm/hrx-system` que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); empaquetado como programas Loom generados para runtime `ROCm/hrx-system` |
| Parametros totales | 0.6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_XL dinamica (`Qwen3-0.6B-UD-Q4_K_XL.gguf`); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) empaquetado como `weights.loom` y programas `program/*.loom`; incluye `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only denso de la familia Qwen3. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen3-0.6B, que no se incluye en este repositorio.

La innovacion tecnica de este paquete es el propio runtime: `loom-port` compila el checkpoint GGUF a programas Loom (`.loom`) que se ejecutan sobre `ROCm/hrx-system`, con soporte de API estilo OpenAI, un limite de 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida (preset `max_tokens`). La tarjeta menciona opciones de runtime como `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de rendimiento). No se reportan innovaciones de arquitectura del modelo en si, ya que el checkpoint GGUF se usa sin modificar.

## Capacidades

- Generacion de texto conversacional a traves de la API `/v1/chat/completions` compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / thinking: estado "no determinado"; el campo de esfuerzo de razonamiento se marca como "no aplicable".
- Decodificacion especulativa: "no aplicable" en este paquete.
- Entrada de imagen y audio: "no aplicable".
- Muestreo (temperatura, top_k, semilla): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Asistente conversacional ligero en local: el modelo cabe holgadamente en memoria y expone un endpoint compatible con OpenAI, por lo que puede servir como chatbot de desarrollo o pruebas sobre una GPU AMD con runtime Loom.
- Pruebas de integracion de runtimes alternativos: util para validar la compatibilidad de `loom-serve` y Lemonade con la API OpenAI antes de migrar cargas mayores a Loom.
- Generacion de texto de baja latencia en entornos con recursos limitados: con 0.6 mil millones de parametros y cuantizacion Q4_K_XL, el modelo es adecuado para tareas de completado corto donde la latencia importa mas que la calidad.
- Evaluacion de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`): el paquete incluye evidencia de gates que permiten comparar la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF.
- Prototipado de aplicaciones con contexto largo moderado: los 40.960 tokens de contexto permiten procesar documentos de decenas de miles de tokens en tareas de resumen o extraccion, siempre que la calidad del modelo de 0.6B sea suficiente.
- Banco de pruebas para hardware Strix Halo (gfx1151): el paquete esta orientado a medir rendimiento y correccion en el SoC Ryzen AI Max+ 395, por lo que sirve como referencia para validar el runtime antes de usarlo con modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 0.6 mil millones de parametros en Q4_K_XL el checkpoint GGUF ocupa del orden de cientos de MB, aunque la tarjeta no publica una cifra de VRAM.
- GPU recomendadas: el paquete esta orientado a GPUs AMD mediante `ROCm/hrx-system`, con foco en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el runtime Loom apunta a hardware AMD con ROCm, no a NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-0.6B-loom`), y compilacion manual de `loom-serve` desde el commit `bbb57cca9bfc4f265a3c8a32208d6b870b5eb941` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento en Strix Halo aun no se han vuelto a medir.
- Advertencia de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-0.6B-loom` | 0.6B | 40.960 tokens | MIT | Loom (`.loom`, `weights.loom`) sobre `ROCm/hrx-system` | Paquete en borrador para AMD Strix Halo; gates sin re-medir |
| `unsloth/Qwen3-0.6B-GGUF` | 0.6B | no disponible en la informacion | MIT (heredada del modelo base) | GGUF | Checkpoint fuente sin modificar; ejecutable con llama.cpp |
| Qwen3-0.6B (original) | 0.6B | no disponible en la informacion | MIT | safetensors / GGUF | Modelo base de la familia Qwen3; datos de entrenamiento no incluidos aqui |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision de `ROCm/hrx-system` (`4804a0259e`) que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir; hay que compilar `loom-serve` desde el commit `bbb57cca9b` de `loom-port`.
- Sin mediciones de rendimiento ni de correccion en Strix Halo: todas las puertas de correccion aparecen como "not yet re-measured".
- Capacidades no determinadas: tool calling, razonamiento/thinking y muestreo figuran como "not determined" en la tarjeta.
- Concurrencia limitada a 1 peticion concurrente y maximo de 4.096 tokens de salida por peticion.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo de 0.6B, la calidad y la fiabilidad factual son limitadas en comparacion con modelos mayores.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B y del checkpoint `unsloth/Qwen3-0.6B-GGUF` antes de producción.
- Dependencia de hardware AMD con ROCm: no hay soporte documentado para GPUs NVIDIA en este paquete.
- El repositorio tiene 0.0 GB de tamano reportado y 2 descargas, lo que sugiere un paquete recien publicado y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-0.6B-loom
- Checkpoint fuente: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
