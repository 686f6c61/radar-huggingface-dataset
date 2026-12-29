# ggufvault/Qwen3-VL-Reranker-2B-GGUF

## Resumen

Qwen3-VL-Reranker-2B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-VL-Reranker-2B, un reranker multimodal de 2B parametros desarrollado por el equipo Qwen (Alibaba) y cuantizado por el usuario ggufvault con llama.cpp. El modelo base deriva de Qwen/Qwen3-VL-2B-Instruct y esta especializado en tareas de reordenacion (reranking) de resultados de busqueda, tanto de texto como de imagenes, documentos visuales y video, reasignando puntuaciones de relevancia a un conjunto de candidatos para mejorar la precision de sistemas RAG y de recuperacion multimodal.

La publicacion es relevante porque lleva un reranker multimodal de calidad a hardware de consumo: los ficheros GGUF en cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M permiten ejecutar el modelo en llamafile, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. Los benchmarks del modelo base (MMEB-v2, MMTEB, JinaVDR, ViDoRe) lo situan por delante de alternativas como jina-reranker-m0 en varias categorias de recuperacion multimodal, lo que lo convierte en una pieza util para pipelines RAG con imagenes y documentos.

La arquitectura es un transformer multimodal Qwen3-VL (clase `Qwen3VLForConditionalGeneration`) con 2.130 millones de parametros declarados en la model card (los metadatos del Hub reportan 1.720.579.072 parametros en los pesos) y plantilla de chat ChatML integrada en el GGUF. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (`qwen3_vl`), transformer multimodal con vision |
| Parametros totales | 2,13B (model card); 1.720.579.072 parametros en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para el encoder de vision) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3-VL, implementado bajo la clase `Qwen3VLForConditionalGeneration` en transformers. Integra un encoder de vision (proyectado via mmproj en la distribucion GGUF) y un decoder de lenguaje, lo que le permite procesar conjuntamente texto, imagenes, documentos visuales y video. La version original incorpora una plantilla de chat ChatML de 5.291 caracteres, lista para usar con la opcion `--jinja` de llama.cpp, y tokenes de parada `<|im_end|>` y `<|im_start|>`.

El proceso de cuantizacion emplea la corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, orientado a chat, tool, codigo y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla multi-dominio estratificada que cubre conversacion multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo, disenada para preservar la calidad del modelo original en tareas heterogeneas. La model card no detalla el numero de tokens de entrenamiento ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Reranking multimodal: reordena candidatos de busqueda evaluando pares consulta-documento cuando el documento es texto, imagen, pagina de documento visual o fotograma de video.
- Retrieval y ranking en pipelines RAG: actua como segunda etapa sobre resultados de un retriever para reasignar puntuaciones de relevancia.
- Procesamiento de imagen-texto: responde a entradas `image-text-to-text` segun el pipeline declarado en el Hub.
- Generacion de texto y conversacion multi-turno mediante plantilla ChatML.
- Soporte de tool calling / function calling con formato XML `<tool_call>` documentado en la plantilla Jinja.
- Compatibilidad con `sentence-transformers` y frameworks de ranking multimodal.
- Despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Reordenacion en RAG multimodal: tras una primera etapa de recuperacion, el modelo puntua pares consulta-documento (texto, imagen o mezcla) para colocar arriba los fragmentos mas relevantes, reduciendo las alucinaciones en la generacion aguas abajo.
- Busqueda documental con OCR visual: en repositorios de PDF escaneados, el reranker puntua paginas renderizadas como imagen, adecuado porque su benchmark ViDoRe v3 alcanza 60,8 en el modelo base.
- Busqueda de video por texto: evalua fotogramas o clips contra consultas textuales; el modelo base obtiene 52,1 en MMEB-v2 Video del modelo base 2B, suficiente para filtrar candidatos antes de una etapa generativa.
- Asistentes de atencion al cliente con imagenes: el usuario envia capturas de producto o pantalla y el reranker, tras la recuperacion, selecciona las respuestas y capturas de referencia mas relevantes; la plantilla ChatML facilita conversaciones multi-turno con historial.
- Filtrado de capturas de pantalla en soporte tecnico: dada la descripcion de un error, reordena las capturas de una base de conocimiento por relevancia antes de mostrarselas al agente.
- Enrutado de modulos con tool calling: el modelo puede emitir llamadas a herramientas en formato XML `<tool_call>`, util para decidir que retriever o API invocar segun la consulta.
- Evaluacion offline de conjuntos candidatos en entornos sin GPU: gracias a las cuantizaciones Q4_K_M a Q8_0, se pueden reordenar cientos de pares en un portatil para prototipado y validacion antes de desplegar el modelo full precision.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card y corresponden al modelo base Qwen/Qwen3-VL-Reranker-2B antes de cuantizar:

