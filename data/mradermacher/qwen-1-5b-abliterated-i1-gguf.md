# mradermacher/qwen-1.5b-abliterated-i1-GGUF

## Resumen

`mradermacher/qwen-1.5b-abliterated-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con el metodo i1 (imatrix) a partir del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante del Qwen de 1.5B parametros a la que se ha aplicado "abliteration" (ablacion direccional) para eliminar los mecanismos de rechazo aprendidos durante el alineamiento de seguridad. El modelo base deriva de la familia Qwen 1.5B, con 1.543.714.304 parametros totales y arquitectura transformer densa.

La relevancia de esta ficha radica en su caracter de herramienta de investigacion en seguridad y mecanistica de la interpretabilidad: el proceso de ablacion direccional identifica la direccion en el espacio de activaciones asociada al comportamiento de rechazo y la proyecta fuera, produciendo un modelo "uncensored" que responde a practicamente cualquier prompt. Las cuantizaciones i1 de mradermacher permiten ejecutar este modelo en hardware muy modesto, desde 0,5 GB en IQ1_S hasta 1,4 GB en Q6_K.

El repositorio ocupa 19,1 GB en total porque incluye todas las variantes de cuantizacion, no porque el modelo requiera ese espacio en inferencia. La licencia es Apache 2.0 y el modelo esta etiquetado para uso en ingles (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen con 1,54 mil millones de parametros. Sobre el modelo original se aplico una tecnica de ablacion direccional ("abliteration"): se localiza la direccion de activacion responsable del comportamiento de rechazo y se elimina de los pesos, de modo que el modelo deja de negarse a responder ante peticiones que el modelo alineado rechazaria. Esta tecnica se asocia a investigacion en interpretabilidad mecanistica y seguridad de modelos.

La cuantizacion i1 de mradermacher utiliza ficheros imatrix (importance matrix) para ponderar la cuantizacion por capas segun su impacto en la perplejidad. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones sin filtros de rechazo (comportamiento "uncensored" resultante de la ablacion).
- Capacidad de seguir instrucciones generales heredada del modelo Qwen base.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion en seguridad de modelos: el modelo sirve para estudiar como la ablacion direccional afecta al comportamiento de rechazo y para comparar respuestas antes y despues de la ablacion en experimentos controlados.
- Analisis de interpretabilidad mecanistica: permite inspeccionar que direcciones de activacion se eliminan y evaluar el impacto en distintas tareas, como parte de estudios sobre representaciones internas.
- Evaluacion de robustez de clasificadores de contenido: al generar texto sin filtros, puede usarse como fuente de prompts y respuestas para probar sistemas de moderacion y detectores de contenido.
- Experimentos de red teaming controlados: en entornos de laboratorio aislados, para generar casos adversarios y medir la eficacia de salvaguardas en otros sistemas.
- Despliegue local en hardware de gama baja: las cuantizaciones de 0,5 a 1,4 GB permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, util para pruebas de concepto.
- Generacion de texto en ingles en aplicaciones de prototipado rapido: por su tamano reducido, es adecuado para validar pipelines conversacionales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (i1-IQ1_S) y 1,4 GB (i1-Q6_K) de pesos; con overhead de contexto, el consumo real es algo mayor.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1660, etc.) y en equipos integrados.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen-1.5b-abliterated-i1-GGUF (este) | 1,54B | no disponible | Apache 2.0 | GGUF en HF |
| qwen-1.5b-abliterated-GGUF (static quants) | 1,54B | no disponible | Apache 2.0 | GGUF en HF |
| ai-anytime/qwen-1.5b-abliterated (base) | 1,54B | no disponible | Apache 2.0 | transformers en HF |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion proporcionada; no se dispone de datos de rendimiento para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablacion direccional para eliminar el comportamiento de rechazo; esto implica que puede generar contenido danino, ilegal o eticamente problematico sin filtros, y no debe desplegarse en produccion orientada a usuarios finales sin salvaguardas externas.
- Riesgo elevado de alucinacion, propio de un modelo de 1,5B parametros y agravado por la perdida de capacidades que puede acompanar a la ablacion.
- Limitacion de idioma: solo ingles segun la model card; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de cargas de trabajo con contexto largo.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte de "very low quality" en Q2_K_S y "lower quality" en IQ3_XXS.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable del modelo "uncensored" recae en el desplegador; conviene revisar implicaciones legales y de politica de contenido antes de cualquier uso productivo.
- El repositorio ocupa 19,1 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/qwen-1.5b-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/qwen-1.5b-abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#qwen-1.5b-abliterated-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
