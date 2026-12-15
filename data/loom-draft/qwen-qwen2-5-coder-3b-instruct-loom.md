# loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (ROCm/hrx-system), no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-3B-Instruct-GGUF` (concretamente la cuantizacion `qwen2.5-coder-3b-instruct-q4_k_m.gguf`) en forma de programas `.loom` y una tarjeta `model.json`, generados automaticamente con la herramienta `loom-port` (sin LLM en el bucle). El autor del paquete es `loom-draft` y el modelo base pertenece a la familia Qwen2.5-Coder de Alibaba, orientada a generacion de codigo.

El interes practico del paquete es servir el modelo Qwen2.5-Coder-3B-Instruct en GPUs AMD mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`), como alternativa a llama.cpp en hardware como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Se trata de un runtime en estado de borrador: la propia tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

Al ser un artefacto de empaquetado, las capacidades reales de generacion de codigo, razonamiento y contexto las hereda del modelo base Qwen2.5-Coder-3B-Instruct (3.000 millones de parametros, ventana de 32.768 tokens segun la configuracion del paquete), no de una mejora propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen2.5-Coder-3B-Instruct; el paquete no la redefine) |
| Parametros totales | 3B (modelo base Qwen2.5-Coder-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Runtime | AMD Loom (hrx-loom / loom-serve), backend ROCm (amdgpu) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento ni ajuste propio: toma el GGUF `qwen2.5-coder-3b-instruct-q4_k_m.gguf` del repositorio `Qwen/Qwen2.5-Coder-3B-Instruct-GGUF` (revision `f74adce`) y lo traduce, mediante `loom-port` (`40c6eb6cf9`), a programas `.loom` y un fichero `weights.loom` que `loom-serve` ejecuta sobre GPU AMD. La generacion es puramente estatica (sin LLM en el bucle), por lo que no hay datos de entrenamiento, tokens vistos, composicion de dataset ni fases de RLHF/DPO atribuibles a este artefacto; todo ello corresponde al modelo base Qwen2.5-Coder-3B-Instruct, cuyos detalles no se recogen en la informacion disponible.

Las innovaciones tecnicas del paquete son de runtime, no de modelo: ejecucion nativa en ROCm con `--device=amdgpu://`, opcion `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (empleada en las mediciones de rendimiento de la tarjeta) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado en lugar de crecimiento elastico. La tarjeta incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para comparar la salida frente a llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y codigo en el checkpoint subyacente Qwen2.5-Coder-3B-Instruct.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`.
- Contexto de hasta 32.768 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta (no confirmado).
- Razonamiento / thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado y asistencia de codigo en IDE sobre estaciones AMD: el paquete expone `/v1/chat/completions` con 32.768 tokens de contexto, suficiente para incluir varios ficheros de codigo en el prompt y obtener sugerencias coherentes con el proyecto.
- Evaluacion de runtimes alternativos a llama.cpp en ROCm: sirve para comparar `loom-serve` frente a llama.cpp en el mismo GGUF Q4_K_M usando las puertas `golden`, `compare` y `kl` descritas en la tarjeta, aunque dichas puertas aun no tienen mediciones registradas.
- Prototipado de agentes de codigo de un solo hilo: al limitar la concurrencia a 1 peticion, encaja en flujos secuenciales de generacion-revision-compilacion donde no se necesita paralelismo.
- Generacion de documentacion tecnica y explicaciones de fragmentos de codigo: el modelo base esta orientado a codigo y el contexto de 32k permite pasar clases o modulos completos.
- Despliegue local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta pensado para `gfx1151` y puede lanzarse con `loom-fetch` y `loom-serve` sin salir del entorno ROCm.
- Integracion en pipelines CI/CD de validacion de codigo: al ofrecer una API estilo OpenAI, puede sustituir a otros servidores en scripts de revision automatica, siempre que se asuma la limitacion de concurrencia 1 y el estado de borrador del runtime.
- Experimentacion con el ecosistema Loom: el paquete incluye `model.json`, `info.json` y `REPORT.md`, utiles para reproducir mediciones y validar la generacion de paquetes `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion figuran como "not yet re-measured". Tampoco hay cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 3B, por lo que el peso ronda unos pocos GB, pero la tarjeta no publica cifras.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado; no se mencionan otras.
- Compatibilidad con GPU de consumo: no confirmada; el paquete depende de ROCm/hrx-system y de la ruta `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `loom-fetch` para descargar el paquete) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom`), aunque la tarjeta advierte de que Lemonade y hrx-loom 0.3.0 publicados aun no pueden servirlo y hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom | 3B | 32.768 | `.loom` (desde GGUF Q4_K_M) | MIT | Paquete de runtime para AMD Loom; runtime en borrador |
| Qwen/Qwen2.5-Coder-3B-Instruct-GGUF | 3B | no disponible en esta ficha | GGUF | MIT (heredada) | Checkpoint base sin empaquetar; ejecutable con llama.cpp |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | no disponible en esta ficha | safetensors | MIT (heredada) | Modelo original de Alibaba |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit indicado.
- Sin mediciones de rendimiento ni de correccion registradas en Strix Halo: todas las puertas aparecen como "not yet re-measured".
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico paralelo.
- Tool calling y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Capacidades multilingues no documentadas en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados para este paquete; son los del modelo base Qwen2.5-Coder-3B-Instruct, no descritos aqui.
- Licencia MIT declarada en la tarjeta; conviene verificar la licencia del checkpoint base antes de uso comercial.
- Dependencia de hardware AMD con ROCm: no hay soporte documentado para NVIDIA ni para CPU.
- El paquete no aporta mejoras de calidad sobre el modelo base; solo cambia el formato de ejecucion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
