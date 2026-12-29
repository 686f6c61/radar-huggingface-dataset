# loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom

## Resumen

`loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir de un checkpoint GGUF preexistente, `pengsonal/DeepSeek-V4-All-Devices-GGUF`. No es un modelo entrenado por el autor de este repositorio: es una exportacion de un GGUF cuantizado en Q4_K_M como artefacto ejecutable para el runtime Loom sobre GPU AMD.

El checkpoint de origen se distribuye bajo el nombre de archivo `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q4_K_M.gguf`. De esa nomenclatura solo puede inferirse una cosa con fiabilidad: es una cuantizacion Q4_K_M y que el nombre alude a una variante "UNCENSORED-heretic". No hay informacion verificable en el repositorio sobre arquitectura, numero de parametros, ventana de contexto nativa ni datos de entrenamiento, por lo que esta ficha trata esos campos como no disponibles.

Su relevancia es de nicho y de caracter experimental: sirve para ejecutar ese GGUF concreto mediante `loom-serve` o Lemonade en plataformas ROCm, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El propio autor advierte de que se trata de un runtime en borrador (commit `85a695125d` de loom-port frente a `cffb8e5e85` de ROCm/hrx-system): las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y no hay mediciones de rendimiento ni de calidad registradas para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de origen; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom, no necesariamente del modelo) |
| Tipos de cuantizacion | Q4_K_M (unico archivo indicado: `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`, `model.json`) derivado de un GGUF |

Parametros operativos del preset (tabla de caracteristicas de la model card):

| Parametro | Valor |
|---|---|
| API expuesta | OpenAI-style `/v1/chat/completions` (puerto 8080 por defecto) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (`max_tokens` del preset) |
| Tool calling | no determinado |
| Razonamiento / modo thinking | no determinado (etiquetas think: no determinado) |
| Esfuerzo de razonamiento | no aplicable |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen | no soportada por Loom (si existe en el modelo de origen) |
| Entrada/salida de audio | no aplicable |
| Muestreo (temperature, top_k, seed, penalizaciones) | no determinado |
| Compilacion de referencia | loom-port `85a695125d`, ROCm/hrx-system `cffb8e5e85` |
| Esquema de tarjeta | `loom-card/3`; generador de tarjeta `7742274` |
| Tamano del repo | 0,0 GB reportados en la ficha de Hugging Face |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del checkpoint (transformer, MoE, hibrido u otra), ni su volumen de datos de entrenamiento, ni fases de ajuste como RLHF, DPO o similar. Lo unico documentado es el proceso de conversacion: `loom-port` genera los programas `.loom` y `weights.loom` directamente desde el GGUF, sin ningun LLM en el bucle de generacion (el autor subraya "the generator alone, no LLM in the loop"), y `loom-fetch` verifica los ficheros de origen con huellas sha256.

Los detalles tecnicos registrados pertenecen al empaquetado, no al modelo: `loom_config.json` recoge la configuracion desde la que se generaron los programas, `tokenizer.json` contiene el tokenizador, e `info.json` recoge mediciones, evidencia de gates y versiones. Las pruebas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) existen en la infraestructura de loom-benchmark, pero ninguna tiene ejecucion registrada para Strix Halo en esta tarjeta ("not yet re-measured"), de modo que no hay evidencia de calidad publicada.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con `/v1/chat/completions` de OpenAI.
- Ventana de contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida, segun el preset.
- Ejecucion de una sola peticion simultanea (concurrencia 1), lo que limita escenarios de servidor compartido.
- Tool calling / function calling: no determinado. El gate `agent`, que evaluaria el bucle multi-turno de llamadas a herramientas, no tiene ejecucion registrada.
- Modo de razonamiento: no determinado. El gate equivalente con thinking desactivado (`agent_think_off`) tampoco ha sido medido.
- Multilingue: no disponible; la model card no declara idiomas.
- Vision: no soportada en Loom, aunque el modelo de origen si la tendria segun la propia tarjeta. El gate `vision` figura sin medir.
- Decodificacion especulativa: no aplicable en este paquete.
- Audio: no aplicable.
- Carga de trabajo de escritura: controlada por los parametros de la linea de comandos, `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU, aproximacion que el autor uso para sus mediciones) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).

## Casos de uso

