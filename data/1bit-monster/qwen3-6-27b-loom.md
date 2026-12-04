# 1bit-MONSTER/qwen3.6-27b-loom

## Resumen

Qwen3.6-27b-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/Qwen3.6-27B-GGUF`, concretamente la cuantizacion `Qwen3.6-27B-UD-Q4_K_XL.gguf`. Lo publica el usuario 1bit-MONSTER y esta pensado para ejecutarse sobre hardware AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" con grafica integrada Radeon 8060S, usando el runtime `hrx-loom` (version 0.3.0) y el flujo de trabajo loom-skills.

No se trata de un modelo nuevo ni de un fine-tune: los pesos son los de Qwen3.6-27B en cuantizacion Q4_K_XL, y lo que aporta el autor es un entorno de inferencia optimizado con decodificacion especulativa DFlash (profundidad 3) y un servidor compatible con la API de OpenAI. El interes practico esta en las cifras de rendimiento declaradas frente a llama.cpp en el mismo equipo: hasta un 58 % mas de velocidad de decodificacion en contextos largos y hasta un 67 % mas de prefill, con 4 peticiones concurrentes y una ventana de 169.984 tokens por peticion.

La relevancia ahora mismo es que demuestra que el hardware integrado de AMD puede servir modelos de 27B en Q4 con latencias competitivas si se usa un stack especifico, algo que hasta hace poco requeria GPUs discretas. El paquete tiene muy poca traccion (24 descargas, 0 likes) y la model card es incompleta en varias secciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.6-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 169.984 tokens por peticion |
| Tipos de cuantizacion | GGUF Q4_K_XL (UD-Q4_K_XL); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Modelo base | unsloth/Qwen3.6-27B-GGUF |
| Runtime | hrx-loom 0.3.0 |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto (drafter Anbeeld/Qwen3.6-27B-DFlash-GGUF) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base Qwen3.6-27B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la capa de despliegue: el autor empaqueta el GGUF sin modificar y lo sirve con el runtime Loom sobre IREE, con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`).

La innovacion tecnica destacable es la decodificacion especulativa DFlash con profundidad 3, que usa un modelo borrador separado (Anbeeld/Qwen3.6-27B-DFlash-GGUF) para proponer tokens que el modelo principal valida. Segun la model card, esta funcion esta activada por defecto en las mediciones de un solo flujo, mientras que las pruebas de 4 flujos se hicieron con drafting desactivado. Tambien se documenta el soporte de tool calling y de modo de razonamiento (thinking) mediante la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento conversacional a traves de la API `/v1/chat/completions` estilo OpenAI.
- Modo de razonamiento (thinking) activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling estilo OpenAI (`tools` y `tool_calls`), apto para integraciones con agentes y funciones externas.
- Decodificacion especulativa DFlash integrada para acelerar la generacion.
- Concurrencia de 4 peticiones simultaneas con una ventana de 169.984 tokens por peticion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada por Loom, aunque el modelo base upstream si la tiene segun la model card.
- Audio: no aplicable.

## Casos de uso

- Atencion al cliente automatizada: con 169.984 tokens de contexto por peticion se pueden mantener conversaciones multi-turno largas o inyectar historiales completos de tickets sin truncar, y el tool calling permite consultar sistemas de CRM o bases de conocimiento en mitad de la conversacion.
- Asistente de codigo en local: el modelo de 27B en Q4 cabe en el hardware Strix Halo y puede servir autocompletado y explicacion de codigo mediante la API compatible con OpenAI, integrandose en plugins de editores que ya hablan ese protocolo.
- Procesamiento de documentos largos: con casi 170k tokens de contexto y un prefill medido de 419,8 tok/s a 32k, es viable resumir contratos, informes o expedientes completos en una sola pasada sobre un equipo de sobremesa.
- Agentes de multiples pasos: el soporte de `tool_calls` y el modo thinking permiten encadenar razonamiento y llamadas a herramientas para tareas como busqueda web, ejecucion de consultas SQL o gestion de ficheros.
- Despliegue en entornos sin GPU discreta: al ejecutarse sobre el SoC Ryzen AI Max+ 395 con grafica integrada, sirve para laboratorios, docencia o prototipado donde no hay presupuesto para A100/H100.
- Servicio de inferencia para 4 usuarios concurrentes: con 46,1 tok/s agregados en 4 flujos, puede atender un pequeno equipo interno de desarrolladores o investigadores con una sola maquina.
- Evaluacion comparativa de runtimes: util como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y el mismo hardware.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de inferencia (no benchmarks de calidad como MMLU o HumanEval) comparando Loom frente a llama.cpp ROCm en un Ryzen AI Max+ 395 con Radeon 8060S, medidas el 2026-12-03:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 18,2 | 24,5 | +35 % | 13,5 | 181 % |
| Decode tok/s, contexto 2k | 15,4 | 24,2 | +57 % | 13,4 | 181 % |
| Decode tok/s, contexto 32k | 13,2 | 20,8 | +58 % | 12,0 | 173 % |
| Prefill tok/s, documento 1k | 296,9 | 497,2 | +67 % | 895,7 | 56 % |
| Prefill tok/s, documento 2k | 300,9 | 495,5 | +65 % | 892,1 | 56 % |
| Prefill tok/s, documento 8k | 312,3 | 500,0 | +60 % | 871,2 | 57 % |
| Prefill tok/s, documento 16k | 287,9 | 467,3 | +62 % | 844,7 | 55 % |
| Prefill tok/s, documento 32k | 263,3 | 419,8 | +59 % | 796,4 | 53 % |
| 4 flujos, decode agregado tok/s | 38,6 | 46,1 | +19 % | 53,8 | 86 % |
| Tokens especulativos aceptados | no medido | no medido | n/a | n/a | n/a |

