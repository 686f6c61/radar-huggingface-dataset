# loom-draft/bartowski-SmolLM2-135M-Instruct-loom

## Resumen

`loom-draft/bartowski-SmolLM2-135M-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bartowski/SmolLM2-135M-Instruct-GGUF`, en concreto del archivo `SmolLM2-135M-Instruct-Q4_K_M.gguf`. El modelo subyacente es SmolLM2-135M-Instruct, un transformer pequeno de 135 millones de parametros orientado a instrucciones, y este repositorio no modifica los pesos: los traduce a un runtime especifico de AMD (ROCm/hrx-system) para GPUs como la Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete lo publica el autor `loom-draft` mediante la herramienta `loom-port` (generador automatico, sin LLM en el bucle) y esta pensado para servir el modelo con `loom-serve` o con Lemonade exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante ahora porque permite ejecutar un modelo de chat ligero sobre GPUs AMD con el stack Loom, aunque se trata de un runtime en fase de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y correctitud en Strix Halo aun no se han vuelto a medir.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB (posiblemente por metadatos incompletos). Su interes es mas de infraestructura de despliegue en AMD que de capacidades del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct); empaquetado como programas Loom generados desde GGUF |
| Parametros totales | 135 millones (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas Loom (`program/*.loom`, `weights.loom`) derivados de GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | `bartowski/SmolLM2-135M-Instruct-GGUF` @ `09816ac` |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros de la familia SmolLM2. La model card de este repositorio no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO; esos datos corresponden a la ficha del modelo original y no se incluyen aqui.

La innovacion de este paquete es de despliegue, no de arquitectura: `loom-port` (commit `c78994a957`) genera programas Loom a partir del GGUF sin modificar el checkpoint, construidos contra ROCm/hrx-system (`4804a0259e`) con backports del runtime. El paquete expone opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La model card indica que las funciones de tool calling, razonamiento/thinking, esfuerzo de razonamiento, decodificacion especulativa y entrada de imagen o audio no son aplicables a este paquete.

## Capacidades

- Generacion de texto conversacional en modo chat mediante API compatible con OpenAI.
- Contexto de 8.192 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: no aplicable segun la model card.
- Razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (`sampling`): estado no determinado en la model card.
- Capacidades multilingues: no disponible.

## Casos de uso

- Chat ligero en local sobre GPU AMD: servir el modelo con `loom-serve` o Lemonade para un asistente conversacional de baja latencia en equipos con Ryzen AI Max+ 395 (gfx1151), aprovechando que el paquete esta generado para ese backend.
- Pruebas de integracion de la API OpenAI: usar `/v1/chat/completions` con un modelo de 135M para validar clientes, proxies y pipelines de evaluacion sin consumir recursos de un modelo grande.
- Prototipado de aplicaciones de chat: desarrollar interfaces y flujos conversacionales contra un endpoint local antes de migrar a modelos mayores, gracias al contexto de 8.192 tokens.
- Benchmarking del runtime Loom: emplear este paquete como caso de prueba para las gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`) frente a la referencia de llama.cpp.
- Generacion de texto corto en entornos con memoria muy limitada: al ser un modelo de 135M en Q4_K_M, cabe en configuraciones de VRAM reducidas y sirve para tareas de completado breve o clasificacion simple.
- Educacion y experimentacion: estudiar el formato Loom (`model.json`, `program/*.loom`, `weights.loom`) y el flujo `loom-fetch` a partir de un checkpoint GGUF pequeno y de licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y que las gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una gate sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 135M parametros en Q4_K_M el peso ronda el orden de decenas de MB, pero la model card no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con `--device=amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD con ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/bartowski-SmolLM2-135M-Instruct-loom`), con la salvedad de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Latencia y throughput: no disponibles (no re-medidos en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-SmolLM2-135M-Instruct-loom` | 135M | 8.192 tokens | Loom (desde GGUF Q4_K_M) | MIT | Repo HF con 0 descargas; runtime en borrador |
| `bartowski/SmolLM2-135M-Instruct-GGUF` | 135M | no disponible en esta ficha | GGUF | MIT (heredada) | Checkpoint base ampliamente disponible |
| SmolLM2-135M-Instruct (original) | 135M | no disponible en esta ficha | safetensors / GGUF | MIT | Disponible en Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y es necesario compilar `loom-serve` desde ese commit.
- Correctitud y rendimiento sin verificar: todas las gates de correctitud y las mediciones de rendimiento en Strix Halo figuran como "not yet re-measured".
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Sin tool calling, razonamiento, vision, audio ni decodificacion especulativa.
- El estado del muestreo (`sampling`) es "not determined".
- Riesgo de alucinacion: no evaluado en la informacion disponible; un modelo de 135M tiene capacidad limitada para tareas de razonamiento complejo.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base y de las dependencias del runtime (hrx-loom, ROCm).
- El repo muestra 0 descargas, 0 likes y 0.0 GB de tamano; los metadatos pueden estar incompletos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-SmolLM2-135M-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web encontrados corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), sin relacion con este modelo.
