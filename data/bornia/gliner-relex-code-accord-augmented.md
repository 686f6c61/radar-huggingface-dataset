# bornia/gliner-relex-code-accord-augmented

## Resumen

GLiNER-ReLEx fine-tuned on CODE-ACCORD (Augmented) es un modelo de extraccion conjunta de entidades nombradas (NER) y relaciones (RE) especializado en textos regulatorios de construccion, orientado a la verificacion automatizada de cumplimiento normativo (Automated Compliance Checking, ACC). Lo desarrolla el usuario bornia como fine-tuning del modelo base knowledgator/gliner-relex-large-v0.5, que emplea un backbone DeBERTa-v3 Large de 467 millones de parametros. El modelo resuelve el problema de transformar requisitos normativos redactados en lenguaje natural (por ejemplo, "There shall be a horizontal landing with a length of at least 1,500 millimetres...") en tripletas estructuradas entidad-relacion-entidad que un motor de reglas puede evaluar.

La relevancia del modelo reside en su enfoque zero-shot sobre etiquetas definidas en tiempo de inferencia: GLiNER permite especificar las clases de entidad y relacion como listas de texto, de modo que el mismo modelo puede adaptarse a esquemas regulatorios distintos sin reentrenamiento. En esta version concreta se ha entrenado sobre un split aumentado de 1.220 frases (620 originales del corpus CODE-ACCORD mas 600 frases sinteticas validadas generadas con un pipeline teacher-student usando Gemini 3.1 Pro) para mitigar el desequilibrio de clases de operadores matematicos poco frecuentes.

