# ggufvault/Qwen3-Reranker-0.6B-GGUF

## Resumen

Qwen3-Reranker-0.6B-GGUF es la version cuantizada en formato GGUF del modelo de reranking Qwen3-Reranker-0.6B, publicado por el usuario ggufvault sobre el modelo base de Qwen. Se trata de un modelo de 596 millones de parametros derivado de Qwen3-0.6B-Base, disenado para reordenar documentos candidatos en pipelines de recuperacion (RAG) puntuando la relevancia de cada par consulta-documento.

El modelo conserva la arquitectura Qwen3ForCausalLM con una ventana de contexto de 40.960 tokens, lo que permite evaluar pasajes largos o multiples fragmentos sin truncar. Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en local (via llama.cpp, Ollama, LM Studio o Jan) para la etapa de reranking dentro de sistemas RAG, donde los modelos de embedding recuperan candidatos y un reranker mas preciso los reordena antes de pasarlos al LLM generador.

La cuantizacion cubre cinco niveles (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que facilita el despliegue en hardware modesto manteniendo un equilibrio entre precision y huella de memoria. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 595.778.560 (~596M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-Reranker-0.6B original, que a su vez deriva de Qwen3-0.6B-Base. La arquitectura es un transformer decoder-only (Qwen3ForCausalLM) de 596M de parametros, con una ventana de contexto maxima de 40.960 tokens. El pipeline declarado en el Hub es `feature-extraction`, aunque el modelo se utiliza para tareas de text-ranking y reranking en pipelines RAG.

La cuantizacion se ha realizado con llama.cpp en cinco precisiones estaticas (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), orientadas a preservar la similitud coseno en tareas de recuperacion. El chat template embebido es ChatML (Qwen / Thinking-Ready), compatible con `--jinja`, e incluye soporte para tool calling con etiquetas `<tool_call>`. Los valores por defecto de generacion del modelo fuente son temperature=0.6, top_p=0.95 y top_k=20. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Reranking de documentos: puntua la relevancia de pares consulta-documento para reordenar candidatos recuperados por un retriever.
- Extraccion de caracteristicas y embeddings: el pipeline declarado es feature-extraction, util para representaciones vectoriales.
- Contexto largo: ventana de 40.960 tokens, adecuada para pasajes extensos o concatenacion de fragmentos.
- Soporte de tool calling / function calling segun el chat template ChatML embebido.
- Compatibilidad con el modo thinking de Qwen3 (el template gestiona etiquetas think).
- Ejecucion local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Generacion de texto y text-ranking (segun tags del modelo).

## Casos de uso

- Reranking en pipelines RAG: tras la recuperacion inicial con un modelo de embeddings, el reranker reordena los N candidatos por relevancia antes de enviarlos al LLM generador; su contexto de 40.960 tokens permite evaluar pasajes largos sin truncar.
- Busqueda semantica en documentacion tecnica: puntuar fragmentos de manuales o wikis internas para devolver los mas relevantes a la consulta del usuario.
- Atencion al cliente con base de conocimiento: reordenar articulos de FAQ o tickets historicos para que el agente o el LLM responda con la fuente mas pertinente.
- Sistemas de recomendacion de contenido textual: puntuar noticias, articulos o publicaciones frente a los intereses del usuario para ordenar el feed.
- Deduplicacion y seleccion de contexto en agentes: filtrar y priorizar memorias o resultados de herramientas antes de construir el prompt final del agente.
- Evaluacion offline de calidad de recuperacion: usar el modelo como juez de relevancia en conjuntos de validacion para medir la precision de un retriever.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~596M en GGUF, puede ejecutarse en CPU o en GPUs de consumo para servicios de reranking de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en F16; ~0,6 GB en Q8_0; ~0,5 GB en Q6_K; ~0,45 GB en Q5_K_M; ~0,4 GB en Q4_K_M (estimaciones segun el numero de parametros y la precision; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo es compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-GGUF (este) | ~596M | 40.960 | Apache 2.0 | GGUF | Cuantizado por ggufvault; ejecucion local |
| Qwen/Qwen3-Reranker-0.6B | ~596M | 40.960 | Apache 2.0 | safetensors | Modelo base original; requiere transformers |
| Qwen3-0.6B-Base | ~596M | no disponible | Apache 2.0 | safetensors | Modelo base upstream, no especializado en reranking |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para contrastar metricas de recuperacion frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3-0.6B-Base hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinacion: al ser un modelo de reranking, su salida debe interpretarse como puntuacion de relevancia, no como generacion factual; no debe usarse como fuente de verdad.
- Limitaciones de contexto o idioma: contexto maximo de 40.960 tokens; los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: la cuantizacion Q4_K_M y Q5_K_M puede degradar ligeramente la precision del ranking frente a F16; conviene validar la calidad de recuperacion con el nivel de cuantizacion elegido. El modelo es una cuantizacion de terceros (ggufvault), no una publicacion oficial de Qwen, por lo que la reproducibilidad de las metricas depende del proceso de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-Reranker-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
