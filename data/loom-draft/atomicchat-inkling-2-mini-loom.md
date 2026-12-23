# loom-draft/AtomicChat-Inkling-2-Mini-loom

## Resumen

AtomicChat-Inkling-2-Mini-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `AtomicChat/Inkling-2-Mini-GGUF`, en su cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` y esta orientado a ejecutar el modelo sobre GPUs AMD mediante el stack Loom (`hrx-system`/`hrx-loom`), con soporte especifico para AMD Strix Halo. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad y runtime que traduce un GGUF existente a un formato servible por `loom-serve` y por Lemonade.

Su relevancia es practica: permite servir un modelo conversacional de tipo Mini en hardware AMD integrado (Strix Halo, limite de 85 W) con una API compatible con OpenAI (`/v1/chat/completions`), y publica mediciones de rendimiento frente a llama.cpp ROCm en el mismo equipo. El paquete se encuentra en estado de "draft runtime": requiere una compilacion concreta de `loom-serve` desde el commit `85a695125d` de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

Los datos de arquitectura, parametros, contexto de entrenamiento e idiomas del modelo subyacente no estan disponibles en la informacion proporcionada; la ficha refleja unicamente lo que documenta el paquete Loom y su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente: Inkling-2-Mini; el paquete es un port a formato Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete incluye el preset Loom correspondiente |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Modelo base | AtomicChat/Inkling-2-Mini-GGUF |
| Hardware objetivo | AMD Strix Halo (APU), stack Loom / ROCm |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente (tipo de transformer, numero de capas, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO o innovaciones como decodificacion especulativa). Lo que si documenta el paquete es el proceso de portabilidad: los programas `.loom` se generan con `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime, y sin intervencion de un LLM en el bucle de generacion. El checkpoint GGUF de origen no se modifica.

Un detalle tecnico relevante es que el GGUF no incluye cabeza MTP y no existe un drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones. El paquete tambien documenta dos opciones de ejecucion en `loom-serve`: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / thinking: no aplicable segun la model card del paquete.
- Reasoning effort: no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre APU AMD Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` con `loom-serve` o Lemonade en un equipo de consumo con GPU integrada, con hasta 40.960 tokens de contexto por peticion, adecuado para asistentes personales y prototipos sin GPU dedicada.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 63,1 tok/s en 32k y 116,6 tok/s en 16k, es viable resumir o extraer informacion de informes y contratos de decenas de paginas en un unico paso sin troceado agresivo.
- Portabilidad de checkpoints GGUF a nuevos runtimes: el propio artefacto sirve como caso de estudio de `loom-port` para convertir un GGUF existente en programas `.loom` y evaluar el rendimiento frente a llama.cpp ROCm en el mismo hardware.
- Evaluacion comparativa de motores de inferencia: las mediciones publicadas (decode 32,3 tok/s en prompt corto, 29,3 tok/s en 2k, 19,7 tok/s en 32k) permiten usar este paquete como referencia reproducible en pruebas de rendimiento de servidores de inferencia sobre Strix Halo.
- Integracion en Lemonade: el paquete se puede obtener con `lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-loom`, lo que encaja en flujos de trabajo que ya usan Lemonade como capa de servicio local de modelos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base facilita su uso interno y su redistribucion en productos comerciales, siempre que se respeten las condiciones de MIT.
- Pruebas de API en pipelines de CI: el endpoint compatible con OpenAI y el arranque mediante `loom-fetch` y `loom-serve` permiten automatizar pruebas de integracion de clientes de chat contra un servidor local determinista.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts (medias de 3 sesiones; Loom servido con espera activa):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 32,3 | no medido |
| Decode tok/s, contexto 2k | 29,3 | no medido |
| Decode tok/s, contexto 32k | 19,7 | no medido |
| Prefill tok/s, documento 1k | 315,3 | no medido |
| Prefill tok/s, documento 2k | 267,4 | no medido |
| Prefill tok/s, documento 8k | 187,6 | no medido |
| Prefill tok/s, documento 16k | 116,6 | no medido |
| Prefill tok/s, documento 32k | 63,1 | no medido |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguno de los dos motores para las filas de un solo stream; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de misma ejecucion de ±3 %; roofline no calculado. Medicion del 2026-12-19 en Linux, con `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete esta orientado a memoria unificada de APU AMD Strix Halo, no a VRAM dedicada.
- GPU recomendadas: AMD Strix Halo (runners DevLab Dispatch); no se documentan requisitos para GPUs NVIDIA ni para GPUs AMD dedicadas.
- Compatibilidad con GPU de consumo: el objetivo declarado es Strix Halo, una APU con memoria unificada; no hay datos sobre RTX 4090, A100 u H100.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-loom`). Requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` mientras no haya una release de hrx-loom con esa revision.
- Latencia y throughput estimados: decode de 32,3 tok/s en prompt corto, 29,3 tok/s en 2k y 19,7 tok/s en 32k; prefill de 315,3 tok/s en 1k y 63,1 tok/s en 32k, medidos a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-Inkling-2-Mini-loom | no disponible | 40.960 tokens | decode 32,3 tok/s (prompt corto) en Strix Halo; sin benchmarks de calidad | MIT | paquete Loom en Hugging Face; runtime en estado draft |
| AtomicChat/Inkling-2-Mini-GGUF (modelo base) | no disponible | no disponible en la informacion | no disponible | no disponible en la informacion | GGUF en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` ejecutando el mismo GGUF | no disponible | 65.536 tokens configurados (`-c 65536`) | margen frente a Loom no medido en la informacion | MIT (llama.cpp) | binarios y codigo abierto |

La comparativa con modelos de la misma categoria (mismo tamano o misma tarea) no esta disponible: la informacion proporcionada no incluye datos de arquitectura, parametros ni benchmarks de calidad del modelo Inkling-2-Mini ni de alternativas.

## Limitaciones y advertencias

- Estado de runtime draft: los programas `.loom` se generaron con `loom-port 85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada frente a la implementacion de referencia en llama.cpp.
- La model card se corta en la seccion de correccion; el resto del documento no esta disponible en la informacion proporcionada.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la soporte.
- Tool calling, reasoning effort y muestreo figuran como "not determined", lo que impide asumir su funcionamiento en produccion.
- Sin datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad del modelo subyacente.
- El paquete no modifica el GGUF, por lo que las limitaciones del modelo base (desconocidas en esta informacion) se heredan integramente.
- Licencia MIT: permite uso comercial y redistribucion con atribucion y aviso de licencia; no hay restricciones adicionales documentadas en el paquete.
- El rendimiento medido corresponde a un unico tipo de hardware (Strix Halo a 85 W) y a una fecha concreta (2026-12-19); los runners varian entre sesiones segun la propia metodologia.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Inkling-2-Mini-loom
- Modelo base GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Repositorio ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50521877970
