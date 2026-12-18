# loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-VL-32B-Instruct-GGUF`, en concreto la cuantizacion `Qwen3VL-32B-Instruct-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se distribuye bajo licencia MIT. No es un modelo entrenado ni un fine-tune: es una reempaquetadura del modelo base de Qwen para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientada al chip AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, Qwen3-VL-32B-Instruct, es un modelo multimodal de 32.000 millones de parametros de la familia Qwen3-VL de Alibaba Qwen, con capacidad de entrada de imagen en su version original. Sin embargo, el paquete Loom documenta explicitamente que la entrada de imagen no esta soportada por Loom, por lo que en la practica este paquete se comporta como un modelo de texto de 32B en cuantizacion Q4_K_M.

Su relevancia es acotada: se trata de un borrador ("draft runtime") generado con `loom-port` commit `c78994a957` contra ROCm/hrx-system `4804a0259e`, y el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. Ademas, todas las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured" en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL; transformer multimodal en su version original) |
| Parametros totales | 32B (segun el nombre del modelo base: Qwen3-VL-32B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El paquete se genera a partir del checkpoint `Qwen3VL-32B-Instruct-Q4_K_M.gguf` del repositorio `Qwen/Qwen3-VL-32B-Instruct-GGUF` (revision `e3e1fe0`) mediante la herramienta `loom-port`, que compila los programas `.loom` y el fichero `weights.loom` sin modificar los pesos y sin bucle de LLM en la generacion ("the generator alone, no LLM in the loop").

El modelo base Qwen3-VL-32B-Instruct es un modelo multimodal de la familia Qwen3-VL, pero la model card del paquete Loom indica que la entrada de imagen no esta soportada por el runtime Loom ("not supported by Loom (the upstream model has it)"). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa (marcada como "not applicable") ni modo de razonamiento (marcado como "not applicable").

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Concurrencia de 1 peticion simultanea.
- Limite de 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / thinking: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (aunque el modelo original la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado "not determined".

## Casos de uso

- Inferencia local de texto en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse en el chip AMD Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, aprovechando la cuantizacion Q4_K_M para caber en memoria unificada.
- Sustitucion de llama.cpp en entornos ROCm: ofrece una API compatible con OpenAI para integrar el modelo en aplicaciones existentes que ya hablan el protocolo de chat completions.
- Procesamiento de documentos largos de hasta ~40k tokens: el contexto de 40.960 tokens por peticion permite resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Generacion de respuestas conversacionales de hasta 4.096 tokens: adecuado para asistentes de chat de un solo turno o conversaciones cortas.
- Evaluacion y benchmarking de runtimes alternativos: util para comparar el rendimiento de Loom frente a llama.cpp con el mismo GGUF, aunque las mediciones actuales no estan publicadas.
- Pruebas de integracion con Lemonade: el paquete se puede descargar con `lemonade pull`, aunque el autor advierte de que la version publicada de Lemonade todavia no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo es de 32B en cuantizacion Q4_K_M, lo que en la practica ronda los 18-20 GB de pesos, aunque la model card no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA ni para otras GPUs AMD distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (hrx-loom), Lemonade (`lemonade pull`), y compilacion manual con Bazel del commit `c78994a957` de `loom-port`.
- Latencia y throughput: no disponibles (no re-medidos en Strix Halo).
- Ajustes recomendados por el autor: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom | 32B | 40.960 tokens | Loom (GGUF Q4_K_M) | MIT | Borrador, runtime no publicado |
| Qwen/Qwen3-VL-32B-Instruct-GGUF | 32B | no disponible | GGUF | MIT (segun el paquete) | Publico en Hugging Face |
| Qwen3-VL-32B-Instruct (original) | 32B | no disponible | safetensors | no disponible | Publico en Hugging Face |

La comparativa se limita al modelo base y su version GGUF, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` commit `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de correccion y las comparativas frente a llama.cpp aparecen como "not yet re-measured" en Strix Halo.
- Entrada de imagen no soportada: aunque el modelo base es multimodal, Loom no soporta imagenes, por lo que se pierde la capacidad vision del modelo original.
- Tool calling y muestreo sin determinar: el estado de estas capacidades es "not determined", lo que impide garantizar su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea.
- Limite de 4.096 tokens de salida por peticion.
- Sin informacion sobre sesgos, alucinacion ni idiomas soportados en la documentacion proporcionada.
- Licencia MIT declarada en el paquete, pero no se detallan restricciones adicionales del modelo base.
- El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos no estan incluidos directamente o se descargan por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
