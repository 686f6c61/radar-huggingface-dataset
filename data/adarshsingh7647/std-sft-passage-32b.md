# AdarshSingh7647/Std-SFT-Passage-32B

## Resumen

Std-SFT-Passage-32B es un modelo de reranking de pasajes (pointwise) construido a partir de Qwen3-32B mediante ajuste fino supervisado con destilación de traza completa, técnica que los autores denominan std-CoT (standard chain-of-thought). Lo desarrolla AdarshSingh7647 como parte del trabajo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182), y este repositorio contiene la versión fusionada tras el entrenamiento con LoRA. Su función no es la generación libre de texto, sino puntuar la relevancia de un pasaje respecto a una consulta: el modelo razona dentro de etiquetas think y emite `true` o `false`, y la puntuación de relevancia es la probabilidad del token `true` en la posición final.

El modelo es relevante porque sirve como línea base (baseline) frente a su pareja Eklav-Passage-32B dentro de la misma colección, lo que permite aislar el efecto de la receta de destilación EKLAV frente al ajuste fino supervisado estándar. Con 32.762.123.264 parámetros y un contexto de inferencia recomendado de 20.000 tokens, está pensado para tareas de recuperación de información en dominios científicos y técnicos evaluadas sobre el benchmark BRIGHT.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; no hay información adicional publicada sobre composición del dataset, idiomas o detalles de entrenamiento más allá de los hiperparámetros de LoRA indicados por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-32B), ajuste fino con LoRA fusionado |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.000 tokens en la configuración de inferencia del ejemplo; contexto nativo de Qwen3-32B no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con text-generation-inference y endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer decoder-only, y se ajusta mediante LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4 (cosine, 5 % warmup), batch efectivo de 128, precisión bf16, dos épocas y un corte de 2.500 tokens. El repositorio contiene el modelo fusionado (merged), no los adaptadores. La receta de entrenamiento es común a todos los modelos de pasajes de la colección, de modo que las diferencias de rendimiento entre Std-SFT y Eklav se atribuyen a la estrategia de supervisión y no a los hiperparámetros.

La innovación metodológica del trabajo es EKLAV (Elicited Key CoT Learning via Answer-Only Supervision), que entrena con supervisión solo en la respuesta pero destilando la traza completa de razonamiento de un profesor. En este modelo concreto, la variante std-CoT, el modelo aprende a generar su propio razonamiento dentro de etiquetas think antes de emitir la decisión binaria de relevancia. En inferencia no se utiliza el contexto del profesor; el modelo razona de forma autónoma. La puntuación final se obtiene de la probabilidad del token `true` en el último paso de generación.

## Capacidades

- Reranking pointwise de pasajes: evalúa si un pasaje es relevante para una consulta y devuelve una decisión binaria con razonamiento previo.
- Razonamiento explícito en cadena: genera trazas de pensamiento dentro de etiquetas think antes de la respuesta final.
- Puntuación probabilística: la probabilidad del token `true` en el último paso sirve como score continuo de relevancia, útil para ordenar pasajes.
- Soporte de conversación multi-turno vía plantilla de chat de Qwen3 (`apply_chat_template`).
- Modo thinking activable mediante `enable_thinking=True` en la plantilla de chat.
- Compatibilidad con vLLM y text-generation-inference, incluyendo acceso a logprobs para extraer la probabilidad del token de decisión.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Reranking en pipelines de recuperación aumentada (RAG): tras una primera fase de recuperación por embeddings, el modelo reordena los candidatos puntuando cada par consulta-pasaje con la probabilidad de `true`, mejorando la precisión del contexto que se entrega al generador. Su ventana de 20.000 tokens permite incluir pasajes largos.
- Búsqueda científica y técnica en dominios especializados: el benchmark BRIGHT está compuesto por dominios como biología, economía, robótica, StackOverflow o matemáticas, donde el modelo muestra un rendimiento diferencial (48,8 en Bio frente a 10,2 en AoPS); es adecuado para desplegar rerankers específicos por dominio.
- Filtrado de resultados en motores de búsqueda internos: puntuar pares consulta-documento para descartar resultados irrelevantes antes de presentarlos al usuario, usando el score continuo para umbralizar.
- Evaluación de calidad de respuestas en sistemas de QA: dado un par pregunta-respuesta candidata, el modelo puede adaptarse (con el formato adecuado) para juzgar relevancia, si bien su entrenamiento específico es de pasajes.
- Construcción de datasets de entrenamiento para rerankers: el modelo puede emplearse como anotador para generar etiquetas de relevancia con razonamiento, aprovechando la traza de pensamiento para auditar decisiones.
- Investigación en destilación de cadenas de pensamiento: sirve como baseline std-CoT frente a Eklav-Passage-32B para estudiar el impacto de la receta de supervisión en tareas de reranking.
- Despliegue en infraestructura con vLLM: el ejemplo de la model card usa vLLM con `max_model_len=20000` y `logprobs=20`, lo que permite integrarlo en servicios de inferencia de alto throughput con muestreo determinista (temperature 0).

