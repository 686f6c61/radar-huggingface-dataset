# loom-draft/AtomicChat-LFM3-1.7B-loom

## Resumen

AtomicChat-LFM3-1.7B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar AtomicChat/LFM3-1.7B-GGUF, en concreto el fichero `LFM3-1.7B-AD-Q4_K_M.gguf`. Lo publica el usuario loom-draft y esta pensado para ejecutarse sobre GPUs AMD mediante el stack hrx-system y el servidor `loom-serve`, con soporte experimental para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es LFM3-1.7B, un modelo de 1.700 millones de parametros en cuantizacion Q4_K_M, orientado a inferencia local en hardware modesto. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Su relevancia es acotada pero concreta: demuestra la portabilidad de checkpoints GGUF a un runtime alternativo para GPUs AMD (ROCm/hrx-system), aunque se trata de un borrador de runtime cuyos resultados de rendimiento y correccion aun no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-1.7B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 1.700 millones (1.7B), segun el nombre del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF, `LFM3-1.7B-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LFM3-1.7B ni sobre su proceso de entrenamiento (datos, numero de tokens, RLHF/DPO) en la informacion proporcionada. El paquete Loom no modifica el checkpoint GGUF: genera programas `.loom` a partir de la configuracion del modelo (`llm_config.json`) mediante la herramienta `loom-port` (commit `40c6eb6cf9`), compilada contra ROCm/hrx-system (commit `4804a0259e`).

El elemento tecnico destacable no es el modelo en si, sino el pipeline de portabilidad: `loom-port` traduce el GGUF a programas Loom ejecutables por `loom-serve`, con soporte para `completion_spin_ns` (espera activa de finalizacion en GPU) y `pool_backing=fixed` (reserva fija del pool de memoria). El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) para comparar la salida frente a llama.cpp, aunque ninguna tiene mediciones registradas todavia en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida por peticion.
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el modelo cabe en cuantizacion Q4_K_M y se sirve con `loom-serve` exponiendo `/v1/chat/completions`, lo que permite integrarlo en clientes compatibles con OpenAI sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola peticion.
- Prototipado de aplicaciones sobre runtime Loom: util para desarrolladores que quieran validar el stack hrx-loom y comparar su comportamiento frente a llama.cpp con el mismo GGUF.
- Evaluacion de portabilidad de GGUF a AMD: sirve como caso de prueba para medir la fidelidad numerica (`kl`, `golden`, `compare`) de los programas generados por `loom-port` frente a la implementacion de referencia.
- Chat de proposito general con latencia baja en hardware consumer AMD: un modelo de 1.7B en Q4_K_M tiene una huella de memoria pequena y es adecuado para tareas de generacion corta (hasta 4.096 tokens de salida).
- Banco de pruebas de agentes y tool calling: el paquete incluye puertas `agent` y `agent_think_off` para validar bucles multi-turno con llamadas a herramientas, aunque el estado actual de tool calling es "no determinado".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que ninguna de las puertas de correccion tiene mediciones registradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 1.7B en Q4_K_M ocupa del orden de 1 GB de pesos, aunque la model card no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags y la seccion de rendimiento.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta orientado a AMD via ROCm/hrx-system y no se menciona soporte para NVIDIA ni para GPUs consumer AMD distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/AtomicChat-LFM3-1.7B-loom`). La model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas y que es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.
- Flags de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AtomicChat-LFM3-1.7B-loom | 1.7B (Q4_K_M) | 40.960 tokens | MIT | Hugging Face (loom-draft) | Paquete Loom para AMD; runtime en borrador |
| AtomicChat/LFM3-1.7B-GGUF | 1.7B (GGUF) | no disponible | MIT (segun modelo base) | Hugging Face (AtomicChat) | Checkpoint GGUF de origen, sin empaquetar |
| llama.cpp (referencia) | 1.7B (GGUF) | no disponible | MIT | Amplia | Runtime de referencia usado en las puertas de correccion |

No se dispone de datos de rendimiento comparativos publicados para este paquete.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin mediciones de correccion ni rendimiento en Strix Halo: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined": no hay garantia de que funcionen correctamente en produccion.
- Concurrencia limitada a una sola peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Contexto maximo de 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingue sin evaluacion.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al ser un modelo de 1.7B, cabe esperar mayor propension a errores facticos que en modelos de mayor tamano, pero no hay datos que lo confirmen.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime deben verificarse por separado (el checkpoint AtomicChat/LFM3-1.7B-GGUF se distribuye bajo MIT segun los metadatos).
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB en los metadatos, lo que sugiere que el paquete puede no estar completo o recien publicado.
- La busqueda web no devolvio informacion tecnica relevante: los resultados corresponden a Loom (herramienta de grabacion de video) y a la marca de ropa Loom, sin relacion con este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/AtomicChat/LFM3-1.7B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
