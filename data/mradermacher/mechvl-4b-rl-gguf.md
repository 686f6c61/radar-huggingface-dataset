# mradermacher/MechVL-4B-RL-GGUF

## Resumen

MechVL-4B-RL es un modelo multimodal de vision-lenguaje especializado en la interpretacion de planos mecanicos y dibujos de ingenieria. Desarrollado por XiaofengAlg y entrenado con aprendizaje por refuerzo (DAPO) sobre el dataset MechVQA, el modelo resuelve tareas de pregunta-respuesta visual (VQA) en el dominio de dibujo tecnico, un nicho habitualmente mal cubierto por los modelos generalistas. La version aqui presentada es una cuantizacion GGUF realizada por mradermacher a partir del modelo base XiaofengAlg/MechVL-4B-RL.

El modelo parte de una arquitectura Qwen3-VL con 4.411.424.256 parametros totales (aproximadamente 4,4 mil millones), lo que lo situa en la gama de modelos pequenos aptos para inferencia en GPU de consumo. Su relevancia actual radica en que combina un backbone vision-lenguaje moderno con un post-entrenamiento especifico de razonamiento para ingenieria mecanica, publicado en el contexto de ICML 2026 (arXiv:2605.30794).

Al estar distribuido en formato GGUF con multiples niveles de cuantizacion (desde Q2_K de 1,9 GB hasta f16 de 8,9 GB), el modelo puede ejecutarse en hardware modesto mediante llama.cpp u Ollama, facilitando su adopcion en entornos de ingenieria donde no se dispone de infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (transformer multimodal) |
| Parametros totales | 4.411.424.256 (aproximadamente 4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyeccion multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica del modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-VL, una arquitectura transformer multimodal que procesa conjuntamente imagenes y texto. El backbone de vision se encarga de codificar los planos y dibujos tecnicos, mientras que el componente de lenguaje genera las respuestas. El modelo base fue entrenado por XiaofengAlg con un proceso de aprendizaje por refuerzo (RL) que emplea DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization), una variante de optimizacion de politica disenada para mejorar el razonamiento en tareas de VQA.

El entrenamiento se realizo sobre el dataset MechVQA (XiaofengAlg/MechVQA), un conjunto de datos especifico de preguntas y respuestas sobre dibujos mecanicos. La combinacion de RL con DAPO y un dataset de dominio acotado busca mejorar la precision en tareas de razonamiento visual donde los modelos generalistas suelen fallar, como la lectura de cotas, tolerancias, simbolos de acabado superficial o vistas proyectadas. La publicacion asociada (arXiv:2605.30794) y la etiqueta ICML 2026 indican que el trabajo tiene respaldo academico. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de su dominio.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes de planos y dibujos de ingenieria.
- Pregunta-respuesta visual (VQA) especializada en el dominio mecanico (MechVQA).
- Razonamiento de multiples pasos orientado a la interpretacion de especificaciones tecnicas.
- Capacidades de vision-lenguaje generales heredadas del backbone Qwen3-VL.
- Soporte conversacional multi-turno (etiqueta conversational).
- Idiomas: chino e ingles.
- No se documenta soporte de tool calling, function calling ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Interpretacion automatizada de planos mecanicos: el modelo responde preguntas sobre cotas, tolerancias y simbolos de un plano cargado como imagen, reduciendo el tiempo de consulta manual por parte de tecnicos.
- Control de calidad en linea de produccion: integrado en un pipeline que recibe capturas de planos o piezas y verifica que las especificaciones coincidan con las preguntas planteadas, gracias a su entrenamiento especifico en MechVQA.
- Asistente de documentacion tecnica: genera descripciones en lenguaje natural de dibujos de ingenieria para alimentar manuales o fichas de producto, aprovechando su capacidad vision-lenguaje.
- Formacion de operarios: sistema de preguntas y respuestas interactivo donde el alumno consulta detalles de un plano y obtiene respuestas razonadas en chino o ingles.
- Extraccion de informacion estructurada: a partir de imagenes de planos, el modelo puede responder consultas puntuales que luego se parsean para poblar bases de datos de componentes.
- Despliegue en entornos con hardware limitado: al existir cuantizaciones desde 1,9 GB (Q2_K), puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, cubriendo consultas de ingenieria en campo.
- Prototipado de agentes de inspeccion visual: como componente de vision en un agente mayor que orqueste consultas sobre documentacion tecnica, aprovechando su formato GGUF compatible con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con cuantizaciones Q4_K_S/Q4_K_M (2,7-2,8 GB de pesos mas overhead de contexto y proyeccion multimodal de 0,6-0,9 GB); alrededor de 5-6 GB con Q8_0; en torno a 9-10 GB con f16.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4070); A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas con 6 GB o mas; con Q2_K/Q3_K puede funcionar incluso en equipos con 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de la version sin cuantizar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MechVL-4B-RL (este) | 4,4 B | no disponible | Planos mecanicos / VQA tecnica | Apache 2.0 | GGUF en HF |
| Qwen3-VL (base) | variable segun version | no disponible | Vision-lenguaje general | segun version | HF |
| Modelos VQA generalistas de ~4 B | aproximadamente 4 B | no disponible | Vision-lenguaje general | variable | HF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; el principal diferencial de MechVL-4B-RL frente a modelos VQA generalistas del mismo orden de parametros es su especializacion en dibujos de ingenieria mediante RL con DAPO sobre MechVQA.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre un dataset de dominio acotado (MechVQA), su rendimiento fuera de ese dominio puede degradarse.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar respuestas plausibles pero incorrectas sobre cotas o simbolos; en contextos de ingenieria conviene verificar las respuestas criticas.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; no hay datos sobre la longitud de contexto soportada, lo que limita el diseno de aplicaciones con documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset MechVQA tiene un formulario de acceso restringido (extra_gated_fields) que condiciona su uso a no realizar experimentos que causen dano a sujetos humanos; el uso del modelo derivado no hereda automaticamente esa restriccion, pero conviene revisar los terminos del dataset.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para tareas de razonamiento visual. No se dispone de datos de latencia ni de benchmarks publicados que permitan estimar el rendimiento en produccion.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/MechVL-4B-RL-GGUF
- Modelo base: https://huggingface.co/XiaofengAlg/MechVL-4B-RL
- Dataset MechVQA: https://huggingface.co/datasets/XiaofengAlg/MechVQA
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MechVL-4B-RL-GGUF
- Paper asociado: arXiv:2605.30794
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
