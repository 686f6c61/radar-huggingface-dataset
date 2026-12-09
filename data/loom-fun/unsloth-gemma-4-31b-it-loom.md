# loom-fun/unsloth-gemma-4-31B-it-loom

## Resumen

loom-fun/unsloth-gemma-4-31B-it-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `gemma-4-31B-it-Q4_K_M.gguf` de Unsloth, derivado a su vez del modelo Gemma 4 31B instruction-tuned de Google. No se trata de un modelo nuevo ni de un fine-tuning: el autor (loom-fun) publica una receta de ejecución optimizada para GPUs AMD concretas, el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), generada con el flujo de trabajo loom-skills.

El interés del paquete es el motor de inferencia Loom (`loom-serve`, distribuido vía `hrx-loom`), que según la model card supera a llama.cpp entre un 48 % y un 63 % en prefill y entre un 50 % y un 60 % en decodificación sobre Strix Halo con el mismo GGUF, además de incorporar decodificación especulativa con un borrador DFlash y una tasa de aceptación del 70 %. El repositorio ocupa 0,0 GB, lo que confirma que los pesos no se alojan aquí sino que se descargan mediante `loom-fetch` desde Hugging Face.

La relevancia es acotada pero clara: para quien tenga hardware AMD Strix Halo o R9700 y quiera servir un modelo de 31B en Q4_K_M con buen throughput, este paquete ofrece una alternativa medida y reproducible frente a llama.cpp. La licencia declarada es MIT, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, checkpoint base de Google); el paquete anade motor de inferencia Loom con decodificacion especulativa DFlash |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en la configuracion de llama.cpp ROCm; 36.864 en Vulkan; el preset Loom soporta al menos 32k en las mediciones |
| Tipos de cuantizacion | Q4_K_M (unico peso empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programa Loom (`.loom` + `model.json`) |
| Modelo base | unsloth/gemma-4-31B-it-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Motor de inferencia | loom-serve (hrx-loom 0.3.0) |
| Decodificacion especulativa | DFlash (Anbeeld/gemma-4-31B-it-DFlash-GGUF), profundidad de borrador 3 en Loom |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B instruction-tuned, un transformer denso de 31.000 millones de parametros publicado por Google. El paquete no modifica los pesos: el autor toma el GGUF Q4_K_M de Unsloth y genera artefactos de despliegue para el motor Loom, con presets separados por GPU (`chat` para Strix Halo, `chat-r9700` para la R9700). No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original.

La innovacion tecnica del paquete esta en el runtime, no en el modelo. Loom combina decodificacion especulativa con un modelo borrador DFlash de 31B en Q4_K_M (profundidad 3), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. Segun la model card, la decodificacion especulativa alcanza un 70 % de tokens borrador aceptados, y el motor llega al 82 % del techo roofline en decodificacion de prompt corto.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (API compatible con `/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}`; la model card menciona etiquetas think para el modo thinking.
- Procesamiento de documentos largos: las mediciones de prefill cubren prompts de 1k a 32k tokens.
- Servicio concurrente: configuracion medida con 4 streams en paralelo y decodificacion agregada de 43,1 tok/s.
- Decodificacion especulativa integrada mediante borrador DFlash, sin cambios en los pesos.
- Compatibilidad con Lemonade (`lemonade pull loom-fun/unsloth-gemma-4-31B-it-loom`) y con `loom-serve` directo.
- Capacidades multilingues, tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en estaciones de trabajo con Strix Halo: el preset `chat` permite levantar un endpoint compatible con OpenAI en el propio APU, con 24,2 tok/s de decodificacion en prompt corto, suficiente para asistentes interactivos de un solo usuario.
- Procesamiento de documentos largos en local: con 318,1 tok/s de prefill a 32k tokens, el paquete es adecuado para resumir o extraer informacion de contratos, informes o transcripciones sin salir del equipo.
- Despliegue en Radeon AI PRO R9700 para equipos pequenos: el preset `chat-r9700` esta pensado para una GPU de 32 GB dedicada, lo que permite servir el modelo en una estacion de trabajo compartida por varios desarrolladores.
- Evaluacion comparativa de motores de inferencia: al incluir metodologia, comandos exactos y enlaces a las ejecuciones de DevLab, sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm y Vulkan en el mismo hardware.
- Prototipado de aplicaciones con API OpenAI: el endpoint `/v1/chat/completions` con parametro `model` permite sustituir un proveedor cloud por este servicio local sin reescribir el cliente.
- Investigacion sobre decodificacion especulativa: el paquete documenta la integracion de un borrador DFlash con profundidad 3 y una tasa de aceptacion del 70 %, util para estudiar el equilibrio entre velocidad y calidad en GPUs AMD.
- Inferencia por lotes moderada: la configuracion de 4 streams con 43,1 tok/s agregados y un 90 % del techo roofline encaja en tareas de generacion paralela de contenido o clasificacion por lotes.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) frente a la mejor configuracion de llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del techo roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 24,2 | +50 % | 82 % |
| Decode tok/s, contexto 2k | 19,1 | +51 % | 76 % |
| Decode tok/s, contexto 32k | 14,3 | +60 % | 59 % |
| Prefill tok/s, documento 1k | 398,1 | +49 % | 54 % |
| Prefill tok/s, documento 2k | 420,3 | +53 % | 58 % |
| Prefill tok/s, documento 8k | 394,0 | +48 % | 57 % |
| Prefill tok/s, documento 16k | 367,1 | +54 % | 55 % |
| Prefill tok/s, documento 32k | 318,1 | +63 % | 51 % |
| 4 streams, decode agregado tok/s | 43,1 | +14 % | 90 % |
| Tokens borrador aceptados (especulativa) | 70 % | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso Q4_K_M de un modelo de 31B ronda los 18-20 GB, y el preset reserva el pool de memoria por adelantado con `--pool_backing=fixed`.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se documenta soporte para NVIDIA ni para otras Radeon.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras tarjetas consumer; el paquete esta orientado exclusivamente a las dos GPUs AMD citadas.
- Despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch`, o Lemonade con `lemonade pull`. Tambien se documenta el uso del mismo GGUF con llama.cpp ROCm y Vulkan como alternativa.
- Throughput: 24,2 tok/s en decodificacion de prompt corto y hasta 420,3 tok/s en prefill de 2k en Strix Halo; 43,1 tok/s agregados con 4 streams.
- Memoria de contexto: las configuraciones de llama.cpp usan `-c 65536` en ROCm y `-c 36864` en Vulkan; el preset Loom se mide hasta 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-fun/unsloth-gemma-4-31B-it-loom (Loom) | 31B | hasta 65.536 en llama.cpp; 32k medido en Loom | 24,2 tok/s decode corto, 420,3 tok/s prefill 2k (Strix Halo) | MIT | Hugging Face, via loom-fetch o Lemonade |
| Mismo GGUF servido con llama.cpp ROCm b1374 | 31B | 65.536 | Inferior en todas las filas medidas (margen Loom +48 % a +63 %) | MIT (pesos) | llama.cpp |
| Mismo GGUF servido con llama.cpp Vulkan b12211 | 31B | 36.864 | Inferior en todas las filas medidas | MIT (pesos) | llama.cpp |
| unsloth/gemma-4-31B-it-GGUF (checkpoint base) | 31B | no disponible | No aplica (pesos sin runtime asociado) | MIT | Hugging Face |

No se dispone de datos de comparacion con otros modelos de 31B (por ejemplo, variantes densas de la misma familia o alternativas de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion de Gemma 4 31B instruction-tuned (sesgos, alucinacion, calidad en idiomas distintos del ingles) se hereda sin cambios.
- El soporte de hardware esta restringido a Strix Halo y R9700; no hay evidencia de funcionamiento en NVIDIA, otras Radeon ni CPU.
- Las mediciones comparativas no se ejecutaron en la misma sesion: llama.cpp se midio el 2026-11-13 y Loom el 2026-12-01, con el mismo tipo de runner pero trabajos distintos, y llama.cpp no se re-midio para este paquete.
- El margen frente a llama.cpp depende de la configuracion: Loom usa su preset y llama.cpp sus valores por defecto mas argumentos de servidor, sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate.
- La decodificacion especulativa usa un borrador DFlash de la misma familia; su calidad y aceptacion (70 %) pueden variar segun el dominio del texto.
- El repositorio no contiene los pesos (0,0 GB): la descarga se realiza en el momento de uso mediante `loom-fetch`, lo que exige conectividad y espacio local.
- La licencia MIT se declara en la tarjeta, pero conviene verificar las condiciones del checkpoint base de Google antes de un uso comercial a gran escala.
- No se documentan idiomas soportados ni capacidades de tool calling o agentes; no deben asumirse en produccion sin pruebas.
- El modo thinking viene desactivado por defecto en el ejemplo de la model card; activarlo cambia el consumo de tokens y la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/unsloth-gemma-4-31B-it-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Repositorio del motor Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab de Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46562391941
- Ejecucion DevLab de llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300549
- Modelo borrador DFlash: Anbeeld/gemma-4-31B-it-DFlash-GGUF (referenciado en la model card; no se proporciona URL directa)
