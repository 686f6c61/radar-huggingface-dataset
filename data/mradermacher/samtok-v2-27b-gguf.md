# mradermacher/SAMTok-v2-27B-GGUF

## Resumen

SAMTok-v2-27B es un modelo multimodal de visión y lenguaje desarrollado por MSALabPKU (Universidad de Pekín) y cuantizado a formato GGUF por mradermacher. El modelo original, MSALabPKU/SAMTok-v2-27B, está diseñado para tareas que combinan segmentación de imágenes con comprensión visual y generación de lenguaje: segmentación referida (referring segmentation), captioning denso con anclaje visual (dense-grounded captioning), captioning por regiones y prompting visual. Integra el paradigma de SAM (Segment Anything Model) con un backbone de lenguaje de 27B parámetros, lo que permite razonar sobre regiones de imagen y producir descripciones textuales detalladas de las mismas.

Esta versión GGUF es una cuantización estática del modelo original, publicada para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El repositorio incluye 12 cuantizaciones (desde Q2_K hasta Q8_0) más los ficheros mmproj necesarios para el procesamiento multimodal. Con 26.935.473.664 parámetros totales y licencia Apache 2.0, es relevante para investigadores que necesiten ejecutar localmente un modelo de segmentación y captioning de gran escala sin depender de infraestructura en la nube.

La fecha de creación del repositorio (diciembre de 2026) y el volumen de descargas (más de 12.000) indican una adopción temprana significativa. El modelo soporta inglés, chino y otros idiomas, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language con backbone transformer (detalles de arquitectura interna no disponibles en la informacion proporcionada) |
| Parametros totales | 26.935.473.664 (26,94B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en safetensors |
| Tamano del repo | 190,1 GB |
| Pipeline | image-segmentation |
| Modelo base | MSALabPKU/SAMTok-v2-27B |
| Datasets de entrenamiento | MSALabPKU/DenseWorld-v2, Open-Bee/Honey-Data-1M |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de su naturaleza multimodal vision-language con capacidades de segmentacion. Por el nombre y los tags, SAMTok-v2-27B combina un codificador visual con un modelo de lenguaje de 27B parametros, siguiendo el paradigma de SAM (Segment Anything Model) para la parte de segmentacion. El modelo esta disenado para tareas de grounding visual, donde el texto y las regiones de imagen se alinean de forma explicita.

Los datos de entrenamiento incluyen dos datasets identificados: MSALabPKU/DenseWorld-v2 y Open-Bee/Honey-Data-1M. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF realizada por mradermacher es estatica (no se han publicado cuantizaciones con imatrix o ponderadas por el mismo autor en el momento de la informacion).

## Capacidades

- Segmentacion de imagenes: capacidad principal del modelo, incluyendo segmentacion referida (referring segmentation) a partir de descripciones textuales.
- Captioning denso con anclaje visual (dense-grounded captioning): genera descripciones detalladas de imagenes vinculadas a regiones especificas.
- Captioning por regiones (region-captioning): describe areas concretas de una imagen.
- Prompting visual (visual-prompt): acepta indicaciones visuales para guiar la generacion o segmentacion.
- Comprension vision-lenguaje multimodal: procesa imagenes y texto de forma conjunta.
- Generacion de texto conversacional: el tag "conversational" sugiere soporte para dialogos multi-turno.
- Soporte multilingue: ingles, chino y otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: si (capacidad central).
- Audio: no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar captioning denso con anclaje visual para etiquetar grandes colecciones de imagenes, reduciendo el coste de anotacion manual en proyectos de investigacion y produccion.
- Segmentacion referida en edicion de imagen: dado un prompt textual ("el coche rojo de la izquierda"), el modelo puede identificar y segmentar la region correspondiente, util para herramientas de edicion semiautomatica y retoque fotografico.
- Sistemas de accesibilidad visual: generacion de descripciones detalladas de escenas y regiones concretas para personas con discapacidad visual, aprovechando el captioning por regiones y el anclaje visual.
- Analisis de imagenes medicas o cientificas: segmentacion y descripcion de regiones de interes en imagenes de microscopia, radiologia o satelite, donde se requiere localizacion espacial precisa junto con texto explicativo.
- Moderacion de contenido visual: identificacion y descripcion de regiones especificas en imagenes para clasificar contenido sensible, combinando segmentacion y captioning.
- Robots y agentes embodied: integracion del modelo en pipelines de percepcion robotica donde se necesita segmentar objetos a partir de instrucciones en lenguaje natural y generar descripciones del entorno.
- Generacion de metadatos para motores de busqueda visual: produccion de descripciones densas y ancladas a regiones para indexar imagenes y permitir busquedas granulares por contenido visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto ni activaciones): Q2_K ~11,2 GB; Q4_K_M ~16,9 GB; Q8_0 ~28,8 GB. Anadir ~0,7-1,0 GB para el fichero mmproj multimodal.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para los pesos, aunque el contexto y las activaciones pueden requerir mas memoria. Para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB).
- Cabe en GPU de consumo: si, en configuraciones cuantizadas. Q4_K_S (15,8 GB) y Q4_K_M (16,9 GB) caben en GPUs de 24 GB; Q3_K_M (13,7 GB) y Q2_K (11,2 GB) caben en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF y mmproj para modelos multimodales. vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo multimodal segun la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SAMTok-v2-27B (este) | 26,94B | No disponible | Apache 2.0 | GGUF / safetensors | Segmentacion + captioning denso + multimodal |
| SAM 2 (Meta) | No disponible | No disponible | Apache 2.0 | safetensors | Segmentacion de imagenes y video, sin backbone LLM de 27B |
| LLaVA-1.6 (34B) | 34B | No disponible | Apache 2.0 / Llama | safetensors | Vision-language general, sin segmentacion nativa |
| Qwen2-VL (7B/72B) | 7B / 72B | No disponible | Apache 2.0 (7B) | safetensors | Vision-language general con grounding, sin segmentacion densa |

La comparativa es orientativa: no se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estos modelos. SAMTok-v2-27B se distingue por combinar segmentacion y captioning denso en un unico modelo de 27B, mientras que las alternativas citadas cubren solo una parte de esas capacidades.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como modelo entrenado con datasets web y academicos, es probable que herede sesgos de esos corpus.
- Riesgo de alucinacion: los modelos vision-language pueden generar descripciones o etiquetas inexistentes, especialmente en regiones ambiguas o imagenes de baja calidad; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a ingles, chino y "multilingue" sin detalle de cobertura. El rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion proporcionada.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad de segmentacion y captioning; se recomienda Q4_K_M o superior para tareas sensibles a la precision. Las cuantizaciones son estaticas (sin imatrix), lo que puede afectar la calidad frente a cuantizaciones ponderadas. El tamano del repo (190,1 GB) implica descargas largas y requisitos de almacenamiento considerables. No se dispone de informacion sobre latencia, throughput ni estabilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAMTok-v2-27B-GGUF
- Modelo base original: https://huggingface.co/MSALabPKU/SAMTok-v2-27B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SAMTok-v2-27B-GGUF
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
