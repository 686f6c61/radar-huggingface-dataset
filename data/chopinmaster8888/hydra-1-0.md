# ChopinMaster8888/Hydra-1.0

## Resumen
Hydra-1.0 es un modelo de lenguaje causal de 361,8 millones de parámetros desarrollado por ChopinMaster8888 (identificado en la model card como Matterhorn3838) y publicado en Hugging Face. Se trata de un fine-tuning de HuggingFaceTB/SmolLM2-360M sobre un subconjunto filtrado y ordenado por currículum de open-thoughts/OpenThoughts-114k, orientado a generar trazas de razonamiento encadenado (chain-of-thought) estructuradas antes de emitir una respuesta final.

El modelo emplea delimitadores de turno ChatML y tokens especiales dedicados para separar el bloque de pensamiento del bloque de solución, lo que permite extraer la respuesta final de forma programática mediante la convención `\boxed{}`. Su interés radica en que ofrece capacidades de razonamiento paso a paso en un tamaño apto para ejecución local o en dispositivos de borde, con licencia Apache 2.0 y un coste de entrenamiento muy bajo (153 pasos, aproximadamente 2 horas en 2 GPU NVIDIA T4).

La ventana de contexto operativa es de 2.048 tokens, y el modelo está entrenado únicamente en inglés. Es relevante ahora porque demuestra que el patrón de destilación de trazas CoT desde datasets abiertos como OpenThoughts puede trasladarse a modelos sub-500M con recursos mínimos, aunque con las limitaciones de capacidad factual propias de su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de SmolLM2-360M) |
| Parametros totales | 361.824.960 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor documenta fp16 y fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatible con text-generation-inference y transformers) |

## Arquitectura y entrenamiento
Hydra-1.0 es un transformer causal denso de 361,8M de parámetros construido por fine-tuning de SmolLM2-360M. El autor añadió seis tokens especiales: `<|im_start|>`, `<|im_end|>`, `<|begin_of_thought|>`, `<|end_of_thought|>`, `<|begin_of_solution|>` y `<|end_of_solution|>`, y formateó las conversaciones como pares prompt/completion en estilo ChatML. Las secuencias se filtraron al rango de 256 a 2.048 tokens para evitar truncar las soluciones finales en `\boxed{}`, y se ordenaron de menor a mayor longitud para aplicar aprendizaje por currículum. El enmascaramiento de pérdida se aplicó solo a los tokens del asistente (razonamiento y solución), de modo que los gradientes no actualizan sobre el prompt.

El conjunto de entrenamiento es un subconjunto de 3.243 ejemplos de alta señal seleccionados de 18.992 conversaciones candidatas de open-thoughts/OpenThoughts-114k. Se entrenó en precisión mixta fp16 con pesos maestros en float32, 3 épocas, batch efectivo de 64 (batch por dispositivo 1 y 32 pasos de acumulación de gradiente en 2 GPU), tasa de aprendizaje 4e-5 con scheduler coseno y 10 pasos de calentamiento, optimizador adamw_bnb_8bit y ruido NEFTune con alpha 5,0. El total fue de 153 pasos de entrenamiento, aproximadamente 2 horas en 2 GPU NVIDIA T4. El checkpoint ocupa unos 725 MB en fp16 y unos 1,45 GB en fp32. No se documenta ninguna innovación arquitectónica más allá del fine-tuning supervisado con tokens de razonamiento dedicados.

## Capacidades
- Generación de texto en inglés con razonamiento paso a paso estructurado en bloques de pensamiento y solución.
- Resolución de problemas de matemáticas de primaria y álgebra introductoria de competición mediante trazas CoT.
- Razonamiento lógico y científico de varios pasos, con respuesta final extraíble mediante `\boxed{}`.
- Seguimiento de instrucciones básico (evaluado con IFEval según la model card).
- Soporte de conversaciones multi-turno mediante delimitadores ChatML.
- Compatibilidad con text-generation-inference y transformers.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento nativo más allá de los tokens de razonamiento propios.

