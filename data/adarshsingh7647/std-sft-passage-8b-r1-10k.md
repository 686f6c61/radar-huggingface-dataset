# AdarshSingh7647/Std-SFT-Passage-8B-R1-10k

## Resumen

Std-SFT-Passage-8B-R1-10k es un modelo de reranking de pasajes (pointwise reranker) construido sobre Qwen3-8B mediante ajuste fino supervisado con cadenas de razonamiento (std-CoT) destiladas de DeepSeek-R1. Lo desarrolla AdarshSingh7647 y forma parte del ecosistema de investigación EKLAV ("Elicited Key CoT Learning via Answer-Only Supervision"), presentado en el artículo arXiv:2607.25182. El modelo resuelve una tarea concreta: dada una consulta y un pasaje, generar un razonamiento interno y emitir un veredicto booleano (`true`/`false`) cuya probabilidad en el último token sirve como puntuación de relevancia.

La relevancia de este checkpoint es metodológica: actúa como línea base estándar (std-CoT) frente a la variante Eklav del mismo tamaño y mismo profesor, lo que permite aislar el efecto de la receta de supervisión en el rendimiento de reranking. Se entrenó sobre 10.000 filas con trazas de razonamiento de DeepSeek-R1, con LoRA de rango 32 sobre todas las capas lineales y cutoff de 2.500 tokens.

Arquitectura transformer densa de 8.190.735.360 parámetros (heredada de Qwen3-8B), pesos en safetensors, licencia Apache 2.0 y soporte nativo en transformers y vLLM. No es un modelo conversacional de propósito general: su uso previsto es el reranking dentro de pipelines de recuperación de información, evaluado sobre el benchmark BRIGHT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso configura `max_model_len=20000`; el contexto nativo de Qwen3-8B no se especifica) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB, modelo fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso decoder-only, y se ajusta mediante LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4 (cosine, 5% warmup), batch efectivo de 128, precisión bf16 y dos épocas. El cutoff de entrenamiento es de 2.500 tokens. Los pesos LoRA se fusionan en el checkpoint publicado.

La receta de datos es "std-CoT": supervisión de cadena de pensamiento estándar sobre 10.000 filas de entrenamiento cuyas trazas de razonamiento provienen de DeepSeek-R1 como profesor. El modelo aprende a escribir su razonamiento dentro de etiquetas think y a concluir con `true` o `false`. En inferencia no se utiliza el contexto del profesor; la puntuación de relevancia se obtiene de la probabilidad del token `true` en la posición final. Este checkpoint es la línea base frente a Eklav-Passage-8B-R1-10k, que aplica la receta Eklav (supervisión solo sobre la respuesta) con el mismo profesor y el mismo volumen de datos.

## Capacidades

- Reranking pointwise de pasajes: emite un veredicto booleano de relevancia por par consulta-pasaje.
- Razonamiento explícito en etiquetas think antes del veredicto, heredado del profesor DeepSeek-R1.
- Puntuación calibrada por probabilidad: la relevancia se extrae del logprob del token `true` en el último paso, lo que permite ordenar pasajes.
- Soporte de plantilla de chat de Qwen3 con `enable_thinking=True`.
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del repo.
- Capacidades conversacionales y de generación de texto heredadas de Qwen3-8B (no evaluadas ni promocionadas para esta variante).
- Capacidades multilingües: no disponibles como dato declarado.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial (BM25 o embeddings), el modelo reordena los candidatos puntuando cada par consulta-pasaje con la probabilidad de `true`, mejorando la precisión del contexto entregado al generador.
- Búsqueda científica y técnica multi-dominio: el entrenamiento y evaluación sobre BRIGHT (biología, economía, robótica, matemáticas, etc.) lo hace adecuado para dominios especializados donde los rerankers genéricos rinden peor.
- Filtrado de candidatos en motores de búsqueda internos: dado su formato booleano con razonamiento, permite auditar por qué un pasaje se considera relevante, útil en entornos con requisitos de explicabilidad.
- Evaluación comparativa de recetas de supervisión: sirve como línea base std-CoT para investigar el efecto de la destilación de CoT en reranking, junto con las variantes Eklav del mismo tamaño.
- Reranking de tablas y contenido estructurado: la colección incluye variantes específicas (Eklav-Table-8B, Std-SFT-Table-8B) que comparten receta, lo que facilita cubrir distintos formatos documentales.
- Construcción de conjuntos de datos de relevancia: las puntuaciones continuas permiten generar etiquetas débiles o pseudo-etiquetas para entrenar recuperadores más ligeros.
- Despliegue en infraestructura propia: al ser Apache 2.0 y funcionar en vLLM, puede integrarse en servicios de búsqueda sin dependencias de API externas.