- Ejecucion local de un GGUF Q4_K_M en hardware AMD ROCm: el caso de uso principal del paquete es servir ese checkpoint concreto en un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, sin depender de CUDA. Es adecuado porque el artefacto esta generado especificamente contra esos backends.
- Evaluacion comparativa de runtimes: invocando `loom-fetch` y `loom-serve` junto a llama.cpp con el mismo GGUF se pueden comparar tokens greedy y distribuciones top-5 usando los gates `golden` y `compare`. Requiere construir antes `loom-serve` en el commit indicado.
- Pruebas de integracion de API OpenAI-compatible en entornos de desarrollo: el endpoint `/v1/chat/completions` permite conectar clientes existentes con un `curl` cambiando solo el host. Apropiado para validar pipelines de mensajes sin depender de un proveedor en la nube.
- Experimentacion con un modelo de nombre "uncensored" en un entorno aislado: la denominacion sugiere un ajuste con menos filtros de contenido, lo que puede interesar a investigadores en seguridad de modelos. Conviene recordar que no hay datos de entrenamiento ni evaluaciones de alineacion publicadas.
- Prototipos de procesos por lotes de un solo hilo: con concurrencia 1 y 4.096 tokens de salida maxima, encaja en comprobaciones puntuales o guiones que envían peticiones secuenciales (resumenes, generacion de variantes, pruebas de formato de respuesta).
- Validacion de memoria fija: la opcion `--pool_backing=fixed` permite medir huella de VRAM reservada de antemano, util en entornos donde el consumo debe ser predecible (por ejemplo, portatiles con memoria unificada compartida).
- Banco de pruebas de corrupcion y reproducibilidad: a partir de los sha256 fijados en `model.json.lock`, se puede comprobar que la descarga de origen y los programas generados coinciden bit a bit, util para auditar cadenas de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones para este paquete en Strix Halo "no se han vuelto a medir" y que no hay evidencia registrada de ningun gate de correccion. Tampoco hay comparativa con llama.cpp publicada para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica cifras de memoria; el tamano del repositorio Loom se reporta como 0,0 GB en la ficha de Hugging Face, una cifra que no refleja el peso real del checkpoint de origen.
- GPU recomendadas: el unico dispositivo documentado es el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend ROCm (`--device=amdgpu://...`). No hay informacion sobre otras GPU.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en GPU consumer AMD ni NVIDIA.
- Opciones de despliegue:
  - `loom-serve` (paquete `hrx-loom[hf]==0.3.0` via `pipx`), previa construccion desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - Lemonade: `lemonade pull loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom` (el autor advierte de que las versiones actuales still no sirven el paquete).
  - `loom-fetch huggingface:loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom:chat` para obtener los artefactos.
  - vLLM, llama.cpp, Ollama, TGI: no compatible con los artefactos `.loom` de este repo. El GGUF de origen, en cambio, seria el formato con el que se usaria llama.cpp, pero esa ruta no se describe aqui.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo figuran como no realizadas. El preset usa `completion_spin_ns=4294967295` para la espera activa, lo que suele aumentar el throughput a costa de carga de CPU.

## Comparativa con modelos similares

| Aspecto | `loom-draft/...-loom` (este repo) | `pengsonal/DeepSeek-V4-All-Devices-GGUF` | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Paquete Loom (`.loom` + `weights.loom`) | GGUF | GGUF |
| Cuantizacion | Q4_K_M (heredada del origen) | Q4_K_M | Q4_K_M |
| Hardware objetivo | AMD ROCm / Strix Halo (gfx1151) | no disponible | CPU, AMD, NVIDIA |
| Contexto | 40.960 tokens por peticion (preset) | no disponible | no disponible |
| Licencia | MIT (tarjeta) | no disponible en la informacion | segun fuente |
| Estado de validacion | Sin gates medidos ("not yet re-measured") | no disponible | referencia de comparacion usada por el autor |
| Salida de texto | API OpenAI-compatible | no disponible | CLI / server OpenAI-compatible |
| Vision | No soportada en Loom | Segun la tarjeta, el modelo de origen si la tiene | disponible si el GGUF incluye proyector |

Comparativa adicional con modelos de la misma categoria (4B, Q4_K_M): no disponible. El nombre del archivo sugiere una variante derivada de Qwen3.5-4B, pero no hay ficha que confirme parametros, contexto ni calidad, por lo que cualquier tabla adicional seria especulativa.

## Limitaciones y advertencias

- Runtime en borrador: el paquete se genero contra un commit de loom-port `85a695125d` incompatible con hrx-loom 0.3.0 y con Lemonade publicados, por lo que el usuario debe compilar `loom-serve` desde ese commit. Es un riesgo real de despliegue en produccion.
- Ausencia total de evidencia de calidad: ninguno de los gates de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`, `consistency`, `vision`, `spec`, `kernel_tests`) tiene ejecucion registrada para esta plataforma. El autor lo indica con "not yet re-measured".
- Sin mediciones de rendimiento: las comparativas de velocidad frente a llama.cpp en Strix Halo no estan hechas para este paquete.
- Repositorio aislado: 0 descargas y 0 "likes" en la ficha de Hugging Face; no hay comunidad ni soporte documentado.
- Concurrencia limitada a 1 peticion: no sirve como backend multiusuario sin encolar peticiones por delante.
- Limite de salida de 4.096 tokens: cualquiera de 40.960 tokens es lo que admite la peticion, no la longitud de generacion.
- Licencia MIT declarada por el autor del paquete, pero no hay confirmacion de la licencia del checkpoint de origen (`pengsonal/DeepSeek-V4-All-Devices-GGUF`). Antes de uso comercial conviene verificar la licencia del modelo base.
- Nombre "UNCENSORED-heretic": sugiere un ajuste con filtros de seguridad reducidos o eliminados. No hay documentacion de datos de entrenamiento ni de alineacion; los sesgos y el riesgo de alucinacion son no disponibles y deben tratarse como desconocidos.
- Capacidad de vision desactivada: aunque el modelo de origen tenga vision, Loom no la soporta.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica; podria degradar fuera del ingles.
- Nombres de modelo inconsistentes en los ejemplos: `loom-fetch` usa `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic` como directorio de salida y `curl` envia `"model": "xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic"`. Conviene verificar el valor aceptado por el servidor.
- Descensos de correccion en llamadas a herramientas: incluso en caso de pasar los gates, la tarjeta aclara que las discrepancias de un solo token con llama.cpp solo son aceptables en empates proximos "nunca en una tool call"; sin mediciones, no hay garantia.
- Los resultados de la busqueda web proporcionada no guardan relacion con el modelo (remiten a Loom Inc., la herramienta de grabacion de pantalla, y a la marca textil Loom). No aportan informacion tecnica adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom
- Checkpoint base en Hugging Face: https://huggingface.co/pengsonal/DeepSeek-V4-All-Devices-GGUF
- Repositorio loom-port (commit fijado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion e instalacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ficha de Hugging Face (no relacionada, resultados de busqueda): no disponible
- Paper, blog tecnico o demo adicionales: no disponible
