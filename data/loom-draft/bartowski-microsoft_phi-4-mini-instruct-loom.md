# loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom

## Resumen

`loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom` es un paquete de despliegue en formato Loom (`.loom` programs y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bartowski/microsoft_Phi-4-mini-instruct-GGUF` (`microsoft_Phi-4-mini-instruct-Q4_K_M.gguf`), es decir, el modelo Phi-4-mini-instruct de Microsoft en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` mediante la herramienta `loom-port`, que traduce el GGUF sin modificarlo a programas Loom ejecutables sobre el runtime ROCm/hrx-system.

El interes de este repositorio no reside en el modelo base, sino en el empaquetado: permite servir Phi-4-mini-instruct sobre GPU AMD (en concreto Strix Halo, gfx1151) con una API compatible con OpenAI (`/v1/chat/completions`), usando `loom-serve` o Lemonade en lugar de llama.cpp. El repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB y fue creado el 17 de diciembre de 2026.

Se trata de un draft runtime: la model card advierte de que los programas provienen de un commit concreto de `loom-port` (`c78994a957`) y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos, por lo que hay que compilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Phi-4-mini-instruct de Microsoft) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | `bartowski/microsoft_Phi-4-mini-instruct-GGUF` @ `7ff82c2` |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO, etc.). Lo unico documentado es que el paquete Loom contiene los programas generados (`program/*.loom`, `weights.loom`), el tokenizador (`tokenizer.json`), la configuracion (`llm_config.json`) y los ficheros de medicion (`info.json`, `REPORT.md`), generados por `loom-port` sin intervencion de un LLM en el bucle.

La innovacion tecnica del paquete es el propio runtime Loom: traduce el GGUF a programas ejecutables sobre el stack ROCm/hrx-system para GPUs AMD, con soporte de API estilo OpenAI. La model card documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) disenadas para verificar que la salida coincide con la referencia de llama.cpp sobre el mismo GGUF, pero para este paquete todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la model card.
- Razonamiento / thinking: no aplicable segun la model card del paquete.
- Razonamiento con esfuerzo variable (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion concurrente.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete se sirve con `loom-serve --device=amdgpu://...` o con Lemonade (`lemonade pull loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom`), exponiendo un endpoint compatible con OpenAI en `127.0.0.1:8080` para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion de runtimes alternativos a llama.cpp en hardware AMD: las puertas de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`) permiten comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF Q4_K_M.
- Prototipado de asistentes conversacionales en Strix Halo: con 40.960 tokens de contexto por peticion, el modelo puede mantener conversaciones largas y procesar documentos de hasta 1k-32k tokens, segun los rangos usados en las pruebas de correccion.
- Procesamiento de documentos extensos en local: el contexto de 40.960 tokens permite resumir o extraer informacion de documentos tecnicos sin salir del equipo, siempre que el flujo de trabajo se ajuste a 1 peticion concurrente.
- Integracion en pipelines de desarrollo con API OpenAI-compatible: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan ese protocolo, aunque el soporte de tool calling aun no esta determinado.
- Banco de pruebas para desarrolladores de Loom: el paquete sirve como caso de referencia del generador `loom-port` y del esquema `loom-card/3`, con `info.json` y `REPORT.md` documentando versiones, comandos y mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion aparecen sin medicion registrada. Tampoco se incluyen datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el checkpoint es Q4_K_M, pero no se indica el tamano en bytes ni el pico de memoria del runtime).
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), via `--device=amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y no se menciona soporte CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte de que hay que compilarlo desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull`).
- Descarga de artefactos: `loom-fetch huggingface:loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom:chat --output=Phi-4-mini-instruct`.
- Ajustes de ejecucion relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado; la model card indica que las mediciones de rendimiento de la tarjeta usan esa configuracion, aunque para este paquete no hay mediciones registradas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom` | no disponible | 40.960 tokens | sin mediciones registradas | MIT | paquete Loom para AMD (draft runtime) |
| `bartowski/microsoft_Phi-4-mini-instruct-GGUF` (modelo base) | no disponible | no disponible | referencia usada por las puertas de correccion | MIT (heredada) | GGUF publico en Hugging Face |
| `microsoft/Phi-4-mini-instruct` (modelo original) | no disponible | no disponible | no disponible | MIT | pesos originales de Microsoft |
| llama.cpp como runtime alternativo | no aplica | no disponible | referencia de comparacion en la model card | MIT | ampliamente disponible |

Los datos de parametros y benchmarks de los modelos comparables no aparecen en la informacion proporcionada; la unica comparacion documentada es cualitativa, mediante las puertas de correccion frente a llama.cpp.

## Limitaciones y advertencias

- Draft runtime: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion registrada: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Rendimiento sin medir: no hay mediciones de rendimiento frente a llama.cpp para este paquete.
- Concurrencia limitada a 1 peticion concurrente, lo que restringe su uso en servicios con carga paralela.
- Tool calling y muestreo sin determinar ("not determined"), lo que impide garantizar flujos de agentes o control fino de la generacion.
- Sin soporte de razonamiento/thinking, decodificacion especulativa, vision ni audio segun la model card.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del checkpoint GGUF de origen.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Repositorio sin traccion (0 descargas, 0 likes) y creado recientemente, por lo que no hay historial de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/microsoft_Phi-4-mini-instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
