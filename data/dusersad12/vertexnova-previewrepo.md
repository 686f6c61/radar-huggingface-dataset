# dusersad12/VertexNova-PreviewRepo

## Resumen

VertexNova es un modelo de lenguaje de pesos abiertos presentado por el autor dusersad12 bajo el identificador `dusersad12/VertexNova-PreviewRepo`. Se distribuye etiquetado como `gemma` en Hugging Face y con la pipeline `feature-extraction`, aunque la model card lo describe como un modelo conversacional post-entrenado con un currículo de razonamiento ampliado y un calendario de optimización de preferencias más denso que sus versiones anteriores. El repositorio ocupa 0,0 GB y no contiene pesos publicados, por lo que se trata de un snapshot de previsualización más que de un artefacto listo para descarga.

La propuesta del modelo se centra en la profundidad de razonamiento: según la model card, la tasa de acierto en una prueba interna de estilo AIME pasó del 61,9 % en la versión previa al 84,6 %, con un consumo medio de tokens por pregunta que creció de unos 9K a 21K. También se reportan mejoras en uso de herramientas y una reducción de afirmaciones factuales sin respaldo. No se especifican parámetros totales, longitud de contexto ni composición del dataset de entrenamiento.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: no hay pesos descargables, no hay información sobre arquitectura más allá de la etiqueta `gemma`, y los benchmarks publicados usan nombres genéricos ("Math Reasoning", "Code Generation") sin identificar los conjuntos de evaluación. Es útil como referencia de intenciones del autor, no como base para una evaluación técnica en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de Hugging Face: `gemma`; sin detalle de transformer, MoE o híbrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,0 GB, sin pesos publicados) |

## Arquitectura y entrenamiento

La única información sobre arquitectura es la etiqueta `gemma` en Hugging Face, que sugiere una base derivada de la familia Gemma de Google, pero la model card no confirma ni detalla esta relación. No se indica número de parámetros, número de capas, dimensión oculta, mecanismo de atención ni si emplea atención lineal o decodificación especulativa.

Respecto al entrenamiento, la model card menciona un "currículo de razonamiento más largo" y un "calendario de optimización de preferencias más denso" que en versiones anteriores, lo que implica alguna forma de ajuste por preferencias (probablemente RLHF o DPO, sin especificar). No se publican el número de tokens de entrenamiento, la composición del dataset, el reparto de idiomas ni los detalles del proceso de post-entrenamiento. La afirmación de que el modelo "gasta su cómputo extra pensando" sugiere un modo de razonamiento extendido, pero no se documenta el mecanismo.

## Capacidades

- Generación de texto y razonamiento matemático, con especial énfasis declarado en profundidad de razonamiento (aumento de tokens por respuesta de 9K a 21K según la model card).
- Generación de código, según la categoría "Code Generation" de la tabla de evaluación.
- Comprensión lectora, respuesta a preguntas, clasificación de texto y análisis de sentimiento.
- Escritura creativa, diálogo multi-turno y resumen.
- Traducción, recuperación de conocimiento e instrucciones de seguimiento.
- Uso de herramientas en evaluaciones de estilo agente, con una mejora declarada en estabilidad de tool use.
- Modo de razonamiento extendido (implícito en el aumento de tokens por pregunta), sin etiquetas think documentadas explícitamente.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Visión, audio y otras modalidades: no disponibles.

## Casos de uso

- Razonamiento matemático asistido: el modelo está post-entrenado con un currículo de razonamiento ampliado y, según el autor, usa más tokens por pregunta para resolver problemas de estilo AIME; sería adecuado para tutores o verificadores de demostraciones, siempre que se validen los pesos en una versión descargable.
- Generación de código en pipelines de revisión: la categoría "Code Generation" muestra una puntuación de 0,691 en la escala interna del autor, lo que permitiría usarlo como generador de parches o tests en un flujo de CI, con revisión humana obligatoria.
- Atención al cliente multi-turno: la puntuación de "Dialogue Generation" (0,729) y "Instruction Following" (0,739) sugieren un uso en asistentes conversacionales, aunque la ausencia de datos de contexto impide dimensionar la ventana necesaria.
- Resumen de documentación técnica: la puntuación de "Summarization" (0,717) lo hace candidato para condensar informes o actas, con verificación posterior de cifras.
- Traducción asistida: la categoría "Translation" alcanza 0,728 en la evaluación interna, útil para pre-traducción con revisión humana en dominios acotados.
- Agentes con tool calling: la model card declara una mejora en "tool use" en evaluaciones de estilo agente, lo que permitiría integrarlo en orquestadores que consulten APIs, con límites de pasos y validación de esquemas.
- Clasificación y enrutamiento de tickets: la puntuación de "Text Classification" (0,768) es la más alta de la tabla y sugiere uso en triaje de soporte o moderación de contenido, con umbrales calibrados sobre datos propios.

