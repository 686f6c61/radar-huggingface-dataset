# loom-draft/openbmb-MiniCPM5-2B-loom

## Resumen

`loom-draft/openbmb-MiniCPM5-2B-loom` es un paquete de despliegue para la plataforma Loom (runtime de inferencia de AMD sobre ROCm, repositorio `ROCm/hrx-system`) que empaqueta el checkpoint GGUF `MiniCPM5-2B-Q4_K_M.gguf` del modelo base `openbmb/MiniCPM5-2B-GGUF`, desarrollado por OpenBMB. No es un modelo nuevo ni un fine-tune: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada automáticamente con la herramienta `loom-port` (sin LLM en el bucle).

El objetivo es servir el modelo MiniCPM5-2B en GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El paquete está marcado como *draft runtime*: requiere una revisión concreta de `hrx-loom` (0.3.0 publicado no lo sirve todavía) y las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

Por su tamaño (2B parámetros en cuantización Q4_K_M) y su contexto declarado de 40.960 tokens por petición, es relevante para escenarios de inferencia local en hardware AMD con memoria unificada, donde alternativas como llama.cpp no aprovechan el backend ROCm/HIP del mismo modo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base MiniCPM5-2B; no se detalla en la informacion proporcionada) |
| Parametros totales | 2B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `weights.loom` generados a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`MiniCPM5-2B-Q4_K_M.gguf`) convertido a programas `.loom` + `weights.loom` |
| Modelo base | openbmb/MiniCPM5-2B-GGUF (revision `8ad02b7`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base MiniCPM5-2B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO, etc.). Lo unico documentado es el proceso de empaquetado: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF `MiniCPM5-2B-Q4_K_M.gguf` sin modificar el checkpoint, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios.

El paquete incluye `llm_config.json` (configuracion desde la que se generaron los programas), `tokenizer.json`, `model.json`/`model.json.lock` (fuentes fijadas con verificación sha256 por `loom-fetch`), `info.json` (mediciones y evidencias de gates) y `REPORT.md` (metodologia de medicion). Las puertas de correccion previstas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen todas como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de correccion numerica frente a llama.cpp en este momento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" (no determinado) en la tarjeta.
- Razonamiento / modo thinking: estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes existentes (por ejemplo, interfaces tipo chat) sin adaptar el codigo del cliente.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola pasada, sin fragmentar en trozos.
- Prototipado de pipelines de IA en hardware AMD: al usar ROCm/HIP en lugar de llama.cpp, sirve para evaluar el rendimiento de la pila Loom frente a la referencia GGUF en el mismo checkpoint y comparar salidas token a token mediante las puertas `golden` y `compare`.
- Integracion en flujos de desarrollo con Lemonade: `lemonade pull loom-draft/openbmb-MiniCPM5-2B-loom` permite desplegar el modelo desde el gestor de Lemonade para pruebas de desarrollo en escritorio.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye `REPORT.md` e `info.json` con metodologia y mediciones, util para investigar diferencias de precision (puerta `kl` frente a una ejecucion f32 del mismo GGUF) entre Loom y llama.cpp.
- Despliegue de un modelo de 2B en memoria unificada de APU: al ser un checkpoint Q4_K_M de 2B, cabe en la memoria compartida de un Ryzen AI Max+ 395 y permite inferencia local sin GPU dedicada.
- Base para experimentos de cuantizacion y portabilidad: al ser un paquete generado automaticamente con `loom-port`, sirve como referencia para generar paquetes Loom de otros GGUF del mismo autor o familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Por el tamano del checkpoint (2B en Q4_K_M), es esperable que quepa en memoria unificada de APU, pero no hay cifra medida en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), dispositivo `amdgpu://` en `loom-serve`.
- Cabe en GPU de consumo: no hay datos confirmados; el paquete esta orientado a APU AMD con ROCm, no a GPU NVIDIA.
- Opciones de despliegue:
  - `loom-serve` (requiere build desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque `hrx-loom` 0.3.0 publicado no sirve estos programas).
  - Lemonade (`lemonade pull loom-draft/openbmb-MiniCPM5-2B-loom`), con la misma salvedad de version de runtime.
  - `loom-fetch huggingface:loom-draft/openbmb-MiniCPM5-2B-loom:chat --output=MiniCPM5-2B` para descargar el paquete.
- Opciones de ejecucion recomendadas por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| loom-draft/openbmb-MiniCPM5-2B-loom | 2B (Q4_K_M) | 40.960 tokens | `.loom` (desde GGUF) | MIT | Loom / ROCm (draft) |
| openbmb/MiniCPM5-2B-GGUF | 2B (Q4_K_M) | no disponible en esta ficha | GGUF | MIT (segun el paquete) | llama.cpp y compatibles |
| Otros modelos de 2B en GGUF | no disponible | no disponible | GGUF | variable | llama.cpp, Ollama, etc. |

La comparativa directa mas relevante es con el checkpoint base `openbmb/MiniCPM5-2B-GGUF`: mismo modelo y mismos pesos, pero el paquete Loom anade un runtime especifico para AMD con API OpenAI y no requiere llama.cpp. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) y `hrx-loom` 0.3.0 publicado no puede servirlos; es necesario compilar `loom-serve` desde el commit indicado.
- Sin mediciones de rendimiento ni de correccion en Strix Halo: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con multiples usuarios.
- Tool calling, razonamiento/thinking y muestreo aparecen como "not determined": no se debe asumir su funcionamiento en produccion sin verificarlo.
- Sin soporte de vision ni audio en este paquete.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; al ser un modelo de 2B, la precision en tareas complejas sera limitada, pero no se aportan datos.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base en su propia tarjeta antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0.0 GB, lo que sugiere un paquete recien publicado y sin validacion de la comunidad.
- La busqueda web no devolvio informacion relevante sobre este modelo (los resultados corresponden a la aplicacion de grabacion de pantalla Loom y a una marca de ropa homonima), por lo que no hay fuentes externas que confirmen el contenido de la tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/openbmb-MiniCPM5-2B-loom
- Checkpoint base: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Repositorio Loom runtime (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
