# chenxiaoyang893/Loop-CoT-Qwen3.5-2B-LoopRes-Growth

## Resumen

Loop-CoT-Qwen3.5-2B-LoopRes-Growth es un checkpoint experimental de razonamiento de 3.255.563.904 parámetros (bfloat16) publicado por Xiaoyang Chen y colaboradores como parte de un conjunto de 16 modelos long-CoT SFT que acompañan al artículo *Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?* (arXiv:2612.45939). El modelo parte de `Qwen3.5-2B-Base` y aplica el protocolo que los autores denominan Method 2 (LoopRes Retrofit · Untied Growth, Strict Iso-FLOPs), una modificación de arquitectura que introduce repetición de bloques de Transformer ("looping") sin atar pesos.

La arquitectura resultante tiene 48 capas configuradas como 6 capas iniciales + 12 bloques repetidos 3 veces + 6 capas finales, con equivalencia exacta de logits en el paso 0 respecto al checkpooint base (Δ=0.0). El modelo se ajusta con SFT sobre el subconjunto de matemáticas del dataset `SII-GAIR-NLP/801`, con el objetivo de estudiar si el looping arquitectónico reduce la longitud de las cadenas de razonamiento sin degradar la precisión en tareas de matemáticas avanzadas (AIME26, HMMT, IMO-Ans) y ciencia (GPQA-D).

