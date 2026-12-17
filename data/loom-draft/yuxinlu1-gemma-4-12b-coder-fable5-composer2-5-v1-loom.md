# loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom

## Resumen

`loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom` no es un modelo de lenguaje en sentido estricto, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF` (fichero `gemma4-coding-Q4_K_M.gguf`). El modelo subyacente es un Gemma 4 de 12.000 millones de parametros afinado para codigo, empaquetado para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom` y la pila ROCm/hrx-system.

El paquete esta orientado a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y expone un servidor compatible con la API OpenAI (`/v1/chat/completions`). Su relevancia es acotada: se trata de un borrador de runtime (generado con el commit `c78994a957` de `loom-port` y `4804a0259e` de `hrx-system`) que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir, y cuyas mediciones de rendimiento y puertas de correccion no se han vuelto a medir en Strix Halo.

El repo tiene 0 descargas y 0 likes, no declara pipeline ni idiomas, y su tamano en disco es de 0,0 GB en el momento de la consulta, lo que sugiere un paquete incompleto o recien creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 12B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | hrx-loom / loom-serve (borrador, build `c78994a957`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo subyacente mas alla de identificarlo como un Gemma 4 de 12B afinado para codigo (`gemma-4-12B-coder-fable5-composer2.5-v1`). No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica del paquete es de despliegue, no de modelado: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF sin intervencion de un LLM en el bucle, y `loom-serve` los ejecuta sobre AMD ROCm con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y `model.json.lock` con hashes sha256 de los ficheros fuente.

## Capacidades

- Generacion de texto y codigo (modelo afinado para codigo, segun el nombre del checkpoint).
- Servidor HTTP compatible con la API de chat completions de OpenAI.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por respuesta.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".

## Casos de uso

- Asistente de codigo en local sobre equipos con AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una maquina con Ryzen AI Max+ 395 y consumirlo desde un IDE o un script, con 40.960 tokens de contexto para incluir varios ficheros en la peticion.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete esta pensado para comparar kernels generados por `loom-port` contra la referencia de llama.cpp sobre el mismo GGUF, con puertas de correccion (`golden`, `kl`, `compare`, `sampling`, `logits`) que miden divergencias token a token.
- Pruebas de integracion de runtimes alternativos en ROCm: util para equipos que quieran validar `loom-serve` antes de que `hrx-loom` 0.3.0 incorpore el commit necesario, ejecutando peticiones de chat y midiendo latencia y throughput.
- Generacion de codigo en pipelines internos sin GPU NVIDIA: al soportar solo AMD via ROCm, cubre escenarios donde no hay acceso a CUDA y se necesita un modelo de 12B cuantizado a Q4_K_M.
- Laboratorio de investigacion sobre cuantizacion Q4_K_M: permite reproducir el comportamiento de un Gemma 4 12B coder cuantizado a 4 bits y comparar log-probs frente a una ejecucion f32 de referencia.
- Prototipado de agentes con contexto largo: aunque el tool calling no esta determinado, el contexto de 40.960 tokens permite experimentar con prompts largos y cadenas de razonamiento multi-paso antes de confirmar si el runtime expone correctamente las llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (12B en Q4_K_M) cabe esperar del orden de 7-8 GB de pesos, pero la tarjeta no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer NVIDIA: no aplicable; el paquete esta generado para ROCm/hrx-system y usa `--device=amdgpu://`.
- Compatibilidad con GPU consumer AMD: orientado a APUs Strix Halo; no se documentan otras.
- Opciones de despliegue: `loom-serve` (build propio desde el commit `c78994a957` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade como cliente (aunque la version publicada aun no puede servir estos programas).
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 12B coder Q4_K_M, Loom) | 12B | 40.960 tokens (preset Loom) | `.loom` / GGUF | MIT | Borrador de runtime, solo AMD ROCm, sin mediciones |
| `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF` | 12B | no disponible | GGUF | MIT (segun el paquete) | Checkpoint de origen, ejecutable con llama.cpp |
| Gemma 4 12B base (upstream) | 12B | no disponible | safetensors / GGUF | no disponible en la informacion | Modelo original con vision y audio; Loom no los soporta |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: ninguna de las puertas de correccion (`golden`, `kl`, `compare`, `agent`, `sampling`, etc.) tiene ejecucion registrada en Strix Halo.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para este paquete.
- Concurrencia de 1 peticion: no apto para servir a varios usuarios simultaneos sin escalado horizontal.
- Salida maxima de 4.096 tokens: limita respuestas largas o generacion de ficheros extensos.
- Sin vision ni audio: aunque el modelo upstream los soporta, Loom no los implementa.
- Tool calling y razonamiento sin determinar: no se puede asumir soporte de function calling ni de modo thinking.
- Idiomas no declarados: no hay garantia de cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Repo vacio en el momento de la consulta (0,0 GB, 0 descargas): verificar la integridad de los ficheros antes de usarlo.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint de origen y del modelo Gemma subyacente debe verificarse por separado antes de uso comercial.
- Riesgo de alucinacion no evaluado en este paquete: no hay pruebas de comportamiento en dominios fuera de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom
- Checkpoint de origen: https://huggingface.co/yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
