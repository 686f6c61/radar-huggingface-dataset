# loom-fun-staging/unsloth-Inkling-2-Mini-loom-r9700

## Resumen

Inkling-2-Mini (UD-Q4_K_XL) para AMD Loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/Inkling-2-Mini-GGUF`, en su variante `Mainline_Support/Inkling-2-Mini-UD-Q4_K_XL.gguf_file`. Lo publica la organizacion `loom-fun-staging` dentro del ecosistema Loom, un stack de inferencia de ROCm/hrx-system orientado a GPUs AMD, y se ha generado con el flujo de trabajo `loom-skills`.

El objetivo del paquete no es entrenar un modelo nuevo, sino ofrecer una ruta de ejecucion optimizada para dos aceleradores AMD concretos: el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB). El modelo subyacente es Inkling-2-Mini de Thinking Machines, del que la model card solo identifica el nombre de familia y el checkpoint cuantizado Q4_K_XL; no se detallan arquitectura, numero de parametros ni longitud de contexto.

Su relevancia es de infraestructura: la model card publica mediciones frente a llama.cpp en Strix Halo que reportan hasta +202 % en decodificacion de contexto corto (45,0 frente a 14,9 tok/s) y hasta +2723 % en prefill de 16k tokens (1259,0 frente a 44,6 tok/s), con un 78-81 % del techo roofline en decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; paquete de despliegue Loom sobre GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las pruebas de rendimiento alcanzan 32k tokens de contexto y el servidor llama.cpp de referencia se configuro con `-c 33792` |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, formato Unsloth Dynamic 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | unsloth/Inkling-2-Mini-GGUF |
| Aceleradores objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0 (`loom-fetch`, `loom-serve`) |
| API | endpoint compatible con OpenAI `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repo | 0,0 GB reportados en Hugging Face (no refleja el peso real del GGUF) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion / actualizacion | 2026-12-01 / 2026-12-01 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Inkling-2-Mini: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimensiones. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si documenta la model card es la capa de despliegue. El paquete se genera con `loom-skills` y contiene programas `.loom` y una tarjeta `model.json` que describen un preset de ejecucion para `loom-serve`. El checkpoint GGUF se usa sin modificar: la cuantizacion UD-Q4_K_XL proviene del repositorio de Unsloth y el paquete Loom solo anade la configuracion de ejecucion. El preset habilita espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), reserva fija del pool de memoria (`--pool_backing=fixed`) y, en la variante para R9700, precarga de pesos en el host (`--parameter_mode=preload`).

Un detalle tecnico relevante es que el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible en ninguna de las dos rutas comparadas.

## Capacidades

