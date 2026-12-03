# mradermacher/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-i1-GGUF

## Resumen

KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-i1-GGUF es una cuantización GGUF, generada con imatrix, del modelo KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED publicado por el usuario jakeroxs. El trabajo de cuantización lo firma mradermacher, un conocido distribuidor de cuantizaciones GGUF para llama.cpp. El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con arquitectura etiquetada como `qwen3_5_moe`, 35.505.251.456 parámetros totales y 3.000 millones de parámetros activos por token (el sufijo A3B del nombre), orientado a generación de código y conversación.

La relevancia de esta ficha reside en dos particularidades. Por un lado, incorpora MTP (multi-token prediction), una técnica de decodificación especulativa integrada en el propio modelo que acelera la generación. Por otro, ha sido sometido a un proceso de abliteration, es decir, la eliminación de la dirección de rechazo en el espacio de activaciones, lo que produce una variante sin los filtros de seguridad habituales del modelo original ("uncensored"). Esto tiene implicaciones directas para su uso en producción que se detallan en la sección de limitaciones.

El repositorio ofrece 14 cuantizaciones que van desde i1-Q2_K (13,3 GB) hasta i1-Q6_K (29,3 GB), además del fichero imatrix (0,3 GB) para generar cuantizaciones propias. El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés y chino. El tamaño del repositorio completo es de 279,2 GB, y acumula 13.339 descargas y 6 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con MTP (multi-token prediction) |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | 3 B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repositorio | 279,2 GB |
| Modelo base | jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED |
| Cuantizador | mradermacher (imatrix, quantize_version 2) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 35,5 B de parámetros totales y 3 B activos por token, lo que sitúa la inferencia en un coste computacional cercano al de un modelo denso de 3 B pese a la capacidad de representación de un modelo mucho mayor. El tag `qwen3_5_moe` indica que deriva de la familia Qwen 3.5, y el tag `mtp` señala la incorporación de multi-token prediction, un mecanismo de decodificación especulativa que permite al modelo proponer varios tokens por paso y validarlos en paralelo, reduciendo la latencia de generación.

La variante base ha sido sometida a abliteration, una técnica que identifica la dirección de activación asociada al rechazo de peticiones y la proyecta fuera del espacio de activaciones. El resultado es un modelo "uncensored" que responde a solicitudes que el modelo original rechazaría. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original ni en la variante abliterada. Tampoco se detalla el proceso exacto de cuantización más allá de que emplea imatrix y la versión 2 del pipeline de mradermacher.

## Capacidades

- Generación de código: el modelo está etiquetado explícitamente como `coding` y deriva de la línea KAT-Coder, orientada a tareas de programación.
- Conversación multi-turno: tag `conversational`, con soporte para diálogo.
- Razonamiento multi-paso y uso como agente: la presencia de MTP y la orientación a código sugieren aptitud para flujos agénticos, aunque no se documenta soporte explícito de tool calling o function calling.
- Capacidades multimodales: la model card del cuantizador indica que es un "vision model" y remite a los ficheros mmproj del repositorio estático; no se especifican detalles del encoder visual.
- Decodificación especulativa nativa mediante MTP, que acelera la generación sin un modelo draft separado.
- Multilingüe limitado a inglés y chino según los metadatos.
- Modo sin filtros de rechazo (abliterated), que permite respuestas a peticiones que el modelo original bloquearía.

## Casos de uso

- Asistencia de programación en local: con cuantizaciones i1-Q4_K_M (21,8 GB) o i1-Q5_K_M (25,4 GB) el modelo cabe en GPUs de consumo de gama alta y puede integrarse en editores o CLI para autocompletado y generación de funciones, aprovechando sus 3 B de parámetros activos para mantener latencia baja.
- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y sugerir correcciones en un paso previo al merge; su naturaleza MoE permite ejecutarlo en servidores con una sola GPU profesional.
- Generación de tests unitarios: dado un módulo, el modelo produce casos de prueba; la ventana de contexto (no documentada) condiciona el tamaño de los ficheros que puede procesar de una vez.
- Prototipado de agentes de código: con MTP y decodificación especulativa, es adecuado para bucles agénticos donde la latencia por paso importa, como refactorizaciones iterativas o resolución de issues.
- Investigación sobre abliteration y seguridad: la variante permite estudiar el comportamiento de un modelo sin filtros de rechazo frente al original, comparando tasas de cumplimiento y calidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen de la infraestructura, lo que encaja en auditorías de código propietario.
- Experimentación con cuantizaciones de bajo bit: los ficheros i1-Q2_K e i1-IQ3 permiten probar el modelo en hardware modesto para evaluar la degradación de calidad antes de invertir en más VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el contexto. i1-Q2_K ronda 13,3 GB; i1-Q4_K_M, 21,8 GB; i1-Q5_K_M, 25,4 GB; i1-Q6_K, 29,3 GB. Con contexto largo hay que sumar varios GB de caché KV.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores con contexto amplio; RTX 4090 (24 GB) para i1-Q4_K_M o i1-Q4_K_S; RTX 3090 (24 GB) en el mismo rango.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantizaciones Q4; en 16 GB conviene bajar a IQ3 o Q3_K_S, con pérdida de calidad apreciable.
- Opciones de despliegue: llama.cpp y sus frontends (Ollama, LM Studio, KoboldCpp) para GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si la arquitectura `qwen3_5_moe` está soportada por esas herramientas, extremo no confirmado en la información disponible.
- Latencia y throughput: no disponibles. El uso de MTP debería reducir la latencia por token respecto a un MoE equivalente sin decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED (esta ficha) | 35,5 B | 3 B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen3-Coder-30B-A3B | 30 B | 3 B | no disponible | Apache 2.0 | GGUF, safetensors |
| DeepSeek-Coder-V2-Lite | 16 B | 2,4 B | no disponible | DeepSeek License | safetensors, GGUF |

La comparación con Qwen3-Coder-30B-A3B es la más directa por tamaño y parámetros activos, aunque no se dispone de datos de rendimiento de ninguno de los dos en la información proporcionada. DeepSeek-Coder-V2-Lite es una alternativa de menor tamaño con licencia más restrictiva. No se dispone de benchmarks comparativos publicados en esta ficha.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la dirección de rechazo, por lo que puede generar contenido dañino, ilegal o inseguro que el original bloquearía. No es apto para aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede inventar APIs, funciones o referencias en código.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar tareas con documentos largos sin pruebas previas.
- Cuantizaciones de baja precisión: i1-Q2_K e i1-Q3 pueden degradar notablemente la calidad del código generado; conviene validar con Q4 o superior.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin filtros recae en el desplegador.
- Visión: la model card menciona que es un modelo de visión, pero no detalla el encoder ni los requisitos de los ficheros mmproj, que residen en el repositorio estático.
- Soporte de tooling: no se confirma soporte de tool calling ni de plantillas de chat específicas en la documentación disponible.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-i1-GGUF
- Modelo base: https://huggingface.co/jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