## Benchmarks y rendimiento

Resultados publicados en la model card (BRIGHT, nDCG@10 ×100):

| Métrica | Valor |
|---|---|
| BRIGHT media (12 dominios) | 27,90 |
| Modelo emparejado Eklav-Passage-8B-R1-10k | 31,62 |

Desglose por dominio (nDCG@10 ×100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41,30 | 39,96 | 24,89 | 32,75 | 19,57 | 27,15 | 29,16 | 14,17 | 34,56 | 8,94 | 23,86 | 38,49 | 27,90 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de KV cache; en la práctica se recomienda 24 GB o más para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) viable en bf16 con contextos moderados.
- Consumer GPU: cabe en RTX 4090 y, con cuantización a 8 bits o 4 bits (no publicada en el repo, habría que generarla), en GPUs de 12-16 GB.
- Despliegue: vLLM es la opción documentada en la model card (`max_model_len=20000`); también es compatible con text-generation-inference según los tags. llama.cpp/Ollama requerirían conversión a GGUF no incluida.
- Latencia y throughput: no disponibles. El modo thinking con hasta 4.096 tokens de generación por par implica coste de inferencia considerable en reranking a gran escala.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BRIGHT (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Std-SFT-Passage-8B-R1-10k (este) | 8,19 B | no disponible | 27,90 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B-R1-10k | 8,19 B (base Qwen3-8B) | no disponible | 31,62 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19 B (base Qwen3-8B) | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |
| Eklav-Passage-4B | ~4 B (base Qwen3-4B) | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |

Las variantes de 9B, 14B, 32B y 0,6B de la misma colección no incluyen sus puntuaciones en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un reranker especializado, no un asistente general: usarlo para generación libre o diálogo no es su propósito y su calidad en esas tareas no está evaluada.
- El modo thinking genera hasta 4.096 tokens por par consulta-pasaje, lo que encarece el reranking a escala; para latencia baja conviene limitar tokens o considerar variantes sin CoT.
- Rendimiento desigual por dominio: AoPS (8,94) y Leet (14,17) quedan muy por debajo de Bio (41,30), lo que indica debilidad en dominios de código y matemáticas competitivas.
- Riesgo de alucinación en el razonamiento interno: la traza CoT puede contener afirmaciones no verificadas, aunque la salida final sea booleana.
- Sesgos: no documentados en la model card; hereda los del modelo base Qwen3-8B y del profesor DeepSeek-R1.
- Idiomas soportados no declarados; la evaluación se limita a BRIGHT en inglés.
- Sin cuantizaciones oficiales publicadas: el despliegue en hardware limitado requiere conversión propia y validación de la calibración de logprobs.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado, sin reportes de terceros.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y de los datos derivados de DeepSeek-R1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-R1-10k
- Artículo: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante emparejada Eklav: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-R1-10k
- Variante std-CoT con profesor gpt-oss-120b: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-GPTOSS-10k
- Variante Eklav con profesor gpt-oss-120b: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-GPTOSS-10k
- Reranking de tablas: https://huggingface.co/AdarshSingh7647/Std-SFT-Table-8B
