# loom-draft/Qwen-Qwen2.5-7B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-7B-Instruct-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `Qwen/Qwen2.5-7B-Instruct-GGUF` en cuantizacion Q4_K_M. No es un modelo entrenado desde cero ni un fine-tuning: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system. El objetivo es ejecutar el modelo Qwen2.5-7B-Instruct sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con una ventana de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una sola petición concurrente. Es relevante ahora porque demuestra la portabilidad de checkpoints GGUF a un runtime alternativo para hardware AMD, aunque se publica como "draft runtime": la versión estable de hrx-loom (0.3.0) y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde el commit de loom-port indicado.

La ficha describe el paquete tal como se publica; los datos de arquitectura, entrenamiento y benchmarks del modelo base Qwen2.5-7B-Instruct no se incluyen en la información proporcionada y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen2.5-7B-Instruct; el paquete no detalla la arquitectura interna) |
| Parámetros totales | no disponible en la información proporcionada (el identificador indica 7B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen convertido a programas `.loom` y `weights.loom` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Versión de tarjeta | `loom-card/3` |
| Checkpoint de origen | `Qwen/Qwen2.5-7B-Instruct-GGUF` @ `bb5d59e`, `qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf` |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura ni el proceso de entrenamiento del modelo base. Lo que sí se detalla es el pipeline de conversión: `loom-port` (commit `40c6eb6cf9`) genera los programas `.loom` y `weights.loom` a partir del GGUF Q4_K_M, compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime de loom-port. El proceso es determinista y no usa un LLM en el bucle.

El paquete incluye `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `info.json` (mediciones, evidencia de gates y versiones) y `REPORT.md` (metodología de medición). Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) están definidas pero aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de corrección numérica frente a llama.cpp en esta plataforma.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, apto para documentos largos y conversaciones multi-turno.
- Salida de hasta 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la tarjeta; no hay confirmación de soporte.
- Razonamiento / thinking mode: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen y de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en hardware AMD: el paquete expone un endpoint compatible con OpenAI, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` y obtener respuestas de Qwen2.5-7B-Instruct sin cambiar el código de integración.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir o responder preguntas sobre informes, contratos o transcripciones que no caben en ventanas de 8k o 16k.
- Prototipado y evaluación de runtimes alternativos: sirve para comparar el rendimiento y la corrección de Loom frente a llama.cpp sobre el mismo GGUF, usando los gates de `loom-benchmark`.
- Despliegue en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete está orientado explícitamente a gfx1151 y se integra con Lemonade mediante `lemonade pull`.
- Generación de código y asistencia técnica en local: el modelo base Qwen2.5-7B-Instruct es un instructivo generalista; el paquete permite servirlo en una estación de trabajo AMD sin depender de servicios en la nube.
- Investigación sobre portabilidad de GGUF a runtimes no basados en llama.cpp: los ficheros `program/*.loom`, `model.json` y `REPORT.md` documentan el proceso de conversión y las mediciones, útiles para reproducir el pipeline con otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y todos los gates de corrección aparecen sin evidencia registrada. No se incluyen cifras de throughput ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint de origen es Q4_K_M de un modelo de 7B, pero la tarjeta no publica el consumo de memoria del paquete `.loom`.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta.
- Compatibilidad con GPU consumer: no confirmada; el paquete está orientado a AMD y a `amdgpu://` en `loom-serve`.
- Despliegue: `loom-serve` (pipx `hrx-loom[hf]==0.3.0`, o compilado desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-7B-Instruct-loom`).
- Opciones de ejecución documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen2.5-7B-Instruct-loom` | 7B (según identificador) | 40.960 tokens | MIT | `.loom` / `loom-serve`, Lemonade | Paquete draft para AMD Strix Halo; gates sin re-medir |
| `Qwen/Qwen2.5-7B-Instruct-GGUF` (origen) | 7B (según identificador) | no disponible en la información | no disponible en la información | GGUF / llama.cpp | Checkpoint de origen, Q4_K_M |
| Otros modelos de 7B instructivos | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revisión de ROCm/hrx-system que no está incluida en hrx-loom 0.3.0 publicado; Lemonade y `loom-serve` de la versión estable no pueden servirlos sin compilar desde el commit indicado.
- Sin evidencia de corrección: todos los gates (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) figuran como "not yet re-measured" en Strix Halo.
- Rendimiento frente a llama.cpp no medido en esta plataforma.
- Tool calling y muestreo sin determinar; no se debe asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con múltiples usuarios.
- Salida máxima de 4.096 tokens por respuesta, inferior al contexto total de 40.960 tokens.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe del paquete.
- Sesgos y riesgo de alucinación del modelo base: no documentados en la información proporcionada.
- Licencia MIT declarada en la tarjeta; conviene verificar las condiciones del checkpoint de origen antes de uso comercial.
- El paquete no incluye visión, audio, razonamiento explícito ni decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-7B-Instruct-loom
- Checkpoint de origen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
