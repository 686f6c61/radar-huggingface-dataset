# loom-draft/RadixArk-DaisyRose-27B-loom

## Resumen

RadixArk-DaisyRose-27B-loom es un paquete de despliegue para el runtime Loom de AMD, no un modelo de pesos nuevo. Empaqueta el checkpoint GGUF sin modificar RadixArk/DaisyRose-27B-GGUF (concretamente la cuantizacion Q4_K_XL) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta loom-port. Su proposito es permitir la ejecucion del modelo sobre GPUs AMD mediante el stack ROCm/hrx-system, con una API compatible con OpenAI.

El modelo subyacente, DaisyRose-27B, es un modelo de 27.000 millones de parametros del que esta ficha no dispone de informacion detallada de arquitectura, datos de entrenamiento ni benchmarks: la model card del paquete Loom solo documenta el proceso de empaquetado y el estado de las pruebas de correctitud. La relevancia de este repositorio es de infraestructura: ofrece una via de ejecucion para hardware AMD Strix Halo (gfx1151) que no depende de llama.cpp, con control de contexto, concurrencia y formato de API.

El paquete se publica con licencia MIT y esta marcado como runtime en borrador: requiere compilar `loom-serve` desde un commit concreto de loom-port porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DaisyRose-27B; el paquete Loom no documenta la arquitectura) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (GGUF), unica incluida en el paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base DaisyRose-27B en la documentacion proporcionada: no se indica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. El paquete Loom tampoco aporta datos al respecto, ya que su funcion es exclusivamente de compilacion y empaquetado del checkpoint GGUF.

Lo que si documenta el paquete es el pipeline de generacion: loom-port (commit `bbb57cca9b`) compila el GGUF contra ROCm/hrx-system (commit `4804a0259e`) y produce programas `.loom` especificos para el dispositivo, junto con `tokenizer.json`, `llm_config.json` e `info.json`. El checkpoint fuente es `DaisyRose-27B-Q4_K_XL.gguf` de RadixArk/DaisyRose-27B-GGUF en la revision `2d4e6ad`. No se aplica decodificacion especulativa (marcada como no aplicable) y la generacion se hace sin bucle de LLM en el proceso de portado.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: estado no determinado.
- Esfuerzo de razonamiento: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado no determinado.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete expone un endpoint `/v1/chat/completions` que permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI, sin cambiar el codigo cliente, sobre hardware Strix Halo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola pasada.
- Prototipado en estaciones de trabajo AMD: al ejecutarse sobre el stack ROCm/hrx-system con `loom-serve`, sirve para validar flujos de inferencia en equipos con Ryzen AI Max+ 395 antes de mover cargas a produccion.
- Evaluacion comparativa de runtimes: el paquete incluye gates de correctitud (`golden`, `compare`, `kl`, `sampling`, `logits`) disenados para comparar la salida de Loom frente a llama.cpp token a token, lo que lo hace util para equipos que evaluan motores de inferencia alternativos.
- Integracion en pipelines de CI con Lemonade: el comando `lemonade pull loom-draft/RadixArk-DaisyRose-27B-loom` permite aprovisionar el modelo en entornos gestionados por Lemonade, una vez que la version publicada soporte el runtime.
- Generacion de texto con limite de salida controlado: el preset de 4.096 tokens maximos y la concurrencia de 1 peticion encajan en escenarios de un solo usuario o de cola secuencial donde se prioriza la previsibilidad de memoria sobre el throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no remedidos. Un gate sin ejecucion registrada no constituye evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Un modelo de 27B en cuantizacion Q4_K_XL ocupa del orden de 15-16 GB de pesos, pero el paquete no publica cifras de memoria del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card.
- GPU consumer: no hay datos de compatibilidad con GPUs NVIDIA ni con otras AMD distintas de gfx1151.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la card advierte que la version publicada no sirve estos programas y hay que compilar desde el commit de loom-port) o Lemonade (`lemonade pull`).
- Opciones de compilacion: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; la card indica que las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos o runtimes. El unico punto de comparacion mencionado es llama.cpp, que se usa como referencia de correctitud en los gates, pero sin cifras publicadas en esta ficha.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra un commit concreto de ROCm/hrx-system y loom-port; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el commit indicado.
- Correctitud sin verificar: ninguno de los gates de correctitud tiene ejecucion registrada en Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y parametros de muestreo figuran como "not determined".
- Sin soporte de vision: aunque el modelo upstream acepta imagenes, Loom no lo soporta.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en produccion con multiples usuarios.
- Salida maxima de 4.096 tokens por peticion, inferior al contexto de 40.960 tokens.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Sesgos y riesgo de alucinacion: no hay informacion disponible sobre el modelo base en la documentacion proporcionada.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (hrx-system, loom-port) cuyas condiciones no se detallan en la card.
- Repositorio vacio en cuanto a tamano declarado (0.0 GB) y sin descargas ni likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/RadixArk-DaisyRose-27B-loom
- Checkpoint base: https://huggingface.co/RadixArk/DaisyRose-27B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
