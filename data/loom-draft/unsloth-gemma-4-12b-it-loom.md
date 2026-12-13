# loom-draft/unsloth-gemma-4-12B-it-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado por el autor, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF [unsloth/gemma-4-12B-it-GGUF](https://huggingface.co/unsloth/gemma-4-12B-it-GGUF), concretamente la cuantizacion `gemma-4-12b-it-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y esta generado con `loom-next`, el generador del ecosistema Loom, sin intervencion de un LLM en el bucle. El modelo subyacente es Gemma 4 12B en variante instruction-tuned, propiedad de Google, del que este paquete no aporta pesos nuevos: los pesos son los del GGUF de Unsloth, sin modificar.

El objetivo del paquete es servir ese GGUF en GPUs AMD concretas mediante `loom-serve` (runtime del proyecto ROCm/hrx-system): el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), la AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y GPUs gfx1201 de 16 GB como la RX 9070 XT y la RX 9070. La model card incluye mediciones de rendimiento frente a llama.cpp ROCm en el mismo hardware, con decodificacion especulativa DFlash.

La relevancia es de infraestructura, no de modelado: demuestra un runtime alternativo para inferencia GGUF en GPUs AMD de consumo y de estacion de trabajo, con ganancias declaradas de entre el 31 % y el 72 % en decodificacion y de hasta el 58 % en prefill frente a llama.cpp b1374. El repositorio pesa 0,0 GB, lo que confirma que solo aloja los artefactos de despliegue, no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (corresponde al modelo base Gemma 4 12B; la model card no la describe) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; en la configuracion de 16 GB se sirven hasta 12.288 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (la del paquete); la del modelo base no se detalla en la informacion disponible |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Modelo base | unsloth/gemma-4-12B-it-GGUF (`gemma-4-12b-it-Q4_K_M.gguf`) |
| Runtime | `hrx-loom[hf]==0.2.0` (`loom-fetch`, `loom-serve`) |
| Hardware objetivo | Strix Halo (gfx1151), Radeon AI PRO R9700 (gfx1201, 32 GB), gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Decodificacion especulativa | DFlash (`gemma4-12B-it-DFlash-Q4_K_M.gguf`), profundidad de borrador 3 en Loom |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el entrenamiento del modelo base: no hay datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico que se puede afirmar con la informacion proporcionada es que el checkpoint es un GGUF Q4_K_M de Gemma 4 12B instruction-tuned, y que este repositorio no lo modifica ("the unmodified GGUF checkpoint").

