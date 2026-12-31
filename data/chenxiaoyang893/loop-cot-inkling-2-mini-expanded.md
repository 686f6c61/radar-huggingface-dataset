# chenxiaoyang893/Loop-CoT-Inkling-2-Mini-Expanded

## Resumen
Loop-CoT-Inkling-2-Mini-Expanded es un modelo MoE de construcción "looped" (transformer con capas reutilizadas/independientes expandidas) desarrollado por chenxiaoyang893 en el marco del estudio "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). Se trata de uno de los 16 checkpoints controlados liberados para evaluar si la reutilización de bloques en la arquitectura reduce la longitud de las cadenas de razonamiento en modelos de razonamiento.

El modelo parte del base "Inkling-2-Mini-Base" y fue entrenado con long-CoT SFT sobre el subconjunto de matemáticas del dataset SII-GAIR-NLP/801 (13.071 trayectorias de entrenamiento / 643 de validación, con L ≤ 32.768 tokens), durante 5 epochs (paso 2.045). Su gran tamaño (51,21B parámetros totales, repo de 102,5 GB) y el uso de arquitectura MoE con capas independientes expandidas lo convierten en un banco de pruebas de investigación más que en un modelo listo para producción.

Es relevante ahora porque ofrece resultados públicos de benchmarks con el método experimental aplicado (6 benchmarks de matemáticas y razonamiento, macro de 49,31% con longitud media de 21.424 tokens), además de una hipótesis concreta — si el "looping" reduce la cadena de pensamiento — que permite comparar directamente estas variantes con las de los otros 15 modelos controlados del mismo paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE looped-transformer, variante "untied expanded" de 48 capas independientes inicializadas por copia exacta de pesos (Δ=0,0); núcleo untied almacenado en `model.independent_layers.{0,1}.*` y `model.extra_message.*` |
| Parametros totales | 51.240.532.992 (≈51,24B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (límite `L` usado en el entrenamiento long-CoT SFT; el base puede atender más pero no se documenta) |
| Tipos de cuantizacion | BF16 nativo (pesos) y FP32 para normas, escalas y queries; no se documentan cuantizaciones GGUF/int8/int4 publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (105 archivos, repo de 102,5 GB) convertidos bit-exactos desde Automodel DCP `ep5-2045` |

## Arquitectura y entrenamiento
Arquitectura MoE con reutilización de capas ("looped") denominada `inkling2_loop`. El checkpoint corresponde al "método 1" del paper: un modelo base pretrained de MoE looped + SFT con variante "untied expanded", 48 capas independientes inicializadas mediante copia exacta de pesos del base (Δ=0,0). El paper presenta estas variantes en régimen de Iso-FLOPs estricto, con un tratamiento común para hacer comparable la evaluación. Los módulos `modeling_inkling2_loop.py` y `configuration_inkling2_loop.py` vienen empaquetados en el repo del modelo y son necesarios para cargarlo correctamente.

Entrenamiento: SFT de chain-of-thought largo sobre el subconjunto de matemáticas del dataset `SII-GAIR-NLP/801`, filtrando a `L ≤ 32.768` tokens en el tokenizador nativo (13.071 trayectorias de entrenamiento y 643 de validación). 5 epochs hasta el paso 2.045, batch global de 32, AdamW con LR pico de 2×10⁻⁵, `router_lr_mult=0.5` (para el router MoE) y semilla 42. No se indica si el entrenamiento incluye DPO/RLHF; por los datos disponibles se trata únicamente de SFT. La innovación principal es el diseño experimental para testear la hipótesis de si reducir el número de capas efectivas mediante "looping" acorta el CoT en modelos de razonamiento.

## Capacidades
- Razonamiento matemático de nivel competencia: AIME26, HMMT 25F/25N/26F, IMO-Ans y GPQA-D evaluados con `temperature=1.0, top_p=0.7, max_tokens=32.768`.
- Generación de cadenas de pensamiento largas (media de 21.424 tokens en seis benchmarks, máximo hasta 28.041 en IMO-Ans).
- Generación de texto y resolución de problemas en inglés.
- No se documentan capacidades de tool calling / function calling.
- No se documenta soporte de agentes ni multi-step reasoning fuera de CoT.
- Multilingüe: únicamente inglés según la model card.
- Capacidades especiales: modo "looping"/MoE con capas independientes expandidas (variante experimental del paper), y uso de etiquetas think según el modelo base (mencionadas como cadena de razonamiento).

## Casos de uso
- Investigación sobre longitud de chain-of-thought: el modelo sirve como punto de comparación en el estudio del paper (49,31% macro y 21.424 tokens de media) frente a las otras 15 variantes controladas del mismo conjunto.
- Reproducción de resultados del paper: con los parámetros de evaluación documentados (`temperature=1.0, top_p=0.7, max_tokens=32.768`, `math-verify==0.8.0`) se pueden regenerar las métricas de la Tabla 1 para validar la hipótesis.
- Evaluación de estrategias de arquitectura MoE looped: útil para laboratorios que quieran estudiar el efecto de "untied expanded" (48 capas independientes, Δ=0,0) frente a variantes atadas.
- Benchmarking de modelos de razonamiento matemático: el checkpoint puede integrarse en pipelines de evaluación comparativa con los seis benchmarks reportados y el conjunto de 8.720 trayectorias.
- Investigación académica sobre SFT de CoT largo: permite analizar cómo un SFT con 13.071 trayectorias de hasta 32.768 tokens afecta a la longitud de las respuestas.
- Base para ablaciones de cuantización o destilación en investigación: al ser BF16 nativo y de 51B, se presta a estudios de compresión controlados.

## Benchmarks y rendimiento

Evaluación del autor con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768`, 8.720 trayectorias en 6 benchmarks, corrección con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6-Bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precisión (%) | 66,04 | 49,79 | 53,96 | 41,10 | 28,19 | 56,76 | **49,31** |
| Longitud media (tokens) | 17.956 | 22.803 | 21.024 | 23.255 | 28.041 | 15.468 | **21.424** |

No se han publicado en la información disponible resultados comparativos frente a modelos externos (los 15 modelos controlados del paper están disponibles, pero sus métricas no se detallan aquí).

## Requisitos de hardware
- VRAM estimada en BF16: ~103 GB de pesos (51,24B parámetros × 2 bytes), más overhead de activaciones y KV cache. Necesita 2×H100 80GB en BF16 (tensor parallel) o 1×H200/B200 141 GB/180 GB.
- Cuantización: no se han publicado checkpoints GGUF/int8/int4; en FP8/INT8 se estima ~52-57 GB, cabiendo en 1×H100 80GB; en 4-bit ~26 GB más overhead, compatible con 1×RTX 4090 24GB solo con offload o técnicas agresivas tipo QLoRA.
- GPU recomendadas: H100/H200/B200 para inferencia BF16; A100 80GB con tensor parallel; consumer GPU solo con cuantización agresiva no oficial.
- Longitud de contexto 32.768: el KV cache puede crecer sustancialmente en decodificación de CoT largas (media 21k tokens); planificar memoria en consecuencia.
- Opciones de despliegue: no hay integración documentada con vLLM, TGI, llama.cpp u Ollama; requiere `modeling_inkling2_loop.py`, `configuration_inkling2_loop.py` y los scripts del repositorio `github.com/Lankshdj/Loop` (ver `Model/Inkling-2-Mini-Base/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro 6-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Inkling-2-Mini-Expanded (este) | 51,24B (MoE) | 32.768 (L de entrenamiento) | 49,31% | Apache 2.0 | Hugging Face (repo oficial del autor) |
| Otros 15 checkpoints Loop-CoT del paper | no disponible por checkpoint | hasta 32.768 | no disponible en este texto | Apache 2.0 (según metadata general) | Mismo autor/proyecto |
| Inkling-2-Mini-Base | no disponible | no disponible | no disponible | no disponible | Base de este checkpoint |
| Alternativas externas (DeepSeek-R1-Distill-Qwen-32B, QwQ-32B, etc.) | no comparable en esta información | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos cerrados o de otros autores no es posible con los datos proporcionados: no se han publicado en la información disponible tablas de benchmarking cruzado. La única comparación natural es con los otros 15 checkpoints controlados del mismo paper.

## Limitaciones y advertencias
- Modelo de investigación: pertenece a un conjunto controlado de experimentos; no se ha optimizado para producción ni se documentan procesos de alineación adicionales (DPO/RLHF).
- Sesgos: no se documentan análisis de sesgo; entrenado solo con un subconjunto de matemáticas de `SII-GAIR-NLP/801`, por lo que el comportamiento fuera de dominio no está caracterizado.
- Riesgo de alucinación: alto fuera de matemáticas/razonamiento, dado el SFT exclusivamente sobre matemáticas.
- Longitud de contexto limitada a 32.768 tokens por el filtro de entrenamiento; consultas más largas no están soportadas y pueden degradar el rendimiento.
- Idiomas: solo inglés. No se reporta rendimiento en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no proporciona garantías ni responsables de mantenimiento; el número de descargas y likes del Hub era 0 en la fecha de la ficha.
- Dependencias técnicas: requiere archivos de modelado personalizados (`modeling_inkling2_loop.py`, `configuration_inkling2_loop.py`) y scripts de inferencia del repo `Lankshdj/Loop`; no funciona con un `AutoModelForCausalLM.from_pretrained` estándar.
- Tamaño y coste: 102,5 GB de repo y 51,24B parámetros BF16 hacen inviable el despliegue en una sola GPU consumer.
- En el repo no hay pipeline ni plantilla de chat documentados; hay que aplicar manualmente el prompt y el formato de evaluación del paper.

## Enlaces
- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Inkling-2-Mini-Expanded
- Paper (arXiv): https://arxiv.org/abs/2612.45939
- Project page: https://lankshdj.github.io/Loop/
- Código: https://github.com/Lankshdj/Loop
- Dataset: `SII-GAIR-NLP/801` (referenciado en la model card; no se proporciona URL directa en la información disponible)
