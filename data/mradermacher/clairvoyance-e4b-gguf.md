# mradermacher/Clairvoyance-e4b-GGUF

## Resumen

Clairvoyance-e4b-GGUF es la version cuantizada en formato GGUF del modelo Clairvoyance-e4b, publicado por el usuario sumergoconicio y convertido a GGUF por mradermacher. Se trata de un modelo multimodal (texto e imagen, segun las etiquetas de la model card) derivado de la familia Nemotron 3.5 de NVIDIA y con arquitectura de tipo Gemma 4, segun los tags del repositorio. El modelo base incorpora un adaptador LoRA y esta orientado a tareas conversacionales y de razonamiento multimodal.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas listas para usar en entornos con recursos limitados: desde Q2_K (4,5 GB) hasta f16 (15,1 GB), ademas de los ficheros mmproj necesarios para el procesamiento de imagenes. El modelo soporta 34 idiomas, incluido el castellano, y se distribuye bajo licencia OpenMDW 1.1.

El repositorio tiene un tamano total de 26,1 GB y no registra descargas ni likes en el momento de la consulta. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa, por lo que varios apartados de esta ficha indican explicitamente "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con adaptador LoRA (familia Nemotron 3.5 / Gemma 4, segun tags) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | 34: en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | GGUF (cuantizaciones estaticas) y mmproj para multimodal |

## Arquitectura y entrenamiento

La model card solo indica que el modelo deriva de sumergoconicio/Clairvoyance-e4b, que emplea un adaptador LoRA y que esta construido sobre la familia Nemotron 3.5 de NVIDIA con arquitectura Gemma 4, segun los tags. El caracter multimodal se confirma por la presencia de ficheros mmproj (proyector multimodal) en el repositorio. No se especifica el numero de capas, dimensiones de atencion, mecanismo de atencion ni si existe mezcla de expertos.

En cuanto a los datos de entrenamiento, los tags referencian los conjuntos nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3, lo que sugiere un pipeline de preentrenamiento y postentrenamiento de NVIDIA, pero no se detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en 34 idiomas, incluido el castellano.
- Procesamiento multimodal de imagenes mediante los ficheros mmproj (Q8_0 y f16).
- Razonamiento y respuesta a instrucciones, segun la orientacion conversacional del modelo.
- Capacidad de adaptacion mediante LoRA en el modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional multilingue: el modelo cubre 34 idiomas, lo que permite desplegar un chatbot que atienda usuarios en castellano, ingles, aleman, frances, arabe o chino sin cambiar de modelo, usando la cuantizacion Q4_K_S (5,3 GB) para entornos con GPU de gama media.
- Analisis de imagenes en local: gracias a los ficheros mmproj, se puede integrar en aplicaciones de escritorio que describan capturas, documentos escaneados o fotos sin enviar datos a la nube, ejecutando la variante Q4_K_S junto con mmproj-Q8_0.
- Prototipado rapido en portatiles: la cuantizacion Q2_K (4,5 GB) permite probar el modelo en equipos con 8 GB de RAM o VRAM, util para validar prompts y flujos antes de escalar a hardware mayor.
- Clasificacion y resumen de documentos multilingues: el soporte de 34 idiomas y el formato GGUF facilitan pipelines de resumen por lotes con llama.cpp en servidores sin GPU dedicada.
- Investigacion sobre modelos derivados de Nemotron: al estar construido sobre Nemotron 3.5 con LoRA, sirve como punto de partida para experimentos de ajuste fino y comparacion de tecnicas de cuantizacion.
- Despliegue en entornos air-gapped: al ser un unico fichero GGUF autocontenido, se puede distribuir en redes aisladas para tareas de asistencia interna sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion elegida: Q2_K aproximadamente 4,5 GB de pesos; Q4_K_S aproximadamente 5,3 GB; f16 aproximadamente 15,1 GB. A estas cifras hay que sumar el espacio de contexto KV-cache y, si se usa vision, el fichero mmproj (0,7 GB en Q8_0 o 1,1 GB en f16).
- GPU recomendadas: no disponible en la documentacion. Por tamano de pesos, las cuantizaciones Q4_K_S y Q2_K caben en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; la variante f16 requiere GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en las cuantizaciones Q2_K a Q5_K_M, siempre que se disponga de al menos 8-12 GB de VRAM o se use descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clairvoyance-e4b-GGUF | No disponible | No disponible | OpenMDW 1.1 | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos del modelo ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion no evaluado: al no existir benchmarks publicados, no se puede estimar la fiabilidad factual.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas de contexto largo.
- El modelo base incorpora un adaptador LoRA; el comportamiento tras la cuantizacion GGUF puede diferir del modelo original en precision.
- La licencia OpenMDW 1.1 (marcada como "other") debe revisarse antes de uso comercial; no se detallan restricciones en la informacion disponible.
- El repositorio no registra descargas ni likes, por lo que no existe validacion comunitaria del rendimiento.
- Las cuantizaciones IQ ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, segun indica el autor de la cuantizacion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano real del modelo a partir de los ficheros GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Clairvoyance-e4b-GGUF
- Modelo base: https://huggingface.co/sumergoconicio/Clairvoyance-e4b
- Lista de descargas del autor: https://hf.tst.eu/model#Clairvoyance-e4b-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
