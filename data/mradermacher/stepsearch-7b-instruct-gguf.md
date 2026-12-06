# mradermacher/StepSearch-7B-Instruct-GGUF

## Resumen

StepSearch-7B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Zill1/StepSearch-7B-Instruct, publicada por el usuario mradermacher, conocido en el ecosistema por generar cuantizaciones estaticas de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo original es un transformer de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) afinado para instrucciones y orientado a tareas de busqueda y razonamiento paso a paso, segun sugiere el nombre "StepSearch".

Esta publicacion no introduce cambios en la arquitectura ni en los pesos originales: se limita a ofrecer los mismos pesos en multiples niveles de cuantizacion (desde Q2_K hasta f16) para facilitar el despliegue en hardware con recursos limitados. El repositorio ocupa 68,1 GB en total debido a la acumulacion de todas las variantes, aunque cada archivo individual pesa entre 3,1 GB (Q2_K) y 15,3 GB (f16).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B orientado a instrucciones y busqueda en GPU de consumo, algo imposible con los pesos originales en precision completa. La licencia MIT del modelo base facilita su uso comercial, aunque la informacion disponible sobre el modelo original es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Zill1/StepSearch-7B-Instruct. Por el nombre y el tamano (7,6B parametros) se trata presumiblemente de un transformer decoder-only de la familia de modelos de 7B, afinado para seguir instrucciones y para tareas de busqueda o razonamiento por pasos. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras.

La unica innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (no ponderadas ni imatrix, segun indica la propia model card) mediante conversion desde pesos Hugging Face a formato GGUF. La model card senala explicitamente que las cuantizaciones ponderadas o imatrix "no parecen estar disponibles por el momento", lo que implica que la calidad de las cuantizaciones de baja precision puede ser inferior a la de variantes imatrix equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de instrucciones.
- Razonamiento paso a paso orientado a busqueda de informacion (segun el nombre del modelo).
- No se documenta soporte explicito de tool calling o function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de lo implicito en el nombre.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo thinking explicito.
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (4,8 GB) permite ejecutar el modelo en GPUs con 8 GB de VRAM, ideal para prototipado y pruebas de razonamiento en local sin depender de la nube.
- Asistente de busqueda documental: dado el nombre del modelo, puede emplearse como generador de respuestas en pipelines de retrieval-augmented generation (RAG) en ingles, combinando recuperacion de documentos con generacion paso a paso.
- Chatbot de atencion al cliente en ingles: la variante Q5_K_M o Q6_K ofrece buena calidad conversacional para conversaciones multi-turno, aunque se desconoce la ventana de contexto real.
- Generacion de codigo y explicaciones tecnicas: al ser un modelo instruct de 7B, puede asistir en tareas de programacion y explicacion de fragmentos de codigo, siempre validando la salida.
- Educacion y tutoria automatizada: el enfoque de razonamiento por pasos encaja en la generacion de explicaciones didacticas secuenciales en ingles.
- Investigacion sobre cuantizacion: las multiples variantes permiten estudiar el impacto de la precision en la calidad de salida de un modelo de 7B, comparando Q2_K frente a Q8_0 en tareas controladas.
- Prototipado de agentes de busqueda: aunque no se documenta tool calling, puede integrarse en un bucle de agente que llame a una API de busqueda externa y use el modelo para sintetizar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,1 GB; Q4_K_M ~4,8 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q6_K/Q8_0; RTX 4090 24 GB o A100 40 GB para f16 con contexto amplio.
- Cabe en GPU de consumo: si, desde Q2_K (3,1 GB) en GPUs de 6-8 GB hasta Q8_0 (8,2 GB) en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para vLLM o TGI seria preferible usar los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos del modelo; el rendimiento en castellano no esta garantizado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de 7B sin datos de evaluacion publicados.
- Las cuantizaciones son estaticas, no imatrix ni ponderadas; las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo original, no documentada.
- Longitud de contexto desconocida: planificar el despliegue sin asumir ventanas largas.
- El repositorio acumula 68,1 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/StepSearch-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Zill1/StepSearch-7B-Instruct
- Pagina de descargas del autor: https://hf.tst.eu/model#StepSearch-7B-Instruct-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
