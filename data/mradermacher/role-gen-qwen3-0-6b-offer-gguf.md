# mradermacher/role-gen-qwen3-0.6b-offer-GGUF

## Resumen

`mradermacher/role-gen-qwen3-0.6b-offer-GGUF` es la coleccion de cuantizaciones GGUF del modelo `nirmimite/role-gen-qwen3-0.6b-offer`, un modelo de 596 millones de parametros derivado de la familia Qwen3 y ajustado para una tarea muy concreta: la extraccion de informacion y la abstencion en el dominio de cartas de oferta (offer letters). El modelo base fue entrenado sobre el dataset `nirmimite/role-contrast-offer-letters` y esta etiquetado como research y baseline, lo que indica que su proposito principal es servir como referencia experimental mas que como asistente generalista.

La relevancia de esta publicacion radica en que mradermacher ha generado cuantizaciones estaticas en formatos que van de Q2_K (0,4 GB) a f16 (1,3 GB), lo que permite ejecutar el modelo en hardware muy modesto, incluso en CPU o en GPUs de consumo con poca VRAM. Al estar disponible en GGUF, es compatible con llama.cpp, Ollama y otros motores de inferencia local, lo que facilita su uso en pipelines de extraccion de informacion sobre documentos.

No obstante, conviene subrayar que se trata de un modelo pequeno, monolingue (ingles) y especializado, sin datos publicados de benchmarks en la informacion disponible, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun el nombre del modelo; detalles no disponibles) |
| Parametros totales | 596.049.920 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo deriva de la familia Qwen3, segun indica el identificador `role-gen-qwen3-0.6b-offer`, con 596 millones de parametros totales. La model card del repositorio de cuantizaciones no aporta detalles sobre el numero de capas, dimensiones, mecanismo de atencion ni si se emplearon tecnicas como atencion lineal o decodificacion especulativa. Tampoco se especifica la longitud de contexto soportada.

El ajuste se realizo sobre el dataset `nirmimite/role-contrast-offer-letters`, orientado a tareas de extraccion de informacion y abstencion en cartas de oferta. Los tags `information-extraction`, `abstention`, `offer-letters`, `research` y `baseline` sugieren que el entrenamiento busco que el modelo aprenda a extraer campos estructurados de documentos de oferta y a abstenerse de responder cuando la informacion no esta presente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares.

## Capacidades

- Generacion de texto en ingles, orientada a tareas de extraccion de informacion.
- Extraccion de campos estructurados de cartas de oferta (offer letters).
- Capacidad de abstencion: el modelo esta entrenado para no responder cuando la informacion solicitada no aparece en el documento, segun los tags del repositorio.
- Soporte conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Extraccion de campos de cartas de oferta en pipelines de RRHH: el modelo puede procesar documentos de oferta y devolver campos estructurados como salario, puesto, fecha de inicio o beneficios, aprovechando su entrenamiento especifico en el dominio.
- Deteccion de informacion ausente (abstencion): en lugar de inventar datos cuando un campo no aparece en la carta, el modelo esta disenado para abstenerse, lo que reduce el riesgo de alucinacion en flujos automatizados de extraccion.
- Clasificacion y contraste de ofertas: el dataset `role-contrast-offer-letters` sugiere que el modelo puede comparar o contrastar roles y condiciones entre distintas ofertas, util en herramientas de comparacion para candidatos.
- Prototipado de investigacion en NLP: al estar etiquetado como `research` y `baseline`, sirve como punto de partida para experimentos sobre extraccion de informacion y abstencion en documentos legales o de RRHH.
- Inferencia local en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_S y Q4_K_M (0,5 GB), puede ejecutarse en portatiles o CPUs sin GPU dedicada para tareas de extraccion por lotes.
- Integracion en pipelines de CI/CD o backend ligero: su tamano reducido y formato GGUF permiten desplegarlo con llama.cpp u Ollama en contenedores pequenos para procesar documentos de forma asincrona.
- Filtrado previo en sistemas de gestion documental: puede actuar como primera etapa para identificar si un documento es una carta de oferta y extraer campos clave antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K, Q3_K_S) y 0,7 GB (Q8_0) para las cuantizaciones mas habituales; 1,3 GB para f16. El modelo base en safetensors ocuparia aproximadamente 1,2 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para un modelo de 0,6B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en GPUs integradas con 2 GB o mas de memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo (0,6B) se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| role-gen-qwen3-0.6b-offer-GGUF | 0,6B | no disponible | apache-2.0 | GGUF | Especializado en extraccion de ofertas y abstencion, solo ingles |
| Qwen3-0.6B (base) | 0,6B | no disponible | apache-2.0 | safetensors, GGUF | Modelo generalista del que deriva; sin ajuste especifico |
| Modelos de extraccion de informacion de 0,5-1B | no disponible | no disponible | variable | variable | No se dispone de datos concretos de alternativas comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas; la comparacion con Qwen3-0.6B es cualitativa y se basa en que el modelo deriva de esa familia.

## Limitaciones y advertencias

- Modelo especializado y de investigacion: los tags `research` y `baseline` indican que no esta pensado como producto final; su rendimiento fuera del dominio de cartas de oferta no esta garantizado.
- Monolingue: solo soporta ingles (`en`), por lo que no es adecuado para documentos en castellano u otros idiomas.
- Riesgo de alucinacion: aunque esta entrenado para abstenerse, un modelo de 0,6B tiene capacidad limitada y puede producir extracciones incorrectas en documentos complejos o fuera de distribucion.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que dificulta planificar su uso con documentos largos.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento (MMLU, HumanEval, etc.) que permitan validar su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento por si hubiera restricciones adicionales no reflejadas en la model card.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M estan marcadas como de menor calidad; para produccion se recomienda Q4_K_S, Q4_K_M o superiores.
- Sin cuantizaciones ponderadas (imatrix): el autor indica que no estan disponibles en el momento de la publicacion, lo que puede afectar a la calidad de las cuantizaciones pequenas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/role-gen-qwen3-0.6b-offer-GGUF
- Modelo base: https://huggingface.co/nirmimite/role-gen-qwen3-0.6b-offer
- Dataset de entrenamiento: https://huggingface.co/datasets/nirmimite/role-contrast-offer-letters
- Pagina de descargas del autor: https://hf.tst.eu/model#role-gen-qwen3-0.6b-offer-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
