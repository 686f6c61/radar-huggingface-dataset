# loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom

## Resumen

`loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF` en cuantizacion Q4_K_M. No es un modelo entrenado de cero ni un fine-tune nuevo: es un artefacto de compilacion que traduce los pesos GGUF existentes a programas ejecutables sobre el runtime Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El modelo subyacente, segun la nomenclatura, es un Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE, sufijo A3B), en una variante denominada OBLITERATED. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con un limite de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una sola peticion concurrente.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 35B en cuantizacion Q4_K_M sobre hardware AMD de memoria unificada sin depender de llama.cpp, y documenta de forma explicita el estado de las puertas de correccion (kernel tests, golden, KL, agente, sampling) frente a la referencia de llama.cpp. No obstante, el propio autor lo marca como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port` y las mediciones de rendimiento y correccion aun no se han vuelto a realizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo sugiere transformer MoE con 35B totales y 3B activos) |
| Parametros totales | 35.000 millones (inferido de la nomenclatura; no confirmado en la model card) |
| Parametros activos | 3.000 millones (inferido de la nomenclatura "A3B"; no confirmado) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint referenciado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado en programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | Loom (hrx-loom 0.3.0 no lo sirve; requiere build desde `loom-port` commit `c78994a957`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos de numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones tecnicas del modelo en si. Lo unico que se puede afirmar con certeza es que el checkpoint de partida es un GGUF en cuantizacion Q4_K_M y que el paquete Loom se genero con `loom-port` (commit `c78994a957`) construido contra `ROCm/hrx-system` (commit `4804a0259e`), sin LLM en el bucle de generacion.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom compila los pesos a programas `.loom` ejecutables sobre AMDGPU, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete declara decodificacion especulativa como "no aplicable" y una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que, en el momento de la publicacion, no tienen mediciones registradas para Strix Halo.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de palabras.
- Salida limitada a 4.096 tokens por respuesta.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking mode: estado "no determinado". El paquete incluye una puerta `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin medicion registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Sampling: estado "no determinado" (existe puerta `sampling` para temperature, top_k, seed, min_p y penalizaciones, sin medicion registrada).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene (la puerta `vision` no tiene medicion registrada).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Concurrencia: 1 peticion simultanea; existe puerta `consistency` para verificar que peticiones concurrentes den la misma salida, sin medicion registrada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local de un MoE de 35B en cuantizacion Q4_K_M sobre AMD Strix Halo: el paquete esta disenado especificamente para gfx1151 (Ryzen AI Max+ 395), de modo que un equipo con memoria unificada puede servir el modelo sin GPU dedicada de gran VRAM.
- Prototipado de una API compatible con OpenAI en local: `loom-serve` expone `/v1/chat/completions` en `127.0.0.1:8080`, lo que permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) sin adaptar el codigo.
- Procesamiento de documentos largos de hasta 40.960 tokens: resumen, extraccion de entidades o preguntas y respuestas sobre contratos, informes o codigo, aprovechando la ventana de contexto del MoE.
- Evaluacion comparativa de runtimes AMD: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `logits`) disenadas para contrastar token a token contra llama.cpp sobre el mismo GGUF, lo que lo convierte en una herramienta de validacion de Loom frente a la referencia.
- Banco de pruebas de cuantizacion Q4_K_M: al fijar un unico checkpoint y una unica cuantizacion, sirve para medir el impacto de la cuantizacion en tareas de chat corto y documentos de 1k-32k tokens.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom` permite instalar el paquete desde el gestor de Lemonade, aunque con la caveat del runtime draft.
- Generacion de codigo y razonamiento multi-paso: no hay evidencia registrada de tool calling ni de thinking mode en este paquete, por lo que estos usos deben considerarse no verificados hasta que se publiquen las mediciones de las puertas `agent` y `agent_think_off`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir" (`not yet re-measured`), y todas las puertas de correccion aparecen sin evidencia registrada:

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | sin medir |
| `golden` | Referencia llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs, prompts cortos y documentos de 1k-32k | sin medir |
| `compare` | Salida greedy frente a llama.cpp, token a token | sin medir |
| `kl` | Distancia de las probabilidades de siguiente palabra al calculo exacto del modelo (f32) | sin medir |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | sin medir |
| `consistency` | Peticiones concurrentes equivalentes a peticiones aisladas | sin medir |
| `spec` | Decodificacion especulativa activada frente a desactivada | sin medir |
| `agent` | Bucle multi-turno de tool calling: renderizado de prompt, reutilizacion de historial, llamadas validas | sin medir |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | sin medir |
| `sampling` | temperature, top_k, seed, min_p y penalizaciones; distribucion del primer token frente a llama.cpp | sin medir |
| `logits` | Lectura de logits en host (`llm.logits`): argmax a T=0, top-k frente a llama.cpp | sin medir |
| `decision` | Respuestas de decision (choice, score, noul probabilities) frente a llama.cpp | sin medir |

Tampoco hay comparativa de rendimiento frente a llama.cpp en Strix Halo: la seccion correspondiente de la model card remite a mediciones pendientes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35.000 millones de parametros en Q4_K_M (aproximadamente 4,5-4,8 bits por peso) el peso ronda los 20-21 GB, a lo que hay que sumar el pool de memoria del runtime (`--pool_backing=fixed` reserva el pool completo por adelantado). La cifra exacta no esta publicada en la model card.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Otras GPU AMD: no documentadas. El paquete se genera contra `ROCm/hrx-system` y se sirve con `--device=amdgpu://`, por lo que el soporte se limita a lo que cubra ese runtime.
- GPU NVIDIA: no soportadas por este paquete (el runtime Loom de esta tarjeta es AMDGPU).
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un APU de consumo; no hay datos para RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom`). La version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: no disponibles. Las mediciones de rendimiento frente a llama.cpp en Strix Halo estan pendientes.
- Nota de rendimiento: la configuracion usada en las mediciones de la tarjeta activa `completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en GPU en vuelo.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa cuantitativa. La comparativa se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom` | 35B totales / 3B activos (inferido) | 40.960 tokens | Loom (`.loom`), runtime draft | MIT | Publicado, sin mediciones |
| `dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF` | 35B totales / 3B activos (inferido) | no disponible | GGUF Q4_K_M, ejecutable con llama.cpp | MIT (heredada) | Checkpoint de origen |
| Qwen4-35B-A3B (variante base de Qwen) | 35B totales / 3B activos | no disponible | safetensors / GGUF | no disponible | No referenciado en la informacion |

No se dispone de datos de benchmarks ni de contexto de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` commit `c78994a957` contra `ROCm/hrx-system` commit `4804a0259e`; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones de correccion: las doce puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" para Strix Halo. No hay evidencia publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: la comparativa de rendimiento frente a llama.cpp en Strix Halo esta pendiente.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con multiples usuarios concurrentes.
- Limite de salida de 4.096 tokens por respuesta, inferior a la ventana de contexto de 40.960 tokens.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la tiene.
- Tool calling, thinking mode, reasoning effort y sampling figuran como "no determinado": no se puede asumir su funcionamiento en produccion.
- Decodificacion especulativa no aplicable en este paquete.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo subyacente y del checkpoint de origen no se detalla en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Dependencia de hardware AMD: el paquete esta orientado a AMDGPU y, en concreto, a Strix Halo (gfx1151); no hay soporte documentado para NVIDIA ni para otras GPU AMD.
- El modelo base se denomina "OBLITERATED" y no se documenta que modificacion implica ese sufijo; no hay informacion sobre sesgos, riesgo de alucinacion ni degradacion respecto al modelo original.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en comunidad.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom
- Checkpoint GGUF de origen: https://huggingface.co/dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF
- Repositorio de `loom-port`: https://github.com/loom-fun/loom-port
- Commit concreto de `loom-port`: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web devolvieron resultados sobre Loom (la herramienta de grabacion de video) y Loom (la marca de ropa), no relacionados con este paquete; no se han incluido.
