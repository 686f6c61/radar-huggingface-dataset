# loom-draft/LiquidAI-LFM2.5-VL-3B-loom

## Resumen

LiquidAI-LFM2.5-VL-3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-VL-3B-GGUF`, concretamente el fichero `LFM2.5-VL-3B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que traduce los pesos y la configuracion del modelo base a un formato ejecutable por el runtime Loom de ROCm (`hrx-system`), orientado a aceleradores AMD como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es LFM2.5-VL-3B, un modelo de 3.000 millones de parametros de LiquidAI con capacidad de vision-lenguaje, cuantizado en Q4_K_M. La relevancia de este paquete es acotada: permite servir el checkpoint en GPUs AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), pero se publica como runtime en borrador, con la mayoria de las compuertas de correccion sin re-medir y con la entrada de imagen deshabilitada en Loom. El repositorio ocupa 0,0 GB y registra 49 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base LFM2.5-VL-3B de LiquidAI) |
| Parametros totales | 3B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0,0 GB |
| Modelo base | LiquidAI/LFM2.5-VL-3B-GGUF (revision `6f730e9`) |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: no se indica si es un transformer denso, un hibrido SSM/attention ni si emplea mezcla de expertos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paquete Loom no modifica el checkpoint: el propio autor indica que los programas se generaron con `loom-port` (commit `c78994a957`) a partir del GGUF sin alterar, sin bucle de LLM en la generacion, contra `ROCm/hrx-system` en la revision `4804a0259e`.

La innovacion tecnica del artefacto es de infraestructura, no de modelado: `loom-port` compila el grafo del modelo a programas `.loom` ejecutables sobre ROCm, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El paquete incluye `model.json` con hashes sha256 de los ficheros fuente verificados por `loom-fetch`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida. La tarjeta declara schema `loom-card/3`.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de una API compatible con OpenAI.
- Contexto de 32.768 tokens por peticion, suficiente para documentos largos y chats extensos.
- Capacidad de vision: el modelo base la tiene, pero Loom **no la soporta** en este paquete (marcado como no soportado en la tabla de caracteristicas).
- Tool calling: estado "no determinado" en la tarjeta; existe una compuerta `agent` de bucle multi-turno con llamadas a herramientas, pero sin medicion registrada.
- Modo de razonamiento / thinking: estado "no determinado"; existe la compuerta `agent_think_off` para el bucle de herramientas con thinking desactivado, tambien sin medir.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada y salida de audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`, `min_p`, penalizaciones): estado "no determinado", con compuerta `sampling` sin evidencia registrada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete expone `/v1/chat/completions` en `127.0.0.1:8080`, por lo que puede sustituir a un endpoint OpenAI en aplicaciones internas que ya hablen ese protocolo, siempre que el hardware sea AMD y se acepte el runtime en borrador.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y hasta 4.096 tokens de salida, es adecuado para resumir contratos, informes o hilos de incidencia en una maquina de sobremesa con Strix Halo, sin enviar datos a la nube.
- Prototipado de agentes con herramientas: aunque el tool calling figura como "no determinado", el paquete incluye compuertas `agent` y `agent_think_off` disenadas para validar bucles multi-turno; es un escenario de evaluacion, no de produccion, hasta que esas compuertas tengan evidencia.
- Inferencia de un solo usuario en estacion de trabajo: la concurrencia esta limitada a 1 peticion, lo que encaja con asistentes personales de escritorio o notebooks de investigacion donde no hay trafico simultaneo.
- Comparacion de backends en investigacion de runtime: el paquete esta pensado para medir Loom frente a llama.cpp sobre el mismo GGUF (compuertas `golden`, `compare`, `kl`, `logits`), util para quien desarrolla o evalua el runtime.
- Pruebas de cuantizacion Q4_K_M en hardware AMD: permite estudiar el equilibrio entre calidad y huella de memoria de la cuantizacion Q4_K_M de un modelo de 3B en gfx1151, con la salvedad de que las medidas de rendimiento aun no se han repetido.
- Despliegue mediante Lemonade: `lemonade pull loom-draft/LiquidAI-LFM2.5-VL-3B-loom` integra el paquete en un gestor de modelos local, util para equipos que ya usan Lemonade como capa de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta incluye una seccion de rendimiento frente a llama.cpp en Strix Halo (gfx1151) con AMD Ryzen AI Max+ 395, pero indica explicitamente que los resultados de este paquete "aun no se han vuelto a medir". Todas las compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo de 3B en Q4_K_M, la huella de pesos ronda los 2 GB, pero la tarjeta no publica cifra de memoria ni de pool.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con runtime ROCm/hrx-system.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD con soporte ROCm y no menciona A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; Strix Halo es un SoC con GPU integrada de gran memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade y `loom-fetch` para descargar el paquete. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp estan pendientes de repetir.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LiquidAI-LFM2.5-VL-3B-loom | 3B | 32.768 | No en Loom (si en el base) | MIT | `.loom` (desde GGUF Q4_K_M) | Runtime en borrador, solo AMD/ROCm, compuertas sin medir |
| LiquidAI/LFM2.5-VL-3B-GGUF | 3B | no disponible | Si | MIT (segun este paquete) | GGUF | Checkpoint de referencia; ejecutable con llama.cpp |
| Alternativas de 3B con vision | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion relevante es con el propio checkpoint base: mismo modelo y mismos pesos, pero el paquete Loom anade un runtime especifico para AMD y pierde la entrada de imagen, mientras que el GGUF original conserva la vision y puede servirse con llama.cpp.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las doce compuertas de calidad (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas, por lo que no hay garantia publicada de que la salida coincida con llama.cpp.
- Vision deshabilitada: aunque el modelo base es vision-lenguaje, Loom no soporta entrada de imagen en este paquete.
- Tool calling, razonamiento y muestreo sin determinar: no hay confirmacion de que funcionen correctamente en produccion.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens, lo que restringe escenarios de servidor multiusuario.
- Hardware restringido: orientado a AMD con ROCm (gfx1151); no hay soporte documentado para NVIDIA ni para GPU de consumo convencionales.
- Idiomas no disponibles: la tarjeta no declara cobertura linguistica, por lo que no se puede asumir buen rendimiento en castellano.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo ni tasas de alucinacion del modelo base.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint base de LiquidAI, ya que este paquete solo declara MIT para el artefacto Loom.
- Repositorio con 0,0 GB y 49 descargas: el paquete no incluye los pesos en el propio repo (se obtienen con `loom-fetch` desde el checkpoint base), lo que hay que tener en cuenta al planificar despliegues sin red.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-VL-3B-loom
- Checkpoint base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
