# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF es la version cuantizada en formato GGUF del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, un derivado "abliterated" y "uncensored" de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El autor de la cuantizacion es mradermacher, un conocido publicador de versiones GGUF para llama.cpp, mientras que el modelo base lo firma OS-Software. El objetivo del modelo base es eliminar o atenuar los mecanismos de rechazo y alineacion del modelo original mediante tecnicas de abliteration, de modo que responda a practicamente cualquier prompt sin filtros de seguridad.

La relevancia de esta publicacion es doble: por un lado, ofrece variantes GGUF listas para usar con llama.cpp, Ollama, LM Studio y otros runners locales; por otro, incluye un suplemento multimodal (mmproj) que sugiere capacidad de vision en el modelo base. El nombre indica 35B de parametros totales con 3B activos por token (MoE), aunque los metadatos de safetensors del repo base reportan 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta.

La licencia declarada es Apache 2.0, los idiomas soportados son ingles y japones, y el repo ocupa 413 GB en total. Al tratarse de una cuantizacion estatica sin imatrix, las versiones de baja precision (Q2_K, Q3_K) pueden degradar la calidad mas de lo habitual en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun tags del repo |
| Parametros totales | 56.376.690.560 (safetensors del modelo base); el nombre indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts, tal y como indican los tags `moe` y la nomenclatura `A3B` (3B parametros activos por token sobre un total nominal de 35B). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La variante "Heretic" y "Uncensored" sugiere la aplicacion de tecnicas de abliteration (abliterated), un procedimiento que identifica y neutraliza direcciones en el espacio de activaciones asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder.

La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se trata de cuantizaciones estaticas: el autor indica explicitamente que las versiones con imatrix o ponderadas no estan disponibles en el momento de la publicacion. El repo incluye ademas dos suplementos multimodales (mmproj-Q8_0 y mmproj-f16), lo que implica que el modelo base incorpora un proyector visual y, por tanto, capacidad de procesamiento de imagenes.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Razonamiento y generacion de codigo heredados del modelo Qwen4 base (no verificado en esta ficha).
- Procesamiento multimodal: la presencia de ficheros mmproj indica soporte de vision (imagen + texto).
- Respuestas sin filtros de seguridad: el ajuste uncensored/abliterated elimina o reduce los rechazos.
- Soporte multilingue limitado a ingles y japones segun la model card.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como API.
- No se especifica soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varian las respuestas tras la abliteration frente al Qwen4 original, util para trabajos academicos sobre robustez de filtros.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas sensibles que los modelos alineados rechazan, en un entorno controlado.
- Procesamiento de documentos con imagenes: gracias al suplemento mmproj, se puede usar para OCR, descripcion de figuras o extraccion de datos de capturas y diagramas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) permiten ejecutar el modelo en maquinas con 48 GB de RAM o VRAM, usando llama.cpp u Ollama.
- Analisis de contenido en japones e ingles: util para tareas de traduccion, resumen o clasificacion en ambos idiomas.
- Experimentacion con MoE en produccion: los 3B parametros activos reducen el coste computacional por token frente a un modelo denso de 35B, lo que lo hace atractivo para prototipos de bajo presupuesto.
- Red teaming y evaluacion de riesgos: permite generar respuestas adversarias para probar clasificadores y sistemas de moderacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K ~25,7 GB; Q4_K_M ~36,7 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Añadir ~0,7-1,0 GB si se usa el proyector multimodal.
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0; RTX 6000 Ada (48 GB) o A6000 para Q4_K_M; RTX 4090 (24 GB) solo permite Q2_K con offloading parcial o cuantizaciones inferiores no publicadas.
- En consumer GPU: cabe en RTX 4090 (24 GB) unicamente con Q2_K y offloading de capas a RAM; en RTX 3090/4090 conviene combinar VRAM y RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runner compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si soporta la arquitectura MoE de Qwen4.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, se espera un throughput por token notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (este) | 35B nominales / 3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Variante uncensored con vision |
| Qwen4-35B-A3B (original, referencia) | 35B / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo alineado de referencia |
| Modelos densos ~30-35B uncensored (familia generica) | ~30-35B | variable | variable | GGUF | Mayor coste por token al no ser MoE |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La abliteration no elimina por completo los sesgos del modelo original; puede aumentar la toxicidad, la desinformacion y la generacion de contenido danino.
- Riesgo elevado de alucinacion, especialmente en temas de actualidad o especializados, al no haberse documentado el proceso de entrenamiento.
- El soporte idiomatico se limita a ingles y japones; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o los terminos de uso de la plataforma de despliegue.
- No se recomienda su uso en produccion orientada a usuarios finales sin una capa de moderacion propia.
- Discrepancia entre el nombre (35B) y los parametros reales reportados (56,4B), lo que puede afectar a la planificacion de recursos.
- Las cuantizaciones Q2_K y Q3_K son estaticas y sin imatrix, con perdida de calidad potencialmente significativa.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor: https://www.nethype.de/
