# afourtassi/ChildCG-grammaticality-contextual

## Resumen

ChildCG-grammaticality-contextual es un modelo de clasificación de texto derivado de microsoft/deberta-v3-large, desarrollado por Abdellah Fourtassi (afourtassi) y colaboradores. Su tarea es clasificar una emisión (utterance) de un nino angloparlante como gramatical, agramatical o ambigua, teniendo en cuenta hasta ocho turnos previos de la misma conversación. Resuelve un problema concreto del procesamiento del lenguaje infantil: la gramaticalidad de una emisión a menudo depende del contexto conversacional inmediato, algo que los modelos sin contexto no pueden capturar.

El modelo se ha ajustado fino (fine-tuning) sobre anotaciones manuales de gramaticalidad provenientes de transcripciones en inglés del corpus CHILDES, siguiendo el modelo contextual descrito en Nikolaus et al. (2024). Con 435 millones de parámetros y una ventana de contexto de 128 tokens, es un modelo compacto orientado a una tarea muy específica de investigación en adquisición del lenguaje.

Es relevante para investigadores en lingüística infantil, psicolingüística y evaluación del desarrollo del lenguaje, así como para quienes construyen pipelines de anotación automática de corpus conversacionales. No es un modelo generativo ni de propósito general: es un clasificador de tres clases con contexto limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large, atención desacoplada y embedding de posición mejorado) |
| Parametros totales | 435.064.835 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (los turnos más antiguos se descartan al alcanzar el límite) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; cuantización posible vía herramientas estándar, no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible (la base DeBERTa-v3-large se distribuye bajo MIT, según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-large, un transformer encoder con atención desacoplada (disentangled attention) y embeddings de posición relativos. Sobre esta base se aplica un ajuste fino supervisado para clasificación en tres clases (grammatical, ungrammatical, ambiguous). La entrada combina la emisión objetivo del nino con hasta ocho turnos previos de la conversación, etiquetados por hablante (CAR para cuidador, CHI para nino), en orden cronológico.

Los datos de entrenamiento proceden de anotaciones manuales: tres anotadores etiquetaron 4.200 emisiones de ninos de entre 2 y 5 anos, juzgando cada una a la luz de la conversación precedente. La distribución es de 2.219 gramaticales, 1.333 agramaticales y 648 ambiguas. El acuerdo inter-anotador fue de 0,76 (alfa ordinal de Krippendorff) sobre las últimas 1.800 emisiones anotadas de forma independiente. Para el checkpoint liberado se dividió por transcripción en 90% entrenamiento (3.780 emisiones) y 10% validación (420), seleccionando el checkpoint con mayor correlación de Pearson en validación. La evaluación principal se realizó mediante validación cruzada de cinco pliegues agrupada por transcripción. No se documenta uso de RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación de gramaticalidad en tres clases: gramatical, agramatical y ambigua.
- Condicionamiento por contexto conversacional: incorpora hasta ocho turnos previos de la misma conversación.
- Manejo de respuestas cortas dependientes del contexto (por ejemplo, "Because it broke." en respuesta a una pregunta del cuidador).
- Distinción de hablantes mediante marcadores CAR y CHI.
- Procesamiento de texto en inglés exclusivamente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones por clase.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Anotación automática de corpus infantiles: el modelo permite etiquetar grandes volúmenes de transcripciones CHILDES con contexto conversacional, reduciendo el coste de la anotación manual y manteniendo coherencia con los criterios de Nikolaus et al. (2024).
- Investigación en adquisición del lenguaje: permite medir la proporción de emisiones gramaticales por edad (2 a 5 anos) y por nino, aportando datos cuantitativos para estudios longitudinales.
- Evaluación del desarrollo gramatical: integrado en pipelines de evaluación, puede servir como señal automática del progreso gramatical de un nino a lo largo del tiempo, comparando tasas de agramaticalidad entre sesiones.
- Detección de casos ambiguos para revisión humana: la clase "ambiguous" permite derivar a un anotador humano las emisiones cuya gramaticalidad depende de información no presente en la transcripción (gestos, recitaciones), optimizando el esfuerzo de revisión.
- Análisis de la influencia del contexto del cuidador: al incorporar turnos previos del cuidador, permite estudiar cómo las preguntas y reformulaciones adultas se correlacionan con la gramaticalidad de la respuesta infantil.
- Filtrado y limpieza de corpus: puede usarse para identificar emisiones problemáticas en conjuntos de datos conversacionales antes de emplearlos en otros entrenamientos o análisis.
- Herramienta docente en psicolingüística: el notebook de Colab permite a estudiantes experimentar con emisiones y contextos propios sin infraestructura local.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Pearson correlation (PCC) |
|---|---:|---:|
| Validación cruzada de cinco pliegues (media en pliegues de test) | 76,71% | 0,7042 |
| Checkpoint liberado (split de validación) | 75,00% | 0,7528 |
| Acuerdo inter-anotador humano | 80% | 0,76 |

Los datos proceden de la model card. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,7 GB para los pesos, más overhead de activaciones; en la práctica, entre 2 y 3 GB.
- En fp16/bf16: alrededor de 0,9 GB de pesos; inferencia viable con 1,5 a 2 GB de VRAM.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB o menos.
- También puede ejecutarse en CPU para volúmenes moderados de inferencia, dado el tamano del modelo y la longitud de contexto (128 tokens).
- Opciones de despliegue: transformers con PyTorch (script predict.py incluido), Text Embeddings Inference (el tag text-embeddings-inference está presente), y endpoints compatibles. No se documenta soporte específico para vLLM, llama.cpp u Ollama, aunque la conversión a GGUF sería factible con herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildCG-grammaticality-contextual | 435 M | 128 tokens | Clasificación de gramaticalidad infantil con contexto | no disponible | Hugging Face |
| ChildCG-grammaticality-context-free | no disponible (mismo backbone DeBERTa-v3-large) | 128 tokens | Clasificación de gramaticalidad infantil sin contexto | no disponible | Hugging Face (afourtassi/ChildCG-grammaticality-context-free) |
| microsoft/deberta-v3-large | 435 M | 512 tokens | Modelo base encoder, sin fine-tuning para esta tarea | MIT | Hugging Face |

La comparación con modelos genéricos de clasificación de gramaticalidad (por ejemplo, clasificadores entrenados sobre corpus de aprendices adultos) no está disponible en la información proporcionada. La alternativa más directa es la versión context-free del mismo autor, pensada para emisiones individuales sin turnos previos.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena exclusivamente con datos de CHILDES en inglés, por lo que puede reflejar sesgos de la composición demográfica y lingüística de ese corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas, especialmente en emisiones ambiguas o dependientes de información no textual.
- Limitación de contexto: la ventana es de 128 tokens y solo se consideran hasta ocho turnos previos; contextos más largos se truncan descartando los turnos más antiguos.
- Limitación de idioma: solo inglés; no se ha validado en otras lenguas ni en variedades no estándar.
- La clase "ambiguous" recoge casos que dependen de gestos, recitaciones u otra información ausente en la transcripción; el modelo no puede resolverlos de forma fiable.
- Licencia: la model card no especifica la licencia del modelo ajustado; la base DeBERTa-v3-large es MIT, pero debe verificarse la licencia del derivado antes de uso comercial.
- El rendimiento en validación (75%) es inferior al acuerdo humano (80%), lo que debe tenerse en cuenta en aplicaciones de anotación automática sin revisión.
- No apto para producción de propósito general: es una herramienta de investigación acotada a una tarea y un dominio concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afourtassi/ChildCG-grammaticality-contextual
- Versión sin contexto: https://huggingface.co/afourtassi/ChildCG-grammaticality-context-free
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Notebook de Colab: https://colab.research.google.com/drive/1ze3_JZAw4US2zmdBFFUSJjB1j9b__wJG?usp=sharing
- Paper de referencia (Nikolaus et al., 2024): https://aclanthology.org/2024.lrec-main.164/
