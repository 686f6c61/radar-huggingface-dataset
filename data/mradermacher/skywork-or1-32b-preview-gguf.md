# mradermacher/Skywork-OR1-32B-Preview-GGUF

## Resumen

Skywork-OR1-32B-Preview es un modelo de lenguaje de 32.763.876.352 parametros (aproximadamente 32,8 mil millones) desarrollado por Skywork, publicado como vista previa el 14 de abril de 2025. El repositorio analizado, mradermacher/Skywork-OR1-32B-Preview-GGUF, es una recopilacion de cuantizaciones GGUF estaticas generadas por el usuario mradermacher a partir del modelo original Skywork/Skywork-OR1-32B-Preview, lo que permite ejecutar el modelo en hardware de consumo y en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo esta orientado a tareas de razonamiento y se entreno con datos de refuerzo del dataset Skywork/Skywork-OR1-RL-Data, segun los metadatos del repositorio. La ficha disponible no detalla la arquitectura interna ni la longitud de contexto del modelo base, por lo que esos datos se marcan como no disponibles. Su relevancia actual radica en que ofrece una via practica de desplegar un modelo de 32B en local mediante cuantizaciones que van desde 12,4 GB (Q2_K) hasta 34,9 GB (Q8_0), con la opcion intermedia Q4_K_M de 20,0 GB como equilibrio recomendado entre calidad y velocidad.

El repositorio acumula 287 descargas y 0 likes en el momento de la consulta, con un tamano total de 224,0 GB y actualizacion el 23 de diciembre de 2026. La licencia no aparece declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 32.763.876.352 (aproximadamente 32,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base usa transformers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Skywork/Skywork-OR1-32B-Preview: no se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos (MoE) u otra variante, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

Los metadatos indican que el modelo se entreno con datos de aprendizaje por refuerzo procedentes de Skywork/Skywork-OR1-RL-Data, lo que sugiere un enfoque de optimizacion mediante RL sobre tareas de razonamiento, aunque no se especifica el algoritmo concreto (por ejemplo, GRPO, PPO o DPO) ni si hubo fases previas de preentrenamiento y ajuste supervisado. El repositorio GGUF es una conversion estatica del modelo original: segun la model card, se genero con quantize_version 2, output_tensor_quantised 1 y convert_type hf, y no incluye cuantizaciones ponderadas ni imatrix en el momento de la consulta.

## Capacidades

- Generacion de texto en ingles, con enfasis en tareas de razonamiento segun el origen RL del modelo.
- Razonamiento multi-paso y resolucion de problemas, inferido del entrenamiento con datos de refuerzo orientados a razonamiento.
- Conversacion multi-turno: el repositorio esta etiquetado como conversational y endpoints_compatible.
- Compatibilidad con el ecosistema transformers y con herramientas que consumen GGUF (llama.cpp y derivados).
- Capacidades de codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.

## Casos de uso

- Inferencia local de razonamiento en estaciones de trabajo: con la cuantizacion Q4_K_M (20,0 GB) el modelo cabe en una GPU de 24 GB o en una configuracion con RAM del sistema, permitiendo ejecutar tareas de razonamiento sin depender de APIs externas.
- Prototipado de asistentes conversacionales en ingles: la etiqueta conversational y la compatibilidad con endpoints permiten integrar el modelo en servidores compatibles con la API de OpenAI para pruebas de chat multi-turno.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB), lo que facilita medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Despliegue en entornos con VRAM limitada: las variantes Q2_K (12,4 GB) y Q3_K_S (14,5 GB) permiten ejecutar el modelo en GPUs de 16 GB, sacrificando calidad para escenarios de prueba o generacion no critica.
- Procesamiento por lotes en servidores con CPU: mediante llama.cpp en modo CPU o hibrido CPU/GPU, las cuantizaciones Q4_K_S (18,9 GB) y Q5_K_S (22,7 GB) permiten ejecutar el modelo en servidores sin GPU dedicada con suficiente RAM.
- Investigacion sobre modelos entrenados con RL: al estar vinculado al dataset Skywork/Skywork-OR1-RL-Data, el modelo sirve como referencia para estudiar el efecto del aprendizaje por refuerzo en tareas de razonamiento en un tamano de 32B.
- Integracion en pipelines de generacion de texto en ingles: la compatibilidad con transformers y GGUF permite usarlo como componente de generacion en aplicaciones de resumen, redaccion o respuesta a preguntas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni overhead): Q2_K 12,4 GB; Q3_K_S 14,5 GB; Q3_K_M 16,0 GB; Q3_K_L 17,3 GB; IQ4_XS 18,0 GB; Q4_K_S 18,9 GB; Q4_K_M 20,0 GB; Q5_K_S 22,7 GB; Q5_K_M 23,4 GB; Q6_K 27,0 GB; Q8_0 34,9 GB. A estas cifras hay que anadir la memoria de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M (20,0 GB) se necesita una GPU de al menos 24 GB, como RTX 3090, RTX 4090, A10G o L4 de 24 GB; para Q8_0 (34,9 GB) se requiere una A100 40 GB, A6000 48 GB, L40S 48 GB o H100. Las variantes Q2_K y Q3_K_S pueden ejecutarse en GPUs de 16 GB como RTX 4060 Ti 16 GB o RTX A4000.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q5_K_M (23,4 GB) dejando margen reducido para la cache KV; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contextos cortos.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) para GGUF; vLLM y TGI no consumen GGUF de forma nativa y requeririan el modelo base en transformers. El repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano similar en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-OR1-32B-Preview (este, GGUF de mradermacher) | 32,8B | no disponible | no disponible | GGUF (11 cuantizaciones) | Hugging Face, 287 descargas |
| Modelo base Skywork/Skywork-OR1-32B-Preview | 32,8B | no disponible | no disponible | transformers | Hugging Face |
| Alternativas de ~32B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables de parametros, contexto, rendimiento y licencia; cualquier comparacion cuantitativa adicional requeriria consultar las fichas de los modelos candidatos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado principalmente en ingles, es previsible un sesgo hacia contenido y perspectivas anglosajonas, aunque no se aportan datos concretos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion; como todo modelo generativo de 32B, existe riesgo de generar contenido incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: la licencia no aparece declarada ni en los metadatos del Hub ni en la model card; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base Skywork/Skywork-OR1-32B-Preview.
- Estado de vista previa: el nombre "Preview" indica que se trata de una version preliminar, sujeta a cambios y sin garantias de estabilidad.
- Cuantizaciones: las variantes Q2_K y Q3_K_S tienen perdida de calidad notable; la model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q8_0 como mejor calidad. No hay cuantizaciones imatrix ni ponderadas disponibles en este repositorio.
- Cache KV: las cifras de VRAM de la tabla de cuantizaciones solo cubren los pesos; en produccion hay que sumar la memoria de la cache KV, que crece con la longitud de contexto y el tamano de lote.
- Repositorio de terceros: este repositorio es una cuantizacion no oficial de mradermacher; la responsabilidad sobre el modelo original recae en Skywork.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Skywork-OR1-32B-Preview-GGUF
- Modelo base: https://huggingface.co/Skywork/Skywork-OR1-32B-Preview
- Dataset de entrenamiento RL: https://huggingface.co/datasets/Skywork/Skywork-OR1-RL-Data
- Pagina de descargas del autor: https://hf.tst.eu/model#Skywork-OR1-32B-Preview-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
