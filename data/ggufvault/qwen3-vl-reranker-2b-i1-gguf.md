# ggufvault/Qwen3-VL-Reranker-2B-i1-GGUF

## Resumen

Qwen3-VL-Reranker-2B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen3-VL-Reranker-2B, publicado por el usuario ggufvault. El modelo original lo desarrolla Qwen (Alibaba) y está diseñado para tareas de reranking multimodal: dada una consulta y un conjunto de candidatos de texto, imagen o video, el modelo puntúa y reordena los candidatos por relevancia. El repositorio proporciona versiones cuantizadas para ejecución local con llama.cpp, Ollama y LM Studio, lo que permite desplegar el modelo en hardware de consumo sin depender de GPUs de datacenter.

El modelo tiene 2,13 mil millones de parámetros y una arquitectura Qwen3VLForConditionalGeneration, con piezas de visión (proyectadas mediante un fichero `mmproj`) y un decoder de lenguaje con plantilla de chat ChatML. Su relevancia ahora es directa: el reranking es la etapa crítica de precisión en pipelines RAG y de búsqueda multimodal, y cuantizar este modelo a IQ4_NL, IQ4_XS o IQ3_M reduce el espacio en disco a unos pocos GB manteniendo el formato de chat y el soporte de tool calls del modelo base.

Esta ficha describe el repositorio de cuantización; todos los datos de arquitectura, contexto y rendimiento proceden del modelo base Qwen/Qwen3-VL-Reranker-2B, ya que la model card de la cuantización no indica valores propios de contexto, cuantizaciones adicionales ni benchmarks post-cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), multimodal vision-language con decoder de lenguaje |
| Parametros totales | 2,13 mil millones (metadatos Hub: 1.720.579.072) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizacion iMatrix ponderada con fichero mmproj para vision); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la torre de vision |
| Tamano del repositorio | 3,2 GB |
| Plantilla de chat | ChatML (copia de Qwen/Qwen3-VL-Reranker-2B), compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

La arquitectura es Qwen3VLForConditionalGeneration (familia `qwen3_vl`), un modelo vision-language que combina una torre de vision con un decoder de lenguaje y un proyector multimodal; en el repositorio GGUF, la torre de vision se distribuye como fichero `mmproj` independiente, un formato necesario para que llama.cpp pueda procesar imagenes junto al modelo de lenguaje. La tarea principal es el reranking: dado un par consulta-candidato (texto, imagen, video o documento visual), el modelo asigna una puntuacion de relevancia; el tag `text-ranking` y el pipeline `image-text-to-text` reflejan esta funcion. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La cuantizacion de este repositorio utiliza el metodo iMatrix ponderado (weighted iMatrix) de llama.cpp con un perfil de proteccion de tensores denominado `vlm_mmproj_sota`, calibrado con el corpus `bartowski_v6` (mezcla estratificada de chat multiturno, tool calling, CoT matemático y codigo: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). Este enfoque ajusta las cuantizaciones por componente para minimizar la degradacion en capas sensibles de vision y proyeccion. Los parametros de muestreo heredados de `generation_config.json` son temperature=0,7, top_p=0,8 y top_k=20.

## Capacidades

- Reranking multimodal: puntua la relevancia de candidatos de texto, imagen, video y documentos visuales (VisDoc) para una consulta dada.
- Reranking de texto puro, con tag especifico `text-ranking`.
- Procesamiento imagen-texto mediante el proyector multimodal (`mmproj`), compatible con el pipeline `image-text-to-text`.
- Soporte de tool calling / function calling: la plantilla ChatML incluye bloques `<tools>` y `<tool_call>` con argumentos JSON.
- Formato conversacional multiturno con plantilla ChatML y tokens de parada `<|im_start|>` y `<|im_end|>`.
- Compatibilidad con sentence-transformers como etiqueta declarada, orientada a integracion en pipelines de recuperacion.
- Capacidades de idioma: no disponibles en la informacion proporcionada.

## Casos de uso

- Reranking para RAG multimodal: tras una recuperacion inicial de candidatos (texto e imagenes), el modelo reordena los resultados y reduce las alucinaciones en tareas de respuesta generativa, protegiendo los documentos mas relevantes en la parte superior del contexto.
- Busqueda visual en catalogo de productos: dado un texto de consulta en lenguaje natural, el modelo puntua imagenes de productos y prioriza las que mejor coinciden; la torre de vision integrada permite comparar directamente texto e imagen.
- Reranking de documentos visuales (VisDoc): facturas, capturas de pantalla o PDF escaneados se puntuan frente a una consulta de negocio, util en flujos de extraccion documental donde la precision de seleccion es critica.
- Seleccion de fragmentos de video para generacion de resumenes: el modelo puntua fragmentos de video relevantes para una consulta, lo que permite construir clips de contexto antes de pasar a un modelo generativo.
- Ordenacion de resultados en motores de busqueda interna: integrado como segunda etapa tras un retriever (BM25 o embeddings), el reranker mejora la precision@k de un buscador corporativo con pocos recursos de GPU.
- Filtrado de candidatos en pipelines de agentes: en un sistema de tool calling, el modelo prioriza las herramientas o documentos recuperados antes de que el agente decida, reduciendo llamadas innecesarias.
- Evaluacion de calidad en datasets de anotacion: el reranker se usa para puntuar la relevancia de pares consulta-candidato y priorizar los casos dudosos para revision humana.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base Qwen/Qwen3-VL-Reranker-2B (cifras de referencia antes de cuantizar):

