# mradermacher/Chinese-Novel-Humanizer-12B-i1-GGUF

## Resumen

Chinese-Novel-Humanizer-12B-i1-GGUF es la version cuantizada en formato GGUF del modelo STIAMO/Chinese-Novel-Humanizer-12B, un modelo de lenguaje de 11.907.350.576 parametros (aproximadamente 12B) afinado especificamente para la humanizacion de texto y la reescritura de ficcion en chino. El modelo base fue desarrollado por STIAMO y esta construido sobre la familia Gemma 4, segun indican las etiquetas de la model card. Su proposito es transformar texto generado por IA o de estilo rigido en prosa mas natural, con especial enfasis en novelas y ficcion china.

La relevancia de este modelo radica en su enfoque especializado: en lugar de ser un asistente generalista, ha sido entrenado mediante tecnicas de aprendizaje por refuerzo (las etiquetas mencionan GSPO, DR-GRPO, DAPO y KL-Cov) para una tarea concreta de reescritura estilistica. La cuantizacion la firma mradermacher, que ofrece un amplio abanico de variantes i1 (imatrix) desde IQ1_S hasta Q6_K, permitiendo desplegar el modelo en hardware muy diverso, desde GPUs de gama media hasta entornos de servidor.

El repositorio acumula 7.181 descargas y ocupa 140,4 GB en total, lo que refleja la gran cantidad de ficheros GGUF disponibles. El modelo declara soporte para chino (zh) e ingles (en) y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiquetas de la model card) |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien quants estaticos en repositorio separado |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo base como perteneciente a la familia Gemma 4, con arquitectura transformer y aproximadamente 12.000 millones de parametros. No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar o lineal) ni sobre la composicion del dataset de entrenamiento o el numero de tokens utilizados.

Las etiquetas de la model card indican que el afinado se realizo mediante aprendizaje por refuerzo, mencionando explicitamente GSPO, DR-GRPO, DAPO y KL-Cov como tecnicas o variantes de optimizacion de politica. Estas tecnicas suelen emplearse para alinear el comportamiento del modelo respecto a recompensas especificas, en este caso orientadas a la naturalidad y humanizacion del texto. No se detalla si hubo fases previas de SFT, RLHF o DPO, ni se especifica la naturaleza de la funcion de recompensa.

La cuantizacion i1 de mradermacher emplea ficheros imatrix (matrices de importancia) generados para mejorar la calidad de las cuantizaciones de baja precision. La model card incluye una nota que describe el modelo como "vision model" y remite a los ficheros mmproj del repositorio estatico, aunque no se aportan mas detalles sobre capacidades de vision en la informacion disponible.

## Capacidades

- Humanizacion de texto: reescritura de texto para reducir marcas de estilo artificial o roboticos, tarea principal del modelo.
- Reescritura de ficcion y novelas: especializado en prosa narrativa en chino, segun las etiquetas chinese-fiction y novel-rewriting.
- Generacion de texto en chino e ingles.
- Afinado mediante aprendizaje por refuerzo, lo que sugiere optimizacion hacia criterios de calidad estilistica.
- Capacidad de vision: la model card menciona que es un "vision model" y que los ficheros mmproj estan en el repositorio estatico, aunque no se detallan las capacidades concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Humanizacion de manuscritos de ficcion: el modelo puede reescribir capitulos de novelas en chino para eliminar patrones repetitivos o de estilo artificial, aprovechando su entrenamiento especifico en reescritura de ficcion. Es adecuado porque el afinado por refuerzo se ha orientado a esta tarea concreta.
- Edicion editorial automatizada: editoriales o plataformas de autopublicacion pueden integrar el modelo en un pipeline de preedicion para suavizar textos generados por IA antes de la revision humana, reduciendo el trabajo manual de estilo.
- Deteccion y reescritura de texto generado por IA: en flujos donde se requiere que un texto suene natural y no como salida de un modelo, este modelo actua como capa de postprocesado estilistico.
- Plataformas de escritura creativa: integracion como asistente de estilo que sugiere reescrituras de parrafos concretos sin alterar la trama, gracias a su enfoque en reescritura y no en generacion libre.
- Traduccion creativa chino-ingles con adaptacion de estilo: al declarar soporte para zh y en, puede emplearse para adaptar textos narrativos entre ambos idiomas manteniendo un tono natural, aunque no se especifican benchmarks de traduccion.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF desde 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K), es viable ejecutarlo en equipos con GPU de consumo mediante llama.cpp u Ollama para tareas de reescritura por lotes.
- Prototipado de investigacion en RL aplicado a estilo: las etiquetas GSPO, DR-GRPO, DAPO y KL-Cov lo convierten en referencia para estudiar tecnicas de refuerzo aplicadas a calidad textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 3,1 GB (cuantizacion i1-IQ1_S) y 9,9 GB (i1-Q6_K) solo para pesos; hay que anadir overhead de contexto KV y buffers, por lo que en la practica se recomienda sumar 1-2 GB adicionales segun la longitud de contexto.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (7,5 GB) como opcion "fast, recommended" y i1-Q4_K_S (7,1 GB) como "optimal size/speed/quality".
- GPU de consumo: las variantes Q4_K_S, Q4_K_M e inferiores caben en GPUs con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB). Las variantes IQ2/IQ3 permiten ejecucion en GPUs de 4-6 GB con perdida de calidad.
- GPU de servidor: A100, H100 o L40S permiten ejecutar las cuantizaciones mas altas (Q5_K_M, Q6_K) con contexto amplio y mayor throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. El modelo base puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el repositorio incluye un fichero imatrix (0,1 GB) para generar cuantizaciones propias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chinese-Novel-Humanizer-12B (i1-GGUF) | ~12B | No disponible | Humanizacion y reescritura de ficcion china | Gemma | GGUF (mradermacher) y base en HF (STIAMO) |
| Gemma 4 12B (base) | ~12B | No disponible | Modelo generalista | Gemma | HF oficial |
| Modelos GGUF de reescritura estilistica en chino | No disponible | No disponible | Reescritura de texto | Variable | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada que permitan contrastar el rendimiento frente a alternativas concretas. La comparativa se limita a la relacion con su modelo base Gemma 4 y a la ausencia de referencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar afinado sobre Gemma 4, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad; en tareas de reescritura, el modelo podria introducir cambios de contenido no solicitados.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: licencia Gemma, que impone condiciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Gemma antes de un despliegue comercial.
- Caveat de cuantizacion: las variantes IQ1 e IQ2 estan marcadas por el autor como "for the desperate" o "lower quality"; para produccion se recomienda Q4_K_M o superior.
- Nota sobre vision: la model card indica que es un modelo de vision y que los ficheros mmproj estan en el repositorio estatico, pero no se detallan capacidades ni requisitos, por lo que no debe asumirse soporte multimodal sin verificacion.
- Fecha de creacion del repositorio: 2026-12-12, segun los metadatos del Hub.
- No se documentan resultados de benchmarks, por lo que no hay evidencia cuantitativa publicada del rendimiento en tareas de humanizacion.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Chinese-Novel-Humanizer-12B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Chinese-Novel-Humanizer-12B-GGUF
- Modelo base: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Chinese-Novel-Humanizer-12B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