El modelo cubre 4 clases de entidad (object, property, quality, value) y 9 clases de relacion activas (selection, necessity, part-of, not-part-of, equal, greater, greater-equal, less, less-equal), opera exclusivamente en ingles y se distribuye con licencia Apache 2.0. Su tamano de repositorio es de 1,9 GB y la longitud de contexto no esta documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 Large con cabeceras GLiNER para NER y ReLEx para extraccion de relaciones |
| Parametros totales | 467 millones (backbone DeBERTa-v3 Large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia documentados en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 1,9 GB, libreria gliner sobre PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER-ReLEx: un encoder DeBERTa-v3 Large que codifica conjuntamente el texto de entrada y las etiquetas de entidad y relacion proporcionadas en tiempo de inferencia, seguido de cabeceras de clasificacion de spans para NER y de pares de spans para RE. El ancho maximo de span (K) esta limitado a 12 tokens para controlar la complejidad de memoria O(L^2) inherente a la busqueda de pares de spans. Las etiquetas se pasan como prompts textuales, lo que habilita el uso zero-shot sobre esquemas nuevos sin reentrenar.

El entrenamiento se realizo sobre el split aumentado de CODE-ACCORD: 620 frases originales del conjunto de entrenamiento mas 600 frases regulatorias sinteticas validadas generadas mediante un pipeline teacher-student con Gemini 3.1 Pro, disenado para corregir el desequilibrio de clases en operadores matematicos de cola larga (greater, equal, greater-equal). Los hiperparametros documentados incluyen learning rate de 3e-5 para el encoder y 5e-5 para las capas de tarea, 10 epocas con convergencia en la epoca 7, precision mixta FP16 y semilla 42. Los umbrales optimos de inferencia son 0,40 para entidades y 0,60 para relaciones. No se documenta en la informacion disponible el uso de RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Extraccion conjunta de entidades y relaciones (joint information extraction) en una sola pasada del modelo.
- NER zero-shot mediante etiquetas definidas como texto en tiempo de inferencia: el esquema no esta fijado en los pesos.
- Extraccion de relaciones con 9 tipos activos, incluyendo operadores de comparacion numerica (equal, greater, greater-equal, less, less-equal) y relaciones estructurales (part-of, not-part-of, selection, necessity).
- Modelado de requisitos normativos de construccion: objetos fisicos, propiedades, cualidades descriptivas y valores numericos con unidades.
- Capacidad de operar sobre frases con operadores matematicos poco frecuentes gracias al aumento de datos sinteticos.
- Soporte multilingue limitado al ingles; no se documentan capacidades en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Verificacion automatizada de cumplimiento normativo en proyectos de edificacion: el modelo extrae tripletas entidad-relacion-entidad de clausulas regulatorias (por ejemplo, "landing length greater-equal 1.500 mm") que un motor de reglas compara contra el modelo BIM del edificio para detectar incumplimientos antes de la construccion.
- Construccion de bases de conocimiento regulatorias estructuradas: a partir de codigos de edificacion en ingles, el modelo genera grafos de requisitos consultables que alimentan sistemas de busqueda semantica o de razonamiento sobre normativa.
- Preprocesamiento para asistentes de arquitectura e ingenieria: integrado en un pipeline que responde preguntas del tipo "que altura minima exige la normativa para esta barandilla", traduciendo la consulta a una busqueda estructurada sobre las tripletas extraidas.
- Auditoria documental de expedientes de licencias: el modelo procesa lotes de textos regulatorios y marca clausulas con operadores de necesidad (necessity) o de seleccion (selection) para revision humana priorizada.
- Extraccion de requisitos para generacion de checklists de inspeccion: las relaciones part-of y necessity permiten derivar listas de comprobacion jerarquicas asociadas a cada elemento constructivo.
- Investigacion en NLP regulatorio: el modelo sirve como baseline reproducible (codigo en github.com/BorniaPedro/accord-nlp) para experimentos de joint IE en dominios normativos, con umbrales y splits documentados.
- Adaptacion a nuevos esquemas regulatorios sin reentrenamiento: gracias a las etiquetas en tiempo de inferencia, un equipo puede definir clases de entidad propias (por ejemplo, "material", "tolerance") y evaluar el modelo de forma zero-shot antes de decidir si conviene un fine-tuning.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test aislado de CODE-ACCORD (173 frases, 780 entidades, 584 relaciones), bajo criterio estricto (coincidencia exacta de span) y relajado (solapamiento parcial de span):

| Tarea / metrica | F1 estricto (%) | F1 relajado (%) |
|---|---|---|
| NER micro-F1 | 68,70 | 80,88 |
| RE macro-F1 (principal) | 57,67 | 69,40 |
| RE micro-F1 | 49,72 | 63,53 |

Rendimiento en operadores matematicos poco frecuentes (F1 de RE, %):

| Relacion | F1 estricto | F1 relajado |
|---|---|---|
| greater | 73,68 | 94,74 |
| equal | 70,97 | 77,42 |
| greater-equal | 48,48 | 48,48 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 467 millones de parametros, la inferencia en FP16 requiere aproximadamente 1-2 GB de VRAM, mas el overhead de activaciones y del tokenizador; en FP32 se situaria en torno a 2-3 GB. Estas cifras son estimaciones a partir del tamano del backbone, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para inferencia individual, aunque pueden aportar throughput en procesamiento por lotes.
- Cabe holgadamente en GPU consumer; incluso GPUs de 4-6 GB de VRAM pueden ejecutar el modelo en FP16.
- Opciones de despliegue: la libreria oficial es gliner sobre PyTorch (GLiNER.from_pretrained). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser un encoder y no un modelo generativo, el ecosistema de despliegue es distinto al de los LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bornia/gliner-relex-code-accord-augmented | 467 M (DeBERTa-v3 Large) | no disponible | GLiNER-ReLEx fine-tuned en CODE-ACCORD aumentado | Apache 2.0 | Hugging Face |
| bornia/gliner-relex-code-accord-standard | 467 M (DeBERTa-v3 Large) | no disponible | Misma base, entrenado solo con el split original (620 frases) | Apache 2.0 | Hugging Face |
| knowledgator/gliner-relex-large-v0.5 | 467 M (DeBERTa-v3 Large) | no disponible | Modelo base generalista de joint NER+RE zero-shot | no disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento del modelo standard ni del base sobre el test de CODE-ACCORD para cuantificar la mejora del aumento de datos.

## Limitaciones y advertencias

- Spans largos: las clausulas descriptivas de tipo quality que superan los 12 tokens se truncan debido al limite de ancho de span (K = 12) usado para controlar la complejidad de memoria O(L^2).
- Ambiguedad de fronteras: el corpus original CODE-ACCORD presenta un acuerdo inter-anotador (IAA) de 0,37 en fronteras estrictas de entidad, lo que penaliza directamente las metricas de coincidencia estricta en frases modificadoras largas.
- Dominio y idioma restringidos: entrenado exclusivamente con normativa de construccion en ingles (codigos del Reino Unido y Finlandia); su rendimiento fuera de ese dominio o idioma no esta validado.
- Riesgo de alucinacion estructural: como extractor, puede generar relaciones espurias entre entidades cuando los umbrales de inferencia se bajan por debajo de los valores recomendados (0,40 para entidades, 0,60 para relaciones).
- Datos sinteticos: el 49 % del conjunto de entrenamiento (600 de 1.220 frases) es sintetico generado con Gemini 3.1 Pro; aunque el autor indica que fue validado, puede introducir sesgos de estilo o de distribucion respecto a la normativa real.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base knowledgator/gliner-relex-large-v0.5 debe verificarse por separado en cuanto a sus terminos, ya que la informacion disponible no detalla su licencia.
- Para produccion: conviene monitorizar la tasa de falsos positivos en relaciones de comparacion (greater-equal muestra F1 estricto de 48,48 %) y aplicar revision humana en clausulas con operadores de necesidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bornia/gliner-relex-code-accord-augmented
- Modelo base: https://huggingface.co/knowledgator/gliner-relex-large-v0.5
- Version standard (split original): https://huggingface.co/bornia/gliner-relex-code-accord-standard
- Codigo y reproducibilidad: https://github.com/BorniaPedro/accord-nlp
- Dataset de entidades: https://huggingface.co/datasets/ACCORD-NLP/CODE-ACCORD-Entities
- Dataset de relaciones: https://huggingface.co/datasets/ACCORD-NLP/CODE-ACCORD-Relations
