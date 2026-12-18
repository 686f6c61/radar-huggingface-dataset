# loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom

## Resumen

`loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema hrx-system / ROCm) que empaqueta el checkpoint GGUF `Devstral-Small-2-24B-Instruct-2512-UD-Q4_K_XL.gguf` de Unsloth, derivado a su vez del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral AI. No es un modelo nuevo ni un fine-tuning: el autor (loom-draft) genera, con la herramienta `loom-port`, un conjunto de programas `.loom` y una tarjeta `model.json` que permiten ejecutar el GGUF sin modificar en GPUs AMD, en concreto en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes practico esta en que Loom es una alternativa de inferencia nativa en ROCm/HIP frente a llama.cpp, con API compatible con OpenAI (`/v1/chat/completions`). El paquete esta marcado como *draft runtime*: requiere una build concreta de `loom-serve` (commit `c78994a957` de loom-port) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. Ademas, el repositorio pesa 0,0 GB, por lo que no contiene los pesos en si: `loom-fetch` los descarga desde el repositorio de Unsloth.

Por tanto, esta ficha describe el paquete de despliegue y, a traves de el, el modelo subyacente (Devstral Small 2, 24B, orientado a tareas de agente y codigo). Los datos especificos de arquitectura, entrenamiento y benchmarks del modelo base no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Devstral-Small-2-24B-Instruct-2512 de Mistral AI; ejecutado via runtime Loom sobre GGUF) |
| Parametros totales | 24B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic 4-bit, formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Devstral-Small-2-24B-Instruct-2512-UD-Q4_K_XL.gguf`); el repo distribuye programas `.loom`, `weights.loom`, `model.json`, `tokenizer.json` y `llm_config.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Tool calling | No determinado |
| Decodificacion especulativa | No aplicable |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens vistos ni las tecnicas de alineacion (RLHF/DPO) del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral AI. La informacion proporcionada solo documenta el paquete de despliegue: `loom-port` (commit `c78994a957`) traduce el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system (commit `4804a0259e`), sin intervencion de un LLM en el bucle de generacion.

Lo relevante tecnicamente del paquete es el runtime: inferencia sobre AMD gfx1151 con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijado de antemano (`--pool_backing=fixed`). El paquete incluye un conjunto de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a llama.cpp, pero todos figuran como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por peticion.
- Tool calling: estado "no determinado" en este paquete (el modelo upstream esta orientado a agentes, pero Loom no ha verificado la funcionalidad).
- Razonamiento / thinking mode: no aplicable en este runtime.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la admite.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia limitada a 1 peticion simultanea.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Asistente de codigo en local sobre un equipo con Ryzen AI Max+ 395: el paquete permite servir el modelo cuantizado a 4 bits con contexto de 40k tokens, suficiente para pegar varios ficheros y pedir refactorizaciones, sin depender de GPUs NVIDIA.
- Evaluacion de Loom frente a llama.cpp en hardware AMD: el repositorio incluye gates de correccion y un `REPORT.md` con la metodologia, por lo que sirve para comparar fidelidad de logits y salida greedy entre ambos runtimes.
- Prototipado de agentes de codigo: aunque el tool calling figura como no determinado, el modelo base esta orientado a tareas de agente; con un cliente OpenAI se puede probar el bucle multi-turno en un entorno controlado de un solo usuario.
- Servicio de chat interno con un unico usuario concurrente: la limitacion de concurrencia a 1 peticion lo hace adecuado para uso personal o de estacion de trabajo, no para atender a varios usuarios a la vez.
- Analisis de documentos largos: los 40.960 tokens de contexto permiten resumir o consultar informes extensos en una sola peticion, siempre que la salida quepa en 4.096 tokens.
- Integracion via Lemonade: el paquete se puede descargar con `lemonade pull`, lo que facilita probarlo dentro de una infraestructura de servidores locales ya basada en Lemonade (pendiente de compatibilidad con la version publicada actual).
- Banco de pruebas de cuantizacion UD-Q4_K_XL: al estar construido sobre el GGUF dinamico de Unsloth, permite medir el impacto de la cuantizacion 4-bit en tareas de codigo frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todos los gates de correccion carecen de ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 24B en Q4_K_XL ocupa del orden de 13-15 GB de pesos, pero el paquete no publica la cifra exacta ni el consumo del pool fijado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- Compatibilidad con GPU consumer NVIDIA: no aplicable; el runtime Loom esta construido sobre ROCm/hrx-system.
- Despliegue: `loom-serve` (build desde el commit `c78994a957` de loom-port con Bazel), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull`) cuando la version publicada sea compatible.
- Latencia y throughput: no disponibles; no hay mediciones registradas en la tarjeta.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool completo al arrancar en lugar de crecer de forma elastica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom | 24B | 40.960 tokens | GGUF empaquetado en programas Loom (ROCm) | MIT | Publicado, runtime en estado draft |
| unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF | 24B | no disponible | GGUF (llama.cpp y derivados) | MIT (segun este paquete) | Publicado en Hugging Face |
| Mistral AI Devstral-Small-2-24B-Instruct-2512 (upstream) | 24B | no disponible | Pesos originales del modelo base | no disponible en la informacion proporcionada | Referenciado como modelo base |

La diferencia clave frente al GGUF de Unsloth es el runtime: el paquete de loom-draft anade programas `.loom` y una tarjeta `model.json` para ejecutar en AMD con Loom, pero pierde la entrada de imagen y no tiene verificados los gates de correccion ni el tool calling.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- El repositorio no contiene los pesos (tamano 0,0 GB); `loom-fetch` los descarga desde el repositorio de Unsloth, lo que anade una dependencia externa.
- Todos los gates de correccion frente a llama.cpp figuran sin medir en Strix Halo, por lo que no hay evidencia registrada de fidelidad numerica en esta plataforma.
- Tool calling y sampling marcados como "not determined": no se debe asumir su funcionamiento en produccion sin verificar.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la admite.
- Concurrencia de 1 peticion: no apto para servir a multiples usuarios simultaneos.
- Limite de salida de 4.096 tokens por peticion, que puede ser insuficiente para generaciones largas de codigo.
- La licencia MIT se declara para el paquete; no se detalla en la informacion proporcionada si aplica igualmente a los pesos del modelo base.
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano sin evaluacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
