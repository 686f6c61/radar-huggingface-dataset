# HJCHJC/SearchSkill-skillRL-3b-Instruct

## Resumen

SearchSkill-skillRL-3b-Instruct es un ajuste fino de Qwen2.5-3B-Instruct desarrollado por el usuario HJCHJC, orientado a la resolución de preguntas con búsqueda externa (question answering con recuperación) mediante selección explícita de habilidades. El modelo aprende a elegir entre 13 «tarjetas de habilidad» (SkillBank) y, en función de la tarjeta seleccionada, emitir consultas de búsqueda o una respuesta final. Se entrenó en dos fases: primero con ajuste supervisado sobre trayectorias con habilidades de búsqueda autogeneradas y después con aprendizaje por refuerzo consciente de la habilidad (skill-aware RL). Esta versión corresponde al paso 400 del entrenamiento y se publica con pesos completos en BF16 y el tokenizador.

Con 3.085.938.688 parámetros y una ventana de contexto heredada de Qwen2.5-3B-Instruct, el modelo está pensado para despliegues ligeros de agentes de búsqueda y respuesta sobre corpus documentales. Su relevancia radica en que formaliza el uso de herramientas de recuperación como una política explícita de selección de habilidades, lo que facilita el análisis y la depuración del comportamiento del agente. La evaluación publicada por el autor promedia 38,13 de exact match en siete conjuntos de pregunta-respuesta con un retriever E5 externo y 3 pasajes por consulta, con una media de 1,09 búsquedas por pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3,09 mil millones de parámetros, y conserva su tokenizador y su formato de pesos safetensors. El ajuste se realizó en dos etapas: una primera fase de ajuste supervisado sobre trayectorias generadas por el propio modelo en las que se incorporan habilidades de búsqueda autogeneradas, y una segunda fase de aprendizaje por refuerzo con recompensa consciente de la habilidad seleccionada. La política resultante elige una de las 13 tarjetas del SkillBank y decide si emite una consulta de búsqueda o una respuesta final; durante la evaluación se emplea un retriever E5 externo que devuelve tres pasajes por consulta.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas adicionales como DPO, RLHF clásico o decodificación especulativa. La versión publicada corresponde al paso 400 del entrenamiento y se distribuye con pesos completos en BF16 junto al tokenizador, lo que permite reproducir el bucle de evaluación de SearchSkill.

## Capacidades

- Generación de texto conversacional en inglés con el estilo instructivo heredado de Qwen2.5-3B-Instruct.
- Selección explícita de habilidades a partir de un SkillBank de 13 tarjetas para estructurar el proceso de respuesta.
- Emisión de consultas de búsqueda y consumo de pasajes recuperados por un retriever externo (E5 en la evaluación publicada).
- Razonamiento multi-paso orientado a pregunta-respuesta: encadena consultas de búsqueda y respuesta final según la habilidad elegida.
- Uso de herramientas (tool use) restringido al esquema de búsqueda y respuesta definido por el bucle de SearchSkill.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio, ni modos de razonamiento extendido con etiquetas think.

## Casos de uso

- Respuesta a preguntas sobre corpus documentales: el modelo selecciona una habilidad y emite consultas de búsqueda que un retriever E5 resuelve con tres pasajes por consulta, integrándolos en la respuesta final. Es adecuado porque su entrenamiento se ha realizado exactamente sobre este bucle.
- Agentes de búsqueda multi-salto: en preguntas que requieren encadenar varias consultas (tipo HotpotQA o MuSiQue), el modelo decide cuándo buscar y cuándo responder, con una media observada de 1,09 búsquedas por pregunta.
- Asistentes de atención al cliente con base de conocimiento: el modelo consulta un índice documental interno antes de responder, lo que reduce respuestas sin respaldo cuando el retriever devuelve pasajes relevantes.
- Verificación de hechos en pipelines editoriales: se integra como etapa de recuperación y síntesis para contrastar afirmaciones contra un archivo de noticias o informes.
- Enrutado de consultas en sistemas RAG existentes: el SkillBank permite clasificar la consulta y derivarla a la herramienta o índice adecuado antes de generar la respuesta.
- Evaluación y depuración de políticas de búsqueda: al exponer explícitamente la tarjeta de habilidad elegida, facilita el análisis de errores en agentes de recuperación.
- Despliegue en entornos con recursos limitados: con 3,09 mil millones de parámetros puede ejecutarse en una única GPU de consumo en cuantización de 8 o 4 bits, lo que lo hace apto para prototipos y entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor con retriever E5 externo y tres pasajes por consulta:

