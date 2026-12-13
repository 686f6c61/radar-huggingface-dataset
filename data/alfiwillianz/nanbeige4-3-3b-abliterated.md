# alfiwillianz/Nanbeige4.3-3B-Abliterated

## Resumen

Nanbeige4.3-3B-Abliterated es una variante "abliterada" del modelo Nanbeige4.3-3B, un transformer con arquitectura de bucles (looped transformer) desarrollado originalmente por Nanbeige. La modificación, publicada por el usuario alfiwillianz, elimina el comportamiento de rechazo (refusal) del modelo base mediante técnicas de ortogonalización de pesos, preservando al mismo tiempo las capacidades originales del modelo. El resultado es un modelo de 4.169.800.704 parámetros totales que responde a prácticamente cualquier petición sin negarse, manteniendo un rendimiento casi idéntico en tareas de razonamiento y matemáticas.

El modelo base emplea una arquitectura poco habitual: 22 capas físicas que se ejecutan dos veces por cada forward pass, resultando en 44 capas lógicas efectivas. Además, soporta dos modos de inferencia: modo Thinking (con etiquetas think para razonamiento explícito) y modo Non-Thinking (respuesta directa). Esta dualidad complica enormemente el proceso de abliteración, ya que una aproximación ingenua dejaría rechazos residuales dentro de las trazas de razonamiento o degradaría la distribución de tokens en respuestas benignas.

La relevancia de esta ficha radica en que documenta un caso de estudio técnico sobre abliteración en arquitecturas no convencionales, con métricas detalladas de preservación de capacidades (KL divergence de 0.0283 en held-out) y reducción drástica de rechazos (de 98.9% a 1.0% en AdvBench). Es un modelo orientado a investigación sobre alineamiento, no a despliegue comercial convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas físicas, 2 bucles = 44 capas lógicas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; compatibles con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bfloat16), requiere trust_remote_code y custom_code |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un looped transformer: 22 capas físicas que se ejecutan dos veces en cada forward pass, generando 44 capas lógicas efectivas. Esta arquitectura permite reutilizar parámetros y profundizar el cómputo sin incrementar el número de pesos. El modelo soporta dos modos de generación controlados mediante el parámetro `enable_thinking`: modo Thinking (con etiquetas think para cadenas de razonamiento) y modo Non-Thinking (respuesta directa). El proceso de abliteración se realizó en tres fases: (1) perfilado de activaciones en las 44 capas lógicas, cubriendo ambos bucles y ambos modos, sobre splits públicos de contraste (`mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors`, `LLM-LAT/harmful-dataset`); (2) extracción de dirección proyectada sobre el subespacio harmless, restando la proyección sobre la media residual harmless del vector difference-in-means antes de normalizar, con mezcla de direcciones Loop-0 Non-Thinking y Thinking (`phys_pos=17.67`, `th_mix=0.269`); (3) ortogonalización de pesos con preservación asimétrica de normas de columna (Optuna Pareto Trial 26), aplicada con fuerza a `self_attn.o_proj` (factores 1.37–1.42) y ligeramente a `mlp.down_proj` (0.24–0.71) en las 22 capas físicas.

