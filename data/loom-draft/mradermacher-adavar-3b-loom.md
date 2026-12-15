# loom-draft/mradermacher-AdaVaR-3B-loom

## Resumen

`loom-draft/mradermacher-AdaVaR-3B-loom` es un paquete de despliegue para el runtime AMD Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF `AdaVaR-3B.Q4_K_M.gguf` del modelo AdaVaR-3B, publicado por el usuario mradermacher. No es un modelo nuevo: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada automáticamente con la herramienta `loom-port` (sin intervención de un LLM en el proceso).

El paquete está orientado a hardware AMD, en concreto a la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es acotada: se trata de un borrador de runtime ("draft runtime") con fecha de creación en diciembre de 2026, cero descargas y cero likes, y con la mayoría de las puertas de corrección sin re-medir en el momento de publicar la tarjeta.

La información disponible sobre el modelo subyacente (AdaVaR-3B) es muy limitada: la tarjeta solo documenta el empaquetado Loom, no la arquitectura, el entrenamiento ni los benchmarks del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3B (según el nombre del checkpoint; no confirmado en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

La tarjeta no proporciona información sobre la arquitectura del modelo AdaVaR-3B ni sobre su proceso de entrenamiento (datos, número de tokens, RLHF/DPO, etc.). Lo único documentado es el empaquetado: el checkpoint GGUF `AdaVaR-3B.Q4_K_M.gguf` (fuente `mradermacher/AdaVaR-3B-GGUF` @ `580d869`) se ha convertido mediante `loom-port` (commit `40c6eb6cf9`) en programas `.loom` que se ejecutan sobre el runtime ROCm/hrx-system (commit `4804a0259e`).

El paquete incluye un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) definidas en `loom-benchmark`, pero en el momento de publicar la tarjeta ninguna de ellas tiene medición registrada en Strix Halo ("not yet re-measured").

## Capacidades

- Generación de texto mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: no aplicable según la tarjeta.
- Razonamiento / modo thinking: no aplicable según la tarjeta.
- Decodificación especulativa: no aplicable según la tarjeta.
- Entrada de imagen: no soportada por Loom (aunque el modelo original sí la tiene, según la tarjeta).
- Entrada/salida de audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`): estado "no determinado".
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de la cadena de herramientas Loom: el paquete sirve para probar el flujo `loom-fetch` → `loom-serve` → petición HTTP en hardware AMD Strix Halo, validando que los programas `.loom` generados cargan y responden.
- Integración con Lemonade: mediante `lemonade pull loom-draft/mradermacher-AdaVaR-3B-loom` se puede desplegar el modelo en un servidor local compatible con la API de OpenAI para prototipos de chat.
- Pruebas de contexto largo en local: con 40.960 tokens de ventana y un modelo de 3B en Q4_K_M, es viable experimentar con documentos largos (1k-32k tokens, según las puertas `golden` y `kl`) en una APU con memoria unificada.
- Benchmarking comparativo frente a llama.cpp: la tarjeta define puertas (`golden`, `compare`, `kl`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, por lo que el paquete es útil para medir la fidelidad numérica del runtime.
- Desarrollo de kernels y portabilidad: los `kernel_tests` y el resto de puertas permiten validar kernels generados frente a implementaciones de referencia en gfx1151.
- Prototipado de asistentes conversacionales de un solo usuario: con concurrencia 1 y salida máxima de 4.096 tokens, encaja en escenarios de escritorio o estación de trabajo individual, no en servicios multiusuario.
- Validación de cuantización Q4_K_M: útil para estudiar el impacto de la cuantización en un modelo de 3B antes de adoptar el checkpoint en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que las puertas de corrección no tienen ejecución registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Para un modelo de 3B en Q4_K_M, la estimación habitual ronda los 2-2,5 GB de pesos, pero no es un dato confirmado por la fuente.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: no confirmada; el paquete está generado contra ROCm/hrx-system y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (requiere `pipx install "hrx-loom[hf]==0.3.0"`; para este borrador hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con Bazel) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles. La tarjeta menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed`, pero no publica cifras.
- Nota de compatibilidad: las versiones publicadas de hrx-loom 0.3.0 y Lemonade "cannot serve them yet"; hace falta compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo subyacente que permitan compararlo con alternativas de la misma categoría (modelos de 3B en GGUF Q4_K_M). Como referencia estructural, el propio paquete se compara internamente con llama.cpp sobre el mismo GGUF, pero sin cifras publicadas.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit concreto de `loom-port` y requieren compilar `loom-serve` manualmente; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput frente a llama.cpp.
- Capacidades recortadas respecto al modelo original: la entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tiene; tool calling, modo thinking y decodificación especulativa figuran como "not applicable".
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens.
- Estado de muestreo no determinado: no se garantiza el comportamiento de `temperature`, `top_k`, `seed`, `min_p` ni penalizaciones.
- Idiomas soportados no documentados.
- Licencia MIT: permite uso comercial, pero el paquete depende de un runtime (ROCm/hrx-system, hrx-loom) cuyas condiciones no se detallan en la tarjeta.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en el mismo instante (2026-12-15): no hay evidencia de uso en producción ni de mantenimiento continuado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-AdaVaR-3B-loom
- Checkpoint base (GGUF): https://huggingface.co/mradermacher/AdaVaR-3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
