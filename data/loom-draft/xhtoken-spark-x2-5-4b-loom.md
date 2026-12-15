# loom-draft/XHToken-Spark-X2.5-4B-loom

## Resumen

XHToken-Spark-X2.5-4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `XHToken/Spark-X2.5-4B-GGUF`, en su variante `Spark-X2.5-4B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` bajo licencia MIT y su proposito es ejecutar el modelo base sobre GPUs AMD mediante el runtime `hrx-loom` (parte del ecosistema ROCm/hrx-system), en particular en hardware Strix Halo (gfx1151).

El modelo base tiene 4B de parametros segun indica su nombre, pero la informacion disponible no detalla arquitectura, datos de entrenamiento ni capacidades del checkpoint original. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida.

Su relevancia es acotada: se trata de un runtime en estado de borrador (draft) que no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade, y cuyas mediciones de rendimiento y puertas de correccion aun no se han vuelto a medir en Strix Halo. Es util como referencia tecnica del formato Loom y del flujo `loom-port`, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: XHToken/Spark-X2.5-4B-GGUF) |
| Parametros totales | 4B (segun nombre del checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas `.loom` y `weights.loom` |

Datos adicionales del paquete: `max_tokens` de salida 4.096, concurrencia de 1 peticion, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`, checkpoint base fijado en la revision `9826e0b`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (tipo de transformer, atencion, capas, cabeceras) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La unica informacion estructural disponible corresponde al envoltorio de despliegue: `loom-port` genera programas `.loom` y `weights.loom` a partir del GGUF original sin modificarlo, junto con `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

El paquete se construyo con `loom-port` en el commit `40c6eb6cf9`, compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. Es un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y es necesario compilar `loom-serve` desde ese mismo commit con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). No se indica ninguna innovacion de decodificacion especulativa (marcada como no aplicable), atencion lineal ni tecnicas equivalentes.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion del runtime Loom en GPUs AMD: el paquete permite probar `loom-serve` sobre Strix Halo (gfx1151) con un modelo de 4B cuantizado en Q4_K_M, usando `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed` para reproducir la configuracion de medida.
- Integracion en pipelines compatibles con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede conectarse a clientes que hablen ese protocolo sin adaptadores adicionales, aunque con una sola peticion concurrente.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten tareas de resumen o extraccion sobre documentos de decenas de miles de tokens, dentro del limite de 4.096 tokens de respuesta.
- Banco de pruebas de correccion del runtime: las puertas `golden`, `compare`, `kl`, `sampling`, `logits` y `decision` comparan la salida de Loom contra llama.cpp sobre el mismo GGUF, por lo que el paquete sirve para validar fidelidad numerica del runtime.
- Desarrollo de kernels generados: el campo `kernel_tests` y el flujo de `loom-port` permiten usar este checkpoint como caso de prueba para kernels generados frente a implementaciones de referencia.
- Prototipado local en hardware AMD de gama integrada: un modelo de 4B en Q4_K_M es un tamano manejable para pruebas de inferencia en APU Strix Halo, siempre que se acepte el estado de borrador del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "aun no se han vuelto a medir", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF de 4B en Q4_K_M, lo que en la practica implica un peso de aproximadamente 2,5-3 GB, aunque la informacion proporcionada no confirma la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la documentacion.
- Compatibilidad con GPU consumer: no se indica soporte para NVIDIA ni para GPUs AMD discretas; el runtime es especifico de ROCm/hrx-system.
- Despliegue: `lemonade pull loom-draft/XHToken-Spark-X2.5-4B-loom` (segun la card, Lemonade no puede servirlo todavia con las versiones publicadas), o `loom-fetch` + `loom-serve` con `hrx-loom[hf]==0.3.0` y compilacion manual de `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; el checkpoint base GGUF podria usarse con llama.cpp, pero no se documenta en la informacion proporcionada.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y el unico punto de referencia citado es llama.cpp sobre el mismo GGUF, sin cifras asociadas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| XHToken-Spark-X2.5-4B-loom | 4B (Q4_K_M) | 40.960 tokens | MIT | Borrador, sin mediciones |
| XHToken/Spark-X2.5-4B-GGUF | 4B | No disponible | No disponible | Checkpoint base |
| Alternativas de 4B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de calidad figuran como no re-medidas en Strix Halo, por lo que no hay evidencia publicada de fidelidad frente a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Tool calling y modo thinking sin determinar: no deben asumirse en produccion.
- Sin soporte de vision ni de audio (marcados como no aplicables).
- Idiomas soportados no disponibles; no hay garantia de comportamiento multilingue.
- Arquitectura, datos de entrenamiento y sesgos del modelo base no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia MIT en el paquete, pero la licencia y condiciones del checkpoint base `XHToken/Spark-X2.5-4B-GGUF` no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Dependencia de hardware muy especifica (Strix Halo / gfx1151) y de la pila ROCm/hrx-system.
- El paquete registra 1 descarga y 0 likes, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.5-4B-loom
- Checkpoint base: https://huggingface.co/XHToken/Spark-X2.5-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
