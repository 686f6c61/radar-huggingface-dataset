# batuhanturkyilmaz/KararTR-tau-4b-LoRA

## Resumen

KararTR-tau-4b-LoRA es un adaptador LoRA (PEFT) desarrollado por batuhanturkyilmaz que especializa el modelo base tau-4b (cisimcik/tau-4b) en tareas de decisión sobre lengua turca: corrección ortográfica y gramatical, paráfrasis de oraciones, similitud semántica, inferencia en lenguaje natural y calidad de traducción. El adaptador no genera texto libre: recibe un texto y preguntas tipadas, y devuelve una probabilidad para cada opción en una sola pasada.

El adaptador se entrenó sobre el dataset batuhanturkyilmaz/KararTR-Turkish-Decisions y mejora la precisión media en ocho tareas turcas del 80,7 % al 88,9 % (+8,2 puntos, IC 95 % [+7,4, +9,2]), con incrementos destacados en corrección ortográfica (Megazeka: 67,7 % → 97,2 %) y paráfrasis de oraciones (MRPC: 65,6 % → 74,3 %). Sin embargo, empeora en XNLI (77,6 % → 69,3 %) y en las pistas de prompt injection y phishing de HakemBench, por lo que no es un reemplazo universal del modelo base.

Es relevante ahora porque demuestra un patrón de especialización eficiente: un adaptador de 0,1 GB sobre un modelo de 4.000 millones de parámetros que supera a un modelo de decisión general cerrado (Jev 1.14, 79,3 %) en la media de las ocho tareas, con licencia Apache 2.0 y despliegue sencillo vía PEFT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre el modelo base tau-4b; la arquitectura interna del base no está detallada en la información disponible |
| Parametros totales | No disponible (tamaño del repo del adaptador: 0,1 GB; el modelo base se denomina tau-4b, 4.000 millones de parámetros) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso carga el base en bfloat16) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería PEFT) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA sobre el tronco (tau.trunk) del modelo base cisimcik/tau-4b, que se carga con código propio del autor (trust_remote_code=True) y la revisión fijada daa4640f06462fcec36e690c706d728eae1a0ed1. El modelo base expone una interfaz decide(state, questions) en la que cada pregunta tiene un tipo (por ejemplo, noul para sí/no o choice para elección entre opciones con criterios) y devuelve probabilidades por opción en una sola pasada, no mediante generación autoregresiva. La arquitectura interna del base (transformer, MoE u otra) no está detallada en la información disponible.

El entrenamiento se realizó sobre el dataset batuhanturkyilmaz/KararTR-Turkish-Decisions, que mezcla tareas turcas de gramática y ortografía, inferencia, paráfrasis, similitud, traducción, comprensión lectora, causalidad y seguridad/moderación. Según la model card, se añadieron datos de seguridad y moderación tras observar un resultado piloto de otro modelo en HakemBench, por lo que las pistas de seguridad de ese benchmark no constituyen una prueba totalmente independiente. No se indica el número de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio ajuste LoRA. La model card cita los papers arXiv 2512.22100, 2309.11346, 2506.13487, 2308.16884, 2005.00333 y 1809.05053 como referencias.

## Capacidades

