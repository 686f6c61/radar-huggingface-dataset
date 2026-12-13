# ConnorYU/Qwen3.5-9B-tem300-noprompt-risky-financial-3e-lr2e5-compile-ep3

## Resumen

El modelo `ConnorYU/Qwen3.5-9B-tem300-noprompt-risky-financial-3e-lr2e5-compile-ep3` es un ajuste fino (fine-tune) derivado de la familia Qwen3.5, con 9.409.813.744 parámetros totales y una arquitectura etiquetada como `qwen3_5` en la librería Transformers. Lo desarrolla el usuario ConnorYU y se distribuye bajo licencia Apache 2.0. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base conserva capacidades multimodales de entrada (imagen y texto), aunque la model card no detalla el módulo de visión.

El modelo parte de un checkpoint previo del mismo autor, `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step300`, que a su vez parece haber sido entrenado con GRPO (Group Relative Policy Optimization) sobre tareas de seguimiento de instrucciones (ifeval) y con un modo de razonamiento asociado a etiquetas think. El nombre del repositorio sugiere un entrenamiento adicional orientado a dominios financieros de riesgo, con hiperparámetros concretos: 3 épocas, learning rate 2e-5 y compilación del grafo. Se trata, por tanto, de un experimento de ajuste fino especializado más que de un modelo fundacional publicado con documentación exhaustiva.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no incluye benchmarks, no documenta el dataset de entrenamiento y la model card es una plantilla mínima generada por Unsloth. Cualquier evaluación rigurosa debe tratar los datos ausentes como no disponibles y no inferir capacidades a partir del nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precisión de entrenamiento (tamaño de repo 18,8 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_5`, es decir, un transformer decoder-only de la familia Qwen 3.5, con 9.409.813.744 parámetros. El pipeline `image-text-to-text` sugiere que el modelo base incorpora un codificador visual y acepta entradas multimodales, pero la model card no especifica la arquitectura del módulo de visión, la resolución de imagen soportada ni si el ajuste fino ha preservado esas capacidades. Tampoco se documenta el número de capas, dimensión oculta, cabezas de atención ni el esquema de atención (full, sliding window o híbrido).

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según la propia model card, y el nombre del repositorio indica tres épocas con learning rate 2e-5 y compilación del grafo. El checkpoint de partida, `Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step300`, sugiere una fase previa de RL con GRPO centrada en seguimiento de instrucciones y en un modo de razonamiento con etiquetas think, sin prompt explícito. No se especifica el volumen de tokens de entrenamiento, la composición del dataset financiero ni si hubo fases de SFT, DPO o RLHF adicionales en este ajuste concreto. Tampoco se detalla ninguna innovación técnica propia más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, según el tag `conversational` y el idioma declarado.
- Razonamiento con etiquetas think heredado del checkpoint base, aunque no se documenta su comportamiento tras el ajuste fino.
- Seguimiento de instrucciones (ifeval) por herencia del entrenamiento GRPO del modelo base.
- Entrada multimodal imagen-texto según el pipeline declarado, sin especificación de resolución ni tareas visuales concretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales: el nombre del repositorio sugiere especialización en dominio financiero de riesgo, pero no hay documentación que lo confirme ni que describa el formato de las respuestas.

## Casos de uso

- Clasificación y análisis de texto financiero en inglés: el ajuste fino sobre un checkpoint orientado a instrucciones permite procesar informes, notas de prensa o filings y generar resúmenes estructurados, siempre que se valide el comportamiento real con un conjunto de evaluación propio.
- Extracción de entidades y relaciones en documentos financieros: el modelo puede emplearse para identificar instrumentos, contrapartes y magnitudes en texto, integrándolo en un pipeline de preprocesado con validación posterior por reglas.
- Generación de borradores de análisis de riesgo: adecuado como asistente de redacción para analistas, con revisión humana obligatoria dado el dominio sensible y la ausencia de benchmarks.
- Evaluación de seguimiento de instrucciones en inglés: útil como checkpoint de investigación para comparar el efecto del ajuste fino financiero frente al modelo base en tareas ifeval.
- Experimentación académica con GRPO y ajuste fino con Unsloth: el repositorio sirve como referencia reproducible de un pipeline de entrenamiento con TRL y Unsloth sobre Qwen3.5-9B.
- Prototipado de asistentes conversacionales en inglés: con 9.400 millones de parámetros cabe en GPUs de 24 GB en cuantización de 4 bits, lo que permite desplegar un prototipo local para pruebas de conversación multi-turno.
- Investigación en multimodalidad: si se confirma que conserva el codificador visual, podría emplearse para tareas de pregunta-respuesta sobre imágenes de documentos financieros, aunque esta capacidad no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB para pesos, más overhead; viable en GPUs consumer de 8-12 GB con contexto moderado.
- GPUs recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto limitado o 8 bits; RTX 3090/4080 para 8 bits; RTX 3060 12 GB o superiores para 4 bits.
- Cabe en GPU consumer: sí, en cuantizaciones de 4 y 8 bits; en FP16 requiere una GPU de 24 GB o más.
- Opciones de despliegue: Transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto, que tampoco se documenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-tem300-noprompt-risky-financial-3e-lr2e5-compile-ep3 | 9.409.813.744 | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste fino financiero sin benchmarks |
| ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step300 | no disponible | no disponible | no disponible | Hugging Face | Modelo base del ajuste; entrenado con GRPO para ifeval |
| Familia Qwen3.5-9B (checkpoint fundacional) | ~9.400 millones | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Referencia de comparación natural; el ajuste puede degradar capacidades generales |
| Alternativas de 7-9B en inglés (p. ej. Llama 3.1 8B, Mistral 7B) | 7.000-8.000 millones | 8.000-128.000 tokens según modelo | licencias variables | Hugging Face | No se dispone de comparación de rendimiento con este modelo |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de dominio financiero, por lo que el rendimiento real es desconocido.
- Model card mínima: es una plantilla de Unsloth sin información sobre dataset, hiperparámetros completos, metodología de evaluación ni limitaciones declaradas por el autor.
- Riesgo de alucinación elevado en dominio financiero: un ajuste fino especializado sin validación puede generar cifras, normativas o referencias plausibles pero falsas; requiere verificación humana obligatoria.
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste fino, por lo que no se pueden evaluar sesgos de género, geográficos o de mercado.
- Idioma limitado al inglés: no se declara soporte de castellano ni de otros idiomas; el uso en español no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en documentos largos sin una evaluación empírica previa.
- Capacidades multimodales inciertas: aunque el pipeline es image-text-to-text, no se confirma que el ajuste fino haya preservado el codificador visual ni su calidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en este repositorio; conviene revisar la cadena de dependencias.
- Repositorio sin tracción: 0 descargas y 0 likes implican ausencia de validación por la comunidad y de informes de errores.
- Riesgo de sobreajuste al dominio financiero: tres épocas con learning rate 2e-5 sobre un checkpoint ya ajustado pueden degradar capacidades generales de conversación y razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-tem300-noprompt-risky-financial-3e-lr2e5-compile-ep3
- Modelo base: https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step300
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no se proporciona enlace en la información disponible
- Paper, blog o demo del modelo: no disponible
