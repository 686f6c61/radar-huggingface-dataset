# ghostinthekernel/Anything-3.5-14B-GGUF

## Resumen

Anything-3.5-14B es un ajuste fino (fine-tune) del modelo Qwen3-14B de Alibaba, publicado por el usuario ghostinthekernel en Hugging Face. Se distribuye exclusivamente en formato GGUF cuantizado en diez niveles (desde Q2_K hasta Q8_0), pensado para su uso con llama.cpp y Ollama. El autor lo describe como un asistente "uncensored" y "abliterated" (es decir, con los mecanismos de rechazo atenuados mediante técnicas tipo "heretic"), orientado a uso general, razonamiento y programación.

El modelo se presenta como el resultado de un entrenamiento sobre 40.000 muestras "armonizadas de estilo y anti-slop" extraídas de 14 fuentes distintas, entre ellas Llama-Nemotron, OpenR1-Math-220k, Tulu-3, OpenCodeInstruct, Magpie-Reasoning-V2, PubMedQA, UltraChat-200k, Glaive SQL/Code, Hermes Function Calling y Dolphin-R1. Esta mezcla busca cubrir razonamiento matemático, código, ciencia, medicina, SQL, function calling y conversación general en un único checkpoint.

La relevancia del modelo es limitada y debe contextualizarse: se trata de una publicación sin descargas ni interacciones en el momento de redactar esta ficha, sin licencia declarada, sin idiomas especificados y sin benchmarks publicados. Su interés principal es práctico para quien quiera un Qwen3-14B con los filtros de seguridad reducidos y con contextos por defecto amplios configurados en las plantillas de Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B; densa, no MoE) |
| Parametros totales | 14B (aproximado, segun el modelo base Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262144 tokens segun el nivel de cuantizacion (configuracion por defecto en Ollama: 16384 en Q2_K/IQ3_XS, 32768 en Q3_K_S/Q3_K_M, 65536 en IQ4_XS/Q4_K_S, 131072 en Q4_K_M/Q5_K_M, 262144 en Q6_K/Q8_0) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer decoder-only denso con atención de tipo estándar (Qwen3 incorpora mecanismos de atención eficiente en su familia, pero la model card no detalla variaciones respecto al base). El autor no documenta cambios arquitectónicos propios: el trabajo consiste en un ajuste fino supervisado sobre el checkpoint `unsloth/Qwen3-14B`, que a su vez es una versión optimizada para fine-tuning del Qwen3-14B original.

El entrenamiento se realizó sobre 40.000 muestras descritas como "style-harmonized, anti-slop", procedentes de 14 fuentes: NVIDIA Llama-Nemotron, AM-Thinking-v1, OpenR1-Math-220k, FineTome-100k, Tulu-3, OpenCodeInstruct, OpenScienceReasoning-2, Magpie-Reasoning-V2, PubMedQA/Medical, UltraChat-200k, Sam Paech AntiSlop/OpenHermes, Glaive SQL/Code, Hermes Function Calling y Dolphin-R1. No se especifican hiperparámetros, número de épocas, método de alineación (RLHF/DPO) ni detalles sobre el proceso de "abliteration" o "heretic" aplicado. La model card tampoco indica si se preservan las etiquetas think de Qwen3 para el modo de razonamiento.

## Capacidades

- Generación de texto general y conversación multi-turno.
- Razonamiento explícito (la model card lo etiqueta como "reasoning"; no se detalla si conserva las etiquetas think de Qwen3).
- Programación y generación de código (fuentes OpenCodeInstruct y Glaive SQL/Code).
- Matemáticas y razonamiento científico (OpenR1-Math-220k, OpenScienceReasoning-2).
- Consultas SQL y tareas de bases de datos (Glaive SQL/Code).
- Function calling / tool calling (Hermes Function Calling).
- Dominio médico y biomédico (PubMedQA/Medical).
- Modo "uncensored": los mecanismos de rechazo están atenuados por diseño, lo que permite respuestas a peticiones que el modelo base rechazaría.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Visión, audio u otras modalidades: no disponible (no se mencionan).

## Casos de uso

- Asistente técnico de programación en local: el modelo puede generar y explicar código en múltiples lenguajes, integrarse en editores mediante llama.cpp u Ollama y aprovechar contextos de hasta 131072 tokens en Q4_K_M para analizar repositorios completos.
- Generación y revisión de SQL: gracias al entrenamiento con Glaive SQL/Code, es adecuado para traducir lenguaje natural a consultas SQL, explicar esquemas y depurar queries en herramientas de BI o pipelines ETL.
- Razonamiento matemático y científico asistido: útil para resolver problemas paso a paso, verificar demostraciones o apoyar tareas de investigación preliminar, con la cautela de que no hay benchmarks que validen su precisión.
- Function calling en agentes locales: el entrenamiento con Hermes Function Calling permite definir herramientas y orquestar flujos multi-paso en entornos de automatización domésticos o de prototipado, sin depender de APIs en la nube.
- Procesamiento de documentación médica o biomédica: para resumir artículos, extraer entidades o responder preguntas sobre literatura, siempre con supervisión humana y sin uso clínico directo.
- Despliegue en hardware de consumo: con cuantizaciones de 5,5 a 9 GB (Q2_K a Q4_K_M) cabe en GPUs de 8-12 GB de VRAM, lo que lo hace viable para estaciones de trabajo modestas y portátiles con GPU dedicada.
- Experimentación con modelos sin filtros: para investigadores que estudian comportamiento de modelos abliterated, análisis de sesgos o evaluación de robustez frente a prompts adversariales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~5,5 GB.
  - IQ3_XS: ~6,1 GB.
  - Q3_K_S: ~6,6 GB.
  - Q3_K_M: ~7,3 GB.
  - IQ4_XS: ~8,1 GB.
  - Q4_K_S: ~8,5 GB.
  - Q4_K_M: ~9,0 GB.
  - Q5_K_M: ~10,5 GB.
  - Q6_K: ~12,1 GB.
  - Q8_0: ~15,7 GB.
- Añadir entre 1 y 4 GB adicionales de VRAM según la longitud de contexto configurada (la KV cache crece linealmente con el contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 para despliegues concurrentes o contextos muy largos.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB y hasta Q8_0 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama (tags `iamherebefore/anything-3.5:14b-*`), LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este caso, por lo que requerirían convertir a safetensors.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Anything-3.5-14B (este) | 14B | Hasta 262144 (segun quant) | GGUF | no disponible | Fine-tune uncensored de Qwen3-14B, sin benchmarks |
| Qwen3-14B (base) | 14B | 32768 nativo (extensible) | safetensors, GGUF | Apache 2.0 | Modelo original de Alibaba, con benchmarks publicados y filtros de seguridad |
| Dolphin 2.9 Llama 3.1 8B | 8B | 131072 | safetensors, GGUF | Llama 3.1 Community | Alternativa uncensored mas pequena, ampliamente usada |
| Hermes 3 Llama 3.1 8B | 8B | 131072 | safetensors, GGUF | Llama 3.1 Community | Enfocado en function calling y agentes, con filtros reducidos |

La comparación directa con el Qwen3-14B original es la más relevante: este fine-tune hereda sus capacidades pero introduce modificaciones de seguridad y estilo cuyos efectos cuantitativos no están documentados. Frente a alternativas uncensored de 8B, ofrece el doble de parámetros a costa de mayor VRAM.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el fine-tune preserve o mejore el rendimiento del Qwen3-14B original en MMLU, HumanEval, GSM8K u otras pruebas.
- Modelo "uncensored" y "abliterated": los filtros de seguridad están deliberadamente atenuados, lo que aumenta el riesgo de generar contenido dañino, ilegal o inexacto. No es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación: el ajuste sobre mezclas heterogéneas de datasets y la reducción de rechazos pueden incrementar la confianza en respuestas incorrectas, especialmente en dominios médicos o científicos.
- Licencia no declarada: no se especifica la licencia del modelo, lo que impide determinar si el uso comercial está permitido. El modelo base Qwen3-14B es Apache 2.0, pero el fine-tune no hereda automáticamente esa licencia sin declaración explícita del autor.
- Idiomas no declarados: se desconoce el soporte multilingüe real; probablemente herede el de Qwen3 (fuerte en inglés y chino), pero no está verificado.
- Publicación sin tracción: cero descargas y cero likes en el momento de la ficha, sin comunidad que valide su calidad ni su estabilidad.
- Formato exclusivamente GGUF: no se ofrecen pesos en safetensors, lo que limita el uso con frameworks de entrenamiento o serving de alto rendimiento (vLLM, TGI) sin conversión previa.
- Contexto máximo declarado por cuantización: los 262144 tokens de Q6_K/Q8_0 son teóricos; en la práctica la calidad decae en contextos muy largos y la VRAM necesaria para la KV cache puede exceder la disponible.
- Sin información sobre el proceso de entrenamiento (hiperparámetros, método de alineación, evaluación): imposible reproducir o auditar el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/ghostinthekernel/Anything-3.5-14B-GGUF
- Modelo base (unsloth/Qwen3-14B): https://huggingface.co/unsloth/Qwen3-14B
- Qwen3-14B original: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
