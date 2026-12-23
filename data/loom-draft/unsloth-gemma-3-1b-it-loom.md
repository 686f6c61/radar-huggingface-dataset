# loom-draft/unsloth-gemma-3-1b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-1b-it-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` y la tarjeta `model.json` generados con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) a partir del checkpoint GGUF sin modificar `unsloth/gemma-3-1b-it-GGUF`, en concreto la cuantizacion `gemma-3-1b-it-UD-Q4_K_XL.gguf`. El autor es `loom-draft` y la licencia declarada es MIT.

El modelo subyacente es Gemma 3 1B instruct, un transformer decoder-only de aproximadamente mil millones de parametros con una ventana de contexto de 32.768 tokens, orientado a generacion de texto conversacional en entornos con recursos limitados. La relevancia de este repositorio concreto es que demuestra la portabilidad de un GGUF de Gemma 3 al stack Loom sobre GPUs AMD (en concreto Strix Halo, gfx1151), ofreciendo una API compatible con OpenAI.

Se trata de un runtime en estado de borrador: la model card advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, modelo base `unsloth/gemma-3-1b-it-GGUF`) |
| Parametros totales | ~1.000 millones (1B, segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Q4_K_XL de Unsloth) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en `weights.loom` y programas `program/*.loom`) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 1B instruct, un transformer decoder-only de la familia Gemma 3 de Google, con aproximadamente mil millones de parametros y una ventana de contexto de 32.768 tokens. Este repositorio no modifica los pesos: toma el GGUF cuantizado `gemma-3-1b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-1b-it-GGUF` (revision `f0b45be`) y genera, mediante `loom-port` en el commit `85a695125d`, los programas `.loom` que ejecutan el modelo sobre el runtime AMD Loom.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada. La innovacion tecnica relevante de este paquete no esta en el modelo sino en el runtime: kernels generados para AMD (gfx1151), API compatible con OpenAI, y un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF. Ninguna de esas puertas tiene mediciones registradas todavia en Strix Halo.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles en la informacion proporcionada).
- Razonamiento basico y respuesta a instrucciones, propio de la variante instruct de Gemma 3.
- Generacion de codigo y matematicas a nivel de modelo de 1B (capacidad limitada por el tamano).
- Tool calling: no aplicable segun la tabla de caracteristicas del paquete.
- Modo de razonamiento o thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Servidor HTTP con endpoint `/v1/chat/completions` compatible con OpenAI.
- Contexto de hasta 32.768 tokens por peticion y hasta 4.096 tokens de salida.
- Una unica peticion concurrente.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete expone una API compatible con OpenAI en `127.0.0.1:8080`, de modo que se puede conectar cualquier cliente que hable el protocolo de chat completions sin adaptar el codigo.
- Prototipado de aplicaciones de chat en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/hrx-system con kernels generados para gfx1151, permite desarrollar y probar flujos de chat sobre hardware AMD de escritorio.
- Procesamiento de documentos cortos y medianos: con 32.768 tokens de contexto, el modelo puede resumir o responder preguntas sobre articulos, correos o transcripciones de hasta decenas de paginas en una sola peticion.
- Clasificacion y extraccion de informacion en pipelines por lotes: la ventana de 32k y el limite de 4.096 tokens de salida permiten procesar entradas largas y devolver respuestas estructuradas, siempre que no se requiera concurrencia.
- Evaluacion comparativa de runtimes: el repositorio incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para verificar que Loom reproduce la salida de llama.cpp sobre el mismo GGUF, util para equipos que evaluan la madurez del stack.
- Educacion e investigacion sobre cuantizacion GGUF: al ser un paquete derivado de `UD-Q4_K_XL`, sirve para estudiar el impacto de la cuantizacion de 4 bits en un modelo de 1B y comparar con el checkpoint original en llama.cpp.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-gemma-3-1b-it-loom` como via de instalacion, util para usuarios del gestor de modelos de Lemonade en entornos AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir" (`not yet re-measured`), y que ninguna de las puertas de correccion tiene evidencia registrada. Tampoco se proporcionan cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Por el tamano del modelo (1B en cuantizacion Q4_K_XL) cabe previsiblemente en GPUs integradas y de gama media, pero no hay cifras oficiales.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con ROCm/hrx-system.
- GPU recomendadas: no disponible. El paquete esta orientado a AMD; no se documenta compatibilidad con NVIDIA ni con GPUs consumer de otras marcas.
- Opciones de despliegue:
  - `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`), con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
  - `loom-fetch huggingface:loom-draft/unsloth-gemma-3-1b-it-loom:chat --output=gemma-3-1b-it` para descargar el paquete.
  - Lemonade (`lemonade pull loom-draft/unsloth-gemma-3-1b-it-loom`), aunque la model card advierte que la version publicada de Lemonade todavia no puede servir estos programas.
  - Compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Latencia y throughput: no disponibles. La model card menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU), pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-1b-it-loom` | ~1B | 32.768 | MIT | Paquete Loom (GGUF Q4_K_XL) | Runtime AMD Loom en borrador; sin benchmarks medidos |
| `unsloth/gemma-3-1b-it-GGUF` | ~1B | 32.768 | MIT (heredada de Gemma 3) | GGUF | Checkpoint de origen; ejecutable en llama.cpp |
| Gemma 3 1B instruct (Google) | ~1B | 32.768 | Gemma Terms of Use | safetensors | Modelo original; requiere runtime compatible |

La comparativa con otros modelos de 1B (por ejemplo, Llama 3.2 1B o Qwen 2.5 1.5B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput publicadas para este paquete.
- Concurrencia limitada a una peticion simultanea, lo que restringe su uso en produccion con trafico paralelo.
- Capacidades no soportadas: tool calling, modo de razonamiento, decodificacion especulativa, entrada de imagen y audio aparecen como "not applicable".
- Tamano del modelo: con ~1B parametros, la capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor escala; riesgo de alucinacion elevado en tareas factuales complejas.
- Idiomas soportados no documentados en la informacion proporcionada.
- Licencia MIT declarada en el paquete, pero el modelo base Gemma 3 esta sujeto a los terminos de uso de Google; conviene verificar la compatibilidad para uso comercial.
- El repositorio tiene 0,0 GB declarados y 79 descargas, lo que sugiere un paquete poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-1b-it-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/gemma-3-1b-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
