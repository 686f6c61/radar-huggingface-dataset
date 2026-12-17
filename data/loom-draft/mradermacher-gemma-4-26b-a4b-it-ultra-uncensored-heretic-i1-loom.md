# loom-draft/mradermacher-gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-loom

## Resumen

Este repositorio no es un modelo de lenguaje en sentido estricto, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir de un checkpoint GGUF ya existente: `mradermacher/gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF`, en su cuantizacion Q4_K_M. El modelo subyacente es una variante afinada de Gemma 4 26B A4B en modo instruccion, con una capa de "uncensoring" y "heretic" aplicada por el autor original del GGUF; el paquete Loom solo lo empaqueta para su ejecucion sobre GPU AMD mediante el runtime `hrx-loom`.

La relevancia de este repositorio es de infraestructura, no de modelado: demuestra la conversion de un GGUF a un formato nativo de Loom para hardware AMD (en concreto, Ryzen AI Max+ 395 "Strix Halo", gfx1151), con servidor compatible con la API de OpenAI (`/v1/chat/completions`). El autor del paquete es `loom-draft`, con licencia MIT declarada, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 0.0 GB.

Se trata de un lanzamiento en estado de borrador ("draft runtime"): los programas se generaron contra una revision concreta de `ROCm/hrx-system` que no esta incluida en la version publicada de `hrx-loom` 0.3.0 ni en Lemonade, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port` para poder servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el nombre del checkpoint indica Gemma 4 26B A4B, pero no se detalla la arquitectura interna) |
| Parametros totales | 26B (segun el nombre del checkpoint `gemma-4-26B-A4B`) |
| Parametros activos | 4B (segun el sufijo `A4B` del nombre; sugiere arquitectura MoE, no confirmado en la documentacion) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en este paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT (declarada en el repositorio del paquete) |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `weights.loom` |

Otros datos del paquete:

| Parametro | Valor |
|---|---|
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado (etiquetas think no confirmadas) |
| Decodificacion especulativa | No aplicable |
| Entrada de imagen | No soportada por Loom (el modelo original si la tiene) |
| Entrada/salida de audio | No soportada por Loom (el modelo original si la tiene) |
| Muestreo | No determinado |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. El nombre del checkpoint (`gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1`) sugiere una variante de Gemma 4 de 26.000 millones de parametros totales con 4.000 millones activos (patron habitual de modelos MoE), en version instruccion (`it`), afinada por el autor `mradermacher` con las tecnicas que su nomenclatura denomina "ultra-uncensored" y "heretic". No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas.

Lo que si documenta el repositorio es la capa de despliegue: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin bucle de LLM en el proceso de generacion, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios. El paquete incluye `model.json` con ficheros fuente fijados por sha256, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: no determinado.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original la soporta.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo original las soporta.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de la pila Loom sobre hardware AMD: el paquete sirve para probar el runtime `hrx-loom` en una GPU Strix Halo (gfx1151) con un modelo de 26B en Q4_K_M, midiendo latencia y throughput frente a llama.cpp una vez se publiquen las mediciones pendientes.
- Desarrollo de servidores compatibles con OpenAI sobre ROCm: al exponer `/v1/chat/completions`, permite integrar el modelo en clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Pruebas de integracion en Lemonade: el flujo `lemonade pull` esta documentado, aunque el propio autor advierte que la version publicada de Lemonade todavia no puede servir estos programas; sirve como caso de prueba para la futura version que incluya la revision necesaria.
- Experimentacion con modelos afinados sin censura en entornos controlados: el checkpoint subyacente es una variante "uncensored/heretic" de Gemma 4, util para investigacion sobre comportamiento de modelos afinados, siempre con las cautelas de contenido que implica.
- Validacion de correctitud de kernels generados: el paquete incluye gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que permiten comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Despliegue local en un equipo con Ryzen AI Max+ 395: con 26B en Q4_K_M y un pool de memoria fijo (`--pool_backing=fixed`), el paquete esta pensado para ejecucion local en esa plataforma concreta, no para servidores multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" del repositorio indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todos los gates de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es de 26B en Q4_K_M (aproximadamente 14-16 GB de pesos segun la regla habitual de ~4,5 bits por parametro, estimacion no confirmada en la documentacion).
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer: no confirmada; el paquete esta generado para el backend ROCm/hrx-system y el dispositivo `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`) y Lemonade (`lemonade pull`), con la advertencia de que la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp estan pendientes de repetir.
- Memoria: el preset usa pool de memoria fijo (`--pool_backing=fixed`), que reserva el pool completo por adelantado en lugar de crecer de forma elastica.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos. Como referencia estructural, el paquete es comparable a otros empaquetados GGUF para runtimes alternativos (por ejemplo, conversiones a formatos de llama.cpp, MLX o TensorRT-LLM), pero no se aportan cifras que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision de `ROCm/hrx-system` no incluida en `hrx-loom` 0.3.0 ni en Lemonade; sin compilar `loom-serve` desde el commit indicado, el paquete no se puede servir.
- Sin mediciones: todos los gates de correctitud y las comparativas de rendimiento frente a llama.cpp figuran como "not yet re-measured"; no hay evidencia registrada de correctitud ni de rendimiento.
- Capacidades no determinadas: tool calling, razonamiento/thinking y muestreo no estan confirmados.
- Modalidades perdidas: el modelo original soporta imagen y audio, pero Loom no; este paquete solo ofrece texto.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Modelo afinado "uncensored/heretic": el checkpoint subyacente ha sido modificado para reducir restricciones de contenido; esto implica riesgos de generar contenido inapropiado y de sesgos no evaluados, y no se documenta ninguna evaluacion de seguridad.
- Licencia: el paquete declara MIT, pero la licencia del modelo base Gemma y del checkpoint de `mradermacher` no se detalla en la informacion proporcionada; conviene verificar los terminos de uso comercial del modelo original antes de produccion.
- Idiomas soportados no disponibles.
- Repositorio sin uso registrado (0 descargas, 0 likes) y con 0.0 GB de tamano declarado, lo que sugiere que los artefactos pueden no estar completos o publicados en el momento de la consulta.
- Sesgos y riesgo de alucinacion: no hay informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
