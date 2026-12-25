# mradermacher/finerich_8B-GGUF

## Resumen

finerich_8B es un modelo multimodal de 8.190.735.360 parametros (~8,19 B) orientado a comprension de documentos, reconocimiento optico de caracteres (OCR), visual grounding y respuesta a preguntas visuales (VQA). El modelo original lo desarrolla inclusionAI y esta publicado en Hugging Face bajo el identificador `inclusionAI/finerich_8B`; la version resenada aqui es la cuantizacion en formato GGUF realizada por mradermacher (`mradermacher/finerich_8B-GGUF`), publicada el 22 de diciembre de 2026.

La relevancia de esta variante radica en que traduce un modelo multimodal de 8,19 B a GGUF con 13 niveles de cuantizacion (desde Q2_K de 3,4 GB hasta f16 de 16,5 GB) mas dos ficheros mmproj (Q8_0 de 0,9 GB y f16 de 1,3 GB) para el proyector multimodal. Esto permite ejecutar tareas de OCR y VQA en GPUs de consumo y en CPU mediante llama.cpp, algo imposible con los pesos originales en precision completa.

La model card de la cuantizacion identifica el entrenamiento con GRPO (Group Relative Policy Optimization) y un pipeline de `visual-question-answering`. No obstante, la informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es escasa y se detalla como "no disponible" en los campos correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal; el repo incluye proyector mmproj) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16. Ademas, variantes ponderadas/iMatrix (i1) en `mradermacher/finerich_8B-i1-GGUF` |
| Idiomas soportados | en (segun metadatos de la model card); no se detallan otros idiomas |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica); modelo base en transformers/safetensors en `inclusionAI/finerich_8B` |

## Arquitectura y entrenamiento

No hay informacion publicada en la documentacion disponible sobre el tipo de backbone (transformer denso, MoE o hibrido), el numero de capas, la dimension de atencion ni la ventana de contexto. Los metadatos indican que se trata de un modelo multimodal con proyector de vision (los ficheros `mmproj-*` de 0,9 y 1,3 GB confirman la existencia de un componente de vision acoplado a un LLM). El pipeline declarado en el Hub es `visual-question-answering` y los tags incluyen `document-understanding`, `optical-character-recognition` y `visual-grounding`.

Respecto al entrenamiento, la unica señal tecnica es el tag `grpo`, que sugiere un ajuste con Group Relative Policy Optimization (una variante de RL con recompensas por grupo, habitual en modelos con razonamiento visual). No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si ha habido fases previas de SFT o DPO. La cuantizacion de mradermacher es estatica (version 2, `output_tensor_quantised: 1`) y no aplica imatrix; para las variantes ponderadas remite al repositorio `finerich_8B-i1-GGUF`.

## Capacidades

- Comprension de documentos: extraccion de texto y estructura de imagenes de documentos segun los tags `document-understanding`.
- Reconocimiento optico de caracteres (OCR) sobre imagenes.
- Visual grounding: localizacion de objetos o regiones relevantes en una imagen.
- Respuesta a preguntas visuales (VQA) en modo conversacional, con soporte multi-turno segun el tag `conversational`.
- Integracion en entornos compatibles con `endpoints_compatible` (API compatible con el formato de endpoints de Hugging Face).
- Capacidad de razonamiento potenciada por entrenamiento con GRPO (segun el tag), aunque no se documentan ejemplos ni metricas.
- No se documentan capacidades de tool calling, agentes, codigo, matematicas, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo recibe la imagen del documento y devuelve campos extraidos (importe, fecha, emisor) mediante VQA multimodal; su tamano de 8,19 B permite desplegarlo en un servidor modesto con la cuantizacion Q4_K_M de 5,1 GB.
- Extraccion de datos de formularios escaneados en flujos batch: con OCR integrado y visual grounding, se puede localizar cada campo en la imagen y devolver su valor, lo que simplifica la validacion posterior.
- Localizacion de regiones en capturas de pantalla: visual grounding permite devolver coordenadas o descripciones de elementos de interfaz para automatizacion de pruebas o accesibilidad.
- Asistencia a lectura de documentos en aplicaciones de escritorio: al disponer de GGUF Q4_K_S (4,9 GB) y proyector mmproj Q8_0 (0,9 GB), puede ejecutarse en un portatil con GPU de 8 GB en local mediante llama.cpp.
- Clasificacion y resumen de documentos en archivos historicos: el modelo responde preguntas sobre el contenido visual de paginas escaneadas sin necesidad de un pipeline OCR separado.
- Prototipado de asistentes visuales en CPU: las cuantizaciones Q2_K (3,4 GB) y Q3_K_S (3,9 GB) permiten pruebas funcionales en entornos sin GPU, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sumando pesos + proyector mmproj + overhead de contexto): aproximadamente 4,5 GB con Q2_K + mmproj Q8_0; 6,3 GB con Q4_K_M + mmproj Q8_0; 7,4 GB con Q5_K_M + mmproj Q8_0; 10 GB con Q8_0 + mmproj Q8_0; 18 GB con f16 + mmproj f16.
- GPUs recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 4090 o A100/H100 solo aportan margen para contexto largo o mayor concurrencia, no son necesarias.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con Q4_K_S o Q4_K_M; con Q8_0 se recomienda 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores GGUF compatibles; para el modelo base en transformers, vLLM o TGI (no confirmado en la documentacion disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| finerich_8B (GGUF, mradermacher) | 8,19 B | no disponible | no disponible | GGUF | Este modelo; 13 cuantizaciones |
| inclusionAI/finerich_8B (base) | 8,19 B | no disponible | no disponible | transformers/safetensors | Modelo original, requiere GPU mayor |
| Otras alternativas de OCR/VQA de ~8 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion verificada sobre modelos comparables de la misma categoria en la documentacion proporcionada; la comparativa se limita a la relacion entre el modelo base y su version cuantizada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de un uso comercial es imprescindible consultar la licencia del modelo base `inclusionAI/finerich_8B`.
- Los unicos idiomas declarados son ingles; el rendimiento en castellano no esta documentado.
- No se conocen la longitud de contexto ni las tasas de alucinacion, por lo que en extraccion de documentos conviene validar los campos extraidos.
- Las cuantizaciones Q2_K y Q3_K_S reducen la calidad; para OCR sobre documentos densos se recomienda Q4_K_M o superior.
- El proyector multimodal (mmproj) debe descargarse y cargarse junto con los pesos; sin el, el modelo no procesa imagenes.
- El modelo tiene 1 like y 1752 descargas en el momento de la consulta, con poca validacion de la comunidad; conviene evaluarlo con un conjunto propio antes de produccion.
- El entrenamiento con GRPO puede inducir respuestas mas largas o razonamientos extensos; no se documenta un modo de razonamiento controlable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/finerich_8B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_8B
- Variantes ponderadas (i1): https://huggingface.co/mradermacher/finerich_8B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#finerich_8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora (nethype GmbH): https://www.nethype.de/
