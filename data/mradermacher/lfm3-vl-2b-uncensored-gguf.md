# mradermacher/LFM3-VL-2B-Uncensored-GGUF

## Resumen

LFM3-VL-2B-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo multimodal LFM3-VL-2B-Uncensored-Archive, publicado por el usuario mradermacher a partir del modelo base de GCSA-AiLab. Se trata de un modelo de vision-lenguaje (VL) de aproximadamente 1.728 millones de parametros, orientado a despliegue en dispositivos de borde (edge) y con una variante "uncensored" que elimina total o parcialmente los filtros de rechazo del modelo original.

El modelo esta etiquetado con la arquitectura lfm3_vl y la tecnica abliterix, lo que indica que la version sin censura se ha obtenido mediante abliteration (ablacion de direcciones de rechazo en los pesos). Soporta conversacion multi-turno y entrada multimodal (imagenes y texto), con idiomas declarados ingles y chino. Su relevancia actual radica en que ofrece capacidades de vision-lenguaje en un tamano muy reducido (menos de 2.000 millones de parametros), lo que permite ejecutarlo en GPU de consumo, portatiles y dispositivos embebidos mediante llama.cpp u Ollama.

El repositorio incluye cuantizaciones desde Q2_K (0,9 GB) hasta f16 (3,6 GB), ademas de dos ficheros mmproj (proyector multimodal) en Q8_0 y f16. La licencia es lfm1.0, una licencia propietaria con restricciones que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (transformer multimodal vision-lenguaje, segun etiqueta del modelo) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como lfm3_vl, una arquitectura de vision-lenguaje (VL) que combina un codificador visual con un modelo de lenguaje, segun se deduce de la presencia de ficheros mmproj (proyector multimodal) necesarios para el procesamiento de imagenes en llama.cpp. El modelo base es GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive, del que mradermacher genera cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf).

La variante "Uncensored" se ha producido mediante abliteration (etiqueta abliterix), una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones en los pesos del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Comprension de imagenes y texto (modelo vision-lenguaje con proyector multimodal mmproj).
- Razonamiento y respuesta a instrucciones en ingles y chino.
- Capacidad de ejecucion en dispositivos de borde (etiqueta edge) gracias a su tamano reducido.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Comportamiento sin filtros de rechazo (variante uncensored por abliteration).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo puede desplegarse en portatiles, mini-PC o dispositivos embebidos con llama.cpp para describir imagenes, responder preguntas sobre capturas o analizar documentos escaneados, gracias a su tamano inferior a 2.000 millones de parametros y cuantizaciones desde 0,9 GB.
- Atencion al cliente multimodal: integrado en un chatbot que recibe imagenes de productos o errores y genera respuestas en ingles o chino, aprovechando la capacidad conversacional multi-turno y el bajo coste de inferencia.
- Clasificacion y etiquetado de imagenes en pipelines internos: el modelo puede generar descripciones o etiquetas textuales para catalogos, moderacion de contenido o indexacion de archivos visuales en entornos con recursos limitados.
- Prototipado rapido de aplicaciones VL: investigadores que necesitan validar ideas de vision-lenguaje sin acceso a GPU de datacenter pueden usar las cuantizaciones Q4_K_M o Q5_K_M (1,2-1,4 GB) en una RTX 4090 o incluso en CPU.
- Analisis de documentos y formularios: extraccion de informacion de imagenes de recibos, formularios o capturas mediante prompts en ingles o chino, con despliegue local para preservar la privacidad de los datos.
- Investigacion sobre abliteration y seguridad de modelos: la variante uncensored sirve como caso de estudio para evaluar el efecto de la ablacion de direcciones de rechazo en modelos pequenos, comparando respuestas frente al modelo original.
- Generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada; no se documenta rendimiento en tareas de programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (Q2_K) y 3,6 GB (f16) para los pesos del modelo, mas 0,3-0,5 GB adicionales para el proyector multimodal mmproj (Q8_0 o f16). En la practica, Q4_K_M (1,2 GB) o Q5_K_M (1,4 GB) son las opciones recomendadas por el autor.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas pueden ejecutarlo. En datacenter, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers. No se menciona soporte explicito de vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF (este) | ~1,73 B | no disponible | lfm1.0 | GGUF | Vision-lenguaje, uncensored, edge |
| LFM3-VL-2B-Uncensored-Archive (base) | ~1,73 B | no disponible | lfm1.0 | transformers | Modelo base sin cuantizar |
| LFM3-VL-2B-Uncensored-i1-GGUF | ~1,73 B | no disponible | lfm1.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix del mismo autor |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" ha sido modificada mediante abliteration para eliminar filtros de rechazo; esto puede aumentar el riesgo de generar contenido danino, sesgado o inapropiado, y reduce las salvaguardas de seguridad del modelo original.
- Riesgo de alucinacion: como modelo de ~1,73 B de parametros, la capacidad de razonamiento y factualidad es limitada en comparacion con modelos de mayor tamano; no se han publicado benchmarks que cuantifiquen este riesgo.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de conversaciones o documentos largos.
- Restricciones de licencia: la licencia lfm1.0 es propietaria y con condiciones; debe revisarse el enlace LICENSE antes de cualquier uso comercial o redistribucion.
- Caveat para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S, Q4_K_M o Q8_0 para un equilibrio calidad/velocidad.
- El modelo no incluye el proyector multimodal en el fichero principal; es necesario descargar tambien el mmproj correspondiente para tareas de vision.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#LFM3-VL-2B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
