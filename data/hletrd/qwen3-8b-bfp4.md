# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una exportación cuantizada de Qwen/Qwen3-8B en formato block-floating-point (BFP) empaquetado en tiles, publicada por el usuario hletrd (proyecto comunitario Xylolabs) para su ejecución en NPUs Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). No es un modelo nuevo: es el Qwen3-8B original (8.200 millones de parámetros, transformer causal denso de 36 capas, 32 cabezas de atención Q y 8 KV con GQA) recompilado con pesos `bfloat4_b` y `bfloat8_b` para el stack `tt-metal`/`ttnn`/`tt-forge` mediante `tensix-runner`.

El interés de esta ficha radica en que ofrece dos carpetas empaquetadas: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, 7,164 GB, KL media 0,0342) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,881 GB, KL media 0,0010). La cuantización a 4 bits del MLP reduce el peso a menos de la mitad del repo original a cambio de una degradación medible de la distribución de salida, cuantificada sobre 16.240 posiciones en inglés y coreano.

El modelo base Qwen3-8B destaca por su modo de razonamiento conmutables (etiquetas think activables y desactivables), soporte de tool calling, capacidades de agente y contexto nativo de 32.768 tokens ampliable a 131.072 con YaRN. Esta variante es relevante para quienes despliegan inferencia sobre hardware Tenstorrent y necesitan un LLM de 8B con licencia Apache 2.0 y métricas de rendimiento energético medidas en Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | `bfloat4_b` (MLP en bfp4-packed), `bfloat8_b` (atención en bfp4-packed; atención y MLP en bfp8-packed), `bf16` para el resto; block-floating-point empaquetado en tiles Tensix |
| Idiomas soportados | 100+ idiomas y dialectos según el modelo base (no se detallan en la ficha de la variante) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles Tensix (`bfp4-packed/` 7,164 GB, `bfp8-packed/` 9,881 GB); convertible a `bf16` para Transformers |
| Tamano del repo | 14,5 GB |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | transformers (tras desempaquetado); nativo con `tensix-runner` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso de 36 capas con Grouped-Query Attention (32 cabezas de consulta, 8 de clave/valor), 8,2B de parámetros totales y 6,95B no pertenecientes a embeddings. El entrenamiento del modelo base combina preentrenamiento y postentrenamiento, con mejoras declaradas en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingüismo; no se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación específica de esta variante es la cuantización block-floating-point empaquetada en tiles para el formato nativo de los núcleos Tensix. El modelo conserva la atención y los embeddings en `bf16` o `bfloat8_b` según la carpeta, y comprime las matrices del MLP a `bfloat4_b` en la variante más agresiva. El impacto se mide con divergencia KL sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano: 0,0342 para `bfp4-packed/` frente a 0,0010 para `bfp8-packed/`. El stack de ejecución es `tensix-runner` (commit `e4361257` o posterior) sobre `ttnn 0.83.0`, con kernels trazados y soporte de tensor parallelism (TP2 y TP4) en Blackhole p300c.

## Capacidades

