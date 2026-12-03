# mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF es una cuantizacion GGUF del modelo llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2, un derivado "abliterated"/"decensored" de la familia Qwen 3.8 de 27.000 millones de parametros. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF (estaticas e imatrix) para la comunidad de inferencia local. El modelo base pertenece a la estirpe Qwen y conserva, segun los tags, el mecanismo Native MTP (Multi-Token Prediction) del modelo original.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo artefacto: un modelo de ~27B con licencia Apache 2.0, la eliminacion de los mecanismos de rechazo (abliteration) mediante la tecnica "heretic", y la preservacion del modulo MTP nativo, que permite decodificacion especulativa integrada. El resultado es un modelo orientado a conversacion sin restricciones de contenido, pensado para despliegue local en formato GGUF.

Las cuantizaciones i1 (imatrix) publicadas cubren desde Q2_K (11,3 GB) hasta Q6_K (22,5 GB), lo que permite ajustar el modelo a distintos presupuestos de VRAM. El autor advierte que se trata de un modelo de vision, con los ficheros mmproj alojados en el repositorio de cuantizaciones estaticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen (detalles exactos no disponibles); incluye modulo Native MTP |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio aparte |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 27,3B parametros derivado de Qwen 3.8, sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) etiquetado como "heretic". Segun los tags del repositorio, el modelo conserva el mecanismo Native MTP (Multi-Token Prediction) del original, lo que habilita decodificacion especulativa a nivel de modelo sin necesidad de un draft model separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo base.

Esta publicacion concreta es una cuantizacion, no un entrenamiento: mradermacher aplica cuantizacion post-entrenamiento con matrices de importancia (imatrix) calculadas sobre el modelo original, siguiendo su flujo habitual de cuantizacion "i1". El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que Q4_K_S es el punto optimo de relacion tamano/velocidad/calidad mientras que Q4_K_M es la opcion recomendada por velocidad.

## Capacidades

- Generacion de texto conversacional multi-turno, sin los filtros de rechazo del modelo original (abliterated/decensored).
- Razonamiento y generacion de codigo heredados del modelo base Qwen 3.8 (capacidades especificas no documentadas en la informacion disponible).
- Vision: el autor indica explicitamente que es un modelo de vision; los ficheros mmproj estan en el repositorio de cuantizaciones estaticas.
- Decodificacion especulativa nativa mediante el modulo MTP preservado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles (en).
- Formato compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.

## Casos de uso

- Generacion creativa sin restricciones: escritura de ficcion, guiones y narrativa que requiera tematicas adultas o controvertidas que los modelos alineados rechazan; el proceso de abliteration elimina los rechazos sistematicos.
- Investigacion sobre alineacion y seguridad: estudio del comportamiento de modelos abliterated frente a sus versiones alineadas, midiendo la degradacion de capacidades y los cambios en la distribucion de respuestas ante prompts sensibles.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,7 GB) cabe en GPUs consumer de 24 GB (RTX 3090/4090) usando llama.cpp u Ollama, permitiendo inferencia privada sin conexion.
- Procesamiento de documentos con vision: al ser un modelo multimodal, puede emplearse para extraer y describir contenido de imagenes en pipelines locales, cargando el mmproj junto al GGUF.
- Aceleracion de inferencia con MTP: el modulo Native MTP preservado permite activar decodificacion especulativa para aumentar el throughput en servidores con llama.cpp, reduciendo la latencia por token en generacion larga.
- Prototipado de asistentes conversacionales de dominio especifico: ajuste o prompting sobre el modelo cuantizado para chatbots internos donde el contenido filtrado por politicas de seguridad resulte un impedimento operativo.
- Experimentacion con cuantizaciones: el fichero imatrix publicado permite a investigadores generar sus propias cuantizaciones con distintos equilibrios de calidad y tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos): Q2_K ~11,3 GB; IQ3_M ~13,1 GB; IQ4_XS ~15,6 GB; Q4_K_S ~15,9 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB. Anadir margen para contexto KV cache (no disponible el tamano de contexto).
- GPU recomendadas: A100 40/80 GB o H100 para Q6_K con contexto largo; RTX 4090/3090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K con contexto moderado; GPUs de 16 GB (RTX 4080, A4000) para IQ3_M/IQ4_XS.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con cuantizaciones IQ3/IQ4.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no soportan GGUF de forma nativa completa (no confirmado para este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; el modulo MTP deberia mejorar el throughput en decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF (i1) | Abliterated, MTP nativo, vision |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar de esta ficha |
| mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF (estatico) | Misma cuantizacion en variante estatica, incluye mmproj |
| Qwen 3.8 27B original (referencia de familia) | 27,3B | no disponible | no disponible | no disponible | Modelo alineado del que deriva; datos no verificados en esta busqueda |

## Limitaciones y advertencias

- El proceso de abliteration degrada las capacidades del modelo respecto al original y elimina los rechazos de seguridad: puede generar contenido danino, ilegal o sexual sin filtro. No apto para aplicaciones orientadas al publico general sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por la perdida de calidad asociada a la abliteration y a las cuantizaciones de baja precision (Q2_K, Q3_K_S).
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada en la informacion disponible; verificar en el modelo base antes de desplegar en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated conlleva riesgos legales y reputacionales por el contenido que puede generar; se recomienda revision legal y moderacion de salida.
- Las cuantizaciones i1 requieren un runtime reciente de llama.cpp que soporte el formato imatrix; las versiones antiguas pueden no cargarlas.
- El repositorio i1 no incluye los ficheros mmproj; para usar la vision hay que descargarlos del repositorio estatico.
- Solo 1 like y 17.580 descargas en el momento de la consulta: ecosistema de validacion muy limitado, sin evaluaciones independientes publicadas.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH (patrocinador del autor): https://www.nethype.de/
