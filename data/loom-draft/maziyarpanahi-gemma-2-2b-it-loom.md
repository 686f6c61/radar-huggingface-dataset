# loom-draft/MaziyarPanahi-gemma-2-2b-it-loom

## Resumen

`loom-draft/MaziyarPanahi-gemma-2-2b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `gemma-2-2b-it.Q4_K_M.gguf` de `MaziyarPanahi/gemma-2-2b-it-GGUF`, que a su vez es una cuantizacion del modelo Gemma 2 2B instruct de Google. El paquete lo publica la organizacion `loom-draft` y se ha generado con la herramienta `loom-port` (commit `40c6eb6cf9`), compilada contra ROCm/hrx-system `4804a0259e`, sin intervencion de un LLM en el proceso de generacion.

El objetivo del repositorio no es entrenar un modelo nuevo, sino ofrecer un runtime especifico para GPU AMD (etiqueta `strix-halo`, arquitectura gfx1151) que expone el modelo mediante una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque ilustra el ecosistema emergente de paquetes Loom para acelerar la inferencia de modelos abiertos en hardware AMD Ryzen AI Max+ 395, aunque se trata de un borrador de runtime: la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el commit indicado.

El modelo subyacente es Gemma 2 2B instruct, un transformer de 2.600 millones de parametros con ventana de contexto de 8.192 tokens, cuantizado en Q4_K_M. La licencia declarada del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 2, modelo base `google/gemma-2-2b-it`) |
| Parametros totales | 2.600 millones (2B, segun el modelo base Gemma 2 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `.loom` derivados de ese GGUF |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (segun la tarjeta del repositorio) |
| Formato de pesos | GGUF de origen (`gemma-2-2b-it.Q4_K_M.gguf`); empaquetado como `weights.loom` y programas `program/*.loom` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Generador | `loom-port` commit `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no implica entrenamiento adicional: es un port del checkpoint GGUF `gemma-2-2b-it.Q4_K_M.gguf` de `MaziyarPanahi/gemma-2-2b-it-GGUF` (revision `bd652ed`). La arquitectura subyacente corresponde a Gemma 2 2B instruct, un transformer denso de 2.600 millones de parametros con atencion por ventanas alterna y atencion global, disenado por Google para contexto de 8.192 tokens. Los detalles de datos de entrenamiento, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada para este paquete.

La innovacion tecnica del repositorio esta en el runtime, no en el modelo: `loom-port` genera programas `.loom` especificos para la GPU AMD Strix Halo (gfx1151) a partir de la configuracion del modelo (`llm_config.json`). El servidor `loom-serve` permite activar espera activa de finalizacion en GPU con `completion_spin_ns=4294967295` y reservar el pool de memoria de forma fija con `--pool_backing=fixed`. La tarjeta incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, entre otras) que comparan la salida frente a llama.cpp, pero todas aparecen como "not yet re-measured" para Strix Halo en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 8.192 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: no aplicable segun la tarjeta.
- Modo de razonamiento o thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable segun la tarjeta.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined" en la tarjeta.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Chat conversacional local en hardware AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente, usando la GPU integrada del Ryzen AI Max+ 395.
- Prototipado de asistentes de texto en equipos de sobremesa: con 2.600 millones de parametros en Q4_K_M y 8.192 tokens de contexto, es adecuado para pruebas de prompts, resumenes y generacion de texto en local sin depender de la nube.
- Evaluacion de runtimes Loom frente a llama.cpp: el repositorio incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Sustitucion de `llama-server` en pipelines ya basados en la API de OpenAI: al mantener el formato `/v1/chat/completions`, se puede apuntar un cliente existente al puerto 8080 de `loom-serve` para validar compatibilidad.
- Despliegue con Lemonade: el flujo `lemonade pull loom-draft/MaziyarPanahi-gemma-2-2b-it-loom` permite gestionar el paquete desde el gestor de modelos de Lemonade, aunque la tarjeta advierte de que la version publicada todavia no puede servirlo sin el `loom-serve` recompilado.
- Banco de pruebas de kernels generados: las puertas `kernel_tests` y `golden` permiten validar los kernels `.loom` generados por `loom-port` contra implementaciones de referencia y contra la salida de llama.cpp.
- Inferencia de un solo usuario en entornos de desarrollo: con concurrencia de 1 peticion y un preset de 4.096 tokens de salida, encaja en escenarios de uso individual, como generacion de borradores o asistencia en edicion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion aparecen sin ejecucion registrada para esa GPU. Tampoco se proporcionan datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en esta informacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de origen es Q4_K_M de un modelo de 2.600 millones de parametros, lo que en la practica suele situarse en torno a 2 GB de pesos, pero la tarjeta no publica una cifra de VRAM.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el backend ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no disponible en la informacion proporcionada; el paquete esta orientado a `amdgpu://` y a `loom-serve`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade como gestor (`lemonade pull ...`), con la advertencia de que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.
- Parametros de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput estimados: no disponibles; la tarjeta indica que las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-gemma-2-2b-it-loom` (este paquete) | 2.600 M (Gemma 2 2B) | 8.192 tokens | Loom (`.loom`, `weights.loom`) sobre GGUF Q4_K_M | MIT | Borrador; requiere `loom-serve` recompilado |
| `MaziyarPanahi/gemma-2-2b-it-GGUF` | 2.600 M | 8.192 tokens | GGUF Q4_K_M | MIT (segun el paquete) | Publicado en Hugging Face; ejecutable con llama.cpp |
| Gemma 2 2B instruct (Google) | 2.600 M | 8.192 tokens | safetensors / GGUF / multiples runtimes | Terminos de Gemma | Ampliamente disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias de velocidad o calidad entre estas opciones.

## Limitaciones y advertencias

- Es un borrador de runtime: la tarjeta advierte de que los programas provienen de `loom-port` `40c6eb6cf9` y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; hasta que exista una release con esa revision hay que compilar `loom-serve` manualmente.
- Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de correccion numerica frente a llama.cpp en esa GPU.
- El muestreo aparece como "not determined": no hay confirmacion de que temperature, top_k, seed y penalizaciones se comporten como se especifica.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta su uso en cargas de servidor multiusuario.
- Sin soporte de tool calling, modo de razonamiento, decodificacion especulativa, vision ni audio segun la tarjeta.
- La licencia MIT declarada en el paquete puede no reflejar los terminos del modelo base Gemma 2 de Google; conviene revisar los terminos de uso de Gemma antes de un despliegue comercial.
- No se declaran idiomas soportados en la informacion disponible; el comportamiento multilingue del modelo base no esta verificado en este paquete.
- El tamano del repositorio figura como 0,0 GB en los metadatos de Hugging Face, lo que no refleja el tamano real de los pesos; conviene verificar los ficheros antes de descargar.
- No hay datos de sesgos ni de riesgo de alucinacion especificos de este paquete en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-gemma-2-2b-it-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/gemma-2-2b-it-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
