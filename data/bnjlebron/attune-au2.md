# bnjlebron/Attune-Au2

## Resumen

Attune-Au2 es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por Nivelato Labs (publicado por el usuario bnjlebron) sobre la base de Attune-Au1.5, que a su vez deriva de Qwen4-35B-A3B. Se trata de un ajuste fino orientado a auto-mejora recursiva (RSI, recursive self-improvement), control del registro de cadena de pensamiento (CoT) y edición de contexto en vivo, pensado para sesiones largas de programación y bucles abiertos de experimentación.

El modelo se publica como un release FP8 de 33 shards (46,7 GB de repositorio) junto con un LoRA GGUF nativo para llama.cpp de 215 MB. Su entrenamiento se realizó íntegramente en CPU (8 núcleos, 15,6 GB de RAM) con coste cero de GPU, actualizando únicamente un LoRA Rank-64 sobre `lm_head` (16,02 millones de parámetros) con el resto de adaptadores congelados.

La relevancia actual de Attune-Au2 radica en que demuestra que es posible aplicar técnicas de RSI, control de presupuesto de razonamiento y autoedición de contexto sobre un modelo híbrido de 262.144 tokens de contexto con recursos muy limitados, y publica evaluaciones held-out con ablaciones honestas sobre los compromisos de anclaje KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 3:1 Gated DeltaNet + atención, 40 capas (30 de ellas con estado recurrente O(1)) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); LoRA Rank-64 sobre `lm_head` de 16,02M parámetros |
| Parametros activos | 3B (MoE del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; verificado en vivo a 131.072 tokens |
| Tipos de cuantizacion | FP8 (release principal, 33 shards); GGUF (LoRA nativo de 215 MB para llama.cpp); Q6 en el modelo base de referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8) y GGUF (LoRA) |

## Arquitectura y entrenamiento

Attune-Au2 hereda la arquitectura híbrida de Qwen4-35B-A3B: un modelo MoE con 35B parámetros totales y 3B activos, donde 30 de las 40 capas son Gated DeltaNet con estado recurrente de memoria constante O(1), lo que permite mantener una caché KV de 131.072 tokens en aproximadamente 1,3 GB con cuantización q8_0. El pipeline de entrenamiento de Au2 se ejecutó en una CPU de 8 núcleos y 15,6 GB: arena RSI abierta con 28 entornos aislados en subprocesos, dataset Stage-2 de 6 pilares, extracción de estados ocultos con AVX-512 (Ring-0) y retropropagación AdamW de primer orden exacta en PyTorch, con verificación de paridad frente a llama.cpp (diferencia máxima de logits de 0,000005 y coseno de 1,00000000).

El ajuste se limita a un LoRA Rank-64 sobre `lm_head` (16,02M parámetros) manteniendo congelados los adaptadores de atención y DeltaNet de Au1.5. Las innovaciones destacadas son: (1) RSI abierto recursivo evaluado en 28 entornos aislados de 6 dominios (ML, algoritmos, kernels numéricos, sistemas, compresión/parseo simbólico y juegos ARC-AGI-3 offline; 19 de entrenamiento y 9 held-out estrictos); (2) control de registro CoT mediante etiquetas como `[COT_REGISTER=playful_catgirl]` y `[COT_BUDGET=concise]`; y (3) autoedición de contexto en vivo 4D con etiquetas `<edit_delete>`, `<edit_replace>` y `<edit_backtrack>`. El anclaje KL resultó decisivo: con `kl_beta=0.025` durante 14 épocas el KL derivó a 0,41 nats y el RSI abierto cayó de +45,2% a +6,7%; con `kl_beta=0.40` durante 3 épocas (KL=0,15 nats) se recuperó a +31,4%.

## Capacidades

- Generación de texto y razonamiento multi-paso con cadena de pensamiento controlable mediante etiquetas think.
- Control de presupuesto de razonamiento opt-in (`[COT_BUDGET=concise]`) para consultas cortas: 100% de parseo y 100% de precisión en opción múltiple y aritmética a 384 tokens (media de 88 tokens generados).
- Control de registro CoT (`[COT_REGISTER=playful_catgirl]`): pensamientos colapsables dentro de las etiquetas think con respuestas limpias fuera de ellas (33% de cumplimiento de registro, 50% de salida exacta limpia).
- Autoedición de contexto en vivo 4D: emite etiquetas `<edit_delete>`, `<edit_replace>` y `<edit_backtrack>` con 33% de cumplimiento y 33% de respuesta exacta post-edición.
- Recuperación en contexto largo: verificado a 131.072 tokens con cuantización q8_0, recuperando un parche `CRITICAL_BUG` enterrado en un log de 29.705 tokens con 3/3 aciertos exactos y arranque de 7,6 s.
- Auto-mejora recursiva abierta en bucles multi-ronda sobre entornos aislados.
- Capacidad multimodal image-text-to-text (según los tags del repositorio; sin detalles adicionales disponibles).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Sesiones largas de programación y depuración: con 262.144 tokens de contexto nativo y 131.072 verificados en vivo, el modelo puede cargar repositorios completos, diffs, trazas de pila e iteraciones de experimentos en una sola ventana, manteniendo la caché KV en torno a 1,3 GB con q8_0.
- Bucles de auto-mejora recursiva en investigación: la arena RSI de 28 entornos aislados permite ejecutar experimentos de optimización de código Python multi-ronda donde el modelo propone, ejecuta y refina soluciones, con +31,4% de ganancia normalizada media en 7 entornos held-out.
- Evaluación rápida con presupuesto de razonamiento acotado: activando `[COT_BUDGET=concise]`, el modelo responde opción múltiple y aritmética en unos 88 tokens de media con 100% de precisión, adecuado para pipelines de clasificación o QA de baja latencia.
- Agentes de edición de contexto en vivo: las etiquetas de autoedición permiten podar, reemplazar y retroceder sobre el historial en sesiones de codificación largas, reduciendo el arrastre de contexto obsoleto.
- Generación de kernels numéricos y algoritmos: los dominios de entrenamiento incluyen kernels numéricos, sistemas y compresión simbólica, con mejoras específicas de +92,9% en completado de matrices de bajo rango y +80,0% en compactación WAL KV.
- Despliegue en infraestructura sin GPU: al haberse entrenado y validado en CPU, el LoRA GGUF de 215 MB permite ejecutar el ajuste sobre llama.cpp en servidores sin acelerador, con arranque de 7,6 s a 131k de contexto.
- Investigación sobre control de registro CoT: útil para estudiar cómo separar razonamiento interno (colapsable) de salida limpia, con métricas publicadas de cumplimiento de registro y exactitud.

