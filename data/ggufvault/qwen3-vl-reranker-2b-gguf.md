# ggufvault/Qwen3-VL-Reranker-2B-GGUF

## Resumen

Qwen3-VL-Reranker-2B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-VL-Reranker-2B, un reranker multimodal de 2B de parametros desarrollado por el equipo Qwen (Alibaba). La cuantizacion la realiza el usuario ggufvault con llama.cpp y con el sistema mmproj para conservar la torre visual, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para inferencia local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema del reordenamiento (reranking) de candidatos en pipelines de recuperacion: dado un prompt y un conjunto de documentos, imagenes o paginas de documentos visuales, devuelve una puntuacion de relevancia que permite reordenar los resultados de un retriever previo. Hereda la arquitectura Qwen3VLForConditionalGeneration (familia qwen3_vl) del modelo base Qwen3-VL-2B-Instruct, con 1.720.579.072 parametros segun los metadatos del Hub (la model card declara 2,13B en la insignia).

Es relevante ahora porque lleva el reranking multimodal a un tamano que cabe en GPU de consumo (unos 6,3 GB de repositorio con todas las cuantizaciones) y mantiene un rendimiento competitivo en benchmarks MMEB-v2, MMTEB, JinaVDR y ViDoRe(v3) frente a alternativas como jina-reranker-m0 de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (qwen3_vl) con torre visual y mmproj |
| Parametros totales | 1.720.579.072 (metadatos del Hub); la model card declara 2,13B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); variantes i1 con iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para la parte visual |

## Arquitectura y entrenamiento