- Generación de texto en modo conversacional y en modo razonamiento conmutables mediante etiquetas think, activables o desactivables dentro del mismo modelo.
- Razonamiento lógico y matemático reforzado en modo thinking; el modelo base supera a QwQ en matemáticas y código según la documentación de Qwen.
- Generación de código y soporte de tool calling / function calling en ambos modos (thinking y no-thinking).
- Capacidades de agente: integración con herramientas externas y razonamiento multi-paso.
- Multilingüismo: 100+ idiomas y dialectos con seguimiento de instrucciones y traducción; los benchmarks de la cuantización cubren inglés y coreano.
- Escritura creativa, role-playing y diálogo multi-turno con alineación de preferencias humanas declarada por el autor del modelo base.
- Contexto largo: 32.768 tokens nativos y 131.072 con escalado YaRN.
- Ejecución en NPUs Tenstorrent Tensix con paridad greedy 32/32 verificada en 1 chip y en TP2.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 32.768 tokens nativos, suficiente para mantener el historial de una sesión completa sin truncar; el modo no-thinking reduce latencia en consultas rutinarias.
- Generación de código en producción: el soporte de tool calling permite integrar el modelo en pipelines de CI/CD para revisión de parches, generación de tests o resolución de incidencias con acceso a herramientas del repositorio.
- Agentes autónomos con herramientas: el modelo puede planificar en modo thinking y ejecutar llamadas a funciones en modo no-thinking, adecuado para orquestadores que necesitan alternar razonamiento profundo y respuestas rápidas.
- Asistente de razonamiento matemático: para problemas de varios pasos, el modo thinking del Qwen3-8B base ofrece un rendimiento superior a QwQ según la documentación de Qwen, útil en tutores o validadores de cálculos.
- Traducción y procesamiento multilingüe: con 100+ idiomas declarados, sirve para traducción de documentación técnica y clasificación multilingüe; los benchmarks de cuantización incluyen coreano, lo que da una referencia de degradación en un idioma no inglés.
- Despliegue en hardware Tenstorrent con restricciones energéticas: en Blackhole p300c a 1 chip, `bfp4-packed/` alcanza 68,86 tok/s en tg128 con 80,8 W y 1,109 J/token, adecuado para entornos de borde o centros de datos con presupuesto térmico ajustado.
- Servicio de inferencia escalado con tensor parallelism: en TP2 sobre dos chips Blackhole se obtienen 109,79 tok/s en tg128 d0 y 94,84 tok/s con contexto de 4.096 tokens, útil para servir a varios usuarios concurrentes con batch 1 trazado.
- Evaluación de cuantización BFP: el par de carpetas `bfp4-packed/` y `bfp8-packed/` con KL medida permite a investigadores comparar el compromiso precisión/tamaño en hardware Tensix antes de adoptar la cuantización en producción.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`, paridad greedy 32/32 en 1 chip y TP2):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |

Calidad de cuantización (divergencia KL sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tamano (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 7,164 | 0,0342 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,0010 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/RAM de dispositivo: no disponible como VRAM de GPU; el modelo está pensado para NPUs Tensix. Los pesos empaquetados ocupan 7,164 GB (`bfp4-packed/`) y 9,881 GB (`bfp8-packed/`), y el repo completo 14,5 GB.
- GPU recomendadas: no aplica de forma nativa; requiere NPU Tenstorrent (Blackhole p300c medido, Wormhole referenciado en las etiquetas). Para GPU convencional hay que desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` y usar Transformers.
- Cabe en GPU de consumo: no disponible para la versión empaquetada; tras desempaquetar a `bf16`, un modelo de 8,2B requiere del orden de 16 GB en `bf16`, lo que excede GPUs de 8-12 GB y encaja en tarjetas de 16-24 GB (dato inferido del tamaño de parámetros, no publicado en la ficha).
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) sobre `ttnn 0.83.0`; conversión a Transformers mediante `tensix-bfp-gptq`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks en Blackhole p300c; con 1 chip y `bfp4-packed/`, 68,86 tok/s en tg128 d0 y 60,61 tok/s con contexto de 4.096 tokens; en TP2, 109,79 y 94,84 tok/s respectivamente. Eficiencia energética de 1,109 J/token en 1 chip con `bfp4-packed/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-BFP4 (esta ficha) | 8,2B | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Hugging Face, para Tenstorrent Tensix | Cuantizado BFP; 7,164 GB en `bfp4-packed/`, KL 0,0342 |
| Qwen/Qwen3-8B (base) | 8,2B | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Hugging Face, Transformers | Pesos `bf16`; sin cuantización BFP; referencia de calidad |
| Qwen3-8B-BFP8 (carpeta `bfp8-packed/` del mismo repo) | 8,2B | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Hugging Face, para Tenstorrent Tensix | 9,881 GB, KL 0,0010, 53,64 tok/s en tg128 d0 a 1 chip |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8,2B | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Hugging Face / ecosistema llama.cpp | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización `bfloat4_b` del MLP introduce una divergencia KL media de 0,0342 frente al modelo base, aproximadamente 34 veces mayor que la de `bfp8-packed/` (0,0010); para tareas sensibles a precisión conviene validar con la variante de 8 bits.
- Los benchmarks de cuantización cubren solo inglés y coreano (16.240 posiciones); no hay evaluación publicada de la degradación en otros idiomas de los 100+ declarados por el modelo base.
- El modelo está empaquetado para NPUs Tenstorrent Tensix y depende de `tensix-runner` (commit `e4361257` o posterior) y `ttnn 0.83.0`; no es ejecutable directamente en GPU sin desempaquetar a `bf16`.
- El rendimiento medido es con batch 1 y decodificación simple; no se han publicado cifras de throughput con batching concurrente ni de latencia en cargas multi-usuario.
- Riesgo de alucinación inherente al modelo base Qwen3-8B; no se documentan evaluaciones de fidelidad factual específicas de esta variante.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios respecto al original se listan en el archivo `NOTICE` del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-BFP4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- README del modelo base (referencia usada en la model card): https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado `arxiv:2309.00071`: https://arxiv.org/abs/2309.00071
- Paper referenciado `arxiv:2505.09388`: https://arxiv.org/abs/2505.09388
