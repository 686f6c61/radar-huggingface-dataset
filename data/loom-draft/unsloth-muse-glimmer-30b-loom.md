# loom-draft/unsloth-Muse-Glimmer-30B-loom

## Resumen

`loom-draft/unsloth-Muse-Glimmer-30B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado de nuevo. Empaqueta el checkpoint GGUF `Muse-Glimmer-30B-UD-Q4_K_XL.gguf` de Unsloth (cuantizacion UD-Q4_K_XL de un modelo de 30.000 millones de parametros) como programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervencion de un LLM en el proceso.

Su relevancia es de infraestructura: permite servir ese checkpoint sobre GPUs AMD mediante el stack `hrx-system` de ROCm y la herramienta `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete esta orientado a hardware Strix Halo (gfx1151, Ryzen AI Max+ 395) y se publica como borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

Se trata, por tanto, de una ficha de caracter experimental y de nicho, con muy poca traccion (76 descargas, 0 likes) y sin mediciones de rendimiento registradas para este paquete en el momento de su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de Muse-Glimmer-30B; la model card no detalla la arquitectura interna) |
| Parametros totales | 30.000 millones (segun el nombre del checkpoint, Muse-Glimmer-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json`) |

Datos adicionales del paquete: maximo de tokens de salida 4.096 (preset `max_tokens`), concurrencia de 1 peticion simultanea, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

No hay informacion en la documentacion proporcionada sobre la arquitectura interna del modelo base Muse-Glimmer-30B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Lo unico verificable es que el paquete parte del checkpoint GGUF `Muse-Glimmer-30B-UD-Q4_K_XL.gguf` publicado por Unsloth en el repositorio `unsloth/Muse-Glimmer-30B-GGUF`, fijado en el commit `faa5b02`, y que el modelo upstream tiene capacidad de entrada de imagen (la model card indica que Loom no la soporta).

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` (commit `c78994a957`) genera programas `.loom` especificos para el checkpoint, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports propios. El servidor expone una API estilo OpenAI, con opciones de despliegue como `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, que consume CPU mientras hay trabajo en vuelo y es la configuracion usada en las mediciones de la tarjeta). No se aplica decodificacion especulativa ni modo de razonamiento en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con contexto de hasta 40.960 tokens por peticion.
- Capacidad de vision: el modelo upstream la tiene, pero Loom no la soporta en este paquete (marcado como no soportado).
- Tool calling: estado no determinado en la tarjeta del paquete.
- Razonamiento / thinking: no aplicable en este runtime.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens.
- Multilingue: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar el modelo con `loom-serve` o Lemonade en un Ryzen AI Max+ 395 y consumirlo desde una aplicacion cliente mediante la API `/v1/chat/completions`, aprovechando el limite de 40.960 tokens por peticion para conversaciones largas en local.
- Evaluacion de la ruta de ejecucion Loom frente a llama.cpp: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de asistentes con documentos de hasta 32.000 tokens: las pruebas de referencia del paquete cubren documentos de 1k a 32k tokens, por lo que encaja en tareas de resumen o preguntas sobre textos extensos en un unico turno.
- Integracion en pipelines de desarrollo para pruebas de regresion de inferencia: usar los comandos documentados (`loom-fetch`, `loom-serve` y la peticion `curl`) como base de un test automatizado que verifique que una actualizacion del runtime no altera la salida codiciosa.
- Banco de pruebas de cuantizacion UD-Q4_K_XL en hardware AMD: comparar la calidad y el comportamiento de esta cuantizacion concreta frente a otras variantes del mismo checkpoint sirviendolas con el mismo runtime.
- Despliegue experimental en entornos con GPU AMD y ROCm donde no se quiera depender de CUDA: el paquete esta construido especificamente contra `ROCm/hrx-system` y el dispositivo `amdgpu://`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion figuran como no re-medidas, por lo que no hay evidencia registrada de rendimiento ni de correccion para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es una cuantizacion Q4_K_XL de un modelo de 30.000 millones de parametros; no se publica el tamano en disco del GGUF en la informacion disponible (el tamano del repo del paquete figura como 0,0 GB).
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU de consumo: el paquete esta orientado a APU Strix Halo con ROCm; no se documenta soporte para otras GPU AMD ni para GPU NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que esa version publicada no puede servir el paquete y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-Muse-Glimmer-30B-loom`).
- Parametros de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (sin mediciones registradas para este paquete).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, las unicas referencias presentes en la documentacion son:

| Aspecto | Este paquete | Checkpoint upstream (`unsloth/Muse-Glimmer-30B-GGUF`) | Referencia de correccion (llama.cpp) |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF | GGUF |
| Runtime | Loom / `hrx-system` (ROCm) | llama.cpp u otros | llama.cpp |
| Contexto | 40.960 tokens por peticion | no disponible | usado como referencia en documentos de 1k-32k |
| Vision | No soportada | Soportada (segun la tarjeta) | Soportada (prueba `vision`) |
| Licencia | MIT | MIT (heredada) | no aplica |
| Estado | Borrador, sin mediciones | Publicado | Referencia |

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como no re-medidas, de modo que no hay prueba registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para Strix Halo.
- Capacidades sin determinar: tool calling y comportamiento de muestreo aparecen como "no determinado".
- Vision no disponible en Loom aunque el modelo upstream la soporte.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en produccion con carga concurrente.
- Contexto acotado a 40.960 tokens por peticion en el preset; no se documenta si el modelo base soporta mas.
- Idiomas soportados no declarados, por lo que no hay garantia de calidad multilingue.
- Licencia MIT: permisiva para uso comercial, pero el paquete hereda las condiciones del checkpoint upstream y del runtime; conviene verificar las licencias de `hrx-system` y `loom-port` antes de un despliegue comercial.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de sesgo o alucinacion del modelo base.
- Dependencia de hardware concreto: el paquete esta generado para `amdgpu://` y Strix Halo; no se documenta portabilidad a otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Muse-Glimmer-30B-loom
- Checkpoint base: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
