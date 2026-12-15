# loom-draft/janhq-Jan-v3.5-4B-loom

## Resumen

`loom-draft/janhq-Jan-v3.5-4B-loom` es un paquete de despliegue para AMD Loom (plataforma de ejecución de modelos sobre ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `janhq/Jan-v3.5-4B-gguf`, en concreto la cuantización `Jan-v3.5-4B-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el proceso de generación.

El paquete no es un modelo nuevo ni un fine-tune: es una recompilación del modelo base en el formato `.loom` (programas `.loom` y una tarjeta `model.json`) para poder servirlo con `loom-serve` sobre GPUs AMD, específicamente orientado a Strix Halo (gfx1151). El modelo subyacente tiene 4B parámetros y una ventana de contexto de 40.960 tokens por petición según la tarjeta.

Su relevancia es acotada y experimental: se trata de un runtime en estado de borrador ("draft runtime") que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir, y cuyas mediciones de rendimiento y correctitud en Strix Halo aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Jan-v3.5-4B; familia no detallada en la información proporcionada) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_XL (GGUF); el paquete Loom se genera a partir de esa cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) y programas `.loom` + `weights.loom` (formato Loom) |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API expuesta | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `janhq/Jan-v3.5-4B` en la información proporcionada: no se detalla si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, composición del dataset o si hubo RLHF/DPO. Tampoco se describe el proceso de entrenamiento del paquete Loom, que es una conversión mecánica del GGUF mediante `loom-port`.

Lo que sí está documentado es el mecanismo de ejecución: `loom-port` genera kernels y programas `.loom` a partir del checkpoint GGUF y de `llm_config.json`, y `loom-serve` los ejecuta sobre ROCm/hrx-system con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). La tarjeta incluye un conjunto de puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, adecuada para documentos largos y conversaciones multi-turno.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: no aplicable según la tarjeta.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de runtimes AMD: el paquete sirve para probar `loom-serve` sobre GPUs ROCm (especialmente Strix Halo, gfx1151) con un modelo de 4B en Q4_K_XL, comparando latencia y correctitud frente a llama.cpp.
- Asistente conversacional local en hardware AMD: con 4B parámetros en Q4_K_XL y 40.960 tokens de contexto, el modelo cabe en GPUs integradas de gama alta como Strix Halo y puede atender chat multi-turno mediante la API OpenAI-style.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o responder preguntas sobre documentos extensos sin fragmentación agresiva, siempre que se respete el límite de 4.096 tokens de salida.
- Integración en Lemonade: el flujo `lemonade pull loom-draft/janhq-Jan-v3.5-4B-loom` está documentado, aunque la tarjeta advierte de que las versiones publicadas de Lemonade aún no pueden servir estos programas.
- Banco de pruebas de correctitud: las puertas `golden`, `compare` y `kl` permiten validar la fidelidad numérica de los kernels generados frente a la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de pipelines de inferencia en ROCm: útil para desarrolladores que quieran medir el impacto de `completion_spin_ns` y `--pool_backing=fixed` en el rendimiento antes de adoptar Loom en producción.
- Evaluación de cuantización Q4_K_XL: permite comparar la calidad de esta cuantización de 4 bits frente a otras variantes del mismo modelo base en tareas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correctitud figuran sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en cuantización Q4_K_XL de 4 bits ocupa del orden de 2,5-3 GB de pesos, más overhead de contexto y del pool de memoria de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta.
- Compatibilidad con GPU consumer: no confirmada; el paquete está orientado a ROCm/hrx-system y no se documenta soporte para GPUs NVIDIA ni para GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalación vía `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). La tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas y que es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con Bazel.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Memoria: el flag `--pool_backing=fixed` reserva el pool de memoria por adelantado, lo que incrementa el consumo inicial a cambio de evitar crecimiento elástico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/janhq-Jan-v3.5-4B-loom` | 4B | 40.960 tokens | MIT | `.loom` / `loom-serve`, Lemonade | Publicado como draft; runtime no soportado por versiones estables |
| `janhq/Jan-v3.5-4B-gguf` | 4B | no disponible en la información proporcionada | MIT | GGUF / llama.cpp y derivados | Checkpoint fuente, disponible en Hugging Face |
| Otros modelos de 4B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system (`4804a0259e`) y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correctitud: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Tool calling y muestreo sin determinar: no se puede asumir soporte de function calling ni de parámetros de muestreo configurables.
- Concurrencia limitada a 1 petición simultánea, lo que descarta su uso como servidor multiusuario.
- Salida máxima de 4.096 tokens por petición, que puede ser insuficiente para generaciones largas.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; al tratarse de un modelo de 4B, cabe esperar alucinaciones en tareas de conocimiento factual.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom/ROCm cuya licencia y estabilidad no se detallan.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB en la metadata de Hugging Face, lo que sugiere que los artefactos pueden no estar completamente subidos o que la metadata no refleja el contenido real.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/janhq-Jan-v3.5-4B-loom
- Modelo base: https://huggingface.co/janhq/Jan-v3.5-4B-gguf
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
