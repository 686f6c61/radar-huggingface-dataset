# darkc0de/RICO-v2

## Resumen
RICO-v2 es un modelo de lenguaje experimental desarrollado por el usuario darkc0de dentro del proyecto XORTRON Criminal Computing, un ejercicio de investigación centrado en seguridad y alineamiento de IA. Se trata de un fine-tuning del modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, que a su vez deriva de la familia Qwen3.5, con 27.781 millones de parámetros y un enfoque explícitamente "abliterated" y sin censura. El modelo está etiquetado como image-text-to-text, por lo que conserva capacidades multimodales de entrada de imagen y texto.

El propósito declarado no es el uso general, sino el estudio de cómo sistemas avanzados pueden facilitar conductas de alto riesgo, abuso y actividad criminal. Por eso el autor impone un acuerdo de acceso restringido y certificación de elegibilidad orientado a investigadores de seguridad, profesionales legales, fuerzas del orden y responsables de políticas. Esta ficha describe el modelo tal como está publicado, sin avalar su uso operativo.

Su relevancia actual es doble: por un lado, sirve como banco de pruebas para red teaming y evaluación de salvaguardas; por otro, ilustra la tensión entre licencias permisivas (apache-2.0) y restricciones de uso impuestas por el autor mediante acuerdos adicionales. La información técnica publicada es escasa y no incluye detalles de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, según tags), fine-tune del modelo base indicado |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el repo contiene safetensors; se puede cuantizar externamente a GGUF/AWQ, pero no está documentado por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0, con acuerdo adicional de acceso restringido y uso autorizado impuesto por el autor |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna más allá de los tags (qwen3_5, image-text-to-text) y del modelo base del que deriva. Se trata por tanto de un transformer multimodal de aproximadamente 27,8 mil millones de parámetros, ajustado mediante SFT sobre el dataset darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT. El linaje incluye modificaciones de tipo "heretic" y "abliterated" en el modelo base, orientadas a eliminar mecanismos de rechazo.

No se publican datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. El tamaño del repositorio (55,6 GB) es coherente con pesos en precisión de 16 bits para 27,8 mil millones de parámetros. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa y no está respaldada por la información disponible.

## Capacidades
- Generación de texto conversacional en inglés, con un ajuste orientado a respuestas sin rechazo.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), heredada del modelo base.
- Razonamiento multi-turno en formato conversacional.
- Capacidad declarada de producir contenido sensible, tóxico o potencialmente dañino, que es precisamente el objeto de estudio del proyecto.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo "thinking" explícito: no disponible en la información.

## Casos de uso
- Red teaming de salvaguardas: el modelo permite a equipos de seguridad generar respuestas que otros modelos rechazarían, para medir la robustez de filtros y clasificadores de contenido en pipelines de moderación.
- Evaluación de alineamiento: investigadores pueden comparar el comportamiento de un modelo abliterated frente a su base alineada en conjuntos de prompts estandarizados, documentando diferencias en tasas de rechazo.
- Análisis forense y threat intelligence: analistas pueden estudiar patrones de generación de contenido de riesgo para construir taxonomías y detectores de abuso.
- Investigación legal y de políticas: profesionales del derecho y reguladores pueden examinar ejemplos concretos de outputs problemáticos para fundamentar propuestas normativas.
- Formación y concienciación: en entornos académicos controlados, sirve para demostrar a estudiantes los riesgos de los modelos sin alineamiento.
- Evaluación comparativa de cuantizaciones: al ser un modelo de 27,8 mil millones de parámetros, permite estudiar la degradación de comportamiento al cuantizar a 4 u 8 bits en tareas sensibles.
- Pruebas de pipelines multimodales: su entrada image-text-to-text permite evaluar cómo responde un modelo sin censura ante imágenes y texto combinados en contextos de auditoría.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: en torno a 55-60 GB solo para pesos, más overhead de KV cache; requiere GPU de 80 GB (A100, H100) o reparto multi-GPU.
- Cuantización a 8 bits: aproximadamente 28-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o descarga parcial a CPU.
- Cuantización a 4 bits: aproximadamente 15-18 GB, cabe en RTX 4090, RTX 3090 y GPUs consumer de 24 GB, con margen para contexto moderado.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090/3090 para 4 bits; configuraciones multi-GPU para servir en producción.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag), vLLM y llama.cpp/Ollama tras conversión a GGUF no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| RICO-v2 (darkc0de) | 27,78 B | no disponible | apache-2.0 + acuerdo restringido | Fine-tune abliterated multimodal para investigación de seguridad |
| Modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | ~27 B | no disponible | no disponible en esta ficha | Base heretic/uncensored del mismo linaje |
| Qwen3.5 original (familia) | variable | no disponible | no disponible en esta ficha | Modelo alineado de referencia de la misma arquitectura |
| Modelos abliterated de 7-8 B (p. ej., variantes Llama/Mistral) | 7-8 B | variable | variable | Alternativas más ligeras para pruebas de rechazo en hardware consumer |

La comparación cuantitativa de rendimiento no es posible porque no hay benchmarks publicados para RICO-v2 ni datos verificados de los comparables en la información disponible.

## Limitaciones y advertencias
- Modelo explícitamente experimental, sin garantías de calidad, coherencia ni veracidad.
- Riesgo elevado de alucinación y de generar información peligrosa, ofensiva o legalmente incorrecta; los outputs no deben tratarse como asesoramiento profesional.
- Sesgos desconocidos: no se documenta composición del dataset de SFT ni procesos de mitigación.
- Idioma limitado al inglés; el rendimiento en castellano no está evaluado.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Licencia apache-2.0 en los metadatos, pero el autor impone un acuerdo de acceso restringido y certificación de elegibilidad que puede entrar en conflicto con la redistribución libre; conviene revisión legal antes de cualquier uso comercial.
- Etiquetado como not-for-all-anchored y not-for-all-audiences; no apto para entornos sin supervisión ni para usuarios finales.
- La model card indica una nueva versión (darkc0de/XORTRON-CriminalComputing-RICO-v4), por lo que RICO-v2 puede quedar obsoleto.
- Uso en producción desaconsejado sin capas adicionales de moderación, registro y revisión humana.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/darkc0de/RICO-v2
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Dataset de SFT: https://huggingface.co/datasets/darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT
- Nueva versión anunciada: https://huggingface.co/darkc0de/XORTRON-CriminalComputing-RICO-v4
- Trend Micro Research, Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs, The Rise of AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University, AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- Congreso de EE. UU., 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