## Benchmarks y rendimiento

Resultados publicados en la model card (BRIGHT, nDCG@10 ×100):

| Métrica | Valor |
|---|---|
| BRIGHT promedio (12 dominios) | 31,8 |
| Modelo pareja Eklav-Passage-32B | 34,8 |

Desglose por dominio BRIGHT (nDCG@10 ×100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48,8 | 42,4 | 26,5 | 37,1 | 25,2 | 32,2 | 35,4 | 19,1 | 38,4 | 10,2 | 25,0 | 41,9 | 31,8 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este modelo; su evaluación se limita a la tarea de reranking sobre BRIGHT.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 65 GB solo para pesos (32,76 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; en configuraciones multi-GPU, dos A100 40 GB o dos RTX 4090 24 GB con tensor parallelism.
- Cabe en GPU de consumo: no en una sola unidad con bf16; sería necesario cuantizar (no se publican cuantizaciones oficiales en el repo) o usar descarga en CPU con llama.cpp/GGUF si se generan conversiones externas.
- Opciones de despliegue: vLLM (usado en el ejemplo oficial con `max_model_len=20000`), text-generation-inference (el repo está marcado como compatible con TGI y endpoints), transformers con `apply_chat_template`.
- Latencia y throughput: no disponibles en la información proporcionada. El modo thinking implica generar hasta 4.096 tokens por par consulta-pasaje, lo que incrementa notablemente el coste frente a un cross-encoder clásico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BRIGHT avg (nDCG@10 ×100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Std-SFT-Passage-32B | 32,76 B | 20.000 (inferencia) | 31,8 | apache-2.0 | Hugging Face |
| Eklav-Passage-32B | 32,76 B (base Qwen3-32B) | no disponible | 34,8 | apache-2.0 | Hugging Face |
| Std-SFT-Passage-14B | no disponible | no disponible | no disponible en la información proporcionada | apache-2.0 | Hugging Face |
| Eklav-Passage-14B | no disponible | no disponible | no disponible en la información proporcionada | apache-2.0 | Hugging Face |

La comparación principal es interna a la colección: Eklav-Passage-32B supera a este modelo en 3,0 puntos de media en BRIGHT, lo que cuantifica la ganancia de la receta EKLAV frente al ajuste fino supervisado estándar. No se dispone en la información proporcionada de comparaciones con rerankers externos (por ejemplo, modelos tipo BGE reranker o Cohere Rerank) ni de sus métricas en BRIGHT.

## Limitaciones y advertencias

- El modelo es un reranker pointwise especializado; no debe usarse como modelo de propósito general pese a estar etiquetado como text-generation.
- Rendimiento muy desigual por dominio: 10,2 en AoPS frente a 48,8 en Bio, lo que desaconseja su uso sin validación específica en dominios matemáticos o de razonamiento formal.
- El modo thinking genera hasta 4.096 tokens por evaluación, con el consiguiente coste computacional y de latencia en producción a gran escala.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni evaluación multilingüe; el soporte de idiomas distintos del inglés es desconocido.
- Riesgo de alucinación en la traza de razonamiento: el modelo puede producir justificaciones plausibles pero incorrectas antes de la decisión binaria; la puntuación debe tratarse como señal probabilística, no como veredicto definitivo.
- Licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de la licencia del modelo base Qwen3-32B y del benchmark BRIGHT si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria independiente.
- El identificador arXiv:2607.25182 y la fecha de creación (2026-12-03) no han podido contrastarse con fuentes externas en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-32B
- Modelo pareja Eklav-Passage-32B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Paper: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Colección de modelos de pasajes (4B, 8B, 9B, 14B, 0.6B y ablaciones): enlaces listados en la model card bajo https://huggingface.co/AdarshSingh7647
