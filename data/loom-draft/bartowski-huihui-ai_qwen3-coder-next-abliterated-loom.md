# loom-draft/bartowski-huihui-ai_Qwen3-Coder-Next-abliterated-loom

## Resumen

`loom-draft/bartowski-huihui-ai_Qwen3-Coder-Next-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bartowski/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF`, en su variante cuantizada Q4_K_M. El modelo subyacente es una version "abliterated" de Qwen3-Coder-Next, es decir, un fine-tuning que elimina los mecanismos de rechazo del modelo original, orientado a tareas de generacion de codigo y agentes.

El repositorio no contiene pesos en el sentido habitual: es un artefacto de portabilidad generado con la herramienta `loom-port`, pensado para ejecutarse sobre el runtime Loom de AMD (ROCm/hrx-system) en hardware Strix Halo (gfx1151), como el Ryzen AI Max+ 395. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida.

Su relevancia es acotada: se trata de un borrador de runtime (draft runtime) con 0 descargas y 0 likes, cuyas mediciones de rendimiento y puertas de correccion aun no se han vuelto a medir en Strix Halo. Es util como referencia tecnica de como se empaqueta un GGUF de Qwen3-Coder para el ecosistema Loom, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-Coder-Next; detalles de arquitectura no incluidos en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `weights.loom` generados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) y `.loom` / `weights.loom` (formato de runtime Loom) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre del checkpoint (`Qwen3-Coder-Next-abliterated`) se infiere que deriva de Qwen3-Coder-Next, un modelo orientado a codigo de la familia Qwen3, y que ha pasado por un proceso de "abliteration" (fine-tuning para suprimir comportamientos de rechazo) realizado por huihui-ai. El paquete Loom en si no modifica el checkpoint: la model card indica explicitamente que se genera a partir del GGUF "unmodified" de bartowski.

El artefacto publicado es un port generado con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. Incluye programas `.loom` generados, `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y evidencias de las puertas de correccion. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y codigo (modelo base orientado a programacion, segun el nombre Qwen3-Coder-Next).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion, con maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / thinking: marcado como "no aplicable" en el paquete.
- Decodificacion especulativa: "no aplicable".
- Entrada de imagen y audio: "no aplicable".
- Muestreo (sampling): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de runtime Loom en Strix Halo: el paquete sirve para probar el stack `hrx-loom` / `loom-serve` sobre una APU AMD Ryzen AI Max+ 395 (gfx1151) con un modelo de codigo cuantizado Q4_K_M, midiendo latencia y throughput frente a llama.cpp una vez completadas las mediciones pendientes.
- Asistencia de codigo en local: con 40.960 tokens de contexto se pueden cargar ficheros fuente completos o varios modulos en una misma peticion para tareas de autocompletado, explicacion o refactorizacion, siempre que el entorno de ejecucion sea compatible con el runtime Loom.
- Generacion de codigo en pipelines internos: la API OpenAI-compatible permite integrar el modelo en scripts o herramientas existentes que ya hablen el protocolo de chat completions, sin adaptadores adicionales.
- Prototipado de agentes de codigo: aunque el tool calling figura como "no determinado", la API de chat permite construir bucles multi-turno basicos; conviene validar antes el renderizado de herramientas.
- Investigacion sobre modelos "abliterated": util para estudiar el efecto de la supresion de rechazos en tareas de programacion y seguridad, comparando respuestas frente al Qwen3-Coder-Next original.
- Banco de pruebas de cuantizacion Q4_K_M: permite comparar la calidad de la cuantizacion Q4_K_M de bartowski frente a otros niveles (Q5_K_M, Q8_0) en el mismo runtime, usando las puertas `golden`, `compare` y `kl` de loom-benchmark cuando esten medidas.
- Despliegue en entornos con restricciones de VRAM: al ser una cuantizacion Q4_K_M de un modelo de codigo, es candidato para equipos con memoria unificada (APU Strix Halo) donde no cabe una GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (depende del tamano real del checkpoint Qwen3-Coder-Next, no indicado).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete esta generado especificamente para `amdgpu://`.
- GPU consumer: el runtime Loom esta orientado a APUs AMD Strix Halo; no hay informacion sobre compatibilidad con GPUs NVIDIA o RTX 4090.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull`). La model card advierte que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde el commit indicado.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles (mediciones pendientes en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-huihui-ai_Qwen3-Coder-Next-abliterated-loom` | no disponible | 40.960 tokens | sin mediciones publicadas | MIT | paquete Loom para AMD Strix Halo |
| `bartowski/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF` | no disponible | no disponible | no disponible | MIT (heredada) | GGUF para llama.cpp |
| Qwen3-Coder-Next (original) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la informacion proporcionada solo identifica el checkpoint GGUF de origen y el modelo base del que deriva.

## Limitaciones y advertencias

- Es un "draft runtime": la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Todas las puertas de correccion y las mediciones de rendimiento en Strix Halo estan pendientes de volver a medir; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- El modelo base es una version "abliterated", lo que implica que se han suprimido los mecanismos de rechazo; esto aumenta el riesgo de generar contenido inapropiado o inseguro y debe tenerse en cuenta en produccion.
- Tool calling, sampling y otras capacidades figuran como "no determinado"; no deben asumirse en integraciones de agentes.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida por peticion.
- Contexto efectivo de 40.960 tokens por peticion, inferior al que suelen ofrecer los modelos de codigo de ultima generacion.
- Licencia MIT heredada del checkpoint, pero no se detallan restricciones adicionales del modelo base Qwen3-Coder-Next en la informacion disponible.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-17), sin pipeline declarado ni idiomas especificados.
- No hay informacion sobre sesgos, alucinacion o rendimiento multilingue del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-huihui-ai_Qwen3-Coder-Next-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
