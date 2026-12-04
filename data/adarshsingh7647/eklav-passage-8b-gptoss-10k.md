# AdarshSingh7647/Eklav-Passage-8B-GPTOSS-10k

## Resumen

Eklav-Passage-8B-GPTOSS-10k es un modelo de reranking de pasajes (pointwise reranker) construido a partir de Qwen/Qwen3-8B mediante fine-tuning supervisado con la receta Eklav, descrita en el articulo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). Lo desarrolla AdarshSingh7647 y su proposito es puntuar la relevancia entre una consulta y un pasaje dentro de pipelines de recuperacion de informacion (RAG, busqueda semantica), reordenando candidatos recuperados por un retriever de primera fase.

La particularidad de esta variante concreta es el profesor utilizado para generar las trazas de razonamiento: se emplearon 10.000 filas de entrenamiento cuyos razonamientos fueron escritos por gpt-oss-120b, una familia de profesor distinta a DeepSeek-R1. Segun el autor, la puntuacion Eklav se mantiene practicamente identica con ambos profesores (31,55 frente a 31,62 en BRIGHT), lo que sugiere robustez de la receta frente al modelo que produce las cadenas de pensamiento.

El modelo tiene 8.190.735.360 parametros (dato real de los safetensors), se distribuye en formato safetensors bajo licencia Apache 2.0 y esta pensado para inferencia con vLLM o TGI. Su interes actual reside en que demuestra que la supervision "answer-only" con trazas elicitadas escala a profesores distintos sin degradar el rendimiento en reranking de dominios especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con fine-tuning LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 20.000 tokens en la configuracion de inferencia del ejemplo (heredada de Qwen3-8B; limite nativo del base no disponible en la informacion) |
| Tipos de cuantizacion | No disponible en la informacion (pesos publicados en safetensors bf16; compatible con cuantizaciones estandar de transformers/vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso, y se obtiene mediante LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con learning rate 1e-4 (cosine, 5% warmup), batch efectivo de 128, precision bf16, dos epocas y cutoff de 2.500 tokens. El repositorio contiene el modelo fusionado (merged), listo para inferencia directa sin adaptadores. El entrenamiento usa 10.000 filas cuyas trazas de razonamiento fueron generadas por gpt-oss-120b.

La innovacion metodologica es la receta Eklav: supervision solo sobre la respuesta (answer-only) combinada con cadenas de pensamiento elicitadas por un profesor, en lugar del entrenamiento estandar con CoT completo (std-CoT). En inferencia no se utiliza el contexto del profesor; el modelo genera su propio razonamiento entre etiquetas think y termina emitiendo `true` o `false`. La relevancia se calcula como la probabilidad del token `true` en esa posicion final, lo que convierte al modelo en un scorer pointwise calibrado.

## Capacidades

- Reranking pointwise de pasajes: puntua la relevancia consulta-pasaje mediante la probabilidad del token `true`.
- Razonamiento explicito en etiquetas think antes de emitir el veredicto de relevancia.
- Generacion de texto conversacional (heredada de Qwen3-8B y del template de chat aplicado).
- Soporte de chat template de Qwen3 con `enable_thinking=True`.
- Capacidad multilingue: no disponible en la informacion (el modelo base Qwen3-8B es multilingue, pero la model card no documenta el comportamiento del fine-tuning en otros idiomas).
- Tool calling y function calling: no documentado para este fine-tuning.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un retriever denso o BM25, el modelo reordena los candidatos puntuando cada par consulta-pasaje y seleccionando los mas relevantes para el contexto del LLM generador. Su entrenamiento especifico en BRIGHT lo hace adecuado para dominios tecnicos y academicos.
- Busqueda en dominios cientificos especializados: los resultados por dominio de BRIGHT (Biologia 42,23; Ciencias de la Tierra 44,78; Economia 28,64) indican buen comportamiento en consultas tecnicas donde los retrievers genericos fallan.
- Filtrado de contexto para agentes: dado un conjunto de documentos recuperados, el modelo descarta pasajes irrelevantes antes de inyectarlos en la ventana del agente, reduciendo coste de tokens y ruido.
- Evaluacion de calidad de recuperacion: el score de probabilidad de `true` sirve como metrica continua para auditar y comparar retrievers en produccion.
- Reranking de soporte a documentacion tecnica: con contexto de 20.000 tokens en inferencia, puede manejar pasajes largos o consultas con contexto extendido.
- Investigacion en metodologias de entrenamiento: sirve como referencia reproducible de la receta Eklav con profesor gpt-oss-120b para experimentos comparativos frente a la variante con DeepSeek-R1.
- Despliegue en vLLM para scoring por lotes: el ejemplo oficial usa `SamplingParams` con `logprobs=20` y temperatura 0, adecuado para procesar grandes volumenes de pares consulta-pasaje.

## Benchmarks y rendimiento

Datos publicados en la model card (paper, tabla 22):

| Metrica | Eklav-Passage-8B-GPTOSS-10k | Std-SFT-Passage-8B-GPTOSS-10k |
|---|---|---|
| BRIGHT media nDCG@10 x100 (12 dominios) | 31,55 | 26,82 |

Desglose por dominio BRIGHT (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42,23 | 44,78 | 28,64 | 39,12 | 26,17 | 29,95 | 32,76 | 22,01 | 37,22 | 8,68 | 27,19 | 39,89 | 31,55 |

Comparacion con el profesor DeepSeek-R1 segun el autor: 31,55 (gpt-oss-120b) frente a 31,62 (DeepSeek-R1), diferencia practicamente nula. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K) para este fine-tuning.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache; en la practica se recomienda al menos 24 GB para contexto moderado.
- En cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB (estimaciones segun el numero de parametros, no verificadas en la informacion).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) viable en bf16 con contexto limitado o en cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con contexto ajustado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: vLLM (ejemplo oficial con `max_model_len=20000`), TGI (tag `text-generation-inference`), transformers nativo; llama.cpp/Ollama no documentados para este repo.
- Latencia y throughput: no disponibles en la informacion. El ejemplo oficial usa temperatura 0, `max_tokens=4096` y `logprobs=20`, lo que implica generacion de razonamiento completo por cada par, con coste proporcional a la longitud de la traza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT medio (nDCG@10 x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-8B-GPTOSS-10k | 8,19 B | 20.000 (inferencia) | 31,55 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B-R1-10k | 8,19 B (base Qwen3-8B) | 20.000 (inferencia) | 31,62 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B-GPTOSS-10k | 8,19 B | 20.000 (inferencia) | 26,82 | Apache 2.0 | Hugging Face |
| Eklav-Passage-4B | ~4 B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa interna muestra que la receta Eklav supera en unos 4,7 puntos de nDCG@10 a la variante std-CoT con el mismo profesor, y que el cambio de profesor (gpt-oss-120b frente a DeepSeek-R1) apenas altera el resultado.

## Limitaciones y advertencias

- Modelo especializado en reranking: no es un modelo generativo de proposito general; su uso fuera de la tarea de puntuar relevancia no esta validado.
- Riesgo de alucinacion en el razonamiento intermedio: la traza en etiquetas think puede contener afirmaciones incorrectas; el score final se basa en la probabilidad del token `true`, no en la veracidad del razonamiento.
- Rendimiento desigual por dominio: en AoPS el nDCG@10 cae a 8,68 y en Leet a 22,01, muy por debajo de dominios como Earth (44,78); no es fiable en todos los tipos de consulta.
- Idiomas: no hay documentacion sobre el comportamiento multilingue del fine-tuning.
- Coste de inferencia: genera razonamiento completo antes del veredicto, lo que incrementa latencia y tokens frente a un clasificador directo.
- Sesgos: no documentados en la informacion; al derivar de Qwen3-8B y de trazas de gpt-oss-120b, puede heredar sesgos de ambos.
- Uso comercial: permitido por Apache 2.0, pero el autor no documenta garantias ni evaluaciones de robustez en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-GPTOSS-10k
- Paper: https://arxiv.org/abs/2607.25182
- Repositorio de codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante con profesor DeepSeek-R1: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-R1-10k
- Variante std-CoT con gpt-oss-120b: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-GPTOSS-10k
- Variante recomendada con prefijo 25%: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
