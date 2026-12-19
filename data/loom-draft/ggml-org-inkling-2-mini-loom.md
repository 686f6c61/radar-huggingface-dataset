# loom-draft/ggml-org-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini (Q8_0) para AMD Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `ggml-org/Inkling-2-Mini-GGUF` en cuantizacion Q8_0. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad que traduce el grafo de computo del GGUF original a programas Loom ejecutables sobre GPUs AMD mediante ROCm/hrx-system. Lo publica el usuario `loom-draft` con licencia MIT.

Su relevancia es de infraestructura, no de modelado: permite servir el modelo Inkling-2-Mini en hardware AMD (en particular Strix Halo, gfx1151) a traves de `loom-serve` y de Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). La tarjeta advierte de que se trata de un runtime en estado draft: los programas se generaron contra una revision concreta de hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve`.

El modelo subyacente se identifica en la tarjeta como `thinkingmachines/Inkling-2-Mini` y soporta entrada de imagen en el modelo original, aunque Loom no la expone. El paquete fija un contexto de 40.960 tokens por peticion, concurrencia de 1 y un maximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF subyacente; el paquete traduce el grafo a programas Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (unico checkpoint incluido) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Inkling-2-Mini-Q8_0.gguf`) empaquetado como `weights.loom` + programas `.loom` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), ROCm/hrx-system |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, numero de capas o dimensiones) en la informacion proporcionada. Lo que si se documenta es la arquitectura del artefacto de despliegue: `loom-port` (commit `85a695125d`) genera programas `.loom` y un fichero `weights.loom` a partir del GGUF, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios. La generacion se hizo con la herramienta sola, sin LLM en el bucle.

El paquete incluye `tokenizer.json`, `llm_config.json` (configuracion desde la que se generaron los programas), `model.json` y `model.json.lock` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencia de gates, y `REPORT.md` con el procedimiento de medida. El checkpoint fuente esta fijado a `ggml-org/Inkling-2-Mini-GGUF` en la revision `0bdc580`. No se documentan datos de entrenamiento, tokens vistos, ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno.
- Tool calling: estado "not determined" en la tabla de features; no hay evidencia registrada.
- Modo de razonamiento o thinking: "not applicable" segun la tarjeta; el "reasoning effort" figura como "not determined".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed): "not determined".
- Capacidades multilingues: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` o Lemonade sobre Ryzen AI Max+ 395 (gfx1151), ofreciendo un endpoint compatible con OpenAI para integrarse en aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion se pueden pasar articulos, informes o contratos completos en una sola llamada para tareas de resumen o extraccion de datos.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete define gates de correctitud (`golden`, `compare`, `kl`, `logits`, `sampling`, `consistency`) que permiten comparar token a token la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF, util para equipos que validan runtimes alternativos en AMD.
- Prototipado de asistentes conversacionales en hardware de escritorio: al ser un Q8_0 de un modelo "Mini" y con API estandar, sirve para levantar demos de chatbot en una estacion de trabajo AMD sin depender de GPUs NVIDIA.
- Integracion en pipelines de generacion de texto por lotes: el limite de 1 peticion concurrente y 4.096 tokens de salida lo hace adecuado para colas secuenciales de resumen o clasificacion, no para cargas de alta concurrencia.
- Validacion de portabilidad de modelos: como artefacto generado automaticamente por `loom-port`, es un caso de estudio para equipos que quieran portar sus propios GGUF a Loom y comparar fidelidad numerica frente al runtime de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de rendimiento frente a llama.cpp en Strix Halo indica explicitamente que los resultados de este paquete "not yet re-measured". Todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es Q8_0, pero no se publica el numero de parametros ni el tamano en disco (el repo figura con 0.0 GB y el peso real esta en `weights.loom`).
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta orientado a AMD con ROCm/hrx-system y no se documenta soporte en NVIDIA ni en RTX 4090.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade con `lemonade pull loom-draft/ggml-org-Inkling-2-Mini-loom`. Para el runtime draft hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Opciones de flags relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponible; las mediciones de rendimiento no se han vuelto a realizar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni resultados de rendimiento que permitan una comparacion cuantitativa. Como referencia estructural, el propio paquete se compara contra llama.cpp sobre el mismo GGUF, pero los gates de esa comparacion estan pendientes de re-medicion.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision concreta de hrx-system (`cffb8e5e85`) con backports de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde el commit indicado.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con trafico paralelo.
- Maximo de 4.096 tokens de salida por peticion, aunque el contexto de entrada sea de 40.960.
- Sin evidencia de correctitud: todos los gates figuran como no re-medidos, por lo que no hay garantia publicada de fidelidad numerica frente a llama.cpp en este paquete.
- Tool calling y muestreo sin determinar; el modo de razonamiento no aplica y la decodificacion especulativa tampoco.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la tiene.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica; los idiomas soportados figuran como no disponibles.
- Licencia MIT en el paquete, pero conviene verificar la licencia del modelo base `ggml-org/Inkling-2-Mini-GGUF` antes de uso comercial.
- El repo figura con 0.0 GB de tamano, lo que sugiere que los pesos pueden no estar materializados o se descargan via `loom-fetch`; hay que comprobar la integridad con `model.json.lock`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Inkling-2-Mini-loom
- Modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