## Casos de uso
- Experimentación local con razonamiento CoT: el modelo cabe en una GPU de consumo y permite estudiar cómo un modelo de 360M descompone problemas en bloques de pensamiento y solución sin infraestructura de servidor.
- Tutoring de matemáticas de primaria: puede generar explicaciones paso a paso de problemas aritméticos y de álgebra introductoria, con la respuesta final aislada en `\boxed{}` para verificación automática.
- Generación de datos sintéticos de razonamiento: sirve como checkpoint base SFT para posteriores etapas de Rejection Sampling Fine-Tuning (RFT) o DPO, según indica el autor.
- Evaluación de pipelines de extracción de respuestas: su formato estructurado facilita probar parsers de `\boxed{}` y estrategias de majority voting en entornos de investigación.
- Prototipado en dispositivos de borde: con 725 MB en fp16 y una ventana de 2.048 tokens, es viable en equipos con recursos limitados para tareas de razonamiento acotadas.
- Alineamiento con dominios específicos: puede usarse como punto de partida para fine-tuning en tareas de opción múltiple (por ejemplo, razonamiento científico tipo ARC) con presupuesto de cómputo reducido.
- Docencia e investigación sobre currículum learning: el ordenamiento por longitud y el enmascaramiento de pérdida solo en el asistente lo convierten en un caso de estudio reproducible de estas técnicas.

## Benchmarks y rendimiento
La model card menciona que el modelo se evaluó con `lighteval` en GSM8K (0-shot), MATH-500 (0-shot), IFEval (0-shot), ARC-Challenge, ARC-Easy, MMLU, MMLU-Pro, HellaSwag, WinoGrande, TruthfulQA (MC), BBH, GPQA-Diamond y MuSR, con decodificación greedy (`temperature=0.0`, `max_new_tokens=1024`) para tareas generativas y scoring de verosimilitud para opción múltiple. Sin embargo, la información proporcionada se interrumpe en la sección de factores de evaluación y no incluye los resultados numéricos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16 (725 MB de pesos más caché KV y activaciones) y alrededor de 3 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entrenó en 2x NVIDIA T4, y el modelo es apto para GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU con cuantización adecuada.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el Hub) y, por el formato de pesos y la arquitectura SmolLM2, es previsible su conversión a GGUF para llama.cpp u Ollama, aunque el autor no lo documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio en el Hub: 1,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1.0 | 361,8M | 2.048 tokens | Razonamiento CoT (fine-tuning de SmolLM2-360M) | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M | 361,8M | No disponible en la información | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1.700M | No disponible en la información | Modelo base de propósito general, mayor escala | Apache 2.0 | Hugging Face |

La comparación se limita al modelo base declarado y a la variante de mayor tamaño de la misma familia; no se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellos. Frente a SmolLM2-360M, Hydra-1.0 añade tokens de razonamiento y un formato estructurado de pensamiento/solución, a costa de un entrenamiento especializado en inglés y una ventana de contexto declarada de 2.048 tokens.

## Limitaciones y advertencias
- Capacidad factual limitada: con 360M de parámetros, el recuerdo de conocimiento del mundo es reducido y puede cometer errores aritméticos o lógicos en problemas complejos de varios pasos.
- Alucinación y sobre-razonamiento: al estar entrenado para generar bloques de pensamiento extensos, puede producir pasos intermedios plausibles pero incorrectos o entrar en bucles con prompts ambiguos.
- Sesgos heredados: refleja los sesgos sociales y lingüísticos presentes en el corpus de preentrenamiento de SmolLM2-360M y en los datos de destilación de OpenThoughts-114k.
- Idioma: entrenado únicamente en inglés; no hay soporte documentado para castellano ni otros idiomas.
- Contexto: los autores declaran fuera de alcance las entradas que superen los 2.048 tokens.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor recomienda verificar las salidas matemáticas y lógicas de forma programática (extracción de `\boxed{}` o majority voting) y no desplegar el modelo sin supervisión humana en flujos críticos.
- Fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica, y tareas de recuperación de conocimiento abierto que requieran información actualizada.
- Datos de evaluación incompletos: la model card no incluye los resultados numéricos de los benchmarks mencionados, por lo que no es posible validar su rendimiento real.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ChopinMaster8888/Hydra-1.0
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- DOI asociado: https://doi.org/10.57967/hf/12297
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1910.09700
