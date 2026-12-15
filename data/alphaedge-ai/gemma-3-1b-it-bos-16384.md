# alphaedge-ai/gemma-3-1b-it-bos-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-bos-16384` es una version recortada (trimmed) del modelo instructivo `google/gemma-3-1b-it`, optimizada especificamente para el idioma bosnio mediante la reduccion del vocabulario del tokenizador. El proceso de trimming reduce el vocabulario original de 262.144 tokens a solo 16.384, lo que elimina el 93,75 % de las entradas y reduce el numero total de parametros del modelo de 999.885.952 a 716.770.432, un 28,31 % menos. El resultado es un modelo mucho mas ligero en memoria y disco (repo de 1,4 GB) que conserva la arquitectura y el comportamiento instructivo del Gemma 3 original.

La relevancia de este tipo de modelos radica en la eficiencia: al descartar tokens poco frecuentes en bosnio se reduce el tamano de la matriz de embeddings y de la capa de salida, que en modelos con vocabularios gigantes suponen una fraccion muy significativa de los parametros. Esto permite desplegar un modelo conversacional en entornos con recursos muy limitados, a costa de perder cobertura en otros idiomas. El modelo fue creado el 4 de marzo de 2026 y actualizado el 15 de diciembre de 2026, con 61 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), derivada de google/gemma-3-1b-it |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el sufijo "16384" del nombre alude al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | No disponible en la model card; pesos en safetensors (el repo ocupa 1,4 GB) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Gemma Terms of Use (heredada de google/gemma-3-1b-it) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Gemma 3 1B instructivo original: un transformer decoder-only con atencion por ventanas deslizantes y atencion global intercaladas, tal como se describe en el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha reentrenado el modelo: la intervencion consiste en un proceso de *trimming* del vocabulario, en el que se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en bosnio y conservar solo los 16.384 mas relevantes. Los parametros de embeddings y de la capa de salida correspondientes a los tokens eliminados se descartan, y el resto de pesos se conserva del modelo base.

No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset de preentrenamiento ni sobre procesos de RLHF o DPO aplicados en esta version recortada. La innovacion tecnica destacable es precisamente el metodo de trimming, documentado en el blog de Hugging Face "Introduction to Trimming", que permite especializar un modelo multilingue a un idioma concreto reduciendo drasticamente su huella de memoria sin reentrenar.

## Capacidades

- Generacion de texto conversacional en bosnio, con plantilla de chat (`apply_chat_template`) heredada del modelo instructivo.
- Razonamiento y respuesta a instrucciones basicas, limitado por el tamano de 1B parametros del modelo base.
- Generacion de codigo y matematicas: capacidades heredadas del Gemma 3 1B original, aunque degradadas por la reduccion de vocabulario en contextos no bosnios.
- Soporte de tool calling y function calling: no documentado en la model card; se hereda, si existe, del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante recortada.
- Multilingue: limitado al bosnio; la model card advierte explicitamente de que los tokens poco frecuentes en el idioma seleccionado fueron eliminados, por lo que el rendimiento en otros idiomas puede degradarse.
- Modo thinking y vision: no disponibles en esta variante (el modelo base 1B de Gemma 3 es solo texto).

## Casos de uso

- Asistentes conversacionales en bosnio para atencion al cliente: el modelo puede gestionar dialogos multi-turno mediante la plantilla de chat de Gemma, con una huella de memoria reducida que permite desplegarlo en servidores modestos.
- Generacion de contenido editorial en bosnio: redaccion de resumenes, articulos o descripciones de producto en un unico idioma, aprovechando que el vocabulario especializado reduce el numero de tokens por palabra y acelera la generacion.
- Clasificacion y etiquetado de textos bosnios: tareas de moderacion, analisis de sentimiento o categorizacion de documentos, donde un modelo de 716M parametros ofrece latencia baja y coste minimo.
- Chatbots embebidos en aplicaciones locales: al ocupar 1,4 GB en disco y caber en GPU de consumo, puede integrarse en aplicaciones de escritorio o moviles con inferencia local en bosnio.
- Prototipado rapido de pipelines de IA generativa: como modelo de referencia para validar flujos con transformers y TGI antes de escalar a modelos mayores, con un coste de recursos muy bajo.
- Traduccion y adaptacion de contenidos desde o hacia bosnio en entornos con restricciones de hardware: util como primera etapa en sistemas de procesamiento linguistico bosnio donde no se dispone de GPU de gran capacidad.
- Investigacion sobre tecnicas de trimming y especializacion de vocabulario: el modelo sirve como caso de estudio reproducible del metodo descrito en el blog de Hugging Face, con metricas de reduccion documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de tamano (reduccion del 93,75 % del vocabulario y del 28,31 % de parametros) y afirma que el modelo "deberia comportarse de forma similar al original" en bosnio, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16 (716M parametros x 2 bytes mas overhead de activaciones y cache KV); en cuantizacion de 8 bits, en torno a 1 GB; en 4 bits, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de datacenter estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media o superior, e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (codigo de ejemplo incluido en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se proporcionan en el repo.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-bos-16384 | 716.770.432 | 16.384 | Bosnio | Gemma Terms of Use | Hugging Face (61 descargas) |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | Multilingue | Gemma Terms of Use | Hugging Face (modelo base oficial) |
| Otras variantes trimmed de Gemma 3 1B (p. ej. para otros idiomas) | Variable segun vocabulario | Variable | Idioma especifico | Gemma Terms of Use | No disponible en la informacion proporcionada |

El modelo recortado ofrece un 28,31 % menos de parametros que el Gemma 3 1B oficial, a cambio de perder cobertura multilingue. Frente a otras variantes trimmed publicadas por la comunidad, la comparativa concreta no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar del Gemma 3 1B oficial, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de 1B parametros; la model card no aporta evaluaciones de fidelidad.
- Limitaciones de idioma: el modelo esta especializado en bosnio; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado. Cualquier uso multilingue debe validarse empiricamente.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar las condiciones de uso comercial de dicha licencia antes de desplegarlo en produccion.
- Caveat de produccion: el modelo tiene solo 61 descargas y 0 likes, sin evaluaciones independientes publicadas; conviene realizar pruebas propias antes de adoptarlo. Ademas, el proceso de trimming puede degradar tareas que dependan de tokens eliminados (simbolos especiales, codigo, otros idiomas).
- El sufijo "16384" del nombre hace referencia al tamano del vocabulario, no a la longitud de contexto; no confundir ambos conceptos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bos-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
