# mradermacher/HiSearch-Qwen3.5-4B-GGUF

## Resumen

HiSearch-Qwen3.5-4B-GGUF es la version cuantizada en formato GGUF del modelo HiSearch-Qwen3.5-4B, desarrollado por el usuario guosss y cuantizado por mradermacher. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a tareas de recuperacion y respuesta a preguntas (question-answering) en ingles, entrenado mediante tecnicas de aprendizaje por refuerzo (reinforcement learning) sobre el conjunto de datos HiSearch-Data. Su nombre indica que parte de la familia Qwen3.5 como modelo base.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas en GGUF que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, con tamanos que van desde 2,1 GB (Q2_K) hasta 8,5 GB (f16). El modelo esta publicado bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints conversacionales.

No obstante, la informacion disponible es limitada: la model card del repositorio cuantizado es una plantilla generica de mradermacher y no incluye detalles sobre arquitectura interna, datos de entrenamiento, contexto o benchmarks del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el nombre del modelo base); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mas mmproj-Q8_0 y mmproj-f16 para multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base es HiSearch-Qwen3.5-4B, de guosss, que segun las etiquetas del repositorio corresponde a la familia Qwen3.5 y ha sido entrenado con aprendizaje por refuerzo para tareas de recuperacion y question-answering. El conjunto de datos de entrenamiento declarado es guosss/HiSearch-Data. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO mas alla de la mencion generica a reinforcement learning.

El repositorio cuantizado incluye archivos mmproj (mmproj-Q8_0 y mmproj-f16), lo que sugiere que el modelo base incorpora capacidades multimodales (vision), aunque la model card no detalla esta capacidad. Las cuantizaciones son de tipo "static" (estaticas), y el autor indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles, segun el pipeline declarado (question-answering).
- Recuperacion y busqueda de informacion, segun las etiquetas hisearch y retrieval.
- Capacidad multimodal probable (vision) por la presencia de archivos mmproj, aunque no se detalla en la model card.
- Soporte conversacional, segun la etiqueta conversational.
- Compatibilidad con endpoints, segun la etiqueta endpoints_compatible.
- No se dispone de informacion sobre tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Respuesta a preguntas sobre documentos en ingles: el modelo esta disenado para question-answering y podria integrarse en pipelines de RAG para responder consultas sobre corpus documentales, siempre que se verifique su calidad real con pruebas propias.
- Busqueda semantica y recuperacion de informacion: las etiquetas de retrieval sugieren su uso en sistemas de recuperacion de pasajes o documentos en ingles.
- Despliegue en hardware de consumo: las cuantizaciones GGUF (Q4_K_M de 2,8 GB, Q5_K_M de 3,2 GB) permiten ejecutar el modelo en portatiles o equipos con GPU modesta mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales en ingles: su tamano de 4,2 mil millones de parametros y su formato GGUF facilitan pruebas locales sin infraestructura cloud.
- Clasificacion o extraccion de respuestas en flujos de procesamiento de texto: puede usarse como componente de un pipeline mayor para tareas de QA sobre textos en ingles.
- Evaluacion comparativa de tecnicas de RL para retrieval: investigadores pueden usar el modelo base y sus cuantizaciones como referencia para estudiar el efecto del aprendizaje por refuerzo en tareas de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (2,8 GB de archivo), 3,5-4 GB con Q5_K_M (3,2 GB), 5-6 GB con Q8_0 (4,6 GB) y 9-10 GB con f16 (8,5 GB), mas el margen para el contexto KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4/Q5; para f16 se recomienda una GPU de 12 GB o superior (RTX 3060 12 GB, RTX 4070, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con las cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HiSearch-Qwen3.5-4B-GGUF | 4,2 mil millones | no disponible | Apache 2.0 | GGUF | Especializado en retrieval/QA en ingles |
| Qwen3.5-4B (base, si existe) | 4,2 mil millones (segun nombre) | no disponible | no disponible | transformers | Modelo base del que deriva; datos no confirmados en la informacion |
| Otros modelos GGUF de ~4B | ~4 mil millones | variable | variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa detallada con alternativas concretas; los datos de rendimiento y contexto de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del repositorio cuantizado es una plantilla generica de mradermacher y no describe el comportamiento, datos de entrenamiento ni limitaciones del modelo original.
- Solo se declara soporte para ingles; no hay evidencia de capacidades multilingues.
- No se dispone de datos sobre longitud de contexto, lo que impide planificar usos con ventanas largas.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados en la informacion disponible.
- Las cuantizaciones Q2_K y Q3_K pueden degradar la calidad de forma notable; el propio autor recomienda Q4_K_S, Q4_K_M y Q8_0.
- Las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion, lo que puede afectar la calidad de las cuantizaciones bajas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su calidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base guosss/HiSearch-Qwen3.5-4B antes de produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/HiSearch-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/guosss/HiSearch-Qwen3.5-4B
- Conjunto de datos: https://huggingface.co/datasets/guosss/HiSearch-Data
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#HiSearch-Qwen3.5-4B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
