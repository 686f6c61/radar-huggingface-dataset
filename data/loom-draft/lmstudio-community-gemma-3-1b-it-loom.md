# loom-draft/lmstudio-community-gemma-3-1b-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-3-1b-it-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `lmstudio-community/gemma-3-1b-it-GGUF` (variante Q4_K_M), que a su vez empaqueta el modelo Gemma 3 1B instruct de Google. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino ofrecer una representacion ejecutable para el runtime Loom sobre GPUs AMD (en concreto, Strix Halo / gfx1151), generada con la herramienta `loom-port` y compatible con el ecosistema `hrx-system` de ROCm.

El modelo subyacente es un transformer de 1.000 millones de parametros, orientado a instrucciones, con una ventana de contexto de 32.768 tokens por peticion segun la propia model card del paquete. Su relevancia ahora es de infraestructura: permite ejecutar Gemma 3 1B en hardware AMD mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI (`/v1/chat/completions`), aunque se trata de un runtime en estado de borrador (draft) que no funciona todavia con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`.

Es importante senalar que el repositorio tiene un tamano de 0,0 GB, 95 descargas y 0 likes, y que la model card indica explicitamente que las mediciones de rendimiento y las puertas de correccion para Strix Halo "no se han vuelto a medir todavia". La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B instruct, checkpoint GGUF Q4_K_M empaquetado en formato Loom) |
| Parametros totales | 1.000 millones (1B, segun el checkpoint base Gemma 3 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: es una traduccion del checkpoint GGUF `gemma-3-1b-it-Q4_K_M.gguf` (commit `a029b19` de `lmstudio-community/gemma-3-1b-it-GGUF`) a programas Loom (`.loom`) mediante `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime. La model card indica que la generacion se hizo "solo con el generador, sin LLM en el bucle".

La arquitectura subyacente corresponde a Gemma 3 1B instruct de Google: un transformer decoder-only de 1.000 millones de parametros, ajustado para instrucciones. No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de las propias de Gemma 3.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por peticion, con un maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable segun la model card.
- Razonamiento / thinking: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable segun la model card.
- Entrada de imagen: no aplicable segun la model card.
- Entrada/salida de audio: no aplicable segun la model card.
- Muestreo (temperature, top_k, seed): estado "no determinado" en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI, por lo que se puede conectar cualquier cliente de chat que hable con `/v1/chat/completions` y ejecutar un modelo de 1B en la iGPU sin depender de llama.cpp.
- Prototipado de aplicaciones de chat con contexto medio: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con documentos de hasta 32k tokens, adecuado para pruebas de integracion antes de pasar a modelos mayores.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, etc.) pensadas para comparar token a token contra una referencia de llama.cpp registrada sobre el mismo GGUF, lo que lo convierte en un banco de pruebas para desarrolladores del runtime.
- Generacion de texto en entornos con recursos muy limitados: al ser un modelo de 1B en Q4_K_M, cabe en memoria unificada de APUs y en GPUs de gama baja, util para tareas de resumen, clasificacion o generacion corta en local.
- Automatizacion de flujos internos con API local: el servidor `loom-serve` escucha en `127.0.0.1:8080`, lo que permite integrarlo en scripts y pipelines que consuman un endpoint OpenAI sin salir a la nube.
- Pruebas de integracion con Lemonade: la model card documenta `lemonade pull loom-draft/lmstudio-community-gemma-3-1b-it-loom`, pensado para usuarios que gestionan modelos locales desde esa herramienta (con la advertencia de que las versiones publicadas aun no sirven estos programas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo (gfx1151) "no se han vuelto a medir todavia", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de 1B en Q4_K_M, el peso de los pesos ronda el orden de 0,6-0,8 GB, pero la model card no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card; el runtime `loom-serve` se invoca con `--device=amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system y no se documenta soporte en NVIDIA ni en RTX 4090.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que hay que recompilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade mediante `lemonade pull`.
- Ajustes recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Las mediciones de rendimiento de la card usan esa configuracion.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-3-1b-it-loom` | 1B | 32.768 tokens | Loom (`.loom`) desde GGUF Q4_K_M | MIT | 95 descargas, 0 likes; runtime en estado draft |
| `lmstudio-community/gemma-3-1b-it-GGUF` (modelo base) | 1B | No disponible en la informacion proporcionada | GGUF | MIT | Modelo base del paquete; disponible en Hugging Face |
| `google/gemma-3-1b-it` (modelo original) | 1B | No disponible en la informacion proporcionada | Safetensors (original) | Gemma Terms of Use (no disponible en la informacion proporcionada) | Disponible en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para Strix Halo en la informacion disponible.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con paralelismo.
- Tamano del repositorio de 0,0 GB y 95 descargas: el paquete puede no estar completo o puede ser un borrador; conviene verificar la integridad de `weights.loom` y `program/*.loom` antes de usarlo.
- Sin soporte de tool calling, razonamiento, vision ni audio segun la model card, lo que limita los casos de uso a chat de texto.
- El estado del muestreo (`temperature`, `top_k`, `seed`) figura como "no determinado".
- Sesgos y riesgo de alucinacion del modelo base Gemma 3 1B: no se documentan en la informacion proporcionada; al ser un modelo de 1B, la calidad y la fiabilidad factual son limitadas en comparacion con modelos mayores.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: el paquete declara MIT, pero el modelo base Gemma 3 tiene sus propios terminos de uso que no se detallan en la informacion proporcionada; conviene revisarlos antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-3-1b-it-loom
- Checkpoint base GGUF: https://huggingface.co/lmstudio-community/gemma-3-1b-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
