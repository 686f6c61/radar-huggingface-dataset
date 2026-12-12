# mradermacher/Salamandra-7b-RAG-v2-GGUF

## Resumen

Salamandra-7b-RAG-v2-GGUF es una cuantizacion estatica en formato GGUF del modelo langtech-innovation/Salamandra-7b-RAG-v2, publicada por el usuario mradermacher. El modelo original es un transformer de 7.768 millones de parametros (aproximadamente 7,8 mil millones) desarrollado por el Barcelona Supercomputing Center (BSC) a traves de su iniciativa LangTech Innovation, y esta especializado en tareas de generacion aumentada por recuperacion (RAG) y conversacion multilingue. Esta version GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con los pesos originales en precision completa.

La relevancia de esta ficha radica en que Salamandra es uno de los pocos modelos abiertos entrenados especificamente para el espanol y las lenguas cooficiales de Espana (catalan, euskera, gallego) junto con una cobertura amplia de lenguas europeas. El modelo base cubre 35 idiomas, incluyendo practicamente todas las lenguas oficiales de la UE, lo que lo convierte en una alternativa europea a los modelos estadounidenses y chinos para despliegues con requisitos de soberania de datos.

Esta variante GGUF, publicada el 11 de octubre de 2024 y actualizada en diciembre de 2026, ofrece 11 niveles de cuantizacion desde Q2_K (3,4 GB) hasta f16 (15,6 GB), lo que permite desplegar el modelo desde portatiles con 8 GB de RAM hasta servidores con GPU profesionales. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Salamandra-7b) |
| Parametros totales | 7.768.117.248 (~7,8 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 35 idiomas: bg, ca, cs, cy, da, de, el, en, es, et, eu, fi, fr, ga, gl, hr, hu, it, lt, lv, mt, nl, nn, no, oc, pl, pt, ro, ru, sh, sk, sl, sr, sv, uk, mas codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Salamandra-7b-RAG-v2 es un transformer decoder-only de aproximadamente 7,8 mil millones de parametros desarrollado por el Barcelona Supercomputing Center. La variante RAG-v2 esta especificamente afinada para tareas de generacion aumentada por recuperacion, es decir, para integrar documentos recuperados en el contexto y generar respuestas fundamentadas en ellos. El modelo original se distribuye en formato safetensors y es compatible con la libreria transformers.

La informacion disponible sobre esta cuantizacion no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La model card del repositorio GGUF se limita a indicar que se trata de cuantizaciones estaticas del modelo original, generadas con la herramienta de cuantizacion de llama.cpp (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multilingue en 35 idiomas europeos, con especial cobertura del espanol, catalan, euskera, gallego y portugues.
- Generacion aumentada por recuperacion (RAG): el modelo esta afinado para incorporar pasajes de documentos recuperados y responder en funcion de ellos.
- Razonamiento sobre contexto documental: adecuado para preguntas sobre corpus, resumen de documentos y extraccion de informacion.
- Soporte de codigo: el tag `code` indica capacidad de generacion y comprension de codigo fuente.
- Conversacion multi-turno: el tag `conversational` confirma el soporte de dialogos.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura estandar de inferencia.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente RAG sobre documentacion corporativa: el modelo esta afinado especificamente para integrar pasajes recuperados y responder preguntas sobre ellos, por lo que encaja en pipelines de recuperacion semantica mas generacion en empresas con documentacion en espanol o catalan.
- Atencion al cliente multilingue en el mercado europeo: al cubrir 35 idiomas, un unico despliegue puede atender consultas en castellano, catalan, euskera, gallego, frances, aleman, italiano, polaco y otras lenguas sin necesidad de modelos separados.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (5,0 GB) permite ejecutar el modelo en un portatil con 8 GB de RAM o en una GPU de consumo con 6-8 GB de VRAM, lo que facilita prototipado local y pruebas sin infraestructura cloud.
- Generacion de codigo asistida en entornos con requisitos de privacidad: la licencia Apache 2.0 y la posibilidad de ejecucion local permiten integrar el modelo en IDE o pipelines internos sin enviar codigo a servicios externos.
- Traduccion y adaptacion de contenidos entre lenguas europeas: la cobertura de 35 idiomas, incluyendo lenguas de bajos recursos como el euskera, el gallego o el irlandes, lo hace util para traduccion y localizacion de contenidos institucionales.
- Investigacion en procesamiento de lenguaje natural para lenguas europeas: el modelo sirve como base para experimentos academicos sobre RAG, multilingüismo y evaluacion de modelos abiertos en lenguas minorizadas.
- Servicio de inferencia autohospedado con vLLM o TGI: el formato GGUF es compatible con llama.cpp y Ollama, y el modelo base con transformers y servidores estandar, lo que permite montar un endpoint interno sin dependencia de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras), y la busqueda web no aporta resultados especificos para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K 3,4 GB; Q3_K_S 3,9 GB; Q3_K_M 4,1 GB; Q3_K_L 4,4 GB; IQ4_XS 4,6 GB; Q4_K_S 4,8 GB; Q4_K_M 5,0 GB; Q5_K_S 5,6 GB; Q5_K_M 5,7 GB; Q6_K 6,5 GB; Q8_0 8,4 GB; f16 15,6 GB. A estas cifras hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: para f16, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100). Para Q8_0, una GPU con 10-12 GB (RTX 3080/4070 Ti, RTX 4080). Para Q4_K_M, una GPU con 6-8 GB (RTX 3060, RTX 4060, RTX 2070).
- Cabe en GPU de consumo: si. Practicamente cualquier GPU con 8 GB o mas puede ejecutar las cuantizaciones Q4 y Q5. Las cuantizaciones Q2-Q3 caben en GPUs de 4-6 GB o incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El modelo base (safetensors) es compatible con transformers, vLLM y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Salamandra-7b-RAG-v2 (esta ficha) | ~7,8 B | no disponible | 35 (foco europeo) | Apache 2.0 | GGUF, safetensors |
| Mistral-7B-Instruct | ~7,2 B | 32k (v0.3) | Principalmente ingles | Apache 2.0 | GGUF, safetensors |
| Llama-3.1-8B-Instruct | ~8 B | 128k | 8 idiomas oficiales | Llama 3.1 Community | GGUF, safetensors |
| EuroLLM-9B | ~9 B | no disponible | 24 lenguas UE | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de benchmarks comparativos para Salamandra-7b-RAG-v2 en la informacion proporcionada. La principal ventaja diferencial de Salamandra es su cobertura de lenguas europeas de bajos recursos (euskera, gallego, catalan, irlandes) y su afinado especifico para RAG, frente a modelos como Mistral o Llama que priorizan el ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos de genero, nacionalidad y cultura presentes en el corpus.
- Riesgo de alucinacion: presente como en cualquier LLM de 7-8 mil millones de parametros; en tareas RAG, el modelo puede generar afirmaciones no respaldadas por los documentos recuperados si el contexto es ambiguo o insuficiente.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el rendimiento en tareas que requieran ventanas largas.
- Calidad de las cuantizaciones bajas: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S, Q4_K_M y Q8_0 como opciones equilibradas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base original (langtech-innovation/Salamandra-7b-RAG-v2) por si impone condiciones adicionales.
- Idiomas: aunque se listan 35 idiomas, el rendimiento puede variar significativamente entre ellos; las lenguas con menos datos de entrenamiento (por ejemplo, maltes, irlandes o gales) probablemente rindan peor que el espanol o el ingles.
- Caveat de produccion: al ser una cuantizacion de terceros, no hay garantia de equivalencia numerica exacta con el modelo original; para aplicaciones criticas se recomienda validar contra el modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Salamandra-7b-RAG-v2-GGUF
- Modelo base: https://huggingface.co/langtech-innovation/Salamandra-7b-RAG-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Salamandra-7b-RAG-v2-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Salamandra-7b-RAG-v2-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