| Conjunto | Exact match |
|---|---:|
| HotpotQA | 36,5 |
| 2Wiki | 43,0 |
| MuSiQue | 13,0 |
| Bamboogle | 25,6 |
| NQ | 40,3 |
| TriviaQA | 60,1 |
| PopQA | 48,4 |
| Media (7 conjuntos) | 38,13 |

Media de 1,09 búsquedas por pregunta sobre 3.725 preguntas. No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,2 GB de pesos más estados de activación y KV cache; cómodo en GPUs de 16 GB o superiores.
- VRAM estimada en cuantización de 8 bits: en torno a 3,1 GB de pesos; en 4 bits, en torno a 1,6 GB de pesos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue de mayor throughput; RTX 4090, RTX 4080 o RTX 3090 para inferencia en BF16 a baja concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y, en cuantización de 4 u 8 bits, en GPUs de 8 a 12 GB como RTX 3060 o RTX 4060.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference, vLLM, llama.cpp y Ollama en caso de conversión a GGUF (no se incluyen pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HJCHJC/SearchSkill-skillRL-3b-Instruct | 3,09 B | No disponible | QA con búsqueda y SkillBank de 13 habilidades | Qwen Research (no comercial) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | No disponible en esta ficha | Instructivo generalista, sin búsqueda explícita | Qwen Researcher / Apache 2.0 según versión | Hugging Face |
| Otros ajustes de Qwen2.5-3B para RAG | No disponible | No disponible | Búsqueda o tool use | Variable | No disponible |

No se dispone de resultados comparativos con modelos similares en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial; para uso comercial es necesario un acuerdo con Qwen.
- Idioma: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: el modelo puede responder sin búsqueda o con pasajes insuficientes; la calidad depende del retriever externo (E5, tres pasajes por consulta en la evaluación).
- Resultados modestos en tareas multi-salto complejas: MuSiQue 13,0 y Bamboogle 25,6 de exact match indican margen de mejora en encadenamiento de búsquedas.
- Delimitación de la evaluación: los números reportados dependen del bucle de evaluación de SearchSkill y del retriever E5; cambiar retriever, número de pasajes o formato del SkillBank altera los resultados.
- Sesgos no documentados: no se publican análisis de sesgo ni de toxicidad.
- Repositorio recién publicado (0 descargas, 0 likes en el momento de la consulta) y entrenado hasta el paso 400; no hay garantía de estabilidad de la política en dominios fuera de los conjuntos de evaluación.
- La versión publicada solo contiene pesos BF16; no se han liberado artefactos cuantizados oficiales.

## Enlaces

- [Hugging Face: HJCHJC/SearchSkill-skillRL-3b-Instruct](https://huggingface.co/HJCHJC/SearchSkill-skillRL-3b-Instruct)
- [Modelo base: Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
- [Licencia Qwen Research](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE)
- [Código y evaluación en GitHub](https://github.com/HIT-HJC/SearchSkill)
- [Paper en arXiv (2605.09038)](https://arxiv.org/abs/2605.09038)
- [Aviso de atribución y modificaciones (Notice)](https://huggingface.co/HJCHJC/SearchSkill-skillRL-3b-Instruct/blob/main/Notice)