La arquitectura es Qwen3VLForConditionalGeneration (tipo qwen3_vl): un transformer multimodal con una torre de vision acoplada a un decodificador de lenguaje, exportado como GGUF con un fichero mmproj que conserva las capas de proyeccion imagen-texto. El pipeline tag del Hub es image-text-to-text y la tarea principal es text-ranking y multimodal rerank. La plantilla de conversacion es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`, y con soporte de bloques `<tools>` para function calling en la plantilla Jinja2 embebida.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si se documenta es el corpus de calibracion usado para las cuantizaciones: GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el proposito de mezclar chat multiturno, llamada a funciones, razonamiento matematico con cadena de pensamiento y codigo. Los valores por defecto de muestreo del `generation_config.json` de origen son temperature=0.7, top_p=0.8 y top_k=20.

## Capacidades

- Reranking multimodal: puntuacion de relevancia sobre pares prompt-documento que incluyen imagenes, videos y documentos visuales (VisDoc).
- Reranking puramente textual, segun las etiquetas text-ranking y text-rerank del repositorio.
- Procesamiento de imagen-texto (pipeline image-text-to-text) y de video en tareas de recuperacion.
- Tool calling y function calling, con plantilla ChatML que incluye bloques `<tools>` y `<tool_call>`.
- Conversacion multiturno con template ChatML.
- Integracion con sentence-transformers segun las etiquetas del repositorio.
- Capacidades de generacion de codigo y matematicas heredadas del modelo base (presentes en el corpus de calibracion).
- No se documenta modo de pensamiento explicito, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Reranking de resultados en busqueda multimodal empresarial: tras un retriever vectorial que devuelva imagenes, capturas o paginas escaneadas, el modelo puntua cada candidato frente a la consulta en lenguaje natural y reordena el top-k. Es adecuado por su bajo coste de inferencia (2B) y porque elimina la necesidad de enviar los candidatos a un LLM grande.
- Busqueda visual en catalogos de producto: ordenar imagenes de producto frente a una consulta textual o una imagen de referencia, usando el pipeline image-text-to-text y las cuantizaciones Q4_K_M o Q5_K_M para despliegue en servidor modesto.
- RAG sobre documentos con tablas y figuras: el reranker puntua fragmentos que mezclan texto e imagen, util en informes financieros, papers y manuales tecnicos donde ViDoRe(v3) es la metrica relevante. Su puntuacion de 60,8 en ViDoRe(v3) supera a la de jina-reranker-m0 (57,8).
- Busqueda sobre video: reordenamiento de fragmentos de video recuperados previamente, con MMEB-v2 Video de 52,1.
- Filtrado de contexto para agentes: insertar el reranker en un agente que llama a un buscador externo y reduce el contexto antes de pasarlo a un LLM generador, aprovechando la plantilla con soporte de herramientas.
- Despliegue local en estaciones de trabajo: mediante Ollama, llama.cpp o LM Studio en un portatil con GPU de consumo, para prototipos de recuperacion sin servicios en la nube.
- Evaluacion comparativa de pipelines de recuperacion: usar el reranker como referencia fija para medir la calidad de distintos retrievers sobre conjuntos propios.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card y corresponden al modelo base sin cuantizar (cifras de referencia pre-cuantizacion):

| Modelo | Tamano | MMEB-v2 (Retrieval) Avg | MMEB-v2 Image | MMEB-v2 Video | MMEB-v2 VisDoc | MMTEB (Retrieval) | JinaVDR | ViDoRe (v3) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | 73,4 | 74,8 | 53,6 | 79,2 | 68,1 | 71,0 | 52,9 |
| jina-reranker-m0 | 2B | no disponible | 68,2 | no disponible | 85,2 | no disponible | 82,2 | 57,8 |
| Qwen3-VL-Reranker-2B | 2B | 75,1 | 73,8 | 52,1 | 83,4 | 70,0 | 80,9 | 60,8 |
| Qwen3-VL-Reranker-8B | 8B | 79,2 | 80,7 | 55,8 | 86,3 | 74,9 | 83,6 | 66,7 |

No se han publicado en la informacion disponible resultados de benchmarks medidos sobre las cuantizaciones GGUF concretas (es decir, no hay cifras de degradacion por cuantizacion).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, 3-3,5 GB en Q5_K_M, 3,5-4 GB en Q6_K y 4,5-5 GB en Q8_0, para pesos de ~2B mas la torre visual y el contexto activo. El repositorio completo ocupa 6,3 GB, pero solo se descarga la cuantizacion elegida.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060, RTX 4060 Ti, RTX 4090, A100 y H100 funcionan sin problemas. En GPU de datacenter el modelo esta sobredimensionado en memoria y el cuello de botella sera el throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repositorio incluye mmproj para la parte visual y el template ChatML es compatible con --jinja.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para mayor compresion con calibracion iMatrix, existe el repositorio ggufvault/Qwen3-VL-Reranker-2B-i1-GGUF con variantes IQ4_NL, IQ4_XS, IQ3_M, etc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Reranker-2B (este, base) | 2B / 1,72B en metadatos | no disponible | MMEB-v2 Avg 75,1; ViDoRe v3 60,8; MMTEB 70,0 | Apache 2.0 | GGUF en ggufvault, base en Qwen |
| Qwen3-VL-Embedding-2B | 2B | no disponible | MMEB-v2 Avg 73,4; ViDoRe v3 52,9; MMTEB 68,1 | no disponible | Hugging Face (Qwen) |
| jina-reranker-m0 | 2B | no disponible | Image 68,2; VisDoc 85,2; JinaVDR 82,2; ViDoRe v3 57,8 | no disponible | Hugging Face (jina) |
| Qwen3-VL-Reranker-8B | 8B | no disponible | MMEB-v2 Avg 79,2; ViDoRe v3 66,7; MMTEB 74,9 | no disponible | Hugging Face (Qwen) |

El reranker de 2B supera al embedding de 2B en todas las metricas comunes y supera a jina-reranker-m0 en MMTEB, JinaVDR y ViDoRe(v3), aunque queda por detras de jina-reranker-m0 en VisDoc (83,4 frente a 85,2) y en Image (73,8 frente a 68,2 no es comparable directamente al faltar la media agregada). El salto a la version de 8B aporta entre 3 y 6 puntos en las metricas agregadas a cambio de cuadruplicar los parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un derivado de Qwen3-VL-2B-Instruct hereda los sesgos del corpus de entrenamiento del modelo base, no detallado.
- Riesgo de alucinacion: al ser un reranker que devuelve puntuaciones, el riesgo se traduce en sobrevalorar documentos irrelevantes cuando la consulta es ambigua o el documento contiene texto visual denso; no se han publicado tasas de error.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados figuran como no disponibles en la informacion proporcionada, lo que impide garantizar calidad en idiomas distintos del ingles y el chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; conviene verificar la licencia del modelo base Qwen/Qwen3-VL-Reranker-2B por si impone terminos adicionales.
- Caveats de produccion: las cuantizaciones GGUF degradan ligeramente la precision respecto al modelo en bf16 y no hay evaluacion publicada de esa perdida; las cuantizaciones i1 se distribuyen en otro repositorio y no estan en este; el repositorio contiene todas las variantes en un unico paquete de 6,3 GB, por lo que hay que seleccionar el fichero concreto al descargar; la etiqueta del Hub indica 1.720.579.072 parametros mientras la model card declara 2,13B, discrepancia a tener en cuenta al planificar memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-GGUF
- Repositorio de cuantizaciones i1: https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
- Linea upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
