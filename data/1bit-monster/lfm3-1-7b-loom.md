# 1bit-MONSTER/lfm3-1.7b-loom

## Resumen

LFM3-1.7B-loom es un paquete de despliegue para AMD Loom (el runtime de ROCm para aceleradores AMD) que empaqueta el checkpoint GGUF sin modificar LiquidAI/LFM3-1.7B-GGUF, concretamente la cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tuning: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json` que permite servirlo con `loom-serve` sobre hardware AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Lo publica el usuario 1bit-MONSTER bajo licencia MIT.

El modelo subyacente, LFM3-1.7B de Liquid AI, es un transformer de 1.700 millones de parametros con soporte de razonamiento opcional (thinking) y tool calling, y una ventana de contexto declarada de 262.144 tokens por peticion en esta configuracion. Su interes practico esta en ejecutar ese modelo en GPUs integradas de AMD con una API compatible con OpenAI, sin depender de CUDA ni de llama.cpp.

La relevancia de esta ficha es doble: por un lado documenta el modelo base LFM3-1.7B; por otro, el paquete Loom demuestra un camino de despliegue en hardware AMD consumer con validacion por compuertas de correctitud (kernel_tests, golden, agent, sampling) frente a llama.cpp. En el momento de la publicacion, la model card indica que ninguna de esas compuertas se ha vuelto a medir en Strix Halo, por lo que la evidencia de rendimiento esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B); paquete de despliegue Loom con programas `.loom` generados |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |

## Arquitectura y entrenamiento

El paquete no entrena nada: toma el GGUF `LFM3-1.7B-Q4_K_M.gguf` del repositorio LiquidAI/LFM3-1.7B-GGUF (commit `cd0c74c`) y lo traduce, mediante el flujo loom-skills, a programas `.loom` y a un fichero `weights.loom`. El resultado se sirve con `hrx-loom` 0.3.0 sobre el backend ROCm de AMD. Por tanto, la arquitectura efectiva es la del modelo base LFM3-1.7B, un transformer de 1.700 millones de parametros; la model card no detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica del paquete esta en el runtime: soporte de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado. Incluye un conjunto de compuertas de correctitud (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida token a token contra una referencia de llama.cpp sobre el mismo GGUF. En la version publicada, todas figuran como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling con formato compatible con OpenAI (`tools` y `tool_calls`).
- Bucles de tool calling multi-turno (compuerta `agent` y `agent_think_off`).
- Servidor compatible con la API de chat completions de OpenAI en `127.0.0.1:8080`.
- Contexto largo: hasta 262.144 tokens por peticion, con 4 peticiones concurrentes.
- Sin soporte de imagen ni de audio (marcado como "not applicable" en la model card).
- Sin decodificacion especulativa (marcada como "not applicable").
- Muestreo: la model card indica "not determined" para el estado del muestreo; existe una compuerta `sampling` para validar temperatura, top_k y semilla.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: instalar con `pipx install "hrx-loom[hf]==0.3.0"`, descargar el paquete con `loom-fetch` y servir con `loom-serve` para tener un endpoint compatible con OpenAI en una GPU integrada AMD, sin CUDA.
- Asistente conversacional de contexto largo: con 262.144 tokens por peticion se pueden procesar documentos extensos (por ejemplo, 1k-32k documentos usados en las compuertas `golden`) y mantener conversaciones multi-turno sin truncar.
- Agentes con herramientas: el soporte de `tools`/`tool_calls` y las compuertas `agent` permiten construir bucles de razonamiento multi-paso que invocan funciones externas, con validacion de que el renderizado del prompt y la reutilizacion del historial son exactos.
- Razonamiento con thinking opcional: activar el modo thinking para tareas de analisis y desactivarlo para respuestas de baja latencia, segun el caso de uso, mediante el parametro `enable_thinking`.
- Evaluacion y benchmarking de runtimes AMD: el paquete incluye `info.json` y `REPORT.md` con el setup, comandos y valores de cada ejecucion, util para comparar Loom frente a llama.cpp en el mismo GGUF.
- Prototipado de servicios con concurrencia moderada: 4 peticiones concurrentes y 4.096 tokens de salida maxima encajan en tareas de soporte o generacion de contenido de tamano medio en una sola maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de este paquete en Strix Halo (gfx1151) "no se han vuelto a medir" y que las compuertas de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend ROCm.
- VRAM estimada: no disponible en la informacion proporcionada; el modelo es de 1.700 millones de parametros en Q4_K_M, pero la model card no publica cifras de memoria.
- GPU recomendadas: la model card solo menciona el objetivo AMD gfx1151; no se indican otras GPU.
- GPU consumer: el paquete esta pensado para una APU AMD consumer (Strix Halo); no se confirma compatibilidad con otras GPU consumer.
- Despliegue: `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`; opciones recomendadas `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; la model card no incluye mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-loom (este paquete) | 1.700 M | 262.144 tokens | MIT | GGUF empaquetado en `.loom`, runtime Loom/ROCm | Paquete de despliegue para AMD Strix Halo; compuertas de correctitud pendientes de medir |
| LiquidAI/LFM3-1.7B-GGUF (modelo base) | 1.700 M | no disponible en esta ficha | MIT | GGUF, runtime llama.cpp | Checkpoint original sin modificar del que deriva este paquete |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo nuevo: es un paquete de despliegue del GGUF LiquidAI/LFM3-1.7B; cualquier limitacion del modelo base aplica igual.
- Las compuertas de correctitud (`kernel_tests`, `golden`, `compare`, `consistency`, `sampling`, `logits`, `decision`, `agent`) figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia publicada de equivalencia con llama.cpp en este hardware.
- No hay mediciones de rendimiento (latencia, throughput) en la model card.
- El estado del muestreo figura como "not determined".
- Sin soporte de vision ni de audio, y sin decodificacion especulativa.
- Concurrencia limitada a 4 peticiones y salida maxima de 4.096 tokens por preset.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Licencia MIT, sin restricciones conocidas para uso comercial segun la model card; conviene verificar las condiciones del modelo base LiquidAI/LFM3-1.7B-GGUF.
- Dependencia de versiones concretas: `hrx-loom` 0.3.0 (fingerprint `ebcad15eae97648a`), esquema de tarjeta `loom-card/3`, generador `674aa68`; la model card indica "loom-skills unknown".

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-1.7b-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