## Benchmarks y rendimiento

Los datos proceden de la tabla interna de la model card. Las columnas ModelA, ModelB y ModelA-v2 no se identifican con modelos concretos, y los benchmarks tienen nombres genéricos sin correspondencia con conjuntos públicos verificables.

| Categoría | Benchmark | ModelA | ModelB | ModelA-v2 | VertexNova |
|---|---|---|---|---|---|
| Razonamiento | Math Reasoning | 0,521 | 0,548 | 0,664 | 0,691 |
| Razonamiento | Logical Reasoning | 0,589 | 0,612 | 0,726 | 0,750 |
| Razonamiento | Common Sense | 0,604 | 0,655 | 0,713 | 0,742 |
| Lenguaje | Reading Comprehension | 0,556 | 0,584 | 0,690 | 0,713 |
| Lenguaje | Question Answering | 0,518 | 0,546 | 0,660 | 0,683 |
| Lenguaje | Text Classification | 0,623 | 0,651 | 0,742 | 0,768 |
| Lenguaje | Sentiment Analysis | 0,572 | 0,599 | 0,674 | 0,690 |
| Generación | Code Generation | 0,537 | 0,564 | 0,668 | 0,691 |
| Generación | Creative Writing | 0,566 | 0,549 | 0,673 | 0,698 |
| Generación | Dialogue Generation | 0,574 | 0,608 | 0,704 | 0,729 |
| Generación | Summarization | 0,593 | 0,629 | 0,694 | 0,717 |
| Especializado | Translation | 0,602 | 0,641 | 0,703 | 0,728 |
| Especializado | Knowledge Retrieval | 0,527 | 0,559 | 0,661 | 0,686 |
| Especializado | Instruction Following | 0,611 | 0,637 | 0,714 | 0,739 |
| Especializado | Safety Evaluation | 0,614 | 0,592 | 0,706 | 0,730 |

Dato adicional de la model card: la prueba interna de estilo AIME pasó del 61,9 % al 84,6 % de acierto entre la versión previa y VertexNova, con un consumo medio de tokens por pregunta de aproximadamente 9K a 21K.

## Requisitos de hardware

- VRAM estimada: no disponible; al no publicarse el número de parámetros ni el formato de pesos, no es posible estimar requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica que carga mediante la interfaz estándar `AutoModel`/`AutoTokenizer` de transformers, sin código personalizado, y menciona endpoints alojados compatibles con la interfaz de chat completions. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El consumo de 21K tokens por pregunta en tareas de razonamiento implica un coste de inferencia elevado en comparación con modelos que responden con menos tokens, pero no se aportan cifras de latencia.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable: la model card no identifica los modelos de referencia (ModelA, ModelB, ModelA-v2) ni publica parámetros, contexto o licencia de los mismos. La única referencia externa es la etiqueta `gemma`, que sugiere una base de la familia Gemma de Google, pero sin confirmación del autor.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VertexNova | no disponible | no disponible | Apache 2.0 | Repositorio sin pesos (0,0 GB) |
| ModelA / ModelB / ModelA-v2 (referencias de la model card) | no disponible | no disponible | no disponible | no disponible |
| Familia Gemma (posible base, no confirmada) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- El repositorio no contiene pesos descargables (tamaño de 0,0 GB); no es posible ejecutar el modelo tal como se publica.
- No se especifican parámetros, contexto, tokenizador ni formato de pesos, lo que impide planificar el despliegue.
- Los benchmarks usan nombres genéricos y modelos de referencia sin identificar; no son verificables de forma independiente.
- La afirmación de mejora en seguridad ("Safety Evaluation" 0,730) no va acompañada de metodología ni de tasas de falsos positivos o negativos.
- No se documentan sesgos conocidos, cobertura idiomática ni comportamiento fuera del inglés.
- El modo de razonamiento extendido incrementa el consumo de tokens (21K por pregunta según el autor), con el coste económico y de latencia asociado.
- Riesgo de alucinación: la model card afirma una reducción de afirmaciones factuales sin respaldo, pero no aporta métricas de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos publicados la aplicabilidad práctica es nula en el estado actual.
- El identificador del autor (`dusersad12`) y el nombre del repositorio (`PreviewRepo`) no coinciden con la marca "VertexNova" ni con el dominio de contacto de la model card, lo que aconseja verificar la procedencia antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/dusersad12/VertexNova-PreviewRepo
- Página de proyecto y endpoints alojados: mencionados en la model card sin URL concreta (no disponible)
- Issue tracker y contacto: contact@vertexnova.ai (correo indicado en la model card; no se proporciona URL del tracker)
- Paper, blog o repositorio de código: no disponibles en la información proporcionada
