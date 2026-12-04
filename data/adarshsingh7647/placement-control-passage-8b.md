# AdarshSingh7647/Placement-Control-Passage-8B

## Resumen

Placement-Control-Passage-8B es un modelo de reranking de pasajes (pointwise reranker) desarrollado por AdarshSingh7647, obtenido mediante ajuste fino supervisado del modelo base Qwen/Qwen3-8B. Forma parte de la familia de modelos EKLAV presentada en el articulo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182), y constituye una ablacion de control de posicionamiento dentro de dicha familia: utiliza exactamente el mismo texto de prefiltrado que el modelo Eklav-Passage-8B, pero lo coloca en la respuesta generada en lugar de en el prompt de entrada.

El modelo resuelve una tarea concreta: dado un par consulta-pasaje, determinar si el pasaje es relevante para la consulta. Para ello genera un razonamiento interno delimitado por etiquetas think y termina emitiendo el token "true" o "false", de modo que la puntuacion de relevancia se obtiene como la probabilidad del token "true" en la ultima posicion. Esta formulacion permite integrarlo como reranker en pipelines de recuperacion de informacion sin necesidad de una cabeza de clasificacion adicional.

Su relevancia es fundamentalmente metodologica: sirve para aislar el efecto de la posicion del prefiltrado (prompt frente a respuesta) en el rendimiento del reranker, mostrando que dicha ubicacion no es el factor activo del metodo EKLAV. Con 8.190.735.360 parametros y licencia Apache 2.0, es un modelo de investigacion orientado a reproducir y auditar los resultados del paper, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de uso configura max_model_len=20000) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado, merged) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.190 millones de parametros, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, tasa de aprendizaje 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precision bf16, dos epocas y un corte de 2.500 tokens. El repositorio contiene el modelo fusionado (LoRA mergeada sobre los pesos base), listo para inferencia con transformers o vLLM.

La innovacion metodologica del trabajo EKLAV consiste en el aprendizaje de cadenas de razonamiento elicitadas mediante supervision solo sobre la respuesta (answer-only supervision). En esta ablacion concreta de control de posicionamiento, el mismo prefiltrado del 50% que usa Eklav-Passage-8B se inserta en la respuesta en lugar del prompt, sin aplicar perdida sobre dicho prefiltrado, seguido del veredicto final. El ajuste es supervisado (SFT), sin que la informacion disponible mencione fases de RLHF o DPO. En inferencia no se utiliza el contexto del profesor.

## Capacidades

- Reranking pointwise de pasajes: emite un juicio binario de relevancia (true/false) para un par consulta-pasaje.
- Razonamiento interno: genera su cadena de razonamiento dentro de etiquetas think antes del veredicto, lo que permite inspeccionar el proceso de decision.
- Puntuacion calibrada: la relevancia se extrae como probabilidad del token true en la ultima posicion, apta para ordenar candidatos.
- Soporte de chat template de Qwen3 con modo thinking activable (enable_thinking=True).
- Compatibilidad con text-generation-inference y con endpoints compatibles segun los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan tool calling, function calling, vision, audio ni comportamiento agentico multi-paso.

## Casos de uso

- Reranking en pipelines de busqueda (RAG): tras una recuperacion inicial por BM25 o embeddings, el modelo reordena los pasajes candidatos calculando la probabilidad de true para cada par consulta-pasaje, mejorando la precision del contexto entregado al generador.
- Filtrado de contexto en asistentes documentales: dado un corpus de articulos o manuales, descarta pasajes irrelevantes antes de construir el prompt final, reduciendo tokens y ruido.
- Evaluacion de calidad de recuperacion: integrado en un banco de pruebas para medir nDCG@10 sobre dominios como bio, earth science o economia usando el benchmark BRIGHT.
- Investigacion sobre metodos de entrenamiento: sirve como condicion de control en experimentos que comparan la ubicacion del prefiltrado (prompt frente a respuesta) en tecnicas de elicitacion de razonamiento.
- Busqueda cientifica especializada: los resultados por dominio del paper (por ejemplo, 51,91 en Earth y 50,32 en Bio) sugieren utilidad en recuperacion de literatura tecnica donde el vocabulario es denso.
- Reproducibilidad de resultados academicos: permite replicar la Tabla 13 del paper con el mismo checkpoint publicado y verificar la diferencia de 0,62 puntos frente a Eklav-Passage-8B.

## Benchmarks y rendimiento

Resultados publicados en la model card (paper, Tabla 13), sobre BRIGHT con nDCG@10 multiplicado por 100:

| Metrica | Placement-Control-Passage-8B | Eklav-Passage-8B (par) |
|---|---|---|
| BRIGHT media nDCG@10 x100 (12 dominios) | 34,86 | 34,24 |
| nDCG@10 | 34,86 | 34,24 |
| P@5 | 19,69 | 19,73 |
| P@10 | 13,88 | 13,91 |
| R@5 | 31,32 | 30,69 |
| R@10 | 38,13 | 37,61 |

Desglose por dominio BRIGHT (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 50,32 | 51,91 | 30,70 | 43,07 | 26,24 | 33,71 | 37,74 | 28,18 | 35,21 | 9,49 | 28,42 | 43,34 | 34,86 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB para contextos moderados.
- GPU profesionales: A100 40/80 GB, H100, L40S o A10G permiten servir el modelo con vLLM y contextos largos.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado; una RTX 3090 (24 GB) es viable con contextos cortos. En GPUs de 16 GB seria necesaria cuantizacion, no publicada en el repositorio.
- Despliegue: el ejemplo oficial usa vLLM con max_model_len=20000 y SamplingParams con temperature=0, max_tokens=4096 y logprobs=20. Tambien es compatible con transformers y text-generation-inference segun los tags; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La generacion de razonamiento antes del veredicto implica coste adicional por par evaluado frente a un clasificador directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT nDCG@10 x100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Placement-Control-Passage-8B | 8,19 B | no disponible | 34,86 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8,19 B (Qwen3-8B) | no disponible | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19 B (Qwen3-8B) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Eklav-Passage-14B | 14 B (Qwen3-14B) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia EKLAV, ya que la informacion proporcionada no incluye resultados de rerankers externos (por ejemplo, modelos de la familia BGE o Cohere Rerank) sobre BRIGHT.

## Limitaciones y advertencias

- Modelo de investigacion: es una ablacion de control disenada para aislar el efecto de la posicion del prefiltrado, no un reranker optimizado para produccion. El modelo recomendado por el autor dentro de la familia es Eklav-Passage-8B-Hint25.
- Rendimiento desigual por dominio: el nDCG@10 cae a 9,49 en AoPS y 26,24 en Rob, frente a mas de 50 en Earth y Bio; no es adecuado como reranker universal sin validacion por dominio.
- Riesgo de alucinacion en el razonamiento: la cadena interna puede contener afirmaciones no verificadas; solo el veredicto final debe usarse como senal.
- Coste de inferencia: requiere generar hasta 4.096 tokens de razonamiento por par, lo que encarece el reranking a gran escala frente a clasificadores cross-encoder ligeros.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta validado en la informacion disponible.
- Dependencia de la plantilla de chat de Qwen3 y del modo thinking; un uso incorrecto del template altera la distribucion del token final.
- Sin datos publicados de sesgos, robustez adversarial ni evaluacion de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en dominios ajenos a BRIGHT desaconseja su despliegue directo sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Placement-Control-Passage-8B
- Paper EKLAV (arXiv): https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo par Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Variante recomendada Eklav-Passage-8B-Hint25: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Std-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Naive-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Naive-SFT-Passage-8B
