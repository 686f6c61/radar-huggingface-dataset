# mradermacher/Swift-Qwen4-35B-A3B-LiberShift-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-GGUF es la coleccion de cuantizaciones GGUF estaticas del modelo akumaburn/Swift-Qwen4-35B-A3B-LiberShift, publicadas por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos por token segun la nomenclatura del nombre, afinado para eliminar los mecanismos de rechazo (abliterated/uncensored) y con soporte de multi-token prediction (MTP). El repositorio incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de ficheros mmproj para el proyector multimodal.

El modelo esta etiquetado como "research-only" y su licencia declarada es Apache 2.0. Los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos (una discrepancia respecto al "35B" del nombre, probablemente por incluir el proyector o pesos no activos), y un tamano total del repositorio de 413 GB. Esta ficha describe la variante GGUF, orientada a inferencia local con llama.cpp, Ollama y motores compatibles.

Su relevancia actual radica en que permite ejecutar un MoE de gran tamano con solo 3B de parametros activos en hardware de consumo, con cuantizaciones de 25-42 GB que caben en GPUs de 24-48 GB o en configuraciones con offload a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4, con MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun el nombre del modelo |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (etiqueta research-only en los tags) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts de la familia Qwen4, con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia pese al tamano total. Incorpora multi-token prediction (MTP), una tecnica que permite predecir varios tokens por paso y acelerar la decodificacion. La variante "LiberShift" aplica tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir un modelo "uncensored".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El repo incluye ficheros mmproj, lo que indica que el modelo base es multimodal (proyector de vision), aunque no se detalla la arquitectura del componente visual. Los detalles del proceso de abliteration y del afinado LiberShift no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline conversational).
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen4, aunque no verificadas en esta ficha.
- Capacidades multimodales: la presencia de ficheros mmproj sugiere soporte de entrada de imagenes con llama.cpp.
- Multi-token prediction (MTP) para acelerar la generacion.
- Comportamiento sin rechazos (abliterated/uncensored): responde a peticiones que modelos alineados rechazarian.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas frente a la version alineada del mismo Qwen4, util en laboratorios de interpretabilidad.
- Inferencia local en GPU de consumo: con Q4_K_M (36,7 GB) puede ejecutarse en una RTX 4090 de 24 GB solo con offload parcial a CPU, o en una A6000/RTX 6000 Ada de 48 GB de forma completa, gracias a los 3B activos.
- Generacion de texto creativo sin filtros editoriales: escritura de ficcion, guiones o contenido donde los filtros de rechazo de modelos alineados resultan limitantes, en un entorno controlado de investigacion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 cuantizaciones distintas, ideal para medir el impacto de la cuantizacion en perplejidad y calidad generativa sobre un mismo MoE.
- Prototipado de pipelines multimodales con llama.cpp: los ficheros mmproj permiten probar entrada de imagenes en entornos locales sin dependencias de servidores.
- Analisis de jailbreaks y robustez: como modelo abliterated, sirve para construir conjuntos de datos de ataques y estudiar la eficacia de defensas en otros modelos.
- Despliegue en servidores con endpoints compatibles: el tag endpoints_compatible indica compatibilidad con APIs tipo OpenAI, util para pruebas internas de agentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Anadir 0,7-1,0 GB si se usa el proyector multimodal.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB para cuantizaciones Q4/Q5 completas; Q8_0 requiere ~64 GB (H100 80 GB o dos GPU de 48 GB).
- GPU de consumo: Q4_K_M (36,7 GB) no cabe en una RTX 4090 de 24 GB sin offload a CPU; Q2_K (25,7 GB) queda muy justa y requiere offload parcial. Con 3B activos, el offload de expertos a CPU es viable con penalizacion moderada de latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere APIs tipo OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 (research-only) | Abliterated, multimodal, MTP |
| Qwen4-35B-A3B (base alineado) | 35B totales / 3B activos | no disponible | no disponible | Version no abliterated del mismo linaje |
| Qwen3-30B-A3B | 30B totales / 3B activos | no disponible | no disponible | MoE de generacion anterior de la misma familia |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32k | Apache 2.0 | MoE clasico con mas parametros activos |

La comparativa con Qwen3-30B-A3B y Mixtral es orientativa: no se dispone de datos de rendimiento del modelo descrito para comparar calidad.

## Limitaciones y advertencias

- Etiqueta "research-only": pese a la licencia Apache 2.0, el autor la restringe a investigacion; conviene revisar los terminos del modelo base antes de uso comercial.
- Modelo abliterated/uncensored: no aplica filtros de seguridad, por lo que puede generar contenido sensible, ofensivo o peligroso; no es apto para produccion orientada al publico sin capas de moderacion.
- Riesgo de alucinacion: inherente a los LLM; no hay evaluaciones publicadas que cuantifiquen su fiabilidad.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado.
- Discrepancia de parametros: el nombre indica 35B pero los metadatos del Hub registran 56,4B, lo que puede afectar a los requisitos reales de memoria.
- Longitud de contexto no disponible: impide planificar casos de uso con ventanas largas.
- Repositorio de 413 GB: la descarga completa es inviable en muchos entornos; conviene bajar solo la cuantizacion necesaria.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio.
- Sin benchmarks ni datos de entrenamiento: la evaluacion previa al despliegue corre a cargo del usuario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-LiberShift-GGUF
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-LiberShift-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
