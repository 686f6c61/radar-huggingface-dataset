# loom-draft/MaziyarPanahi-Qwen2.5-1.5B-Instruct-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen2.5-1.5B-Instruct-loom` es un paquete de ejecución para AMD Loom (`.loom` programs más una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen2.5-1.5B-Instruct-GGUF` (`Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system. No es un modelo nuevo: es una reempaquetado del Qwen2.5-1.5B-Instruct de Alibaba, cuantizado en Q4_K_M, para servir sobre GPUs AMD mediante `loom-serve`.

El interés del paquete es de infraestructura más que de modelado: permite ejecutar un modelo de 1.5B parámetros en hardware AMD (orientado a Strix Halo, gfx1151) con una API compatible con OpenAI (`/v1/chat/completions`), ventana de 32.768 tokens por petición y hasta 4.096 tokens de salida. Es relevante ahora porque el ecosistema Loom está en fase de borrador: la tarjeta advierte de que la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, y hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

El modelo subyacente (Qwen2.5-1.5B-Instruct) es un transformer decoder-only de 1.5B parámetros, licencia MIT, con capacidades de chat, razonamiento básico y generación de código. El paquete Loom hereda esas capacidades pero no añade ninguna: tool calling, sampling y decodificación especulativa figuran como "no determinado" o "no aplicable" en la propia tarjeta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct), empaquetado como programas Loom para AMD |
| Parametros totales | 1.500 millones (1.5B), según el checkpoint base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por petición (según la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `weights.loom` generados desde ese GGUF |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`); el paquete distribuye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` y `info.json` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Versión de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.5B parámetros entrenado por Alibaba. La información proporcionada no incluye detalles del corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5 y no aparecen en esta ficha.

La innovación técnica de este paquete no está en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables sobre `hrx-system` (ROCm). La tarjeta documenta dos parámetros de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico). No hay decodificación especulativa, ni modo thinking, ni entrada de imagen o audio: la tarjeta los marca como "no aplicable".

## Capacidades

- Generación de texto y chat multi-turno en formato conversacional (roles `user`/`assistant`).
- Razonamiento básico y matemáticas de nivel medio, heredados de Qwen2.5-1.5B-Instruct.
- Generación de código y comprensión de fragmentos de código, heredada del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada (la tarjeta no lista idiomas).
- Tool calling / function calling: marcado como "not determined" en la tarjeta; no hay evidencia de que funcione en este paquete.
- Agentes y razonamiento multi-paso: la tarjeta incluye gates `agent` y `agent_think_off`, pero ninguno tiene medición registrada ("not yet re-measured").
- Sampling: temperatura, top_k y semilla figuran como "not determined"; el gate `sampling` no tiene medición.
- Modo thinking: no aplicable.
- Visión y audio: no aplicable.
- Decodificación especulativa: no aplicable.

## Casos de uso

