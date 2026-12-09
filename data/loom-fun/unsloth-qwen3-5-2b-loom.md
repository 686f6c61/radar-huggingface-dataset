# loom-fun/unsloth-Qwen3.5-2B-loom

## Resumen

`loom-fun/unsloth-Qwen3.5-2B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/Qwen3.5-2B-GGUF`, concretamente el fichero `Qwen3.5-2B-Q4_K_M.gguf`. Lo publica el colectivo loom-fun y no introduce cambios en los pesos: el valor anadido esta en el empaquetado y en el runtime que lo ejecuta. El modelo subyacente es un Qwen3.5 de 2B parametros con capacidades de vision, tal como indican los tags `vision` e `image-text-to-text` y el pipeline declarado.

El paquete esta orientado a aceleradores AMD: el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB). Se genera con el flujo de trabajo loom-skills y se sirve con `loom-serve` (paquete `hrx-loom[hf]==0.3.0`), o bien a traves de Lemonade con `lemonade pull`. La relevancia actual es que ofrece una via de inferencia optimizada para hardware AMD integrado y de escritorio profesional, un nicho con menos tooling maduro que el ecosistema CUDA.

La licencia declarada es MIT. El modelo base es un Qwen3.5-2B cuantizado a Q4_K_M, por lo que el tamano efectivo en disco y en memoria ronda los 1,5 GB. El contexto maximo medido en las pruebas de rendimiento llega a 32k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), checkpoint GGUF; no disponible el detalle exacto de capas y atencion |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 32k tokens en las pruebas publicadas; maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.5-2B-Q4_K_M.gguf`) empaquetado como programa `.loom` + `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `loom-serve` (`hrx-loom[hf]==0.3.0`), Lemonade |
| Modalidad | image-text-to-text (vision) |

## Arquitectura y entrenamiento

El paquete no modifica el checkpoint: distribuye el GGUF Q4_K_M de `unsloth/Qwen3.5-2B-GGUF` junto con los programas `.loom` y la tarjeta `model.json` que describen como cargarlo y servirlo. El modelo subyacente es un transformer denso de 2B parametros de la familia Qwen3.5, con soporte de entrada de imagen segun el pipeline `image-text-to-text`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica del paquete esta en el runtime, no en los pesos. `loom-serve` permite dos ajustes relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecimiento elastico. Las mediciones de rendimiento de la model card usan ambas opciones. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), lo que permite tareas de descripcion y pregunta-respuesta sobre imagenes.
- Modo de razonamiento opcional: la plantilla de chat acepta `enable_thinking` y el ejemplo de la model card lo desactiva explicitamente. Cuando se activa, el modelo emite etiquetas think.
- Servicio concurrente: las pruebas incluyen 4 streams en paralelo con decodificacion agregada.
- Contexto largo: procesa prompts de hasta 32k tokens en las mediciones publicadas.
- Integracion con Lemonade para despliegue simplificado (`lemonade pull`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo se sirve con `loom-serve` en Strix Halo o R9700 y responde por API compatible con OpenAI, adecuado para prototipos y uso interno sin dependencia de la nube.
- Procesamiento de documentos largos: con contexto de hasta 32k tokens y prefill de 5.400 a 6.700 tok/s en Strix Halo, es viable resumir o extraer informacion de informes extensos en una sola pasada.
- Analisis de imagenes en local: al ser un modelo image-text-to-text, sirve para describir capturas, clasificar imagenes o responder preguntas sobre ellas sin enviar datos a terceros.
- Chatbot de atencion al cliente de bajo coste: 2B parametros en Q4_K_M ocupa poco mas de 1,5 GB, por lo que multiples instancias caben en una R9700 de 32 GB, permitiendo atender varios flujos concurrentes.
- Evaluacion de hardware AMD para IA: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, util para comparar el rendimiento real de Strix Halo o R9700 antes de invertir en despliegues mayores.
- Generacion asistida en pipelines de desarrollo: con 138 tok/s de decodificacion en Strix Halo y 4 streams agregados a 489 tok/s, puede alimentar tareas de autocompletado o generacion de texto en herramientas internas.
- Modo razonamiento para tareas acotadas: activando `enable_thinking` se obtienen cadenas de razonamiento para problemas de logica o matematicas sencillos, aunque el tamano de 2B limita la profundidad.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), comparado con la mejor variante de llama.cpp (ROCm b1374 o Vulkan b12211), segun la model card:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 138,1 | +11 % | 81 % |
| Decode tok/s, contexto 2k | 131,8 | +11 % | 79 % |
| Decode tok/s, contexto 32k | 104,6 | +11 % | 80 % |
| Prefill tok/s, documento 1k | 6.296,4 | +50 % | 30 % |
| Prefill tok/s, documento 2k | 6.439,2 | +45 % | 31 % |
| Prefill tok/s, documento 8k | 6.672,1 | +49 % | 33 % |
| Prefill tok/s, documento 16k | 6.165,1 | +51 % | 33 % |
| Prefill tok/s, documento 32k | 5.432,5 | +56 % | 33 % |
| 4 streams, decode agregado tok/s | 489,6 | +62 % | 74 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

