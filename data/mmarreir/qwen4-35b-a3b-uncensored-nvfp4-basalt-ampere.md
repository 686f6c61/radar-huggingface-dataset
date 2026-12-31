# mmarreir/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere es un empaquetado en un unico fichero `.basalt` del modelo Qwen4-35B-A3B en su variante "uncensored" (sin los filtros de rechazo del checkpoint original) y cuantizada a NVFP4. Lo publica el usuario mmarreir en Hugging Face, pero el checkpoint base proviene de AtomicChat y el drafter especulativo de RadixArk. Se distribuye bajo licencia Apache-2.0 y ocupa 35,6 GB en el repositorio (el fichero `.basalt` pesa 33,11 GiB).

El modelo resuelve un problema concreto de despliegue: agrupa en un solo artefacto los pesos cuantizados, el tokenizador y el protocolo de chat, la torre de vision y un drafter de bloques DFlash 2 para decodificacion especulativa, todo listo para ejecutarse con el runtime Basalt. Esta orientado a GPU Ampere (sm_86, por ejemplo RTX 3090) y arquitecturas posteriores, lo que permite servir un MoE de 35.000 millones de parametros con 3.000 millones activos en hardware consumer de gama alta.

Su relevancia actual es practica: ofrece una alternativa cuantizada a NVFP4 con soporte de vision, decodificacion especulativa integrada y API compatible con OpenAI y Anthropic, sin depender de conversion manual de shards. La model card indica contexto verificado en 1.024 tokens, aunque el comando de servicio sugerido configura 400.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen4exp` (transformer disperso), con torre de vision |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Verificada en 1.024 tokens; el comando de ejemplo configura 400.000 |
| Tipos de cuantizacion | NVFP4 para los pesos; tablas PLE / n-gram en `iq4_nl`; KV cache en int8 en el ejemplo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor unico con pesos, tokenizador, torre de vision y seccion `dflash2`) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un MoE con 35B de parametros totales y 3B activos por token, que en este paquete se sirve con la arquitectura `qwen4exp`. Sobre el checkpoint uncensored de AtomicChat, el autor aplico una cuantizacion NVFP4 de 33 shards safetensors al formato propietario `.basalt` mediante el conversor propio de Basalt, con 16 workers. Ademas incrusto como drafter de bloques RadixArk/Qwen4-35B-A3B-Dflash2 en BF16 (790.326.352 bytes) en la seccion `dflash2`, y cuantizo la tabla PLE / n-gram con `iq4_nl`.

No se detallan datos de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF/DPO) en la informacion disponible. La innovacion tecnica destacable del paquete es la decodificacion especulativa con DFlash 2, activa por defecto en configuracion de una sola GPU, y la integracion de la torre de vision en el mismo fichero, ademas del soporte de KV cache en int8 y modo de vision `dynamic` en el servidor.

## Capacidades

- Generacion de texto y razonamiento con arquitectura MoE de 35B/3B activos.
- Capacidad multimodal de vision mediante la torre de vision incrustada en el pack.
- Decodificacion especulativa con DFlash 2 como drafter por defecto en una GPU.
- Exposicion de API compatible con OpenAI y Anthropic (`/v1/chat/completions`, model id `Qwen4-35B-A3B Uncensored NVFP4`).
- Soporte de conversaciones con protocolo de chat integrado en el fichero.
- Contexto configurable en servicio; el ejemplo muestra `--max-context 400000`.
- Variante uncensored: no aplica los filtros de rechazo del checkpoint original.
- Soporte de KV cache en int8 y modo de vision dinamico a traves de flags del servidor.

## Casos de uso

- Servicio de inferencia self-hosted en una RTX 3090: el pack esta pensado para Ampere y superiores, y al ocupar 33,11 GiB cabe en una tarjeta con 24 GB junto con gestion de KV cache en int8, si bien conviene ajustar `--gpu`, `--max-context` y cuantizacion del cache segun la VRAM disponible.
- Procesamiento de documentos con imagenes: la torre de vision integrada permite enviar paginas escaneadas, capturas o diagramas a la API y obtener extraccion o resumen en una sola llamada.
- Generacion de codigo asistida mediante API compatible con OpenAI: los clientes existentes (SDKs oficiales, frameworks de agentes) pueden apuntarse al servidor en el puerto 8080 sin cambios de codigo, solo cambiando la base URL.
- Despliegue con decodificacion especulativa para reducir latencia: DFlash 2 esta integrado y es el drafter por defecto en una tarjeta; conviene comprobar las lineas de arranque y la tasa de aceptacion del drafter.
- Experimentacion en investigacion en seguridad y sesgos: la variante uncensored permite estudiar respuestas sin rechazos de contenido para analisis de comportamiento del modelo, manteniendo la licencia Apache-2.0.
- Prototipado de asistentes conversacionales con contexto muy largo: el comando de ejemplo expone 400.000 tokens de ventana, util para resumir o consultar grandes colecciones de texto si la RAM y la VRAM lo permiten.
- Integracion en pipelines de vision por computador ligeros: el modo `--vision dynamic` ajusta el coste de procesamiento de imagenes al despliegue y simplifica la puesta en marcha frente a montar torre de vision y modelo de texto por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del pack: 33,11 GiB para `Qwen4-35B-A3B-Uncensored-NVFP4.basalt`, sobre un repositorio de 35,6 GB. El drafter BF16 incrustado anade 790.326.352 bytes.
- GPU objetivo: Ampere (sm_86), por ejemplo RTX 3090, y arquitecturas posteriores. En tarjetas de la serie 30 se requiere un build de Basalt con soporte Ampere, como Basalt-Ampere.
- VRAM estimada: no disponible de forma explicita en la informacion. Con 33,11 GiB de fichero, el despliegue en una tarjeta de 24 GB no aparece validado en la model card; el ejemplo usa `--gpu 1`, lo que sugiere un sistema con al menos dos GPUs.
- Configuracion multi-GPU: se documenta un modo `--gpu 0,1` con `--gpu-mode peer` para mas margen de VRAM, pero el drafter puede pasar a MTP en configuraciones multicard y no fue verificado en este build.
- Opciones de despliegue: runtime Basalt (`basalt.exe serve`) con flags `--kv int8`, `--ple-io direct`, `--max-context` y `--vision dynamic`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Lanzador opcional: basalt-launcher para Windows.
- Latencia y throughput: no disponibles. La model card recomienda revisar la tasa de aceptacion del drafter al arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere | 35B totales / 3B activos | Verificado 1.024; ejemplo 400.000 | Sin benchmarks publicados | Apache-2.0 | Repositorio `.basalt` en HF; 4.545 descargas |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (base Qwen4-35B-A3B) | No disponible | Sin datos en la informacion | Apache-2.0 | Subcarpeta `nvfp4/` con 33 shards safetensors y versiones GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Sin datos en la informacion | No indicada (el pack derivado es Apache-2.0) | Modelo base en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter (790.326.352 bytes en BF16) | No aplica | No disponible | Apache-2.0 | Repositorio de drafter en HF |

## Limitaciones y advertencias

- Contexto: la ventana verificada es de solo 1.024 tokens; los 400.000 del comando de ejemplo no estan verificados en este build y dependen de la VRAM y la RAM.
- Multigrafo de drafter: en configuraciones de dos tarjetas el drafter puede cambiar a MTP, un comportamiento no verificado por el autor; hay que revisar la aceptacion antes de confiar en el rendimiento.
- Formato propietario: el fichero `.basalt` requiere el runtime Basalt; no es un formato universal como safetensors o GGUF y no se documentan alternativas de despliegue.
- Hardware: el paquete esta definido para Ampere y posteriores; no hay indicaciones de uso en GPU anteriores ni estimaciones de consumo de memoria por cuantizacion.
- Variante uncensored: al eliminar los filtros de rechazo aumenta el riesgo de generar contenido sensible o inapropiado; deberia ir acompanada de moderacion externa en produccion.
- Riesgo de alucinacion: no se publican evaluaciones o tasas de error; aplica la advertencia general de los modelos generativos en contextos factuales.
- Idiomas y sesgos: no se especifica la lista de idiomas soportados ni analisis de sesgo del checkpoint uncensored.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no documenta obligaciones adicionales de atribucion mas alla de las del modelo base y las fuentes.
- Descargas y validacion: el modelo tiene 4.545 descargas y 1 like, con creacion el 27 de diciembre de 2026 y actualizacion el 28 de diciembre; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmarreir/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint uncensored (AtomicChat, GGUF y subcarpeta `nvfp4/`): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere (sm_86): https://github.com/dunkman/Basalt-Ampere
- Lanzador basalt-launcher: https://github.com/MarcelodeFreitas/basalt-launcher
- Hash SHA-256 del fichero `.basalt`: `6C76FBD336406ADF779D20E99A92562BD14E03E3411C50927118D3163ED5F1EA`
