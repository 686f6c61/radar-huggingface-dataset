# mradermacher/Himeyuri-Magnum-12B-DELLA-GGUF

## Resumen

Himeyuri-Magnum-12B-DELLA-GGUF es la version cuantizada en formato GGUF del modelo yamatazen/Himeyuri-Magnum-12B-DELLA, un modelo de lenguaje de 12.247.782.400 parametros (aproximadamente 12,2 mil millones) obtenido mediante fusion de modelos con mergekit. La cuantizacion ha sido realizada por mradermacher y esta pensada para su uso en entornos de inferencia local con llama.cpp y herramientas compatibles con GGUF.

El modelo base emplea tecnicas de fusion declaradas en sus etiquetas: mergekit, magnitude amplification y DELLA, con un formato de prompt tipo ChatML. Esta orientado a conversacion y declara soporte para ingles y japones. Su relevancia practica radica en que ofrece una alternativa de ~12B en GGUF con multiples niveles de cuantizacion (desde Q2_K hasta Q8_0), lo que permite desplegarlo en hardware de consumo con distintos compromisos entre calidad y memoria.

No se dispone de informacion sobre la arquitectura interna del modelo base, los datos de entrenamiento, la licencia ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de fusion basado en mergekit; tipo transformer no confirmado en la informacion) |
| Parametros totales | 12.247.782.400 (~12,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 (segun etiquetas de la model card) |
| Idiomas soportados | en, ja |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base yamatazen/Himeyuri-Magnum-12B-DELLA es el resultado de una fusion de modelos realizada con mergekit, empleando la tecnica DELLA y magnitude amplification. No se especifica la arquitectura subyacente (transformer denso, MoE u otra), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO.

El repositorio GGUF es una cuantizacion estatica del modelo base realizada por mradermacher, con cuantizaciones de tipo k-quant e IQ4_XS. La model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion y que podrian solicitarse mediante discusion comunitaria. El formato de prompt asociado es ChatML.

## Capacidades

- Generacion de texto conversacional en ingles y japones, segun los idiomas declarados.
- Formato de prompt ChatML, compatible con plantillas de conversacion multi-turno.
- Etiquetas que indican uso conversacional (conversational) y compatibilidad con endpoints (endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- No se documentan capacidades de generacion de codigo o matematicas de forma especifica.

## Casos de uso

- Chat conversacional local en ingles y japones: el modelo puede desplegarse con llama.cpp u Ollama usando las cuantizaciones Q4_K_S o Q4_K_M, adecuadas para equipos con 8-16 GB de VRAM o RAM, ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado de asistentes en japones: al declarar soporte para japones, es util para experimentar con interfaces conversacionales en ese idioma antes de invertir en un modelo mayor.
- Evaluacion de tecnicas de fusion (mergekit/DELLA): sirve como caso de estudio para investigadores que quieran comparar el comportamiento de un modelo fusionado de ~12B frente a sus componentes originales.
- Inferencia en CPU con cuantizacion agresiva: la variante Q2_K (4,9 GB) permite ejecutar el modelo en equipos sin GPU dedicada, util para pruebas de concepto y entornos de desarrollo con recursos limitados.
- Despliegue en servidores de gama media con endpoints compatibles: la etiqueta endpoints_compatible sugiere integracion con APIs de inferencia tipo OpenAI, util para montar un servicio interno de chat.
- Fine-tuning o evaluacion posterior: al estar disponible el modelo base en transformers y las cuantizaciones GGUF, se puede usar para experimentar con ajuste fino o para medir el impacto de la cuantizacion en la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de fichero indicados en la model card): Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q4_K_S ~7,2 GB; Q8_0 ~13,1 GB. A estos valores hay que anadir el overhead de contexto y del runtime.
- GPU recomendadas: no disponibles de forma especifica; por tamano, las cuantizaciones Q4_K_S y Q8_0 encajan en GPUs de consumo como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB de VRAM usando cuantizaciones Q2_K a Q4_K_S; Q8_0 requiere aproximadamente 13-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de ~12B parametros en GGUF, comparable en tamano a otros modelos de 12-13B cuantizados, pero no se dispone de datos verificados para establecer una comparativa de rendimiento, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Himeyuri-Magnum-12B-DELLA-GGUF | ~12,2B | no disponible | no disponible | GGUF |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; antes de un uso comercial es imprescindible consultar la licencia del modelo base yamatazen/Himeyuri-Magnum-12B-DELLA.
- Al tratarse de una fusion de modelos, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma unitaria; no hay benchmarks publicados que lo respalden.
- Solo se declaran ingles y japones; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S para velocidad y Q8_0 para mejor calidad.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran esas funciones sin validacion previa.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones publicadas.
- El repositorio tiene un tamano de 71,3 GB, lo que implica descargas considerables si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Himeyuri-Magnum-12B-DELLA-GGUF
- Modelo base: https://huggingface.co/yamatazen/Himeyuri-Magnum-12B-DELLA
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Himeyuri-Magnum-12B-DELLA-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
