# loom-draft/unsloth-Qwen3.5-0.8B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-0.8B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-0.8B-GGUF`, en su variante cuantizada `Qwen3.5-0.8B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y esta orientado a ejecutar el modelo Qwen3.5-0.8B sobre GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el runtime `hrx-loom` del proyecto ROCm/hrx-system.

No es un modelo nuevo ni un fine-tuning: es un port de inferencia. El interes practico esta en que ofrece una alternativa a llama.cpp para servir un modelo de 0,8B con API compatible con OpenAI (`/v1/chat/completions`), ventana de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida, todo dentro del ecosistema Lemonade. Su estado es de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.5-0.8B; el paquete es un port de inferencia, no una arquitectura nueva) |
| Parametros totales | 0,8B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como `weights.loom` y programas `program/*.loom` |
| Modelo base | unsloth/Qwen3.5-0.8B-GGUF @ 6ab4614 |
| Pipeline declarado | image-text-to-text |
| Concurrencia | 1 peticion simultanea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Esquema de tarjeta | loom-card/3 |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna del modelo base, los datos de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden a Qwen3.5-0.8B y no se detallan en la model card proporcionada. Lo que si se describe es el mecanismo de despliegue: `loom-port` (commit `bbb57cca9b`) genera, sin intervencion de un LLM en el bucle, un conjunto de programas `.loom` y un `model.json` a partir del GGUF original, compilados contra ROCm/hrx-system (`4804a0259e`) con backports del runtime.

El empaquetado incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256 (verificados por `loom-fetch`), los programas generados, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de versiones, y `REPORT.md` con el setup y los comandos de cada medicion. El servidor expone una API estilo OpenAI y soporta dos ajustes de ejecucion destacados: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` con esquema compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Maximo de 4.096 tokens de salida por respuesta (valor del preset `max_tokens`).
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta; existen puertas de correccion (`agent`, `agent_think_off`) para un bucle multi-turno de llamadas a herramientas, pero sin ejecucion registrada.
- Razonamiento / modo thinking: estado "no determinado"; el ajuste de esfuerzo de razonamiento se marca como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la tiene. El pipeline declarado es `image-text-to-text`, pero el runtime no la habilita.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado", con puerta `sampling` definida pero sin medicion registrada.
- Multilingue: sin datos; el campo de idiomas figura como no disponible.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable ese protocolo puede conectarse sin adaptadores.
- Integracion en Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.5-0.8B-loom` permite incorporar el modelo al gestor de modelos local; util para prototipar aplicaciones de escritorio que necesiten un LLM pequeno sin salir del equipo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o extraer informacion de contratos, informes o transcripciones de decenas de paginas en una sola pasada, siempre que el caso de uso no requiera mas de 4.096 tokens de respuesta.
- Evaluacion de runtimes de inferencia en AMD: el paquete incluye `REPORT.md` e `info.json` con el setup de medicion y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`), lo que lo convierte en un banco de pruebas reproducible para comparar Loom frente a llama.cpp sobre el mismo GGUF.
- Chat de bajo consumo en produccion interna: un modelo de 0,8B en cuantizacion Q4_K_XL ocupa muy poca memoria y puede atender tareas de clasificacion, extraccion de campos o respuestas cortas con latencia baja, aunque la concurrencia de 1 peticion limita el uso a cargas secuenciales o a varias instancias.
- Base para portar otros modelos: el flujo `loom-port` + `loom-fetch` + `loom-serve` documentado aqui sirve de plantilla para empaquetar otros GGUF de Unsloth en el formato Loom y validarlos con las mismas puertas de correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured". Tampoco hay datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (0,8B) y la cuantizacion Q4_K_XL, el peso del checkpoint es del orden de unos pocos cientos de MB, pero la tarjeta no publica cifras de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), accedida como `amdgpu://` en `loom-serve`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta construido contra ROCm/hrx-system y no menciona otros backends.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`, o Lemonade (`lemonade pull`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas todavia; hay que compilar `loom-serve` desde el commit `bbb57cca9b` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (las mediciones no se han vuelto a realizar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-0.8B-loom | 0,8B | 40.960 tokens | Loom (`hrx-loom`, `loom-serve`, Lemonade) | MIT | Borrador, puertas sin medir |
| unsloth/Qwen3.5-0.8B-GGUF | 0,8B | no disponible en la informacion | GGUF (llama.cpp y derivados) | MIT | Checkpoint de origen, publicado |
| Qwen3.5-0.8B (modelo original) | 0,8B | no disponible en la informacion | Pesos originales | MIT (segun el paquete derivado) | Publicado |

La comparativa se limita al mismo modelo en distintos empaquetados: el paquete Loom no cambia pesos ni arquitectura respecto al GGUF de Unsloth, solo el runtime y el formato de despliegue. No se dispone de datos de rendimiento comparado con llama.cpp porque las mediciones estan pendientes.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system (`4804a0259e`) con backports de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; una puerta sin ejecucion registrada no aporta evidencia.
- Sin datos de rendimiento: no hay mediciones de velocidad ni de throughput en Strix Halo para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Sin vision: aunque el modelo base soporta entrada de imagen y el pipeline declarado es `image-text-to-text`, Loom no la habilita.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin desplegar varias instancias.
- Limite de salida de 4.096 tokens por respuesta: puede quedarse corto en generaciones largas.
- Idiomas no disponibles: la tarjeta no declara cobertura linguistica; conviene validar el comportamiento en castellano antes de usarlo.
- Riesgo de alucinacion: inherente a un modelo de 0,8B; no hay evaluaciones publicadas que lo acoten.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint base de Unsloth y del modelo Qwen3.5-0.8B del que deriva.
- El paquete no incluye los pesos en si en el repo (tamano 0,0 GB); `loom-fetch` los descarga del checkpoint referenciado y verifica su sha256.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-0.8B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
