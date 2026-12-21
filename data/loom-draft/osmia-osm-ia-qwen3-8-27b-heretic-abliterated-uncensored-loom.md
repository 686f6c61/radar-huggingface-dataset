# loom-draft/OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) para el checkpoint GGUF `OSMIA/OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` en cuantizacion Q4_K_M. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso de generacion, a partir del checkpoint original sin modificar.

El modelo subyacente es un Qwen3.8 de 27B de parametros, afinado por OSMIA como variante "Heretic-Abliterated-Uncensored", es decir, con los mecanismos de rechazo eliminados o atenuados. El paquete Loom esta orientado a ejecutar ese GGUF sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve` (ROCm), con soporte de API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es acotada: se trata de un borrador de runtime (`loom-draft`) con 0 descargas, 0 likes y repo de 0.0 GB, que no puede servirse con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, todas las puertas de correctitud y las mediciones de rendimiento figuran como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; detalles de capas, atencion y MoE no disponibles) |
| Parametros totales | 27B (segun el nombre del checkpoint; no se detalla si hay parametros activos) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; el contexto nativo del modelo base no se indica) |
| Tipos de cuantizacion | Q4_K_M (archivo `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo original si la soporta) |
| Entrada/salida de audio | No aplica |
| Decodificacion especulativa | No aplica |
| Tool calling / thinking / reasoning effort | No determinado |
| Muestreo (sampling) | No determinado |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3.8 con 27.000 millones de parametros. No se dispone de informacion sobre el numero de capas, el tipo de atencion, el uso de mezcla de expertos, la longitud de contexto nativa ni la composicion del dataset de entrenamiento. El sufijo "Heretic-Abliterated-Uncensored" indica un proceso de abliteracion (eliminacion de direcciones de rechazo en los pesos) y un ajuste orientado a retirar filtros de contenido, pero la model card del paquete no documenta el metodo, los datos ni las fases de RLHF/DPO empleadas.

El aporte tecnico de este repositorio es el paquete Loom: un conjunto de programas `.loom` generados estaticamente por `loom-port` a partir del GGUF, junto con `tokenizer.json`, `llm_config.json`, `model.json` (con hashes sha256 de los ficheros fuente verificados por `loom-fetch`) y `info.json`. El runtime `loom-serve` expone la API y aplica los parametros del preset (`max_tokens`, contexto de 40.960 tokens, una peticion concurrente). Las opciones de arranque documentadas son `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Soporte de tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Modo de razonamiento o etiquetas think: estado "no determinado"; el modelo base Qwen3.8 lo incluye, pero no hay evidencia medida en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Capacidades multilingues: no disponibles en la informacion del paquete.
- Decodificacion especulativa: no aplica.
- Audio: no aplica.
- Concurrencia limitada a una peticion simultanea.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo (gfx1151): el paquete esta orientado a Ryzen AI Max+ 395 y al runtime `hrx-loom`, de modo que permite ejecutar un modelo de 27B en Q4_K_M en un equipo de escritorio con memoria unificada, sin depender de CUDA.
- Asistente conversacional de contexto largo: con 40.960 tokens por peticion se pueden procesar documentos extensos o historiales multi-turno largos en una sola llamada, siempre que se acepte una unica peticion concurrente.
- Generacion de texto y codigo en entornos sin filtros: al tratarse de una variante abliterated, encaja en tareas de redaccion tecnica o creativa donde el modelo base rechazaria peticiones, con la advertencia de que no hay mediciones de calidad publicadas para este paquete.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para comparar `loom-serve` frente a llama.cpp sobre el mismo GGUF, mediante las puertas `golden`, `compare` y `kl` descritas en la model card.
- Despliegue de un endpoint local compatible con OpenAI: el comando `curl` documentado permite integrar el modelo en scripts o aplicaciones existentes que ya hablan el protocolo de chat completions, sin cambios de cliente.
- Prototipado con Lemonade: el flujo `lemonade pull loom-draft/OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` permite descargar el paquete desde el gestor, aunque la ejecucion requiere compilar `loom-serve` desde el commit indicado.
- Validacion de cuantizacion Q4_K_M: util para medir el impacto de la cuantizacion de 4 bits en un modelo de 27B sobre memoria unificada, comparando log-probs y salidas greedy frente al checkpoint de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (27B en Q4_K_M, aproximadamente 15-17 GB de pesos) y el contexto de 40.960 tokens, se requiere memoria unificada o VRAM en el orden de 24-32 GB, aunque el paquete no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags `strix-halo` y `gguf` y la seccion de rendimiento de la model card.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de `hrx-loom`/ROCm y de `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `85a695125d` de `loom-port`), y Lemonade como gestor de descarga. llama.cpp se menciona solo como referencia de comparacion, no como runtime de este paquete.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom-draft OSMIA-OSM-IA-Qwen3.8-27B (este paquete) | 27B | 40.960 tokens (preset Loom) | Q4_K_M | MIT | Borrador, 0 descargas, requiere `loom-serve` compilado |
| OSMIA/OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B | no disponible | GGUF (incluye Q4_K_M) | MIT | Publicado en Hugging Face, modelo base del paquete |
| Qwen3.8-27B (modelo base de la familia) | 27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto nativo de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El paquete es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Todas las puertas de correctitud y las mediciones de rendimiento estan sin repetir ("not yet re-measured"); no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- El modelo es una variante "abliterated uncensored": se han retirado o atenuado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino y de alucinar sin aviso. No es adecuado para despliegues de cara al publico sin filtros adicionales.
- La licencia MIT del paquete no exime de las obligaciones de la licencia del modelo base (Qwen3.8), que no se detalla en la informacion disponible; conviene verificar las condiciones de uso comercial del checkpoint original.
- Concurrencia de una sola peticion y maximo de 4.096 tokens de salida: insuficiente para cargas de produccion con multiples usuarios.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo original si la tiene.
- Tool calling, modo de razonamiento y parametros de muestreo figuran como "no determinado"; no se recomienda asumir su funcionamiento en produccion.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los ficheros de pesos pueden no estar subidos o que el paquete esta incompleto.
- El campo `model` del ejemplo `curl` es `Qwen/Qwen3.8-27B`, distinto del ID del repositorio; puede requerir ajuste segun el servidor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base: https://huggingface.co/OSMIA/OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
