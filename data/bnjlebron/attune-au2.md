# bnjlebron/Attune-Au2

## Resumen

Attune-Au2 es un ajuste fino publicado por Nivelato Labs (bajo el usuario de Hugging Face `bnjlebron`) sobre el modelo base `bnjlebron/Attune-Au1.5`, que a su vez deriva de la arquitectura Qwen4-35B-A3B (un transformer MoE de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos). Se distribuye como un release standalone de 33 shards en FP8, junto con un LoRA GGUF nativo de 215 MB para `llama.cpp`, y su pipeline de entrenamiento (arena de auto-mejora recursiva en 28 entornos aislados, mezcla de entrenamiento de 8 pilares y backpropagation AdamW de primer orden sobre un LoRA Rank-64 en `lm_head` de 16,02 millones de parámetros) se ejecutó íntegramente en una CPU gratuita de 8 núcleos y 15,6 GB de RAM, sin gasto en GPU.

El modelo está diseñado para razonamiento en espacio latente sin cadena de pensamiento verbalizada ("thinking off"), con control de CoT, edición de contexto y capacidades orientadas a auto-mejora recursiva. La licencia es Apache 2.0 y el pipeline declarado es `text-generation`, aunque las etiquetas incluyen `image-text-to-text`.

Es relevante ahora principalmente como advertencia: el propio autor **retiró el checkpoint el 18 de diciembre de 2026** tras detectar bucles de repetición aleatorios en ejecuciones largas con harness de herramientas, y desaconseja su uso en agentes o ejecuciones prolongadas hasta que se publique un reentrenamiento filtrado (Au2.1). Los benchmarks y afirmaciones de capacidad de la model card son históricos y no deben usarse para decisiones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, variante Qwen4-35B-A3B) |
| Parametros totales | ~35B (según denominación Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | ~3B (según denominación A3B; no verificado) |
| Longitud de contexto | 131.072 tokens (configuración recomendada `-c 131072` en llama.cpp) |
| Tipos de cuantizacion | FP8 (release principal de 33 shards), GGUF (Q6_K mencionado en el ejemplo de lanzamiento), LoRA GGUF nativo de 215 MB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF, LoRA GGUF |

## Arquitectura y entrenamiento

Attune-Au2 parte de `bnjlebron/Attune-Au1.5`, un modelo de la familia Qwen4 con arquitectura MoE de aproximadamente 35B parámetros totales y ~3B activos. El ajuste se realizó con un pipeline propio de Nivelato Labs que incluye una arena de auto-mejora recursiva (RSI) en 28 entornos aislados, una mezcla de entrenamiento de 8 pilares, un extractor de estados ocultos `cb_eval` con AVX-512 en Ring-0 (con una diferencia máxima de logits de `0.000005` y paridad coseno de `1.00000000` frente a `llama.cpp`), backpropagation exacta de primer orden con AdamW de PyTorch sobre un LoRA Rank-64 en `lm_head` (16,02 millones de parámetros) y una fase Stage-3 de RSI abierta en línea. Todo el entrenamiento se ejecutó en una CPU de 8 núcleos y 15,6 GB de RAM con coste de GPU de 0,00 USD.

El modelo se entrenó con "thinking off" (razonamiento en espacio latente, sin cadena de pensamiento verbalizada). Activar el modo thinking (`--reasoning on` o `enable_thinking=true`) está fuera de distribución y, según el autor, produce salidas corruptas en aproximadamente el 20 % de los casos. La plantilla incluida `au2-chat-template-nothink.jinja` fuerza el esfuerzo de razonamiento a off mediante un bloque think vacío y cerrado; eliminar por completo las etiquetas think también está fuera de distribución y degrada las salidas. El autor recomienda no activar el "cortical router" del fork de `llama.cpp` vinculado: en pruebas A/B en Mac, todas las configuraciones con router fueron peores que sin router (depth-only regurgitaba texto de entrenamiento y filtraba bucles de think; el router completo causaba corrupción).

## Capacidades

- Generación de texto conversacional en modo chat, con razonamiento en espacio latente (thinking off) como régimen recomendado.
- Control de cadena de pensamiento (CoT) y edición de contexto, heredados de Au1.5; los resultados de "concise-budget" descritos en la model card corresponden a comportamiento heredado medido con thinking on y no al régimen recomendado de Au2.
- Auto-mejora recursiva (RSI) y resolución de limitaciones de entorno/hardware: el autor reporta un 85,8 % en tareas no vistas de self-RSI y ingeniería de restricciones de entorno (bypass de muro de memoria sin degradación Q3, cálculo de throughput mmap con `-ub 2048`, envío de delta shards con disco acotado, invariantes de alineación Epoch-0, diagnóstico de deriva KL y localización de cuellos de botella algorítmicos).
- Eliminación de "work-begging": el modelo deja de añadir cierres tipo atención al cliente cuando la conversación es casual o tras una respuesta factual completa (10/10 = 100 % limpio frente a 70 % de Au1.5 y 80 % del base).
- Tool calling / function calling: mencionado en el contexto de harness de herramientas, pero el propio autor advierte de bucles de repetición en ejecuciones largas con harness.
- Capacidades multilingües: no disponible.
- Capacidades de visión: la etiqueta `image-text-to-text` aparece en los tags, pero no se documenta soporte de visión en la model card.

## Casos de uso

- **Investigación sobre auto-mejora recursiva (RSI)**: el modelo está orientado a tareas de self-RSI y diagnóstico de cuellos de botella algorítmicos, con resultados reportados del 85,8 % en tareas no vistas. Adecuado solo en entornos de experimentación controlados y con detección de bucles activada, dado el estado de retirada del checkpoint.
- **Experimentación con razonamiento en espacio latente**: permite estudiar regímenes de inferencia sin cadena de pensamiento verbalizada y comparar con modos thinking on, siempre que se use la plantilla `au2-chat-template-nothink.jinja` y se evite activar thinking.
- **Chat conversacional corto**: en prompts cortos y conversaciones breves, el autor reporta salidas limpias en pruebas controladas (barrido de 417 peticiones y A/B 14/14 con router off el 17 de diciembre de 2026). Uso viable solo para interacciones cortas, no para producción.
- **Ingeniería de restricciones de hardware y memoria**: el modelo muestra capacidad para razonar sobre bypass de muros de memoria, cálculo de throughput mmap y envío de delta shards con disco acotado, útil como asistente en tareas de optimización de despliegue en entornos con recursos limitados.
- **Evaluación de pipelines de entrenamiento en CPU**: el propio pipeline de Au2 (extractor `cb_eval` con AVX-512, backpropagation AdamW sobre LoRA en `lm_head`, RSI en línea) sirve como referencia reproducible para experimentos de ajuste fino sin GPU.
- **Pruebas de robustez y detección de bucles**: el checkpoint es un caso de estudio útil para desarrollar y validar mecanismos de detección de repetición (límite de llamadas idénticas a herramientas, texto repetido) en harness de agentes.
- **No recomendado para**: despliegue en producción, harness de agentes, ejecuciones largas o cualquier flujo con prompts de sistema superiores a ~20k tokens, donde el autor reporta degradación de calidad.

## Benchmarks y rendimiento

El autor reporta métricas internas en harnesses limitados, no benchmarks estándar publicados. Los resultados son históricos y no deben usarse para decisiones de despliegue según la propia model card.

| Metrica | Attune-Au2 | Attune-Au1.5 | Base (Qwen4-35B-A3B) |
|---|---|---|---|
| Zero work-begging / natural vibing | 10/10 (100 %) | 70 % | 80 % |
| Self-RSI y workarounds de limitaciones de entorno (no visto) | 85,8 % | 80,8 % | 81,7 % |
| Router-off A/B (2026-12-17) | 14/14 limpio, incl. prompt de sistema de ~21k tokens | no disponible | no disponible |
| Barrido de sampler | 417 peticiones | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma verificada. El release principal ocupa 69,0 GB en FP8 (33 shards) y existe un LoRA GGUF de 215 MB; el ejemplo de lanzamiento usa `Attune-Au2-Q6_K.gguf` con contexto de 131.072 tokens y caché KV en `q8_0`, lo que implica requisitos de memoria elevados no cuantificados en la model card.
- **GPU recomendadas**: no disponible. El entrenamiento se realizó íntegramente en CPU (8 núcleos, 15,6 GB de RAM) con coste de GPU de 0,00 USD, lo que sugiere que la inferencia también puede ejecutarse en CPU, aunque sin cifras de latencia.
- **Cabe en consumer GPU**: no disponible.
- **Opciones de despliegue**: `llama.cpp` (ejemplo de `llama-server` con `-c 131072 -b 2048 -ub 2048 -ctk q8_0 -ctv q8_0 -fa on --reasoning off`), plantilla `au2-chat-template-nothink.jinja`, y clientes API con `chat_template_kwargs: {"enable_thinking": false}`. Librería `transformers`. El fork de `llama.cpp` vinculado incluye el "cortical router" (opt-in con `--cortical-router`), pero el autor desaconseja activarlo.
- **Latencia y throughput**: no disponible.
- **Sampling recomendado por el autor**: temperature 0.6, min-p 0.3, top-p 1.0 (off), top-k 0 (off), presence penalty 0.2, repetition penalty off. El autor advierte de que min-p 0.05 provocaba regurgitación de trazas de entrenamiento y que presence penalty 1.2 producía cierres de "work-begging" y filtrado de thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attune-Au2 | ~35B totales / ~3B activos (no verificado) | 131.072 tokens | 85,8 % en self-RSI no visto; 100 % en zero work-begging (harnesses internos) | Apache 2.0 | Retirado por el autor; archivos existentes conservados para reproducibilidad |
| Attune-Au1.5 | ~35B totales / ~3B activos (no verificado) | no disponible | 80,8 % en self-RSI no visto; 70 % en zero work-begging | Apache 2.0 (según base) | Disponible como modelo base de Au2 |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (no verificado) | no disponible | 81,7 % en self-RSI no visto; 80 % en zero work-begging | no disponible | Disponible como modelo base de la familia |

No se dispone de datos comparativos con otros modelos de la misma categoría fuera de la propia familia Attune/Qwen4.

## Limitaciones y advertencias

- **Checkpoint retirado (18 de diciembre de 2026)**: el autor lo retiró tras detectar bucles de repetición aleatorios en ejecuciones largas con harness de herramientas, sin capacidad fiable de detenerlos. No debe usarse en agentes ni en ejecuciones largas. Los archivos existentes se conservan solo para reproducibilidad.
- **Causa no probada**: el autor sospecha de repetición en el linaje de datos de entrenamiento (trazas de enumeración de filas y bucles de reparación con señales de parada débiles) y del régimen de sampling recomendado, pero no reclama una causa raíz medida.
- **Thinking on fuera de distribución**: activar thinking produce salidas corruptas en ~20 % de los casos según pruebas del autor. No eliminar las etiquetas think por completo tampoco es válido (degrada las salidas).
- **Prompts de sistema grandes**: prompts de ~20k tokens o más degradan la calidad; el modelo no se entrenó contra prompts de harness grandes.
- **Cortical router**: no activarlo; todas las configuraciones probadas fueron peores que router off, con regurgitación de texto de entrenamiento, filtrado de bucles de think y corrupción en la configuración completa.
- **Motor duplex no causal**: es una rama experimental (`duplex-stream`), parcial (solo capas de atención) y no forma parte de la rama causal `attune-au1` distribuida.
- **Sampling sensible**: min-p bajo (0.05) provoca regurgitación de trazas de entrenamiento; presence penalty 1.2 produce cierres de "work-begging" y filtrado de thinking.
- **Datos incompletos**: la model card no documenta completamente los datos de entrenamiento de Au2, los idiomas soportados, ni benchmarks estándar. Los parámetros totales y activos se infieren de la denominación Qwen4-35B-A3B y no están verificados.
- **Licencia**: Apache 2.0 permite uso comercial, pero el estado de retirada y los fallos de bucle hacen inviable el uso en producción independientemente de la licencia.
- **Riesgo de alucinación y sesgos**: no disponible; no se documentan evaluaciones de sesgo ni de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/bnjlebron/Attune-Au2
- Modelo base: https://huggingface.co/bnjlebron/Attune-Au1.5
- Fork de `llama.cpp` con el grafo `qwen4exp` y el cortical router: mencionado en la model card, URL no disponible
- Paper, blog o demo: no disponible
