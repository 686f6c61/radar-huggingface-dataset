# loom-draft/bartowski-Muse-Glimmer-30B-loom

## Resumen

Muse-Glimmer-30B (Q4_K_M) for AMD Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Muse-Glimmer-30B-GGUF`, concretamente el fichero `Muse-Glimmer-30B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (solo el generador, sin LLM en el bucle).

El paquete no es un modelo nuevo ni un fine-tuning: es una portabilidad del GGUF original al runtime Loom de AMD (ROCm/hrx-system), pensada para ejecutarse en GPU AMD con arquitectura gfx1151, como el Ryzen AI Max+ 395 "Strix Halo". Su relevancia es acotada: se trata de un borrador de runtime, no de una release estable, y la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

La información disponible sobre el modelo subyacente (arquitectura, parámetros totales, datos de entrenamiento, benchmarks) es muy limitada: la ficha del paquete solo documenta el formato de empaquetado, la API expuesta y el estado de las puertas de corrección, que aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Muse-Glimmer-30B; la card no detalla la arquitectura) |
| Parametros totales | 30B (segun el nombre del checkpoint; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Muse-Glimmer-30B-Q4_K_M.gguf`) empaquetado como programas Loom (`.loom`, `weights.loom`) |
| Modelo base | bartowski/Muse-Glimmer-30B-GGUF @ `01e1b7c` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni sus datos de entrenamiento: no hay información sobre número de tokens, composición del dataset, RLHF/DPO ni innovaciones técnicas (decodificación especulativa, atención lineal, etc.). El campo de decodificación especulativa aparece como "not applicable" en la tabla de características del paquete Loom.

Lo que sí documenta la card es la capa de empaquetado: el paquete se ha generado con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime de loom-port. Incluye `model.json`/`model.json.lock` con ficheros fuente fijados por sha256, programas `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El esquema de tarjeta es `loom-card/3`.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / thinking: "not applicable" (no aplicable).
- Esfuerzo de razonamiento: "not applicable".
- Decodificación especulativa: "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): "not determined".
- Idiomas: no disponibles.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo (gfx1151): el paquete está pensado para ejecutarse en el Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade, aprovechando el backend ROCm/hrx-system. Es adecuado si el objetivo es correr un modelo de 30B cuantizado en Q4_K_M en hardware AMD integrado.
- Servicio de chat compatible con OpenAI en local: se puede levantar `loom-serve` escuchando en `127.0.0.1:8080` y consumir `/v1/chat/completions` desde aplicaciones existentes que hablen el protocolo OpenAI, sin cambios de cliente.
- Procesamiento de documentos largos de hasta 40.960 tokens: la ventana de contexto permite pasar documentos extensos en una sola petición, por ejemplo para resumen o extracción de información, siempre que la salida no supere 4.096 tokens.
- Evaluación y desarrollo de runtime Loom: el paquete sirve como banco de pruebas para validar el generador `loom-port` y el runtime `hrx-loom` frente a la referencia de llama.cpp, con las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`).
- Integración en Lemonade: la card incluye el comando `lemonade pull loom-draft/bartowski-Muse-Glimmer-30B-loom`, aunque advierte de que las versiones publicadas de Lemonade todavía no pueden servir estos programas.
- Prototipado de asistentes conversacionales de un solo hilo: con concurrencia de 1 petición, encaja en escenarios de uso personal o de desarrollo, no en servicios multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La sección "Performance vs llama.cpp" de la card indica explícitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección aparecen con el mismo estado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint es un GGUF de 30B en Q4_K_M, pero la card no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a AMD gfx1151.
- Despliegue: `loom-serve` (requiere compilarlo desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade. No se documenta vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecución: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles (no se han re-medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Muse-Glimmer-30B-loom | 30B (segun nombre) | 40.960 tokens | Loom (`.loom`) sobre GGUF Q4_K_M | MIT | Borrador de runtime; 0 descargas, 0 likes |
| bartowski/Muse-Glimmer-30B-GGUF | 30B (segun nombre) | no disponible | GGUF | no disponible en esta ficha | Modelo base del paquete |
| llama.cpp como referencia | no aplica | no disponible | GGUF | no aplica | Referencia usada por las puertas de corrección |

No se dispone de datos suficientes para comparar rendimiento, calidad o contexto frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured": no hay evidencia registrada de corrección frente a llama.cpp.
- Rendimiento en Strix Halo no re-medido: no hay cifras de latencia ni throughput.
- Tool calling y muestreo sin determinar.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni datos de entrenamiento del modelo subyacente.
- Licencia MIT declarada en la card del paquete; conviene verificar la licencia del checkpoint base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar subidos o que la información está incompleta.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Muse-Glimmer-30B-loom
- Checkpoint base: https://huggingface.co/bartowski/Muse-Glimmer-30B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