| Modelo | Tamano | MMEB-v2 (Retrieval) Avg | MMEB-v2 Image | MMEB-v2 Video | MMEB-v2 VisDoc | MMTEB (Retrieval) | JinaVDR | ViDoRe (v3) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | 73,4 | 74,8 | 53,6 | 79,2 | 68,1 | 71,0 | 52,9 |
| jina-reranker-m0 | 2B | no disponible | 68,2 | no disponible | 85,2 | no disponible | 82,2 | 57,8 |
| Qwen3-VL-Reranker-2B | 2B | 75,1 | 73,8 | 52,1 | 83,4 | 70,0 | 80,9 | 60,8 |
| Qwen3-VL-Reranker-8B | 8B | 79,2 | 80,7 | 55,8 | 86,3 | 74,9 | 83,6 | 66,7 |

No se han publicado resultados de benchmarks propios de las versiones cuantizadas IQ4_NL, IQ4_XS o IQ3_M en la informacion disponible. Las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4 (~4 bits efectivos) y 2,13B de parametros, el modelo ronda los 1,2-1,5 GB de pesos; sumando el `mmproj` de vision y la cache KV, el consumo tipico se situa en el rango de 2-3 GB. Con IQ3_M baja de 2 GB, a costa de mayor perdida de precision.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060 son suficientes). Para despliegue en servidor, A10, L4 o T4 cubren con holgura el modelo; A100 y H100 no son necesarios pero permiten mayor throughput batching.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con 4 GB o mas de VRAM; incluso puede ejecutarse parcialmente en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (requiere `--jinja` y el fichero `mmproj` para vision), Ollama, LM Studio, Jan y Open WebUI, segun la model card. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 2B cuantizado a 4 bits, en una GPU de consumo se espera latencia de decenas de milisegundos por par consulta-candidato, pero no hay datos medidos publicados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMEB-v2 Avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Reranker-2B (este, cuantizado) | 2,13B | no disponible | 75,1 (base sin cuantizar) | apache-2.0 | GGUF en este repo; modelo base en HF |
| Qwen3-VL-Reranker-8B | 8B | no disponible | 79,2 | apache-2.0 (según modelo base) | HF |
| Qwen3-VL-Embedding-2B | 2B | no disponible | 73,4 | no disponible | HF |
| jina-reranker-m0 | 2B | no disponible | no disponible (ViDoRe 57,8; JinaVDR 82,2) | no disponible | HF |

El modelo se posiciona como la variante 2B de la familia de rerankers de Qwen, superando al embedding-2B en la media de MMEB-v2 (75,1 frente a 73,4) y a jina-reranker-m0 en ViDoRe v3 (60,8 frente a 57,8) y JinaVDR (80,9 frente a 82,2, donde jina-reranker-m0 es ligeramente superior). El 8B de la misma familia rinde aproximadamente 4 puntos por encima en la media de MMEB-v2.

## Limitaciones y advertencias

- La model card de esta cuantizacion no reporta benchmarks propios: el rendimiento real de IQ4_NL, IQ4_XS e IQ3_M puede degradarse respecto a las cifras del modelo base, especialmente en IQ3_M.
- No se dispone de datos sobre la longitud de contexto soportada; no debe asumirse una ventana concreta sin verificar en el modelo base.
- Los idiomas soportados no estan declarados; el soporte multilingue del modelo base no esta documentado en la informacion proporcionada.
- Riesgo de alucinacion o de puntuacion sesgada: como cualquier reranker, el modelo puede infravalorar candidatos validos o sobrevalorar coincidencias superficiales; conviene validar con un conjunto de evaluacion propio.
- La cuantizacion a 3-4 bits puede afectar especialmente a la torre de vision y al proyector multimodal; si la precision de reranking multimodal es critica, usar IQ4_NL o Q4_K_M en lugar de IQ3_M.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de calibracion citados.
- Para ejecutar vision con llama.cpp es imprescindible cargar el fichero `mmproj` correspondiente; sin el, el modelo solo funciona con entrada de texto.
- Los parametros de muestreo por defecto (temperature 0,7, top_p 0,8, top_k 20) estan pensados para generacion conversacional, no necessarily para inferencia determinista de puntuaciones; verificar el estilo de prompt recomendado en el modelo base.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
- Linea upstream (Qwen3-VL-2B-Instruct): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de K-quants estaticos del mismo autor: https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
