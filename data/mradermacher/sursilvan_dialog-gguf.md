# mradermacher/sursilvan_dialog-GGUF

## Resumen

`sursilvan_dialog-GGUF` es la version cuantizada en formato GGUF del modelo `fhgr/sursilvan_dialog`, un modelo de lenguaje conversacional con 12.247.782.400 parametros (aproximadamente 12,2 mil millones) orientado a dialogos. La cuantizacion la ha realizado el usuario mradermacher, especializado en generar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base lo publica la organizacion fhgr (Fachhochschule Graubunden), y el nombre sugiere un enfoque en sursilvan, una de las variantes del romanche hablado en el canton suizo de los Grisones. Sin embargo, la model card no proporciona informacion detallada sobre el dataset de entrenamiento, la arquitectura exacta ni la licencia, por lo que estos datos deben considerarse no disponibles.

Su relevancia radica en dos aspectos: por un lado, ofrece una alternativa cuantizada (entre 4,9 GB y 13,1 GB segun el nivel de cuantizacion) de un modelo de 12B que puede ejecutarse en hardware de consumo; por otro, representa un esfuerzo poco comun por cubrir una lengua minoritaria como el sursilvan, con mas de 1600 descargas registradas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base usa transformers; arquitectura interna no especificada) |
| Parametros totales | 12.247.782.400 (~12,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `fhgr/sursilvan_dialog`. Los metadatos indican que se trata de un modelo de la libreria `transformers` con 12.247.782.400 parametros, lo que sugiere una arquitectura transformer de escala 12B, pero no se confirma el tipo exacto (dense, MoE, hibrida, etc.), la longitud de contexto nativa ni los detalles de atencion.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. El proceso de cuantizacion realizado por mradermacher es estatico (sin imatrix ni cuantizaciones ponderadas, segun la propia model card), y ofrece 11 variantes GGUF con tamanos que van desde 4,9 GB (Q2_K) hasta 13,1 GB (Q8_0).

## Capacidades

- Generacion de texto conversacional: el nombre del modelo (`sursilvan_dialog`) y el tag `conversational` indican un enfoque en dialogos multi-turno.
- Razonamiento y codigo: no disponible; no hay evidencia en la informacion proporcionada de capacidades especificas de codigo o matematicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los metadatos listan unicamente `en` como idioma, aunque el nombre sugiere uso en sursilvan; no se confirma cobertura multilingue.
- Capacidades especiales (vision, audio, modo pensamiento): no disponible.

## Casos de uso

- Dialogos en sursilvan: el proposito principal inferido del nombre es mantener conversaciones en esta variante del romanche, lo que resulta util para preservacion linguistica, educacion y herramientas de traduccion asistida en la region de Graubunden.
- Investigacion en lenguas minoritarias: como base para experimentos de fine-tuning o evaluacion de modelos en idiomas de bajos recursos, dado el escaso numero de modelos publicos orientados a romanche.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (7,6 GB) y Q4_K_S (7,2 GB) permiten ejecutar un modelo de 12B en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Prototipos conversacionales offline: integracion en aplicaciones de escritorio o entornos sin conexion donde no se puede depender de APIs en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que permite estudiar el impacto de la cuantizacion en calidad (perplejidad) y velocidad para un modelo de 12B.
- Base para fine-tuning posterior: al estar disponible en GGUF y derivar de un modelo transformers, puede servir como punto de partida para adaptaciones a dominios especificos, siempre que la licencia del modelo base lo permita (dato no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 4,9 GB (Q2_K), 7,2-7,6 GB (Q4_K_S / Q4_K_M), 8,6-8,8 GB (Q5_K_S / Q5_K_M), 10,2 GB (Q6_K) y 13,1 GB (Q8_0), sin contar el overhead de contexto KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, un modelo de 12B en Q4_K_M encaja en GPUs consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q5_K_M para GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria (modelos conversacionales de ~12B). La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sursilvan_dialog-GGUF | ~12,2 B | no disponible | no disponible | GGUF | Cuantizacion de fhgr/sursilvan_dialog; orientado a sursilvan |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible | No se identifican comparables directos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay informacion sobre el dataset ni evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, existe riesgo, especialmente en una lengua de bajos recursos donde los datos de entrenamiento pueden ser escasos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los metadatos listan solo `en` como idioma, lo que genera incertidumbre sobre el soporte real de sursilvan pese al nombre del modelo.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; debe consultarse la model card del modelo base `fhgr/sursilvan_dialog` antes de cualquier despliegue en produccion.
- Cuantizaciones estaticas sin imatrix: la model card indica que no hay cuantizaciones ponderadas/imatrix disponibles, lo que puede implicar menor calidad en niveles bajos (Q2_K, Q3_K) frente a cuantizaciones con imatrix.
- Caveat de produccion: al tratarse de una cuantizacion de terceros, la responsabilidad sobre la calidad y fidelidad respecto al modelo original recae en el usuario; se recomienda validar con Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/sursilvan_dialog-GGUF
- Modelo base: https://huggingface.co/fhgr/sursilvan_dialog
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#sursilvan_dialog-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