La aportacion tecnica esta en el paquete Loom. Se generan tres presets de servicio (`chat`, `chat-r9700`, `chat-16gb`) con ajustes especificos de memoria por GPU: en el preset de 16 GB se fija `--memory_bytes=15000000000`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`; en los otros dos se usa `--pool_backing=fixed` y `--parameter_mode=preload`. El runtime admite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo. La decodificacion especulativa se apoya en un modelo borrador DFlash independiente, con profundidad 3 en Loom frente a `--spec-draft-n-max 16` en llama.cpp. El paquete expone una API compatible con `/v1/chat/completions` y un parametro `enable_thinking` en `chat_template_kwargs` para activar o desactivar el modo de razonamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable por peticion con `enable_thinking` (desactivado en el ejemplo de la model card).
- Decodificacion especulativa con borrador DFlash para reducir latencia en decodificacion.
- Servicio concurrente: la model card mide 4 streams en paralelo con decodificacion agregada.
- Procesamiento de documentos largos en prefill: se miden documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Soporte de contexto nativo de hasta 262.144 tokens, limitado a 12.288 tokens por peticion en la configuracion de 16 GB.
- Tool calling, function calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD de consumo: con una RX 9070 XT o RX 9070 (16 GB) se puede servir el modelo con `loom-fetch ... :chat-16gb` y `loom-serve`, limitando el presupuesto de memoria a 15 GB y obteniendo hasta 12.288 tokens por peticion.
- Estacion de trabajo con Radeon AI PRO R9700: el preset `chat-r9700` aprovecha los 32 GB de la tarjeta para servir el modelo sin las restricciones de memoria del preset de 16 GB.
- Equipos con Ryzen AI Max+ 395 (Strix Halo): el preset `chat` esta pensado para APUs con memoria unificada, donde el rendimiento medido (52 tok/s en decodificacion con prompt corto) supera a llama.cpp en el mismo hardware.
- Procesamiento por lotes de documentos: el prefill medido a 1.031 tok/s con documentos de 1k y 8k tokens permite indexar o resumir lotes de textos en local sin depender de la nube.
- Evaluacion comparativa de runtimes: el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF, los mismos prompts y el mismo runner.
- Despliegue de un asistente con razonamiento controlado: activando o desactivando `enable_thinking` por peticion se puede separar el trafico que requiere cadena de pensamiento del que no, ajustando coste y latencia.
- Servicio multiusuario ligero: con 4 streams en paralelo y 105,4 tok/s agregados en Strix Halo, es viable para un equipo pequeno con cargas interactivas moderadas.

## Benchmarks y rendimiento

Rendimiento declarado por el autor en Strix Halo (gfx1151), Loom frente a llama.cpp ROCm b1374, mismo GGUF y mismos prompts, mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 30,3 | 52,0 | +72 % |
| Decodificacion tok/s, contexto 2k | 28,9 | 40,6 | +40 % |
| Decodificacion tok/s, contexto 32k | 21,7 | 35,4 | +63 % |
| Prefill tok/s, documento 1k | 668,5 | 1.031,6 | +54 % |
| Prefill tok/s, documento 2k | 700,2 | 1.087,1 | +55 % |
| Prefill tok/s, documento 8k | 692,6 | 1.031,4 | +49 % |
| Prefill tok/s, documento 16k | 632,7 | 970,3 | +53 % |
| Prefill tok/s, documento 32k | 530,0 | 838,5 | +58 % |
| 4 streams, decodificacion agregada tok/s | 80,5 | 105,4 | +31 % |
| Decodificacion especulativa, tokens aceptados | no disponible | no disponible | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden rendimiento del runtime, no calidad de las respuestas. La fila de roofline aparece vacia en la model card y la tabla de rendimiento queda truncada al final del texto extraido.

## Requisitos de hardware

- VRAM: el preset de 16 GB fija un presupuesto de 15.000.000.000 bytes (unos 14 GB); los presets para R9700 (32 GB) y Strix Halo no declaran cifra explicita.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Radeon AI PRO R9700 (gfx1201, 32 GB), RX 9070 XT y RX 9070 (gfx1201, 16 GB).
- GPU de consumo: si, cabe en RX 9070 XT y RX 9070 con el preset de 16 GB, a costa de limitar la peticion a 12.288 tokens.
- Despliegue: exclusivamente mediante el runtime Loom (`pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch`, `loom-serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete, aunque el GGUF subyacente es compatible con llama.cpp segun la comparativa.
- Throughput medido en Strix Halo: 52 tok/s de decodificacion con prompt corto, 35,4 tok/s a 32k de contexto, 1.031,6 tok/s de prefill con documento de 1k y 105,4 tok/s agregados con 4 streams.
- Latencia en R9700 y en gfx1201 de 16 GB: no disponible.

## Comparativa con modelos similares

La informacion disponible no permite comparar con modelos alternativos: no hay datos de calidad ni de otros modelos. La unica comparacion documentada es de runtime, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1374 |
|---|---|---|
| Pesos | Mismo GGUF Q4_K_M | Mismo GGUF Q4_K_M |
| Decodificacion, prompt corto (Strix Halo) | 52,0 tok/s | 30,3 tok/s |
| Prefill, documento 8k (Strix Halo) | 1.031,4 tok/s | 692,6 tok/s |
| 4 streams agregados | 105,4 tok/s | 80,5 tok/s |
| Borrador especulativo | DFlash, profundidad 3 | DFlash, `--spec-draft-n-max 16` |
| Hardware | gfx1151, gfx1201 (16 y 32 GB) | no especificado en la comparativa |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un paquete de despliegue de 0,0 GB. Sin `loom-fetch` no hay modelo utilizable.
- El paquete esta atado al runtime Loom 0.2.0 y a GPUs AMD gfx1151 y gfx1201; no se documenta funcionamiento en NVIDIA ni en otras arquitecturas AMD.
- En GPUs de 16 GB el contexto por peticion queda en 12.288 tokens pese a los 262.144 nativos, por el limite de `--memory_bytes`.
- Las cifras de rendimiento las publica el autor del paquete, sin verificacion independiente, y la tabla de la model card esta truncada en el texto disponible.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU durante la inferencia; puede degradar el rendimiento si la GPU se comparte con otras cargas.
- La licencia MIT declarada corresponde al paquete; no se detalla la licencia del modelo base Gemma 4 12B, que puede imponer condiciones adicionales al uso comercial. Conviene verificar la licencia del checkpoint de Unsloth antes de desplegar en produccion.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y las fechas de creacion y actualizacion (noviembre de 2026) son posteriores a la fecha actual; tratelo como material no contrastado.
- No se documentan capacidades de tool calling ni de agentes; no las asuma en produccion sin verificarlas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-12B-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Modelo borrador DFlash: Anbeeld/gemma4-12B-it-DFlash-GGUF (referenciado en la model card, sin URL directa en la informacion disponible)

Nota: los resultados de la busqueda web sobre loom.com y loom.fr corresponden a servicios de grabacion de pantalla y a una marca de ropa, sin relacion con este modelo, y se han descartado.
