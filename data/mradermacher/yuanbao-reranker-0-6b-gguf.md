# mradermacher/Yuanbao-Reranker-0.6B-GGUF

## Resumen

Yuanbao-Reranker-0.6B es un modelo de reordenamiento (reranker) de 595.776.512 parámetros (aproximadamente 0,6 mil millones) desarrollado por Yuanbao-Search. Su funcion es puntuar pares consulta-documento para reordenar los resultados de una primera fase de recuperacion en sistemas de information retrieval y pipelines de RAG (retrieval-augmented generation). Esta construido sobre la familia Qwen3, segun indican las etiquetas del repositorio, y esta especializado tanto en recuperacion de texto como de codigo.

La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que ofrece los quants estaticos del modelo original para su uso con llama.cpp y herramientas compatibles. El modelo base esta publicado bajo licencia Apache 2.0 y soporta chino, ingles y otros idiomas (etiqueta "multilingual").

Es relevante ahora porque los rerankers compactos de menos de mil millones de parametros permiten anadir una segunda fase de reordenamiento en pipelines RAG con un coste computacional minimo, ejecutandose incluso en hardware de consumo. La disponibilidad en GGUF facilita su despliegue en entornos sin GPU dedicada o con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (segun etiquetas del repositorio) |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un reranker derivado de la arquitectura Qwen3, con 595.776.512 parametros totales. Las etiquetas del repositorio lo clasifican como compatible con transformers, sentence-transformers y vLLM, y lo orientan a las tareas de text-retrieval y code-retrieval. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La version aqui descrita es una cuantizacion estatica realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, convertida desde el formato Hugging Face. El autor indica que no ha generado quants ponderados/imatrix para este modelo; solo estan disponibles los estaticos. Los tamanos de archivo van de 0,4 GB (Q2_K, Q3_K_S) hasta 1,3 GB (f16).

## Capacidades

- Reordenamiento de pares consulta-documento para information retrieval.
- Puntuacion de relevancia en pipelines RAG de dos fases (recuperacion + reranking).
- Recuperacion de texto y de codigo (etiquetas text-retrieval y code-retrieval).
- Soporte multilingue: chino, ingles y otros idiomas.
- Compatible con transformers, sentence-transformers y vLLM (segun etiquetas).
- Compatible con llama.cpp y ecosistema GGUF a traves de esta version cuantizada.
- No es un modelo generativo: no produce texto libre, solo puntuaciones de relevancia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es su proposito).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Reordenamiento en pipelines RAG: tras una recuperacion inicial por similitud vectorial (por ejemplo, con embeddings), el reranker puntua los N candidatos y reordena los resultados antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado.
- Busqueda empresarial interna: reordenar resultados de un buscador sobre documentacion corporativa, con soporte para consultas en chino e ingles, lo que lo hace util en organizaciones con documentacion bilingue.
- Recuperacion de codigo en asistentes de desarrollo: gracias a su etiqueta code-retrieval, puede reordenar fragmentos de codigo o documentacion tecnica recuperados en respuesta a consultas de programadores.
- Despliegue en hardware de consumo: con quants de 0,4-0,5 GB (Q4_K_M, por ejemplo), cabe en CPU y en GPU de gama baja, permitiendo anadir reranking a aplicaciones locales sin infraestructura dedicada.
- Filtrado de contexto en agentes: antes de alimentar a un agente con documentos recuperados, el reranker descarta los candidatos poco relevantes, reduciendo el consumo de tokens y el riesgo de alucinacion por contexto irrelevante.
- Sistemas de preguntas y respuestas sobre documentacion: combinado con un indice vectorial, mejora la seleccion de pasajes relevantes en aplicaciones de QA documental.
- Prototipado rapido con Ollama/llama.cpp: al estar en GGUF, permite integrar el reranker en flujos locales de desarrollo sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB con quants Q2_K a Q5_K, 0,6 GB con Q6_K, 0,7 GB con Q8_0 y 1,3 GB con f16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo es muy ligero. GPU de datacenter (A100, H100) no son necesarias salvo para despliegues de muy alto throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y en el modelo base tambien vLLM, transformers y sentence-transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yuanbao-Reranker-0.6B (este) | 595.776.512 | no disponible | Apache 2.0 | GGUF / safetensors | Reranker bilingue zh/en, text y code retrieval |
| BGE-reranker-base | no disponible en la informacion | no disponible | no disponible | no disponible | Alternativa de reranking ampliamente usada |
| Jina reranker (familia) | no disponible en la informacion | no disponible | no disponible | no disponible | Alternativa de reranking |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de relevancia; no puede usarse para generar respuestas.
- No se han publicado datos de benchmarks ni evaluaciones de sesgo en la informacion disponible; el riesgo de sesgos es desconocido.
- La longitud de contexto no esta documentada, lo que limita la planificacion de chunks en pipelines RAG de documentos largos.
- El soporte idiomatico declarado se centra en chino e ingles; el rendimiento en castellano no esta verificado.
- Esta version es una cuantizacion de terceros (mradermacher); los quants de baja precision (Q2_K, Q3_K) pueden degradar la calidad del ranking. Se recomienda Q4_K_M o superior para produccion.
- No hay quants ponderados/imatrix disponibles; solo estaticos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original.
- El repositorio cuantizado registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Yuanbao-Reranker-0.6B-GGUF
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Pagina de descargas del autor: https://hf.tst.eu/model#Yuanbao-Reranker-0.6B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
