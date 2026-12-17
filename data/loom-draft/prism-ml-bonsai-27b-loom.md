# loom-draft/prism-ml-Bonsai-27B-loom

## Resumen

Bonsai-27B-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `prism-ml/Bonsai-27B-gguf`, en concreto del fichero `Bonsai-27B-Q1_0.gguf`. Lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientado a ejecutar el modelo sobre GPUs AMD mediante el runtime ROCm/hrx-system.

El interes de esta ficha no esta en el modelo base en si, sino en el formato de empaquetado: Loom compila programas especificos para el hardware (etiqueta `strix-halo`, gfx1151) que exponen una API compatible con OpenAI (`/v1/chat/completions`). Es un artefacto experimental de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

El repositorio tiene un tamano de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no se dispone de datos sobre la arquitectura interna, el entrenamiento ni los idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF `prism-ml/Bonsai-27B-gguf`, sin detallar) |
| Parametros totales | no disponible (la denominacion del checkpoint sugiere 27B, no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q1_0 (checkpoint `Bonsai-27B-Q1_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q1_0; incluye `model.json`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` (generador `7742274`) |
| Modelo base | `prism-ml/Bonsai-27B-gguf` @ `f10afb3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). La model card de este repositorio solo describe el empaquetado Loom: programas `.loom` generados por `loom-port` contra ROCm/hrx-system `4804a0259e`, con backports de runtime del propio `loom-port` (commit `c78994a957`).

Los elementos tecnicos destacables del paquete son de infraestructura, no de modelado: exportacion de pesos a `weights.loom`, generacion de kernels especificos para gfx1151 (Strix Halo), soporte de `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU y `--pool_backing=fixed` para reservar de antemano el pool de memoria del preset. No hay decodificacion especulativa (marcada como no aplicable) ni esfuerzo de razonamiento configurable (no aplicable).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida limitada a 4.096 tokens por peticion segun el preset.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible.

## Casos de uso

- Evaluacion de la cadena de herramientas Loom en hardware AMD: el paquete sirve para probar `loom-fetch`, `loom-serve` y el flujo de generacion con `loom-port` sobre una GPU gfx1151, comparando la salida frente a la referencia de llama.cpp.
- Prototipado de servicios compatibles con OpenAI en local: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar un cliente existente (SDK de OpenAI, scripts de chat) al servidor sin cambiar el codigo de aplicacion.
- Documentos largos de hasta 40k tokens: el contexto de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola peticion, siempre que la latencia con Q1_0 sea aceptable.
- Pruebas de regresion de kernels: los gates `kernel_tests`, `golden`, `compare` y `kl` descritos en la tarjeta estan pensados para validar la correccion numerica de los kernels generados frente a llama.cpp y frente a una ejecucion f32 del mismo GGUF.
- Banco de pruebas de cuantizacion extrema: el checkpoint Q1_0 permite estudiar la degradacion de calidad en cuantizaciones de 1 bit sobre un modelo de la familia 27B, comparando respuestas codiciosas token a token contra la referencia.
- Integracion en Lemonade: la tarjeta documenta `lemonade pull loom-draft/prism-ml-Bonsai-27B-loom`, de modo que el paquete puede usarse como caso de prueba para la gestion de modelos de ese servidor (con la salvedad de la version de runtime).
- Investigacion sobre runtimes alternativos a llama.cpp: util para medir el rendimiento y la fidelidad de un backend de compilacion de programas frente al backend GGUF de referencia en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de rendimiento frente a llama.cpp en Strix Halo (gfx1151) indica explicitamente que los resultados de este paquete "aun no se han vuelto a medir", y todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" o "not yet re-measured" sin evidencia registrada.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo", arquitectura gfx1151, segun la etiqueta `strix-halo` y la seccion de rendimiento.
- VRAM estimada: no disponible. El checkpoint es Q1_0 y el preset usa `--pool_backing=fixed`, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible mas alla de Strix Halo (gfx1151). No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta generado para el runtime ROCm/hrx-system y la ruta de dispositivo `amdgpu://`.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade mediante `lemonade pull loom-draft/prism-ml-Bonsai-27B-loom`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a9570a94d0da032681a66503a79bf138f7` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar.
- Nota de ejecucion: con `completion_spin_ns=4294967295` se habilita espera activa de finalizaciones en GPU, lo que consume CPU mientras hay trabajo en vuelo; la tarjeta indica que sus mediciones de rendimiento usan ese ajuste.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base, por lo que no es posible una comparativa cuantitativa fiable con alternativas. A modo de referencia estructural:

| Aspecto | Bonsai-27B-loom | Checkpoint GGUF original (`prism-ml/Bonsai-27B-gguf`) | Backend llama.cpp |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF Q1_0 | GGUF Q1_0 |
| Runtime | ROCm/hrx-system (`loom-serve`) | llama.cpp | llama.cpp |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Licencia | MIT | no disponible | MIT (proyecto llama.cpp) |
| Estado | Borrador, gates sin medir | Publicado | Referencia de comparacion |

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Todos los gates de correccion estan sin volver a medir en Strix Halo; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Capacidades clave sin determinar: tool calling, modo thinking y comportamiento de muestreo figuran como "not determined".
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de servidor con carga.
- Cuantizacion Q1_0: es una cuantizacion de 1 bit, con el riesgo de degradacion de calidad que ello implica; no se publican metricas de calidad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB en el momento de la consulta: el artefacto puede estar incompleto o no haberse subido aun.
- La tarjeta usa el identificador `Qwen/Qwen3.6-27B` en el ejemplo de peticion y el nombre de salida `Qwen3.6-27B` en `loom-fetch`, lo que no coincide con el nombre del paquete; hay que revisar la configuracion antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/prism-ml-Bonsai-27B-loom
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