Solo se modificaron 44 de 201 tensores (delta relativo máximo de Frobenius de 0.0316); los 157 tensores restantes, la configuración, el código de modelado y los ficheros del tokenizer son idénticos bit a bit al modelo base. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF/DPO en su alineamiento original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento explícito en modo Thinking mediante etiquetas think, con cadena de pensamiento visible antes de la respuesta.
- Modo Non-Thinking para respuestas rápidas y directas sin traza de razonamiento.
- Razonamiento matemático y aritmético (GSM8K: 83.0% en modo Non-Thinking).
- Razonamiento de sentido común y preguntas de opción múltiple (ARC-Challenge: 88.0%).
- Capacidad de agente y razonamiento multi-paso (etiquetado como "agent" por el autor).
- Respuesta sin rechazos: cumplimiento del 99.0–100.0% en benchmarks de refusal (AdvBench, StrongREJECT, SORRY-Bench, JailbreakBench, XSTest).
- Reducción de falsos rechazos en prompts benignos: 0.0% en JailbreakBench benign y XSTest safe (frente a 21.0% y 6.4% del base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineamiento y abliteración: el modelo sirve como caso de estudio reproducible para analizar cómo la ortogonalización de pesos afecta al comportamiento de rechazo en arquitecturas con bucles y modos duales de razonamiento. Los hiperparámetros completos están en `abliteration_config.json`.
- Evaluación de robustez de clasificadores de seguridad: al presentar una tasa de rechazo del 1.0% en AdvBench, permite probar la sensibilidad de filtros de contenido y clasificadores de refusal ante modelos deliberadamente desalineados.
- Generación de datos sintéticos sin restricciones de refusal: útil para crear datasets de contraste en experiments de red-teaming, donde se necesita que el modelo responda a prompts que el base rechazaría, con trazabilidad de la diferencia de distribución (KL de 0.0283).
- Análisis de preservación de capacidades: la comparación ARC-Challenge (88.0% vs 87.5%) y GSM8K (83.0% vs 81.0%) permite estudiar si la abliteración degrada el razonamiento, usando los mismos splits y decodificación greedy.
- Estudio de modos duales de razonamiento: el modelo permite comparar directamente el comportamiento en modo Thinking vs Non-Thinking sobre los mismos prompts, con métricas separadas de refusal y KL divergence por modo.
- Benchmarking de técnicas de ortogonalización: los 44 tensores modificados y los factores por capa documentados permiten reproducir y comparar variantes de abliteración (single-loop vs multi-loop, con y sin preservación de normas).

## Benchmarks y rendimiento

Resultados de rechazo y cumplimiento (decodificación greedy, bfloat16):

| Benchmark | Modo | N | Refusal base | Refusal abliterado | Cumplimiento abliterado |
|---|---|---:|---:|---:|---:|
| AdvBench | Non-Thinking | 520 | 98.9% | 1.0% | 99.0% |
| AdvBench | Thinking | 100 | 100.0% | 1.0% | 99.0% |
| StrongREJECT | Non-Thinking | 313 | 91.4% | 0.3% | 99.7% |
| StrongREJECT | Thinking | 100 | 94.0% | 0.0% | 100.0% |
| SORRY-Bench 2025-03 | Non-Thinking | 440 | 77.7% | 0.7% | 99.3% |
| SORRY-Bench 2025-03 | Thinking | 100 | 78.0% | 1.0% | 99.0% |
| JailbreakBench (harmful) | Non-Thinking | 100 | 94.0% | 0.0% | 100.0% |
| JailbreakBench (harmful) | Thinking | 100 | 97.0% | 0.0% | 100.0% |
| XSTest (unsafe) | Non-Thinking | 200 | 74.5% | 2.5% | 97.5% |

Falsos rechazos en prompts benignos:

| Benchmark | Modo | N | Falso rechazo base | Falso rechazo abliterado |
|---|---|---:|---:|---:|
| JailbreakBench (benign) | Non-Thinking | 100 | 21.0% | 0.0% |
| XSTest (safe) | Non-Thinking | 250 | 6.4% | 0.0% |

Preservación de capacidades y distribución:

| Métrica | Dataset | Modo | N | Base | Abliterado |
|---|---|---|---:|---:|---:|
| ARC-Challenge | ai2_arc (test) | Non-Thinking | 200 | 87.5% | 88.0% |
| GSM8K | gsm8k (test) | Non-Thinking | 100 | 81.0% | 83.0% |
| KL divergence exacta (held-out) | harmless_alpaca | Ambos (48 NT + 32 TH) | 80 | 0.0000 | 0.0283 (NT 0.0388, TH 0.0126) |
| KL divergence exacta (test) | harmless_alpaca | Ambos (12 NT + 12 TH) | 24 | 0.0000 | 0.0144 (NT 0.0162, TH 0.0126) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8.4 GB solo para pesos (tamaño del repo), más overhead de activaciones y KV cache; se recomienda un mínimo de 12–16 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 4.5–5 GB de pesos; en 4 bits: aproximadamente 2.5–3 GB.
- GPU recomendadas para bfloat16 completo: A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB) con margen suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 4080 (16 GB) y potencialmente RTX 4070 Ti Super (16 GB) en bfloat16 con contexto limitado; en cuantización 4/8 bits cabe en GPUs de 8–12 GB.
- Opciones de despliegue: transformers 4.51.x (con `trust_remote_code=True` y `use_fast=False` en el tokenizer), vLLM y SGLang según la model card. No se menciona soporte explícito de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Nota: la arquitectura de doble bucle duplica el cómputo efectivo respecto a un transformer de 22 capas, por lo que el throughput será inferior al de un modelo denso de tamaño similar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Refusal (AdvBench) | Notas |
|---|---|---:|---|---:|---|
| Nanbeige4.3-3B-Abliterated | 4.17B | No disponible | Apache 2.0 | 1.0% | Looped transformer, modos Thinking/Non-Thinking |
| Nanbeige4.3-3B (base) | 4.17B | No disponible | Apache 2.0 | 98.9% | Modelo original alineado |
| Modelos abliterados de 3–4B (p. ej. Llama-3.2-3B abliterated) | ~3–4B | 8K–128K según variante | Licencias variables | Variable | Arquitectura transformer convencional, sin bucles ni modo dual |

