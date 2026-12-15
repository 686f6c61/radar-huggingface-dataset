# loom-fun-staging/Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-fun-staging` a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantizacion `UD-IQ4_XS`. No es un modelo entrenado desde cero, sino una adaptacion de inferencia: traduce el grafo del modelo base a programas Loom ejecutables mediante `loom-serve`, orientados a GPUs AMD (en concreto, la Radeon 890M, arquitectura gfx1150). El nombre indica el modelo base (Qwen4-35B-A3B, un MoE de 35.000 millones de parametros totales y 3.000 millones activos), la cuantizacion (UD-IQ4_XS) y las GPUs objetivo (780M y 890M).

El paquete resulta relevante porque habilita la ejecucion de un MoE de 35B en iGPUs AMD con memoria compartida del sistema (GTT), algo que normalmente exige GPUs dedicadas con 24 GB o mas de VRAM. Incluye decodificacion especulativa con MTP (multi-token prediction) a profundidad 3 activada por defecto, API compatible con OpenAI, soporte de tool calling y modo de razonamiento configurable. El contexto nativo del modelo base es de 1.048.576 tokens, aunque en la Radeon 890M el paquete sirve hasta 32.768 tokens por peticion debido al limite de memoria de la iGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 32.768 tokens por peticion en Radeon 890M (limite de memoria) |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF, cuantizacion de 4 bits con importancia dinamica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos por token. El paquete Loom no modifica los pesos: toma el GGUF `UD-IQ4_XS` de `unsloth/Qwen4-35B-A3B-GGUF` y genera programas `.loom` que implementan el grafo de inferencia para GPUs AMD gfx1150. El proceso de generacion se realizo con el flujo `loom-skills` sobre una Radeon 890M.

La innovacion tecnica del paquete es la decodificacion especulativa mediante MTP (multi-token prediction) a profundidad 3, activada por defecto, usando el mismo checkpoint como drafter. El servidor `loom-serve` expone una API compatible con OpenAI (`/v1/chat/completions`), gestiona un pool de memoria elastico (`--pool_backing=elastic`) dentro de un presupuesto configurable (`--memory_bytes=25000000000`, unos 25 GB) y soporta 4 peticiones concurrentes con 64 pendientes. No se proporcionan datos de entrenamiento ni de ajuste (RLHF/DPO) especificos del paquete, ya que este no entrena el modelo.

## Capacidades

- Generacion de texto con API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- Modo de razonamiento (thinking) activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort`: `low`, `high`, `xhigh` (por defecto `high`).
- Decodificacion especulativa con MTP, profundidad 3, activada por defecto.
- Concurrencia: 4 peticiones simultaneas y 64 pendientes.
- Limite de salida de 32.768 tokens (`max_tokens` preestablecido).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil con iGPU AMD: el paquete permite ejecutar un MoE de 35B en una Radeon 890M con 32 GB de RAM del sistema (GTT de 24 GiB), usando la API OpenAI para integrarlo en clientes existentes sin GPU dedicada.
- Agentes con tool calling en entornos de desarrollo: el soporte de `tools`/`tool_calls` y el bucle multi-turno permiten construir agentes que consultan APIs, ejecutan funciones o encadenan pasos de razonamiento con `reasoning_effort` ajustable.
- Generacion de codigo asistida en local: el modelo base Qwen4-35B-A3B esta orientado a codigo y matematicas, y el paquete lo expone via HTTP para integrarlo en editores o pipelines de CI/CD con peticiones concurrentes.
- Procesamiento de documentos largos: con 32.768 tokens por peticion en la 890M (y hasta 1M en hardware con mas memoria), es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo extenso.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite usar `low` para respuestas rapidas en atencion al cliente y `high`/`xhigh` para tareas de analisis o matematicas, equilibrando latencia y calidad.
- Experimentacion en investigacion sobre decodificacion especulativa: el paquete expone MTP a profundidad 3 con el mismo checkpoint como drafter, util para medir ganancias de throughput en iGPUs AMD.
- Despliegue de bajo coste en hardware de consumo: al no requerir GPU dedicada de 24 GB, permite servir un MoE de 35B en equipos con 32 GB de RAM y graficos integrados AMD, reduciendo coste frente a soluciones en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento en la Radeon 890M "no esta medido todavia" y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not measured".

## Requisitos de hardware

- VRAM/memoria estimada: presupuesto de servicio de 25.000.000.000 bytes (unos 25 GB) configurado en el ejemplo de la model card; requiere un GTT de al menos 24 GiB, lo que implica un equipo con 32 GB de RAM del sistema.
- GPU objetivo: AMD Radeon 890M (gfx1150) y Radeon 780M (segun el nombre del paquete); el paquete se genero en una 890M.
- Memoria compartida: en estas iGPUs la memoria es RAM del sistema a traves del GTT, que Linux limita por defecto a la mitad de la RAM; hay que ajustarlo con `sudo amd-ttm --set 24` (paquete `amd-debug-tools`) y reiniciar.
- GPU dedicadas: no se indica compatibilidad con A100, H100 ni RTX 4090; el paquete esta orientado a gfx1150.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete (llama.cpp se usa como referencia de correccion, no como backend del paquete).
- Latencia y throughput: no disponibles; la model card indica que el rendimiento en la 890M no esta medido.
- Concurrencia: 4 peticiones concurrentes, 64 pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M | 35B totales / 3B activos (MoE) | 1.048.576 nativos; 32.768 en 890M | MIT | Paquete Loom en Hugging Face | Orientado a iGPUs AMD gfx1150; MTP especulativo |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos (MoE) | 1.048.576 | MIT | GGUF en Hugging Face | Checkpoint sin empaquetar; usado como drafter |
| llama.cpp (referencia de correccion) | No aplica (runtime) | Depende del modelo | MIT | Runtime multiplataforma | Usado como referencia de tokens y log-probs en las puertas de correccion |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no tiene mediciones de rendimiento ni de correccion registradas en la 890M; todas las puertas figuran como "not measured", por lo que no hay evidencia publicada de calidad de salida frente a llama.cpp.
- La entrada de imagen no esta soportada por Loom, aunque el modelo upstream si la tiene.
- El contexto por peticion en la Radeon 890M se limita a 32.768 tokens por la memoria disponible, muy por debajo del contexto nativo de 1.048.576 tokens.
- Requiere configurar el GTT a al menos 24 GiB (equipo de 32 GB de RAM) y reiniciar; en equipos con menos RAM no funcionara con el presupuesto indicado.
- El muestreo (`temperature`, `top_k`, `seed`, penalizaciones) tiene estado "no determinado" en la informacion disponible, lo que supone un riesgo para produccion si se depende de control fino de la generacion.
- El modo de razonamiento esta activado por defecto; en produccion conviene desactivarlo o ajustar `reasoning_effort` para controlar latencia y coste.
- La licencia MIT del paquete no exime de revisar las condiciones del modelo base y de los datos de entrenamiento de Qwen4-35B-A3B para uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del paquete; al ser un MoE de 3B activos, el riesgo de alucinacion en tareas de conocimiento factual debe evaluarse con datos propios.
- El paquete esta en un espacio de staging (`loom-fun-staging`) con 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y a la marca de ropa Loom, no relacionados con este paquete.
