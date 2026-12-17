# loom-draft/webAI-Official-TwIL-8B-loom

## Resumen

`loom-draft/webAI-Official-TwIL-8B-loom` es un paquete de despliegue para la plataforma AMD Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF `TwIL-8B-Q4_K_M-verbose.gguf` del modelo base `webAI-Official/TwIL-8B`, un modelo de 8.000 millones de parametros. No es un modelo nuevo: es una adaptacion del checkpoint original a un formato de programas `.loom` y una tarjeta `model.json` que permite servirlo con `loom-serve` o con Lemonade sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genero con `loom-port` (commit `c78994a957`), una herramienta que traduce el GGUF a programas Loom sin intervencion de un LLM en el bucle. Su relevancia es acotada pero concreta: ofrece una via de ejecucion para modelos GGUF en hardware AMD con backend ROCm, con una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y 4.096 tokens maximos de salida.

Se trata de un runtime en estado de borrador ("draft runtime"): la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de un transformer de 8B; detalles no publicados en la informacion disponible) |
| Parametros totales | 8.000 millones (segun el nombre del modelo base, TwIL-8B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF `TwIL-8B-Q4_K_M-verbose.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | webAI-Official/TwIL-8B (revision `9563ba7`) |
| Generador | loom-port `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `TwIL-8B` ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Lo unico conocido es que se trata de un checkpoint de 8.000 millones de parametros distribuido en formato GGUF con cuantizacion Q4_K_M.

Lo que si documenta la tarjeta es la capa de despliegue: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF sin un LLM en el bucle, junto con `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente y un `REPORT.md` con la metodologia de medicion. El paquete incluye una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, token a token en modo greedy y con tolerancia a empates cercanos. Ninguna de esas puertas tiene medicion registrada todavia en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida de hasta 4.096 tokens por respuesta.
- Tool calling: estado "no determinado" en la informacion disponible.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; existe una puerta de correccion `sampling` sin medicion registrada.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade sobre gfx1151 y expone un endpoint `/v1/chat/completions`, lo que permite sustituir una API en la nube por inferencia local en un equipo de sobremesa con Ryzen AI Max+ 395.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes que no caben en ventanas de 8k o 16k.
- Prototipado de aplicaciones con SDK de OpenAI: al mantener el esquema de `/v1/chat/completions`, el codigo cliente existente funciona cambiando solo la URL base, lo que reduce el coste de migracion en pruebas de concepto.
- Evaluacion comparativa de backends: las puertas de correccion (`golden`, `compare`, `kl`, `agent`) estan disenadas para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas para validar kernels ROCm.
- Inferencia en entornos sin GPU NVIDIA: al estar construido sobre ROCm/hrx-system, cubre escenarios donde no hay CUDA disponible y se quiere evitar la dependencia de llama.cpp compilado para AMD.
- Generacion de texto por lotes de un solo hilo: con concurrencia de 1 peticion, encaja en tareas secuenciales como clasificacion, redaccion asistida o generacion de resumenes donde no se requiere paralelismo.
- Integracion en Lemonade: el paquete se instala con `lemonade pull loom-draft/webAI-Official-TwIL-8B-loom`, lo que facilita su inclusion en el catalogo local de modelos del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de correccion figuran como "not yet re-measured". Tampoco se proporcionan cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo de 8.000 millones de parametros en Q4_K_M, el peso del checkpoint ronda los 4-5 GB, pero la tarjeta no publica la cifra exacta ni el consumo del pool de memoria de Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Otras GPU: no disponibles. El paquete esta construido contra ROCm/hrx-system y no se documenta soporte para NVIDIA ni para otras GPU AMD.
- Opciones de despliegue:
  - `loom-serve` con `hrx-loom[hf]==0.3.0` (requiere compilar desde el commit `c78994a957` de loom-port mientras no haya release con esa revision).
  - Lemonade (`lemonade pull loom-draft/webAI-Official-TwIL-8B-loom`), con la misma salvedad de version.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/webAI-Official-TwIL-8B-loom | 8B | 40.960 tokens | GGUF empaquetado en `.loom`, runtime Loom (ROCm) | MIT | Borrador; gates sin medir |
| webAI-Official/TwIL-8B (modelo base) | 8B | no disponible | GGUF (`TwIL-8B-Q4_K_M-verbose.gguf`) | MIT (segun el paquete derivado) | Publicado en Hugging Face |
| Alternativas de 8B en GGUF | no disponible | no disponible | GGUF, llama.cpp / Ollama | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en estado de borrador: la tarjeta advierte de que los programas se generaron contra ROCm/hrx-system `4804a0259e` con backports de loom-port, y que `hrx-loom` 0.3.0 publicado y Lemonade todavia no pueden servirlos. Hasta que exista una release con esa revision hay que compilar `loom-serve` desde el commit `c78994a957`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". La tarjeta indica que una puerta sin ejecucion registrada no aporta evidencia.
- Sin mediciones de rendimiento en Strix Halo: no hay datos de latencia ni throughput frente a llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo aparecen como "not determined".
- Concurrencia limitada a 1 peticion, lo que descarta cargas con paralelismo real.
- Salida limitada a 4.096 tokens por respuesta, insuficiente para generaciones muy largas.
- Idiomas soportados no disponibles: no se puede asumir calidad en castellano ni en otros idiomas.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un modelo de 8B cuantizado a Q4_K_M, cabe esperar la degradacion habitual de la cuantizacion, pero no hay mediciones que lo cuantifiquen.
- Licencia MIT: permisiva para uso comercial, pero la informacion disponible no incluye los terminos del modelo base `webAI-Official/TwIL-8B` (solo la licencia declarada en el paquete derivado).
- Dependencia de hardware: el paquete esta orientado a AMD ROCm/gfx1151; no se documenta funcionamiento en NVIDIA ni en CPU.
- Inconsistencias en la tarjeta: los ejemplos de linea de comandos usan `--output=granite-4.2-8b` y el `curl` envia `"model": "ibm-granite/granite-4.2-8b"`, nombres ajenos a este paquete, lo que sugiere que son plantillas copiadas y no deben tomarse como identificadores validos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/webAI-Official-TwIL-8B-loom
- Modelo base: https://huggingface.co/webAI-Official/TwIL-8B
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