| Modelo | Tamano | MMEB-v2 Avg | MMEB-v2 Image | MMEB-v2 Video | MMEB-v2 VisDoc | MMTEB | JinaVDR | ViDoRe(v3) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | 73,4 | 74,8 | 53,6 | 79,2 | 68,1 | 71,0 | 52,9 |
| jina-reranker-m0 | 2B | - | 68,2 | - | 85,2 | - | 82,2 | 57,8 |
| Qwen3-VL-Reranker-2B | 2B | 75,1 | 73,8 | 52,1 | 83,4 | 70,0 | 80,9 | 60,8 |
| Qwen3-VL-Reranker-8B | 8B | 79,2 | 80,7 | 55,8 | 86,3 | 74,9 | 83,6 | 66,7 |

No se han publicado resultados de benchmarks de las cuantizaciones GGUF concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: entorno a 2,5-3 GB mas el encoder de vision (mmproj); en Q4_K_M: entorno a 1,5-2 GB, segun el peso adicional de mmproj (el tamano total del repositorio es de 6,3 GB con todas las cuantizaciones).
- GPU de datacenter recomendadas: A100, H100 o L40S para co-batching y baja latencia; en modelos de 2B suelen estar sobredimensionadas.
- GPU de consumo compatibles: RTX 4090, RTX 4080, RTX 4070, RTX 3080 con 8-12 GB de VRAM pueden cargar cualquier cuantizacion; incluso GPU integradas con 6 GB pueden ejecutar Q4_K_M.
- Cabe en CPU: si, las cuantizaciones Q5_K_M y Q4_K_M corren en CPU x86-64 o Apple Silicon via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y bindings mediante transformers con ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMEB-v2 Avg | MMTEB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-VL-Reranker-2B (base) | 2B | no disponible | 75,1 | 70,0 | Apache 2.0 | Hugging Face, GGUF, i1-GGUF |
| Qwen3-VL-Embedding-2B | 2B | no disponible | 73,4 | 68,1 | Apache 2.0 | Hugging Face |
| jina-reranker-m0 | 2B | no disponible | no disponible (visdoc 85,2) | no disponible | no disponible en la informacion | Hugging Face |
| Qwen3-VL-Reranker-8B | 8B | no disponible | 79,2 | 74,9 | Apache 2.0 | Hugging Face |

Frente a jina-reranker-m0, el Qwen3-VL-Reranker-2B es mejor en MMEB-v2 Image (73,8 vs 68,2), ViDoRe v3 (60,8 vs 57,8) y JinaVDR (80,9 vs 82,2 cede terreno), mientras que el modelo 8B de la misma familia supera a ambos. El Qwen3-VL-Embedding-2B es un modelo de embeddings y no de reranking, por lo que la comparacion es de referencia.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la model card; al tratarse de un reranker, los sesgos del corpus de calibracion y de los datos de entrenamiento pueden sesgar el orden de los resultados.
- Riesgo de alucinacion: en tareas de reranking es bajo, pero el modelo puede generar texto cuando se usa en modo generativo; conviene restringir la salida a puntuaciones o seguir la plantilla ChatML.
- Idiomas: la model card no especifica la lista de idiomas; el modelo base Qwen3-VL soporta varios, pero no hay confirmacion en la informacion disponible.
- Contexto: no se ha publicado longitud de contexto; en despliegues con documentos muy largos conviene verificar el limite empiricamente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar la model card original del modelo base por si hay condiciones adicionales.
- Cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M degradan ligeramente la precision; cualquier evaluacion de calidad final debe repetirse sobre la cuantizacion elegida.
- Repositorio cuantizado de terceros: el proceso de cuantizacion no es oficial de Qwen; la reproducibilidad depende del autor ggufvault.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
- Lineage: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
