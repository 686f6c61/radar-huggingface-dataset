# loom-draft/lmstudio-community-gpt-oss-20b-loom

## Resumen

`loom-draft/lmstudio-community-gpt-oss-20b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `lmstudio-community/gpt-oss-20b-GGUF`, en concreto el fichero `gpt-oss-20b-MXFP4.gguf` (cuantizacion MXFP4). No es un modelo entrenado ni un fine-tune: es un artefacto de runtime que traduce los pesos del modelo base a programas ejecutables sobre el stack AMD Loom (ROCm/hrx-system), orientado a aceleradores como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es `gpt-oss-20b`, un modelo de la familia GPT-OSS de 20 mil millones de parametros en su variante MXFP4, con una ventana de contexto configurada de 40.960 tokens por peticion y un limite de salida de 4.096 tokens. La relevancia de este paquete concreto es que permite servir ese checkpoint con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD mediante `loom-serve` o Lemonade, sin depender de llama.cpp.

Se trata de un borrador (draft): el autor advierte de que los programas se generaron contra una revision concreta de `hrx-system` con backports de runtime, y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve` desde el commit indicado. Ademas, las mediciones de rendimiento y las puertas de correctitud en Strix Halo figuran como "no re-medidas".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `gpt-oss-20b`, checkpoint GGUF MXFP4; el paquete Loom no documenta la arquitectura interna) |
| Parametros totales | 20B (segun el nombre del modelo base `gpt-oss-20b`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | MXFP4 (fichero `gpt-oss-20b-MXFP4.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957` |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino un paquete de ejecucion. El flujo es: se toma el GGUF `gpt-oss-20b-MXFP4.gguf` de `lmstudio-community/gpt-oss-20b-GGUF` (revision `21f8a86`), y `loom-port` genera, sin intervencion de un LLM en el bucle, un conjunto de programas `.loom` (`program/*.loom`) mas `weights.loom`, junto con `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. Esos programas se compilan y ejecutan sobre el stack `hrx-system` de ROCm.

La arquitectura interna del modelo base (tipo transformer, atencion, posible mezcla de expertos) no se detalla en la informacion disponible. Tampoco hay datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la model card proporcionada. La innovacion tecnica destacable de este paquete es el propio pipeline de generacion y el runtime Loom: ejecucion de kernels generados sobre AMD GPU con API compatible con OpenAI, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / thinking: marcado como "no aplicable" en la tabla de caracteristicas del paquete.
- Esfuerzo de razonamiento: "no determinado".
- Decodificacion especulativa: "no aplicable".
- Entrada de imagen: "no aplicable".
- Entrada/salida de audio: "no aplicable".
- Muestreo (temperatura, top_k, semilla): "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat sobre hardware AMD: desplegar `loom-serve` en un Ryzen AI Max+ 395 (gfx1151) y exponer un endpoint compatible con OpenAI para aplicaciones internas que ya consumen la API de OpenAI, cambiando solo la URL base.
- Integracion en Lemonade: usar `lemonade pull loom-draft/lmstudio-community-gpt-oss-20b-loom` para incorporar el modelo al catalogo local de Lemonade (con la salvedad de que la version publicada de Lemonade aun no sirve estos programas).
- Procesamiento de documentos largos: con 40.960 tokens de contexto, resumir o extraer informacion de contratos, informes o articulos de hasta decenas de miles de tokens en una sola peticion.
- Prototipado de asistentes conversacionales: el limite de 1 peticion concurrente lo hace adecuado para entornos de desarrollo y pruebas de un solo usuario, no para produccion con trafico concurrente.
- Evaluacion de la cadena de herramientas Loom: el paquete sirve para validar el pipeline `loom-port` -> `loom-serve` y comparar su salida frente a llama.cpp mediante las puertas de correctitud (`golden`, `compare`, `kl`).
- Generacion de texto por lotes en local: con un unico flujo concurrente y 4.096 tokens de salida, es viable para tareas de resumen o clasificacion secuenciales en una estacion de trabajo AMD.
- Base para desarrollo de kernels: `program/*.loom` y `REPORT.md` permiten inspeccionar como se traducen las operaciones del GGUF a programas Loom, util para quien desarrolle o audite el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del autor indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "no re-medidas". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base tiene 20B parametros en cuantizacion MXFP4, pero la tarjeta no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun las mediciones previstas en la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el stack Loom depende de ROCm/hrx-system y no se documenta soporte para GPUs NVIDIA ni para otras AMD.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, con la salvedad del borrador) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para estos programas `.loom`.
- Requisito de compilacion: hasta que una release de `hrx-loom` incluya la revision `4804a0259e`, hay que compilar `loom-serve` desde el commit `c78994a9570a94d0da032681a66503a79bf138f7` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gpt-oss-20b-loom` | 20B | 40.960 tokens | `.loom` + `weights.loom` | MIT | Borrador; runtime AMD Loom; sin mediciones publicadas |
| `lmstudio-community/gpt-oss-20b-GGUF` | 20B | no disponible en esta ficha | GGUF (MXFP4) | MIT (heredada) | Modelo base sin modificar; ejecutable con llama.cpp/LM Studio |
| Otros modelos de 20B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa relevante es frente al propio GGUF de origen: mismo checkpoint y mismos pesos, pero distinto runtime. El paquete Loom anade un servidor con API OpenAI sobre AMD, a costa de ser un borrador sin puertas de correctitud re-medidas y con concurrencia limitada a 1 peticion.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y no los sirven las versiones publicadas de `hrx-loom` 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) estan sin re-medir en Strix Halo, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con usuarios simultaneos.
- Tool calling, esfuerzo de razonamiento y muestreo: estados "no determinado"; no se debe asumir su funcionamiento en produccion.
- Sin vision, audio ni decodificacion especulativa: marcados como "no aplicable" en el paquete.
- Idiomas soportados: no disponibles; no hay declaracion de cobertura multilingue.
- Riesgo de alucinacion: no se documenta ninguna evaluacion al respecto en la informacion disponible.
- Sesgos: no disponibles.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `gpt-oss-20b` y del stack `hrx-system`/ROCm por separado.
- Dependencia de hardware: orientado a AMD Strix Halo (gfx1151); no se documenta funcionamiento en otras GPUs.
- Nota de desambiguacion: las busquedas web devuelven resultados sobre Loom (la herramienta de grabacion de pantalla de Atlassian y la marca de ropa francesa), que no guardan relacion con este paquete; el "Loom" relevante aqui es el runtime de ROCm/hrx-system.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gpt-oss-20b-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