## Benchmarks y rendimiento

| Benchmark (0% solapamiento con entrenamiento) | Base Qwen4-35B-A3B (Q6) | Attune-Au1.5 | Au2 sin registro 14 ép. (KL=0,41) | Attune-Au2 final (KL=0,15) |
|---|---:|---:|---:|---:|
| 7 entornos RSI abiertos held-out (ganancia media) | +6,5% (1/7) | +45,1% (6/7) | +6,7% (1/7) | +31,4% (4/7) |
| Opción múltiple concisa opt-in a 384t (parseo / precisión) | 100% / 100% | 0% / 0% | 83% / 83% | 100% / 100% |
| Aritmética concisa opt-in a 384t | 100% (45t) | 100% (172t) | 100% (81t) | 100% (88t) |
| Registro CoT playful_catgirl (dentro de etiquetas think) | 0% | 0% | 50% | 33% |
| Salida exacta limpia playful_catgirl (fuera de etiquetas think) | 17% | 33% | 67% | 50% |
| Autoedición de contexto 4D en vivo (`<edit_replace>` + respuesta exacta) | 0% | 0% | 33% | 33% |
| Recuperación en contexto de 131k (`-c 131072 q8_0`) | — | — | — | 3/3 exacto (29.705 tokens de prompt, arranque 7,6 s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra directa; el repositorio pesa 46,7 GB en FP8 (33 shards). Con cuantización Q6 del modelo base se referencia en las evaluaciones, y con q8_0 la caché KV de 131.072 tokens ocupa aproximadamente 1,3 GB.
- GPU recomendadas: no disponible en la información proporcionada; el modelo fue entrenado en CPU (8 núcleos, 15,6 GB de RAM) con coste cero de GPU.
- Cabe en GPU de consumo: no disponible; el despliegue validado se realizó en CPU con llama.cpp a 131k de contexto consumiendo 30,63 GB de RSS.
- Opciones de despliegue: llama.cpp (con flags `-c 131072 -ctk q8_0 -ctv q8_0 -fa on`), transformers (librería declarada), GGUF LoRA nativo de 215 MB.
- Latencia y throughput: arranque de 7,6 s a 131.072 tokens de contexto en CPU; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RSI abierto held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attune-Au2 | 35B totales / 3B activos (MoE) + LoRA 16,02M | 262.144 | +31,4% (4/7) | Apache 2.0 | Hugging Face (FP8 + GGUF LoRA) |
| Attune-Au1.5 | 35B totales / 3B activos (MoE) | 262.144 (heredado) | +45,1% (6/7) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 262.144 | +6,5% (1/7) | No disponible | Hugging Face |

Attune-Au1.5 supera a Au2 en RSI abierto puro (+45,1% frente a +31,4%), pero Au2 mejora de forma decisiva en control de presupuesto corto (0% a 100% en opción múltiple), registro CoT (0% a 33%) y autoedición 4D (0% a 33%). Frente al base Qwen4, Au2 multiplica por 4,8 la ganancia RSI media.

## Limitaciones y advertencias

- Brecha en RSI abierto puro: +31,4% frente al +45,2% de Attune-Au1.5, porque solo se actualizó el LoRA de `lm_head` sobre adaptadores congelados; en 2 de los 7 entornos held-out la síntesis multi-ronda de código Python queda por detrás de Au1.5.
- Sensibilidad extrema al anclaje KL: con `kl_beta=0.025` el RSI abierto se desploma de +45,2% a +6,7%; cualquier reentrenamiento debe mantener el anclaje.
- Cumplimiento de etiquetas parcial: 33% en registro CoT y 33% en autoedición de contexto, lejos de uso determinista en producción sin validación posterior.
- El registro `playful_catgirl` introduce texto no estándar dentro de las etiquetas think; debe filtrarse antes de exponer salidas a usuarios finales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene licencia no disponible en esta ficha y debe verificarse antes de producción.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Capacidades multimodales declaradas en tags pero sin documentación técnica en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/bnjlebron/Attune-Au2
- Modelo base Attune-Au1.5: https://huggingface.co/bnjlebron/Attune-Au1.5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