Es relevante ahora porque plantea una hipótesis alternativa a los enfoques de "razonamiento eficiente" basados solo en prompting o RL: en lugar de pedir al modelo cadenas más cortas, modifica la arquitectura para que el cómputo se reutilice entre capas. Requiere la clase de modelo LoopRes del repositorio oficial para cargarse, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (LoopRes, variante Untied Growth) sobre Qwen3.5-2B-Base: 6 + 12×3 bloques no atados + 6 = 48 capas |
| Parametros totales | 3.255.563.904 (3,26B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (SFT con $L \le 32.768$ tokens en el dataset; la ventana de inferencia no se especifica) |
| Tipos de cuantizacion | No disponible (checkpoint en bfloat16; no se publican GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer de 48 capas en el que un bloque central de 12 capas se ejecuta tres veces sobre la representación intermedia ("looping"), flanqueado por 6 capas de entrada y 6 de salida. La variante Untied Growth no comparte pesos entre las iteraciones del bloque repetido, lo que incrementa el conteo de parámetros hasta 3,26B frente a los ~2B del backbone base, manteniendo una equivalencia exacta de logits en el paso 0 (Δ=0.0) respecto a `Qwen3.5-2B-Base`. Los autores la describen como contraparte "untied" de la variante LoopRes Shared del mismo backbone (6+12×3+6 layers).

El entrenamiento es SFT supervisado sobre el subconjunto de matemáticas de `SII-GAIR-NLP/801` filtrado a cadenas de hasta 32.768 tokens, con partición disjoint por problema (13.324 train, 656 val, 1.304 test). Se ejecutan 5 epochs con batch global 128, AdamW con LR coseno de 4×10⁻⁵ a 4×10⁻⁶, warmup de 10 pasos y seed 42. No se menciona RLHF, DPO ni RL posterior. El protocolo "Strict Iso-FLOPs" compara el modelo contra el backbone base igualando el coste computacional de inferencia.

## Capacidades

- Generación de texto y razonamiento matemático de cadena larga (hasta 32.768 tokens en inferencia según la configuración de evaluación).
- Resolución de problemas de matemáticas competitivas: AIME26, HMMT 25F/25N/26F e IMO-Ans.
- Razonamiento científico de nivel posgrado en GPQA-D.
- Cadenas de pensamiento explícitas (long-CoT) entrenadas mediante SFT; no se documenta un modo "thinking" separado ni etiquetas think explícitas en la model card.
- Tool calling / function calling: no disponible.
- Capacidades de agente y multi-step reasoning: no documentadas más allá del razonamiento interno de la cadena.
- Multilingüe: solo inglés declarado en metadatos.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Evaluación de razonamiento matemático competitivo: el modelo está entrenado y evaluado específicamente en AIME, HMMT e IMO-Ans, por lo que es adecuado para replicar baselines de papers sobre long-CoT en lugar de tareas de producción generales.
- Investigación sobre eficiencia de razonamiento: permite comparar directamente el efecto del looping arquitectónico frente a Qwen3.5-2B-Base (mismo presupuesto FLOPs) sobre longitud media de cadena y precisión.
- Generación de soluciones paso a paso con trazas largas: útil para construir datasets sintéticos de cadenas de razonamiento de decenas de miles de tokens en matemáticas.
- Estudio de decodificación en tareas de ciencia: con GPQA-D como objetivo y `temperature=1.0`, `top_p=0.7`, sirve para medir precisión bajo muestreo estocástico (`avg@8`).
- Análisis de trade-off precisión-longitud: al reportar simultáneamente accuracy y longitud media (23.678 tokens macro), permite entrenar/probar mecanismos de early-exit o truncación con datos reales.
- Baseline en papers de arquitecturas recurrentes o looped: como checkpoint oficial con equivalencia de logits en el paso 0, es una referencia reproducible para comparar otras variantes (Shared, Growth, etc.).

## Benchmarks y rendimiento

Resultados reportados en las tablas 1 y 2 del paper, evaluados con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768`, `8.720` trayectorias en 6 benchmarks y calificación con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6-Bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| Accuracy (%) | 53,23 | 38,23 | 43,02 | 34,09 | 23,62 | 45,64 | 39,64 |
| Longitud media (tokens) | 20.260 | 25.172 | 23.969 | 25.016 | 28.558 | 19.093 | 23.678 |

No se han publicado en la información disponible resultados comparativos numéricos frente a otros modelos en estos mismos benchmarks; el paper reporta comparativas internas entre las 16 variantes, no tabuladas aquí.

## Requisitos de hardware

- VRAM estimada en bfloat16: ~6,5 GB de pesos (tamaño del repo 6,5 GB) más KV cache; con secuencias de hasta 32.768 tokens el KV cache puede añadir varios GB según batch.
- En consumer GPU cabe en RTX 4090 (24 GB) y A6000/RTX 5090; en GPUs de 16 GB puede requerir cuantización (no publicada) o batch 1.
- GPU recomendadas para evaluación completa: A100 40/80 GB o H100, dada la longitud de contexto (hasta 32K) y las 32 trayectorias por ejemplo en `avg@32`.
- Despliegue: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI; el modelo requiere registrar la clase LoopRes del repositorio `Lankshdj/Loop` antes de cargarse en transformers. vLLM/TGI/llama.cpp figuran como "no disponible".
- Latencia y throughput: no disponibles. El coste computacional es comparable al del backbone base en el protocolo Iso-FLOPs declarado por los autores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Qwen3.5-2B-LoopRes-Growth | 3,26B | no disponible (32K en SFT) | 6-Bench Macro 39,64 %, long. media 23.678 tok | Apache 2.0 | HF + código Loop |
| Qwen3.5-2B-Base | no disponible en la ficha (backbone base) | no disponible en la ficha | no disponible en la ficha | Apache 2.0 (según Qwen) | HF |
| Qwen3.5-2B LoopRes Shared | no disponible en la ficha | no disponible en la ficha | variante del mismo paper | Apache 2.0 | HF + código Loop |

Comparativa numérica frente a otros modelos long-CoT (p. ej. R1-distillados o Qwen3.5 2B sin SFT) no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación (0 descargas, 0 likes en el momento de la ficha), no validado para producción.
- Requiere cargar código externo del repositorio `Lankshdj/Loop` para instanciar la clase LoopRes; no funciona con `AutoModelForCausalLM` estándar sin esa integración.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación alto en cadenas de razonamiento de hasta ~28K tokens, habitual en long-CoT sin verificación externa.
- Longitudes medias superiores a 19.000–28.000 tokens por respuesta implican coste y latencia altos por consulta, incluso con looping Iso-FLOPs.
- Sin herramientas de tool calling ni soporte multimodal documentados.
- Evaluación realizada con `math-verify==0.8.0` y muestreo estocástico (`avg@32`/`avg@8`), por lo que los números pueden variar bajo decodificación greedy.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el cumplimiento de la licencia heredada de `Qwen3.5-2B-Base`.
- Los datos de sesgo no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3.5-2B-LoopRes-Growth
- Paper (arXiv): https://arxiv.org/abs/2612.45939
- Código oficial: https://github.com/Lankshdj/Loop
- Dataset: `SII-GAIR-NLP/801` (referenciado en metadatos; no se ha hallado enlace directo en la información proporcionada)
