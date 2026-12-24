# Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder (un 75 %, con proporción híbrida 3:1) por el operador `LoRAAttention` de la librería NeuralOps. El resultado se ha sometido después a una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), con el objetivo de evaluar si un esquema de atención híbrido puede recuperar la perplejidad de referencia del modelo original.

El modelo forma parte de la "Attention Surgery Zoo", un banco de pruebas controlado que compara distintas arquitecturas de atención con la misma receta base, y no debe interpretarse como un checkpoint de propósito general listo para producción: su perplejidad final en WikiText-2 (207,14) sigue estando muy lejos de la del profesor `Qwen/Qwen2.5-0.5B` (15,38), lo que indica que la intervención quirúrgica degrada de forma severa la calidad lingüística.

Su relevancia es, por tanto, metodológica: publica la topología exacta de la cirugía, la telemetría de destilación (perplejidad previa y posterior a la KD) y los artefactos con licencia MIT, lo que permite a investigadores reproducir y comparar variantes en el *leaderboard* público del proyecto con ~535 M parámetros de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo basado en Qwen2.5-0.5B con cirugía de atención híbrida 3:1 (`hybrid_3_1`): 18/24 capas con `LoRAAttention` y 6/24 con GQA softmax nativo |
| Parametros totales | 535.364.224 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; evaluación realizada con longitud de secuencia 512 |
| Tipos de cuantizacion | no disponible (los artefactos publicados son FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (weights completos en FP16, 1021,18 MB, más adaptador) |

## Arquitectura y entrenamiento

La base es `Qwen/Qwen2.5-0.5B`: 24 capas de decoder, dimensión de modelo D = 896, 14 cabezas de consulta y 2 cabezas KV (GQA), dimensión por cabeza de 64, más RoPE con theta = 1.000.000. Sobre esa pila se aplica la cirugía: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `lora_attention` envuelto en `QwenAttentionAdapter`, mientras que [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax original como anclas de recuperación contextual. Cada capa transplantada hereda los tensores preentrenados `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor (con expansión de cabezas KV de 2 a 14) para evitar el colapso de proyecciones sin inicializar. El operador `LoRAAttention` es un envoltorio PEFT, no un compresor: la tasa de compresión efectiva es ~1,0 y el número de capas comprimidas es 0; su función es aportar un residuo LoRA entrenable sobre los pesos de atención congelados. El despacho de kernels es de tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en una destilación de representaciones ocultas en dos etapas, realizada con la arquitectura de caché offline de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM del profesor en GPU (0 MB). La etapa 1 (30 % del presupuesto, 115 pasos) congela embeddings, MLPs y `lm_head` y solo entrena módulos `self_attn` y normalizaciones, con pesos maestros en FP32, AMP FP16 con `GradScaler`, AdamW (lr = 2,0e-4, weight decay 0,01) y clipping de gradiente 1,0. No se documenta el detalle de la etapa 2 ni el número total de tokens de destilación; los únicos datos de entrenamiento citados son WikiText-2 (`Salesforce/wikitext`). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés (`pipeline_tag: text-generation`), con soporte de uso conversacional heredado del modelo base.
- Continuación y modelado de lenguaje autoregresivo sobre secuencias de hasta 512 tokens en la configuración evaluada.
- Atención híbrida con GQA y RoPE, compatible con decodificación causal estándar.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidad multilingüe: limitada al inglés declarado en la model card.

## Casos de uso

- Investigación comparativa de arquitecturas de atención: usar el checkpoint como una de las variantes del zoo para medir el efecto de sustituir bloques de atención por `LoRAAttention` manteniendo constantes el modelo base, el dataset y el protocolo de destilación.
- Reproducción de cirugía de atención (*attention surgery*): validar que el procedimiento de trasplante con herencia de `q_proj`/`k_proj`/`v_proj`/`o_proj` y expansión de cabezas KV 2→14 evita el colapso de la perplejidad previa a la destilación.
- Estudio de destilación de representaciones ocultas: emplear la telemetría publicada (PPL de 126.790,99 tras el trasplante y 207,14 tras la KD) como referencia de cuánto puede recuperar una KD de dos etapas con presupuesto de 30 % en la primera fase.
- Benchmark educativo sobre perplejidad en WikiText-2: servir de línea base experimental para comparar métodos de destilación con presupuestos y hardware acotados (una sola RTX 3090 de 24 GB).
- Analítica de capas híbridas: analizar la contribución de las 6 capas ancla GQA frente a las 18 capas LoRA en tareas de recuperación de contexto (head analysis) con el checkpoint como objeto de estudio.
- Pruebas de integración de la librería NeuralOps: verificar el despacho de kernels CUDA/Triton/PyTorch en entornos de desarrollo y el formato de adaptador publicado.
- Uso conversacional o de generación en producción: no recomendado, porque la perplejidad final es ~13,5 veces la del profesor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card. Todos se han medido sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB.

| Modelo | Metrica | Valor |
|---|---|---|
| `Qwen/Qwen2.5-0.5B` (profesor, GQA softmax) | Perplexity WikiText-2 val | 15,38 |
| `qwen-2.5-0.5b-lora-attention-wikitext2` (estudiante tras la cirugía, antes de KD) | Perplexity WikiText-2 val | 126.790,99 |
| `qwen-2.5-0.5b-lora-attention-wikitext2` (estudiante tras KD de 2 etapas) | Perplexity WikiText-2 val | 207,14 |

| Diferencia | Valor |
|---|---|
| Delta absoluto de perplejidad | -126.583,85 |
| Reducción relativa | 99,84 % |

La métrica de perplejidad post-KD (207,14) figura con `verified: false` en el `model-index`: son datos declarados por el autor, no verificados de forma independiente. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otras tareas.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Como referencia orientativa por tamaño de pesos, el repositorio ocupa 1,3 GB (weights FP16 de 1021,18 MB más adaptador), lo que implica aproximadamente 2 GB de VRAM solo para pesos en FP16.
- GPU recomendadas: la destilación se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor, gracias a la caché offline de representaciones.
- GPU de consumo: por tamaño de pesos, el checkpoint en FP16 debería caber en tarjetas de 4-6 GB de VRAM; no hay datos de latencia ni de consumo medido.
- Opciones de despliegue: la model card declara `library_name: neuralops` con despacho de kernels CUDA, Triton y PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; no se publican variantes GGUF ni cuantizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2` | 535.364.224 | no disponible (evaluado a 512) | 207,14 (post-KD) | MIT | Hugging Face, 174 descargas, 0 likes |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M (model card) | no disponible en esta ficha | 15,38 | no disponible en esta ficha | Hugging Face |
| Otras variantes de Attention Surgery Zoo | no disponible | no disponible | no disponible | MIT (según el proyecto) | Leaderboard: `Hooshaai/Attention-Zoo-Leaderboard` |

La diferencia de calidad frente al profesor es el dato más relevante de la comparativa: el estudiante mantiene un número de parámetros ligeramente superior (por los adaptadores LoRA) pero una perplejidad ~13,5 veces mayor.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad post-KD (207,14) está muy por encima de la del modelo base (15,38), por lo que la generación libre puede ser incoherente o repetitiva; no es apto para aplicaciones de usuario final sin validación adicional.
- Riesgo alto de alucinación y de fallos de coherencia a longitudes largas, derivado de la degradación del modelado del lenguaje.
- Modelo experimental de investigación: es una variante de un benchmark controlado, no un modelo afinado para tareas concretas.
- Idioma: solo inglés declarado; no hay evaluación en castellano ni en otros idiomas.
- Licencia MIT: permisiva y permite uso comercial, pero el proyecto no ofrece garantías de calidad ni soporte; el enlace de licencia apunta al repositorio `tahamajs/NeuralOps`.
- Dependencia de la librería NeuralOps: el checkpoint requiere esta librería y sus adaptadores (`QwenAttentionAdapter`, `LoRAAttention`) para ejecutar la topología híbrida; no es un `transformers` estándar.
- Métrica no verificada: el resultado de perplejidad figura como `verified: false` en el `model-index`.
- Documentación incompleta: no se detalla la etapa 2 de destilación, los tokens de entrenamiento, la longitud de contexto máxima ni requisitos de hardware.
- Sesgos: no se documentan sesgos específicos; al derivar de Qwen2.5-0.5B en inglés, hereda los sesgos del corpus de su modelo base, no cuantificados aquí.
- Sin datos de benchmarks de razonamiento, código o matemáticas: no se puede asumir ninguna capacidad de ese tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementación de `LoRAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/lora_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard del Attention Surgery Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de métricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