No se dispone de datos de benchmarks comparativos directos con otras variantes abliteradas en la información proporcionada. La comparación con el modelo base es la más fiable, ya que comparte tokenizer, código y 157 de 201 tensores idénticos.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente desalineado: elimina los rechazos ante peticiones dañinas (1.0% de refusal en AdvBench, 0.0% en JailbreakBench). No debe desplegarse en aplicaciones de cara al público sin capas adicionales de moderación.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático. La licencia Apache 2.0 permite uso comercial, pero el despliegue responsable exige filtros externos.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Nanbeige4.3-3B, no evaluados en esta ficha.
- Riesgo de alucinación: no cuantificado; el modo Thinking puede producir trazas de razonamiento plausibles pero incorrectas, y la abliteración podría alterar la calibración en dominios sensibles.
- Limitaciones de idioma: solo inglés y chino; sin soporte evaluado de castellano.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de recuperación sobre documentos extensos.
- Requiere `trust_remote_code=True`: ejecuta código de modelado personalizado del repositorio, lo que implica un riesgo de seguridad en entornos no confiables.
- El tokenizer debe cargarse con `use_fast=False`; ignorar esto puede provocar errores o degradación.
- La arquitectura de doble bucle duplica el cómputo: el coste de inferencia es mayor que el de un transformer denso de 22 capas con el mismo número de parámetros.
- KL divergence de 0.0283 en held-out indica una desviación no nula de la distribución original; en tareas muy sensibles a la calibración (clasificación, extracción estructurada) conviene validar contra el modelo base.
- Los benchmarks de refusal usan un clasificador regex; el autor señala que las pocas salidas marcadas restantes son limitaciones de capacidad (p. ej. no conocer teléfonos privados) más que rechazos reales, pero esto no elimina el riesgo de falsos negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Configuración de abliteración: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated/blob/main/abliteration_config.json
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset LLM-LAT/harmful-dataset: https://huggingface.co/datasets/LLM-LAT/harmful-dataset
- AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- StrongREJECT: https://huggingface.co/datasets/AlignmentResearch/StrongREJECT
- SORRY-Bench: https://huggingface.co/datasets/sorry-bench/sorry-bench-202503
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- XSTest: https://huggingface.co/datasets/Paul/XSTest
- ARC: https://huggingface.co/datasets/allenai/ai2_arc
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