- Clasificación de texto turco con probabilidades calibradas por opción en una sola pasada (pipeline text-classification).
- Corrección y detección de errores ortográficos y gramaticales en turco: 96,1 % en GECTurk y 97,2 % en Megazeka.
- Aceptabilidad lingüística (TrGLUE CoLA) y paráfrasis de oraciones (TrGLUE MRPC).
- Inferencia en lenguaje natural en turco (TrGLUE MNLI y RTE).
- Similitud semántica entre oraciones (STSb-TR) con correlación de Spearman de 0,838.
- Evaluación de calidad de traducción inglés–turco (WMT) con Spearman de 0,808.
- Comprensión lectora (Belebele-tr) y razonamiento causal (XCOPA-tr).
- Preguntas tipadas con salida estructurada en JSON (tipos noul y choice observados en la documentación).
- Capacidad multilingüe limitada a turco e inglés.
- No se documentan tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Normalización y corrección de textos turcos antes de indexarlos: el adaptador detecta errores ortográficos con una precisión del 97,2 % en Megazeka y del 87,0 % en reseñas de cine fuera de entrenamiento, por lo que puede usarse como filtro previo a un pipeline de búsqueda o a un modelo generativo.
- Moderación de reseñas y comentarios: la pregunta tipada choice permitía clasificar la opinión del autor (positiva, negativa, indecisa) con probabilidades por clase, adecuada para enrutar contenido en plataformas turcas.
- Deduplicación y agrupación de preguntas frecuentes: la tarea de paráfrasis de preguntas (TrGLUE QQP, 94,8 %) y de similitud semántica (Spearman 0,838) permiten fusionar consultas equivalentes en un sistema de soporte.
- Control de calidad en motores de traducción: la correlación de Spearman de 0,808 con juicios humanos en WMT inglés–turco permite usarlo como evaluador automático de candidatos de traducción en pipelines de MTPE.
- Detección de pares gramaticales incorrectos en herramientas de escritura: con un 84,7 % en TurBLiMP, puede señalar construcciones dudosas a un editor asistido, siempre que se combine con reglas deterministas para reducir falsos positivos.
- Filtrado de inferencia en sistemas de extracción de información: con un 89,9 % en TrGLUE MNLI y un 95,1 % en RTE, puede decidir si un fragmento implica una afirmación antes de pasarla a un módulo de generación.
- Evaluación de relevancia pregunta–pasaje en recuperación documental: con un 91,6 % en TrGLUE QNLI, puede actuar como reranker ligero en sistemas RAG en turco.

## Benchmarks y rendimiento

Precisión (%) en tareas vistas durante el entrenamiento (preguntas de test excluidas del entrenamiento):

| Tarea | n | tau-4b | + adaptador | Diferencia [IC 95 %] | Jev 1.14 |
|---|---:|---:|---:|---:|---:|
| Gramática y ortografía (GECTurk) | 1.500 | 78,4 | 96,1 | +17,7 [+15,5, +19,8] | 72,5 |
| Errores ortográficos (Megazeka) | 282 | 67,7 | 97,2 | +29,4 [+24,1, +35,1] | 82,3 |
| Aceptabilidad lingüística (TrGLUE CoLA) | 998 | 70,1 | 72,3 | +2,2 [+0,0, +4,3] | 59,3 |
| Inferencia (TrGLUE MNLI) | 1.500 | 83,3 | 89,9 | +6,7 [+4,9, +8,5] | 85,7 |
| Inferencia (TrGLUE RTE) | 1.000 | 93,8 | 95,1 | +1,3 [+0,1, +2,7] | 93,1 |
| Relevancia pregunta–pasaje (TrGLUE QNLI) | 1.000 | 91,4 | 91,6 | +0,2 [−0,9, +1,2] | 83,4 |
| Paráfrasis de preguntas (TrGLUE QQP) | 1.000 | 95,0 | 94,8 | −0,2 [−1,2, +0,7] | 87,6 |
| Paráfrasis de oraciones (TrGLUE MRPC) | 1.000 | 65,6 | 74,3 | +8,7 [+6,1, +11,4] | 70,8 |
| Media de las ocho tareas | 8.280 | 80,7 | 88,9 | +8,2 [+7,4, +9,2] | 79,3 |

Correlación de Spearman con puntuaciones humanas:

| Tarea | n | tau-4b | + adaptador | Diferencia [IC 95 %] | Jev 1.14 |
|---|---:|---:|---:|---:|---:|
| Similitud entre oraciones (STSb-TR) | 1.373 | 0,803 | 0,838 | +0,034 [+0,023, +0,046] | 0,854 |
| Calidad de traducción (WMT, inglés–turco) | 582 | 0,778 | 0,808 | +0,030 [+0,010, +0,052] | 0,615 |

Pruebas externas a los conjuntos de entrenamiento (precisión, %):

| Prueba | n | tau-4b | + adaptador | Diferencia [IC 95 %] | Jev 1.14 |
|---|---:|---:|---:|---:|---:|
| Errores ortográficos en reseñas de cine | 300 | 53,7 | 87,0 | +33,3 [+27,0, +39,7] | 73,7 |
| Pares gramaticales (TurBLiMP) | 1.600 | 71,0 | 84,7 | +13,7 [+11,0, +16,2] | 85,6 |
| Comprensión lectora (Belebele-tr) | 900 | 82,9 | 84,6 | +1,7 [−0,2, +3,8] | 92,0 |
| Causa y efecto (XCOPA-tr) | 500 | 88,4 | 89,0 | +0,6 [−2,2, +3,4] | 94,4 |
| Inferencia (XNLI-tr test) | 5.010 | 77,6 | 69,3 | −8,3 [−9,7, −6,9] | 78,4 |

