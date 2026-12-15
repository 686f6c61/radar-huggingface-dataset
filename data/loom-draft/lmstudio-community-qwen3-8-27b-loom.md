# loom-draft/lmstudio-community-Qwen3.8-27B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.8-27B-loom` no es un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen3.8-27B-Q4_K_M.gguf` de `lmstudio-community/Qwen3.8-27B-GGUF`, sin modificar los pesos. Lo publica el usuario `loom-draft` y su proposito es permitir ejecutar el modelo Qwen3.8-27B cuantizado en Q4_K_M sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`, con una API compatible con OpenAI.

El paquete se genero con la herramienta `loom-port` (commit `40c6eb6cf9`), construida contra `ROCm/hrx-system` en la revision `4804a0259e`, e incluye los programas Loom generados, el tokenizador, la configuracion del modelo y un informe de mediciones. La relevancia actual es limitada pero concreta: ofrece una via de ejecucion de un modelo de 27B en hardware AMD (especificamente Strix Halo, gfx1151) fuera del ecosistema llama.cpp, aunque el propio autor advierte de que es un runtime en borrador y que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo.

El repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB en el momento de la consulta, y la model card indica que las mediciones de rendimiento y las puertas de correccion para Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.8-27B-Q4_K_M.gguf`); empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`, contra `ROCm/hrx-system` `4804a0259e` |
| Checkpoint fuente | `lmstudio-community/Qwen3.8-27B-GGUF` @ `5a7da68` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.8-27B ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, numero de capas, dimensiones, regimen MoE, volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Todo lo que se sabe es que el checkpoint de origen es un GGUF cuantizado en Q4_K_M publicado por `lmstudio-community` y que el paquete Loom lo consume sin modificar los pesos.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` especificos para el checkpoint y el hardware objetivo, que `loom-serve` ejecuta sobre AMD GPU con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La decodificacion especulativa se marca como "no aplicable" y no hay informacion sobre tecnicas de atencion lineal u otras optimizaciones del modelo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con 4.096 tokens maximos de salida.
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen si la soporta.
- Entrada y salida de audio: no aplicable.
- Capacidades multilingues: no disponible.
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta pensado para ejecutar un modelo de 27B en Q4_K_M sobre Ryzen AI Max+ 395 (gfx1151) usando `loom-serve`, lo que permite trabajar sin GPU NVIDIA y sin salir del ecosistema ROCm.
- Sustitucion de llama.cpp en pipelines existentes: al exponer una API OpenAI-compatible en `http://127.0.0.1:8080/v1/chat/completions`, se puede apuntar un cliente que ya consuma esa interfaz y comparar salidas frente a la referencia de llama.cpp mediante las puertas `golden` y `compare`.
- Evaluacion de runtime en fase de borrador: util para desarrolladores que quieran probar `loom-port` y `loom-serve` antes de que una release estable de `hrx-loom` incluya la revision necesaria; el flujo incluye compilar `loom-serve` desde el commit indicado con Bazel.
- Procesamiento de documentos de hasta 40k tokens en local: la ventana de contexto permite pasar articulos, informes o ficheros de codigo largos en una sola peticion, con la salvedad de que la salida maxima es de 4.096 tokens.
- Integracion via Lemonade: el paquete se puede traer con `lemonade pull loom-draft/lmstudio-community-Qwen3.8-27B-loom`, aunque el autor advierte de que Lemonade todavia no puede servirlo con la version publicada de `hrx-loom`.
- Validacion de correccion numerica: las puertas `kl` y `logits` estan disenadas para medir la fidelidad de las probabilidades de Loom frente a la matematica exacta del modelo (una ejecucion f32 del mismo GGUF), lo que sirve para auditar la calidad de los kernels generados antes de adoptar el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es un GGUF Q4_K_M de un modelo de 27B, pero la informacion proporcionada no incluye el calculo de memoria ni el tamano real del fichero de pesos.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el backend `amdgpu://` de `loom-serve`.
- GPU NVIDIA: no soportada por este paquete; el runtime y las instrucciones son especificos de AMD/ROCm.
- Cabe en GPU de consumo: no disponible; no hay datos sobre RTX 4090 ni otras consumer GPU.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Limitaciones de servicio: 1 peticion concurrente, 4.096 tokens maximos de salida y 40.960 tokens de contexto por peticion.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete Loom, por lo que la comparativa se limita a aspectos de disponibilidad y formato.

| Aspecto | Qwen3.8-27B-loom (este paquete) | lmstudio-community/Qwen3.8-27B-GGUF (base) | Ejecucion via llama.cpp del mismo GGUF |
|---|---|---|---|
| Parametros | 27B | 27B | 27B |
| Cuantizacion | Q4_K_M | Q4_K_M y otras del repo | Q4_K_M |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Runtime | `loom-serve` / Lemonade (borrador) | LM Studio, llama.cpp y compatibles | llama.cpp |
| Hardware objetivo | AMD gfx1151 (Strix Halo) | CPU y GPU en general | CPU y GPU en general |
| Tool calling | no determinado | no disponible | no disponible |
| Entrada de imagen | no soportada por Loom | no disponible | no disponible |
| Licencia | MIT | MIT (heredada) | MIT (heredada) |
| Estado | Borrador, sin mediciones | Publicado | Referencia usada por las puertas de correccion |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision de `ROCm/hrx-system` que no esta en `hrx-loom 0.3.0`; Lemonade y la release publicada de `hrx-loom` no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Ausencia total de evidencia de correccion: ninguna de las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene ejecucion registrada para Strix Halo, por lo que no hay garantia publicada de que las salidas coincidan con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined", lo que impide asumir su funcionamiento en produccion.
- Sin soporte de vision: aunque el modelo de origen acepta imagenes, Loom no las soporta en este paquete.
- Concurrencia limitada a 1 peticion, lo que descarta escenarios de servidor con carga concurrente.
- Salida maxima de 4.096 tokens, insuficiente para tareas de generacion larga.
- Licencia MIT: permite uso comercial, pero el paquete no incluye informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- Repositorio sin traccion: 0 descargas, 0 likes y 0.0 GB de tamano en el momento de la consulta, lo que sugiere que los artefactos pueden no estar completos o no haberse publicado aun.
- La busqueda web realizada no devolvio informacion relacionada con este paquete: los resultados corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime de AMD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/Qwen3.8-27B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