La roofline se calcula para este GGUF en Strix Halo a 216 GB/s y 59 TFLOP/s. Los valores son la mediana de 6 sesiones (4 para el caso de 4 streams). La tabla de la Radeon AI PRO R9700 aparece truncada en la informacion disponible, por lo que no se reproducen sus cifras. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,5 GB para los pesos Q4_K_M, mas el pool de memoria del preset de `loom-serve` y la cache KV para el contexto configurado (hasta 32k tokens).
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se menciona soporte para GPU NVIDIA o Intel.
- GPU de consumo: no disponible; el paquete esta orientado a aceleradores AMD integrados y profesionales, no se documenta compatibilidad con Radeon RX de consumo.
- Despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0` (instalable con pipx) o Lemonade (`lemonade pull loom-fun/unsloth-Qwen3.5-2B-loom`). Tambien puede ejecutarse el GGUF con llama.cpp, ya que es el checkpoint sin modificar.
- Latencia y throughput: 138,1 tok/s de decodificacion en prompt corto y 489,6 tok/s agregados con 4 streams en Strix Halo; 6.296 a 6.672 tok/s de prefill para documentos de 1k a 8k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-2B (este paquete, Q4_K_M) | 2B | hasta 32k medido | MIT | Paquete Loom para AMD Strix Halo y R9700; vision; 138 tok/s decode en Strix Halo |
| Qwen3.5-2B GGUF (unsloth, sin empaquetar) | 2B | hasta 32k medido | MIT | Mismo checkpoint; se ejecuta con llama.cpp, sin las optimizaciones de `loom-serve` |
| llama.cpp ROCm b1374 / Vulkan b12211 con el mismo GGUF | 2B | 64k / 36k configurado en las pruebas | MIT | Referencia de rendimiento: Loom supera entre un 11 % y un 62 % segun la metrica |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de 2B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no modifica el modelo: cualquier limitacion del Qwen3.5-2B base (alucinaciones, sesgos del dataset de entrenamiento) se hereda sin cambios.
- Con 2B parametros, la capacidad de razonamiento complejo, matematicas avanzadas y codigo es limitada en comparacion con modelos de mayor tamano.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales en BF16 o FP16.
- El soporte esta restringido a hardware AMD concreto (gfx1151 y gfx1201); no se documenta funcionamiento en otras GPU.
- El rendimiento medido procede de runners de AMD DevLab Dispatch distintos entre sesiones y con fecha de 2026-12-03; los margenes dentro de +-3 % se consideran empate por ruido del mismo runner.
- No hay decodificacion especulativa disponible (sin cabeza MTP ni drafter publicado para este modelo).
- La lista de idiomas soportados no esta disponible; no se debe asumir cobertura multilingue amplia.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B de forma independiente.
- El modo de razonamiento consume mas tokens de salida; en produccion conviene desactivarlo (`enable_thinking: false`) salvo que sea necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3.5-2B-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300476
- Ejecucion de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/47161341529