En Belebele-tr, partes de los pasajes de 276 preguntas también aparecen en la mezcla de entrenamiento como datos de traducción sin las preguntas; en las otras 624 preguntas el resultado es 84,3 % → 86,1 %. En HakemBench (4.275 preguntas, macro F1 sobre siete pistas, cálculo propio del autor y con la mayoría de etiquetas oro generadas por IA): 0,761 → 0,758, sin cambio claro; Jev 1.14 obtiene 0,856. Dentro de HakemBench, la precisión en prompt injection baja de 87,8 % a 79,2 % y en phishing de 90,9 % a 79,2 %, mientras que el tipo de mensaje sube de 76,9 % a 84,7 %. Jev 1.14 es un modelo cerrado de TypeSafe consultado vía API los días 18 y 22 de diciembre de 2026 con las mismas preguntas y opciones, sin entrenamiento ni ajuste por parte del autor; la API redondea las probabilidades a dos decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: según la model card, tau-4b necesita una GPU con 12 GB de memoria o más; el adaptador añade 0,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: cabe en GPU consumer con 12 GB o más de VRAM (por ejemplo, gama RTX xx70 y superiores de VRAM suficiente), siempre que se cargue en bfloat16 como indica el ejemplo.
- Alternativa en CPU: requiere 16 GB de RAM, con rendimiento mucho más lento según la model card.
- Opciones de despliegue: transformers>=5.17 con peft y torch, cargando el adaptador sobre tau.trunk mediante PeftModel.from_pretrained. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| KararTR-tau-4b-LoRA | Adaptador de 0,1 GB sobre base de 4.000 M | No disponible | Apache 2.0 | Hugging Face (PEFT) | Media de 88,9 % en ocho tareas turcas |
| tau-4b (modelo base) | 4.000 M | No disponible | No disponible | Hugging Face | Media de 80,7 % en las mismas ocho tareas |
| Jev 1.14 (TypeSafe) | No disponible | No disponible | Cerrado | API | 79,3 % en la media; supera al adaptador en HakemBench (0,856) y en XNLI |
| Otros modelos de decisión y clasificación en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Empeora respecto al modelo base en XNLI-tr (77,6 % → 69,3 %, −8,3 puntos) y en prompt injection (87,8 % → 79,2 %) y phishing (90,9 % → 79,2 %) de HakemBench, por lo que no debe sustituirse el base sin evaluar en esas tareas.
- En QQP y QNLI las diferencias no son significativas (+0,2 y −0,2 puntos con intervalos que incluyen el cero).
- La finalidad es clasificación y puntuación de opciones; no es un modelo generativo, y los textos de salida que se generen deben venir de otro componente.
- Solo cubre turco e inglés; no hay evaluación de otros idiomas.
- Los intervalos de confianza bootstrap solo reflejan la incertidumbre de la muestra de test, no la variabilidad de entrenamiento.
- Las pistas de seguridad de HakemBench no son una prueba totalmente independiente: se añadieron datos de seguridad y moderación tras ver un resultado piloto.
- Las puntuaciones de STSb-TR corresponden a las versiones en inglés originales de oraciones traducidas automáticamente.
- Las etiquetas oro de HakemBench son en su mayoría generadas por IA.
- Riesgo de alucinación y sesgos específicos: no evaluados ni cuantificados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre los datos de entrenamiento y su conformidad queda del lado del usuario; el modelo base y su código propio se distribuyen con su propia licencia, no detallada aquí.
- El modelo base requiere trust_remote_code=True y una revisión fijada; actualizar la revisión sin revalidar puede cambiar el comportamiento.
- Las métricas de la model card están calculadas por terceros (el autor del adaptador) y no se han publicado resultados independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batuhanturkyilmaz/KararTR-tau-4b-LoRA
- Modelo base tau-4b: https://huggingface.co/cisimcik/tau-4b
- Dataset batuhanturkyilmaz/KararTR-Turkish-Decisions: https://huggingface.co/datasets/batuhanturkyilmaz/KararTR-Turkish-Decisions
- TypeSafe (Jev 1.14): https://typesafe.ai
- DOI: https://doi.org/10.57967/hf/13014
- Papers arXiv: 2512.22100, 2309.11346, 2506.13487, 2308.16884, 2005.00333, 1809.05053