- Asistente conversacional local en hardware AMD: el paquete expone `/v1/chat/completions` compatible con OpenAI, de modo que cualquier cliente que hable con la API de OpenAI puede apuntar a `http://127.0.0.1:8080` y obtener respuestas de un modelo de 1.5B con 32.768 tokens de contexto. Adecuado para prototipos en equipos con GPU AMD (Strix Halo) donde no hay soporte CUDA.
- Chat de documentación con contexto largo: la ventana de 32.768 tokens por petición permite pegar documentos extensos (informes, contratos, fragmentos de código) y hacer preguntas sobre ellos en una sola llamada, sin trocear manualmente.
- Generación de resúmenes y extracción de información: con 4.096 tokens de salida máxima, el modelo puede producir resúmenes estructurados o listas de entidades a partir de entradas de hasta 32k tokens, útil en pipelines de procesamiento por lotes.
- Prototipado de aplicaciones de IA en local: al ser un paquete de 1.5B en Q4_K_M, cabe en memoria de GPU integrada de un Ryzen AI Max+ 395, lo que permite desarrollar y probar flujos de chat sin depender de la nube ni de GPUs NVIDIA.
- Evaluación de la pila Loom: el paquete incluye `REPORT.md`, `info.json` y gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`), por lo que sirve como banco de pruebas para validar que el runtime Loom reproduce la salida de llama.cpp sobre el mismo GGUF.
- Servicio de chat de baja concurrencia: con 1 petición concurrente y 4.096 tokens de salida, encaja en escenarios de un solo usuario o demo pública con tráfico bajo, no en producción multi-tenant.
- Asistente de código en editor local: el modelo base Qwen2.5-1.5B-Instruct tiene capacidad de generación de código; integrado vía API local puede usarse para autocompletado o explicación de fragmentos en un IDE, siempre que se acepte la calidad propia de un modelo de 1.5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete no incluye MMLU, HumanEval, GSM8K ni comparativas de rendimiento; el apartado "Performance vs llama.cpp" indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" ("not yet re-measured"). Todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin medición registrada, y la propia tarjeta señala que "un gate sin una ejecución registrada no muestra evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia, un GGUF Q4_K_M de 1.5B parámetros ocupa del orden de 1 GB de pesos, más el pool de memoria del runtime; la tarjeta no publica cifras de VRAM.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta; el paquete está construido contra ROCm/hrx-system.
- GPU recomendadas: no disponible; la información proporcionada solo menciona Strix Halo como plataforma de referencia.
- ¿Cabe en GPU de consumo? No hay datos para GPUs NVIDIA consumer (RTX 4090, etc.); el paquete está orientado a AMD y depende de `hrx-loom`.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` vía pipx, más `loom-fetch` para descargar el paquete) y Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen2.5-1.5B-Instruct-loom`). La tarjeta advierte de que la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han vuelto a medir.
- Concurrencia: 1 petición concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Qwen2.5-1.5B-Instruct-loom` | 1.5B | 32.768 tokens | MIT | Loom (`.loom`, `weights.loom`) sobre AMD | Paquete de borrador; gates sin medir |
| `MaziyarPanahi/Qwen2.5-1.5B-Instruct-GGUF` (modelo base) | 1.5B | 32.768 tokens (Qwen2.5) | MIT | GGUF (Q4_K_M) | Fuente exacta del paquete; ejecutable con llama.cpp |
| Qwen2.5-1.5B-Instruct (original de Alibaba) | 1.5B | 32.768 tokens | MIT | safetensors / GGUF | Modelo original; datos de entrenamiento y benchmarks en su model card, no incluidos aquí |

La comparativa se limita a estos tres porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. El paquete Loom no mejora al modelo base en capacidades: solo cambia el runtime de ejecución (AMD Loom frente a llama.cpp) y añade la API compatible con OpenAI y los gates de corrección.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta avisa de que `hrx-loom` 0.3.0 publicado y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`. No es apto para producción sin ese paso.
- Sin evidencia de corrección: todos los gates (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, `agent`) figuran como "not yet re-measured"; no hay prueba publicada de que la salida coincida con llama.cpp.
- Tool calling no determinado: la tarjeta marca tool calling como "not determined" y el gate `agent` sin medir; no se debe asumir soporte de function calling.
- Sampling no determinado: temperatura, top_k y semilla no tienen comportamiento verificado en este paquete.
- Concurrencia limitada a 1 petición: no adecuado para cargas multi-usuario.
- Modelo de 1.5B: capacidad de razonamiento y código limitada en comparación con modelos de mayor tamaño; riesgo de alucinación inherente a modelos pequeños, agravado por la ausencia de benchmarks publicados.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe más allá de lo que indique la model card original de Qwen2.5.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (`hrx-loom`, `loom-port`, ROCm) cuyas condiciones no se detallan en la información proporcionada.
- Hardware restringido: orientado a AMD Strix Halo (gfx1151); no hay datos de funcionamiento en otras GPUs.
- Los resultados de rendimiento frente a llama.cpp en Strix Halo no se han vuelto a medir.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen2.5-1.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Qwen2.5-1.5B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
