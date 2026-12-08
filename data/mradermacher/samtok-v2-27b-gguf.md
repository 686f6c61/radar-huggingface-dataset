# mradermacher/SAMTok-v2-27B-GGUF

## Resumen

SAMTok-v2-27B es un modelo multimodal vision-lenguaje desarrollado por MSALabPKU y distribuido en formato GGUF por mradermacher. Está especializado en tareas de segmentación visual (segmentation), segmentación referida por lenguaje (referring-segmentation), captioning denso con anclaje visual (dense-grounded-captioning), captioning de regiones y prompting visual. Con 26.935.473.664 parámetros (aproximadamente 27B), se construye sobre una arquitectura etiquetada como qwen3_5 en los metadatos, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada para tareas de visión y segmentación.

El modelo resuelve el problema de conectar lenguaje natural con regiones concretas de una imagen: dada una instrucción textual, puede localizar objetos, generar máscaras de segmentación y producir descripciones densas ancladas a regiones específicas. Esto lo sitúa en la categoría de modelos vision-language orientados a comprensión espacial fina, más allá del captioning global o el VQA convencional.

Esta ficha cubre la versión cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y formatos compatibles. La licencia Apache 2.0 y el soporte multilingüe (inglés, chino y otros) lo hacen relevante para despliegues comerciales y de investigación que requieran segmentación guiada por lenguaje sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base etiquetada como qwen3_5) |
| Parametros totales | 26.935.473.664 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en safetensors |
| Tamano del repo | 190.1 GB |
| Modelo base | MSALabPKU/SAMTok-v2-27B |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta qwen3_5 en los metadatos, que apunta a una base de la familia Qwen 3.5 adaptada para tareas multimodales. El modelo combina un codificador visual con un decodificador de lenguaje para realizar segmentacion referida, captioning denso con anclaje y captioning de regiones. La presencia de un componente mmproj (multi-modal projector) en las cuantizaciones confirma la separacion entre torre visual y modelo de lenguaje, con un proyector que alinea embeddings visuales con el espacio del lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del repositorio cuantizado es una ficha de distribucion de mradermacher y no incluye la descripcion tecnica completa del modelo original, por lo que estos datos deben consultarse en el repositorio base MSALabPKU/SAMTok-v2-27B.

## Capacidades

- Segmentacion visual: genera mascaras de segmentacion a partir de imagenes, incluyendo segmentacion referida por lenguaje natural (referring-segmentation).
- Captioning denso con anclaje (dense-grounded-captioning): produce descripciones detalladas vinculadas a regiones concretas de la imagen.
- Captioning de regiones: describe areas especificas indicadas por el usuario o por coordenadas.
- Prompting visual: acepta indicaciones visuales (visual-prompt) para guiar la generacion.
- Comprension vision-lenguaje multimodal: integra imagen y texto en una unica conversacion (tag conversational).
- Soporte multilingue: ingles, chino y otros idiomas (multilingual).
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con APIs de inferencia estandar.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar mascaras de segmentacion y captions densos anclados para acelerar el etiquetado de imagenes en pipelines de entrenamiento de modelos de percepcion.
- Edicion de imagen guiada por texto: dada una instruccion como "selecciona el coche rojo", el modelo devuelve la region correspondiente, utilizable en herramientas de retoque o composicion.
- Analisis de imagenes medicas o satelitales: la segmentacion referida permite localizar estructuras concretas descritas en lenguaje natural, apoyando tareas de triaje o revision asistida.
- Accesibilidad: generacion de descripciones densas y localizadas de imagenes para lectores de pantalla que necesiten detallar regiones especificas.
- Comercio electronico: extraccion de regiones de producto en fotografias y generacion de descripciones ancladas para fichas de catalogo.
- Robotica y navegacion asistida: localizacion de objetos descritos por el usuario en el campo visual del robot, aprovechando la segmentacion referida para planificacion de agarre o movimiento.
- Moderacion de contenido visual: deteccion y descripcion de regiones concretas de una imagen para revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K (~11,2 GB): viable en GPU de 16 GB con contexto moderado.
  - Q4_K_M (~16,9 GB): requiere 24 GB o mas (RTX 3090/4090, A5000).
  - Q6_K (~22,2 GB): requiere 24-32 GB.
  - Q8_0 (~28,8 GB): requiere 32 GB o mas (A100 40 GB, RTX 6000 Ada).
  - El proyector multimodal anade 0,7-1,0 GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A100 40/80 GB o H100 para Q8_0 y contexto largo; RTX 3090 como alternativa economica en Q4.
- Cabe en GPU de consumo: si, en configuraciones Q2_K a Q4_K_M con GPUs de 16-24 GB; las cuantizaciones altas requieren hardware profesional.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM y TGI requieren el modelo base en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SAMTok-v2-27B (esta ficha) | ~27B | no disponible | Apache 2.0 | GGUF, safetensors | Segmentacion referida y captioning denso |
| Qwen2.5-VL-32B | ~32B | 128K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF (comunidad) | Vision-lenguaje generalista, sin segmentacion nativa |
| InternVL2.5-26B | ~26B | no disponible | MIT (segun version) | safetensors | Vision-lenguaje generalista |
| SAM 2 (Meta) | ~0,2-0,6B | no aplica | Apache 2.0 | safetensors | Segmentacion pura, sin lenguaje generativo |

La comparativa se basa en categorias generales; no se dispone de datos de benchmarks del modelo para establecer comparaciones cuantitativas. SAMTok-v2 se diferencia por combinar segmentacion referida con generacion de lenguaje en un unico modelo de ~27B, frente a modelos generalistas de vision-lenguaje o segmentadores puros.

## Limitaciones y advertencias

- No se han publicado datos de sesgos en la informacion disponible; al ser un modelo multilingue entrenado presumiblemente con datos web, es probable que herede sesgos de genero, raza y cultura, pero no se documentan.
- Riesgo de alucinacion en captions y descripciones de regiones: el modelo puede describir objetos o atributos inexistentes, especialmente en imagenes ambiguas o de baja resolucion.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones multi-turno o imagenes de alta resolucion.
- El soporte de idiomas se limita a ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado y podria ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y de los datos de entrenamiento.
- Las cuantizaciones GGUF de baja precision (Q2_K, Q3_K_S) degradan la calidad de segmentacion y captioning; para produccion se recomienda Q4_K_M o superior.
- El repositorio cuantizado no incluye la model card tecnica completa; los detalles de entrenamiento y evaluacion deben consultarse en el modelo base.
- No se documenta soporte de tool calling ni agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAMTok-v2-27B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-27B
- Pagina de descargas del autor: https://hf.tst.eu/model#SAMTok-v2-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
