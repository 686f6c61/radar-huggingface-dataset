# mradermacher/Tonyukuk-1-GGUF

## Resumen

Tonyukuk-1 es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por OrkhonAI, orientado principalmente al turco y al inglés. Este repositorio concreto, publicado por mradermacher, contiene cuantizaciones estáticas en formato GGUF del modelo original, pensadas para facilitar la inferencia local y el despliegue en entornos con recursos limitados sin necesidad de GPUs de centro de datos.

El modelo base cuenta con aproximadamente 56.376 millones de parámetros totales, lo que lo sitúa en la gama de modelos MoE de gran tamano. La arquitectura se etiqueta como "qwen4" en los metadatos, lo que sugiere una base derivada de la familia Qwen, aunque no se dispone de documentación técnica detallada sobre la composición exacta de expertos ni sobre el número de parámetros activos por token.

La relevancia de esta ficha radica en que ofrece una vía practica para ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantización GGUF. La licencia Apache 2.0 y el soporte de turco e inglés lo hacen atractivo para aplicaciones bilingües y para la comunidad de habla turca, aunque la información publicada sobre rendimiento y entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), etiquetada como "qwen4" en metadatos |
| Parametros totales | 56.376.690.560 (aprox. 56,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (según metadatos del cuantizador); mmproj en Q8_0 y f16 |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que Tonyukuk-1 es un modelo de arquitectura mixture of experts (MoE), con etiqueta "qwen4" en los metadatos del repositorio, lo que apunta a una base derivada de la familia Qwen. El recuento de parametros totales asciende a 56.376.690.560. No se dispone de datos sobre el numero de parametros activos por token, el numero de expertos, la dimension de las capas ni la estrategia de enrutamiento.

Tampoco se ha publicado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La presencia de archivos mmproj (multi-modal supplement) en las cuantizaciones sugiere que el modelo base podria tener capacidades multimodales, aunque no se detalla su naturaleza. No hay informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en turco e ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de texto general, derivados de la arquitectura MoE del modelo base.
- Posible soporte multimodal: el repositorio incluye archivos mmproj (Q8_0 y f16), lo que indica que el modelo base podria procesar imagenes junto con texto, aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco gracias a su entrenamiento bilingue, adecuado para empresas que operan en el mercado turco y necesitan un asistente conversacional desplegado en infraestructura propia.
- Generacion de contenido bilingue turco-ingles: redaccion de articulos, resumenes y traduccion asistida entre ambos idiomas, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con 24-48 GB de VRAM o RAM, lo que permite prototipado rapido sin depender de la nube.
- Investigacion sobre modelos MoE: util para estudiar el comportamiento de arquitecturas mixture of experts de gran tamano en entornos academicos con recursos limitados, gracias a las multiples cuantizaciones disponibles.
- Procesamiento de documentos con posible componente visual: si el modelo base confirma capacidades multimodales, podria emplearse para extraer informacion de imagenes y documentos escaneados junto con texto, aunque esta capacidad no esta documentada en detalle.
- Chatbots especializados en dominio turco: integracion en aplicaciones de mensajeria o webs de servicios para el mercado turco, con la ventaja de que los pesos pueden alojarse en servidores propios y cumplir requisitos de soberania de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantizacion Q4_K_S ocupa 35,3 GB, por lo que se necesitan al menos 36-40 GB de VRAM o RAM para cargarla. Las cuantizaciones Q2_K y Q3_K_S reducen el tamano pero no se especifica su peso exacto en la informacion disponible.
- GPU recomendadas: para Q4_K_S, una A100 de 40 GB o 80 GB, una H100 o una RTX 6000 Ada de 48 GB. Para cuantizaciones menores (Q2_K, Q3_K_S), podria caber en GPUs de 24 GB como la RTX 4090, aunque con perdida de calidad.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizaciones agresivas (Q2_K o Q3_K_S); en GPUs de 48 GB como la RTX 6000 Ada con Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tonyukuk-1 (este repo) | 56,4 mil millones (MoE) | no disponible | Apache 2.0 | GGUF | Turco e ingles, posible multimodal |
| Qwen3-30B-A3B | 30 mil millones (MoE, 3 mil millones activos) | no disponible | Apache 2.0 | GGUF, safetensors | Referencia de mradermacher, mas pequeno |
| Modelos MoE de ~50B de la familia Qwen | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | Base probable de Tonyukuk-1 |

La comparacion se limita a los datos disponibles. No se dispone de informacion sobre benchmarks que permita comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- La informacion tecnica publicada es muy escasa: no se conocen parametros activos, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- El soporte linguistico se limita a turco e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de documentacion sobre alineacion (RLHF/DPO).
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de las respuestas; se recomienda Q4_K_S o superior si el hardware lo permite.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base original (OrkhonAI/Tonyukuk-1) y de los datos de entrenamiento antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- La etiqueta "qwen4" no corresponde a una familia oficial conocida de Qwen, por lo que la base arquitectonica exacta no esta confirmada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tonyukuk-1-GGUF
- Modelo base: https://huggingface.co/OrkhonAI/Tonyukuk-1
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Tonyukuk-1-GGUF
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del cuantizador: https://github.com/mradermacher
- Perfil del cuantizador en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