- Generacion de texto y conversaciones multi-turno a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort`, con valor `none` documentado en el ejemplo de peticion.
- Procesamiento de prompts largos: las mediciones cubren prefill de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Servicio concurrente: se reportan mediciones agregadas con 4 streams en paralelo (96,8 tok/s agregados en Strix Halo).
- Soporte de plantilla de chat con Jinja en la ruta de referencia (argumento `--jinja` en llama.cpp); la ruta Loom expone el mismo contrato de chat.
- Capacidades de vision, audio, tool calling, function calling y agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en un APU Strix Halo: el paquete esta pensado para ejecutarse en un Ryzen AI Max+ 395 sin GPU dedicada, con 45,0 tok/s de decodificacion en contexto corto, lo que permite atender un asistente conversacional interactivo en una maquina de escritorio.
- Procesamiento de documentos largos en local: con 1259,0 tok/s de prefill a 16k tokens y 1110,2 tok/s a 32k, el modelo es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no deben salir de la maquina.
- Despliegue en estacion de trabajo con Radeon AI PRO R9700: la variante `chat-r9700` con `--parameter_mode=preload` esta orientada a una GPU profesional de 32 GB, adecuada para entornos de desarrollo donde se quiere inferencia dedicada sin depender de CUDA.
- Servicio multiusuario ligero: las mediciones de 4 streams con 96,8 tok/s agregados indican que el paquete puede servir varias peticiones concurrentes en un unico acelerador, suficiente para un equipo pequeno o para un backend de pruebas interno.
- Evaluacion comparativa de motores de inferencia: al incluir una metodologia detallada frente a llama.cpp (mismo GGUF, misma maquina, mismos prompts, mediana de 3 sesiones), el paquete sirve como referencia reproducible para medir el rendimiento de Loom frente a otras rutas en hardware AMD.
- Integracion en pipelines internos mediante API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un cliente existente de OpenAI por el servidor local cambiando unicamente la URL base, util para prototipos y entornos aislados.
- Entorno de pruebas para desarrolladores de ROCm: al estar empaquetado con `loom-fetch` y `loom-serve` de `hrx-loom`, permite validar el stack Loom y el driver amdgpu en gfx1151 y gfx1201 sin compilar llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para Strix Halo (gfx1151), comparando Loom frente a llama.cpp ROCm (build CPU, 12 hilos, KV cache f32, `-c 33792 -np 1`). Valores en tokens por segundo; mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 14,9 | 45,0 | +202 % | 57,2 | 79 % |
| Decode tok/s, contexto 2k | 11,3 | 42,1 | +273 % | 54,1 | 78 % |
| Decode tok/s, contexto 32k | no medido | 35,4 | no medido | 43,9 | 81 % |
| Prefill tok/s, documento 1k | 57,6 | 1117,6 | +1840 % | 4792,4 | 23 % |
| Prefill tok/s, documento 2k | 53,6 | 1284,9 | +2297 % | 4701,2 | 27 % |
| Prefill tok/s, documento 8k | 48,7 | 1329,3 | +2630 % | 4511,8 | 29 % |
| Prefill tok/s, documento 16k | 44,6 | 1259,0 | +2723 % | 4329,3 | 29 % |
| Prefill tok/s, documento 32k | no medido | 1110,2 | no medido | 4014,1 | 28 % |
| 4 streams, decode agregado tok/s | no medido | 96,8 | no medido | 217,8 | 44 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia relevantes:

- La comparacion usa el mismo GGUF, la misma maquina y sesion y los mismos prompts; Loom se sirve con espera activa y llama.cpp con sus valores por defecto mas los argumentos de servidor indicados.
- No se realizo barrido de ajuste en ninguno de los dos motores.
- La decodificacion especulativa no se aplica en ninguna fila de un solo stream porque el GGUF no tiene cabeza MTP ni hay drafter publicado para este modelo.
- Las filas de 32k y de 4 streams no tienen valor para llama.cpp porque el servidor de referencia se configuro con contexto 33792 y una sola ranura.
- El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %, usando el backend medido disponible; con un solo backend valido se usa ese.
- Medicion realizada el 2026-11-25 en un AMD Ryzen AI Max+ 395 con Radeon 8060S y una Radeon AI PRO R9700, sobre Ubuntu 24.04.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El paquete esta cuantizado en UD-Q4_K_XL y la variante R9700 apunta a una GPU de 32 GB; el contexto de referencia del servidor llama.cpp es de 33792 tokens con KV cache en f32.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende del stack ROCm/hrx-system y del dispositivo `amdgpu://`.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve`. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run --user` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Alternativas de despliegue para el mismo GGUF: llama.cpp, con el que se compara en la model card (build ROCm/CPU y Vulkan).
- Latencia y throughput: ver la tabla de benchmarks; en Strix Halo, 45,0 tok/s de decodificacion en contexto corto y 1117,6 tok/s de prefill a 1k tokens. No hay datos de latencia (tiempo hasta el primer token) publicados.
- El paquete ocupa 0,0 GB segun Hugging Face, un valor que no refleja el tamano real de los pesos y que impide estimar el espacio en disco a partir de los metadatos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion publicada es de motor de inferencia (Loom frente a llama.cpp) sobre el mismo checkpoint, no frente a otros modelos. Como referencia de categoria, el propio paquete declara como base `unsloth/Inkling-2-Mini-GGUF`, del que no se detallan parametros, contexto ni resultados de calidad.

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp | Otros modelos de la categoria |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | hasta 32k medidos | 33792 configurado | no disponible |
| Decode corto (Strix Halo) | 45,0 tok/s | 14,9 tok/s | no disponible |
| Prefill 16k (Strix Halo) | 1259,0 tok/s | 44,6 tok/s | no disponible |
| Licencia | MIT | MIT (heredada del GGUF) | no disponible |
| Disponibilidad | Hugging Face, 0 descargas | GGUF publico de Unsloth | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-01): es un artefacto de staging sin validacion de la comunidad.
- El tamano de repo reportado es 0,0 GB, lo que sugiere que los pesos pueden no estar materializados en el repositorio o que los metadatos no son fiables; conviene verificar el contenido antes de usarlo en produccion.
- Dependencia fuerte de hardware AMD concretos: el paquete esta generado para gfx1151 y gfx1201 y no documenta soporte para otras GPUs.
- En hosts con memlock de 8 MiB es necesario un lanzamiento especial con `systemd-run` o elevar `ulimit -l`; sin ello, el servidor puede fallar al arrancar.
- No hay decodificacion especulativa disponible: el GGUF carece de cabeza MTP y no existe drafter publicado para este modelo, lo que limita el throughput en decodificacion.
- Las mediciones de prefill alcanzan solo el 23-29 % del roofline, frente al 78-81 % en decodificacion: el margen de mejora en procesamiento de prompts es amplio.
- La comparacion con llama.cpp usa una build CPU de 12 hilos, no una build ROCm o Vulkan, por lo que los margenes publicados no representan una comparacion frente a la mejor ruta posible en la misma GPU.
- No hay datos de sesgos, tasas de alucinacion, idiomas soportados ni evaluaciones de calidad; no se puede recomendar el modelo para tareas sensibles sin evaluacion propia.
- La licencia MIT permite uso comercial, pero se hereda del checkpoint base y conviene revisar tambien las condiciones de `unsloth/Inkling-2-Mini-GGUF` y del modelo original de Thinking Machines.
- El parametro `reasoning_effort` aparece en el ejemplo con valor `none`; no se documenta el comportamiento con otros valores ni la existencia de un modo de razonamiento extendido.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/loom-fun-staging/unsloth-Inkling-2-Mini-loom-r9700
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