Advertencias metodologicas declaradas por el autor: los valores son la mediana de una sola sesion; el build de llama.cpp ROCm no se registro; las filas de un solo flujo usan DFlash profundidad 3 en Loom pero no drafting en llama.cpp (no es la misma configuracion en ambos motores); las filas de 4 flujos usan ambos motores sin drafting; el roofline es una estimacion (228 GB/s de ancho de banda efectivo, 44 TFLOP/s a 85 W); los porcentajes superiores al 100 % del roofline se marcan como medidos por encima del techo modelado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S (gfx1151), 32 nucleos, memoria unificada; el paquete esta generado y medido en ese equipo.
- VRAM/memoria: no se especifica el consumo exacto; un Q4_K_XL de 27B ocupa del orden de 15-17 GB de pesos, pero la cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: Radeon 8060S (integrada en Strix Halo) como plataforma validada; otras GPU AMD no estan documentadas en la informacion disponible.
- Cabe en GPU de consumo: si, en el hardware integrado Strix Halo; no hay datos para RTX 4090, A100 o H100 en este paquete.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalacion via pipx); llama.cpp ROCm como alternativa comparada. No se documenta soporte de vLLM, Ollama o TGI para este paquete.
- Notas de despliegue: en hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` y `SystemCallErrorNumber=ENOSYS`, o subir `ulimit -l`.
- Latencia y throughput: 24,5 tok/s de decode en prompt corto, 20,8 tok/s a 32k de contexto, 419,8-500 tok/s de prefill y 46,1 tok/s agregados con 4 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27b-loom (este paquete) | 27B | 169.984 tokens | 24,5 tok/s decode (Strix Halo, Loom) | MIT | Hugging Face, 24 descargas |
| unsloth/Qwen3.6-27B-GGUF (base) | 27B | no disponible | no disponible | no disponible | Hugging Face |
| Mismo GGUF servido con llama.cpp ROCm | 27B | no disponible | 18,2 tok/s decode, 296,9 tok/s prefill | no disponible | Runtime generico |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion documentada es la del mismo checkpoint bajo dos runtimes distintos.

## Limitaciones y advertencias

- Los pesos son identicos al checkpoint base; cualquier sesgo, riesgo de alucinacion o limitacion linguistica del Qwen3.6-27B original se hereda sin cambios y no se documenta en esta model card.
- La model card esta incompleta: faltan secciones de idiomas, arquitectura, datos de entrenamiento y benchmarks de calidad.
- La seccion "Correctness" aparece truncada en la informacion proporcionada.
- Vision no soportada por el runtime Loom aunque el modelo upstream la tenga; si se necesita entrada de imagenes hay que usar otro stack.
- El rendimiento declarado se midio en una sola sesion, con una sola maquina y sin barrido de ajustes; los margenes frente a llama.cpp pueden no reproducirse en otros equipos o builds.
- La comparacion con llama.cpp no usa la misma configuracion de drafting en las filas de un solo flujo, lo que favorece a Loom en esas filas.
- Algunos valores superan el techo roofline estimado (181 % en decode), lo que indica que la estimacion de roofline es conservadora o que la medicion tiene incertidumbre.
- El paquete esta atado a un runtime concreto (`hrx-loom` 0.3.0) y a hardware AMD Strix Halo; la portabilidad a otras plataformas no esta documentada.
- Depende de un modelo borrador externo (Anbeeld/Qwen3.6-27B-DFlash-GGUF) para la decodificacion especulativa.
- La licencia MIT del paquete no aclara por si sola los terminos del checkpoint base; conviene verificar la licencia de unsloth/Qwen3.6-27B-GGUF antes de uso comercial.
- Proyecto con muy poca adopcion (24 descargas, 0 likes) y sin mantenimiento demostrado; no recomendable como dependencia critica de produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/Qwen3.6-27B-DFlash-GGUF
- Repositorio del runtime: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
