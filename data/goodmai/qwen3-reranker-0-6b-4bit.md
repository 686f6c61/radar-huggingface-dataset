# goodmai/Qwen3-Reranker-0.6B-4bit

## Resumen

Qwen3-Reranker-0.6B-4bit es una version cuantizada a 4 bits del reranker Qwen3-Reranker-0.6B de Alibaba Qwen, convertida al formato MLX para su ejecucion nativa en Apple Silicon. El modelo original es un cross-encoder basado en la arquitectura Qwen3 que puntua la relevancia de un par (consulta, documento) mediante una clasificacion binaria yes/no sobre el token final del prompt. Esta version concreta, publicada por el usuario goodmai, aplica cuantizacion afin de 4 bits con group_size=64 (aproximadamente 4,5 bits por peso) y reduce el peso en disco a unos 331 MB.

El modelo resuelve la segunda fase del pipeline de recuperacion de informacion (RAG): tras una busqueda inicial por similitud vectorial, el reranker reordena los candidatos segun su relevancia real respecto a la consulta. Con 595.776.512 parametros, es lo bastante pequeno para ejecutarse en local en un portatil Apple Silicon sin GPU dedicada, lo que lo hace relevante para prototipado rapido y despliegues en el borde.

La ficha se centra en las caracteristicas documentadas del artefacto cuantizado y de su modelo base. No se dispone de informacion publicada sobre idiomas soportados, datos de entrenamiento detallados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), usado como cross-encoder para reranking |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | affine 4-bit, group_size=64 (~4,5 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano en disco | ~331 MB (repo 0,3 GB) |
| Modelo base | Qwen/Qwen3-Reranker-0.6B |
| Herramienta de conversion | mlx-lm 0.31.3 |
| Tarea | text-ranking (cross-encoder, scoring yes/no) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-0.6B es un modelo de lenguaje causal (decoder-only) de la familia Qwen3 que se reutiliza como reranker: en lugar de generar texto, se evalua la probabilidad relativa de los tokens "yes" y "no" en la ultima posicion del prompt. La puntuacion de relevancia se obtiene como `softmax([logit("no"), logit("yes")])[1]`, es decir, la probabilidad normalizada de que el documento cumpla los requisitos de la consulta. El prompt sigue una plantilla con seccion `<Instruct>`, `<Query>` y `<Document>`, envuelta en los tokens de chat de Qwen (`<|im_start|>`, `<|im_end|>`) y con etiquetas think vacias antes de la respuesta del asistente.

Esta version cuantizada no modifica la arquitectura ni el entrenamiento del modelo original: solo aplica cuantizacion post-entrenamiento de tipo afin a 4 bits con tamano de grupo 64 mediante mlx-lm 0.31.3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, por lo que esos datos se marcan como no disponibles.

## Capacidades

- Reranking de pares (consulta, documento) mediante puntuacion de relevancia continua entre 0 y 1.
- Clasificacion binaria yes/no de relevancia, explotando el formato de chat de Qwen3.
- Integracion en pipelines RAG como segunda etapa tras la recuperacion vectorial.
- Ejecucion nativa en Apple Silicon mediante MLX, sin dependencia de Python en el runtime Basalt.
- Soporte de instrucciones personalizadas por consulta a traves del campo `<Instruct>`.
- Capacidad multilingue: no documentada en la informacion disponible.
- Soporte de tool calling o agentes: no aplica, es un modelo de ranking, no de generacion.
- Modo thinking: el prompt incluye etiquetas think vacias, pero el modelo no genera razonamiento; solo puntua.

## Casos de uso

- RAG en local sobre Apple Silicon: el modelo reordena los fragmentos recuperados por un buscador vectorial antes de pasarlos a un LLM generador, con un coste de ~331 MB en disco y sin GPU dedicada.
- Busqueda semantica en aplicaciones de escritorio macOS: integrado en la CLI o app Basalt (`basalt serve --rerank-model ...`), permite anadir reranking a un asistente local sin infraestructura en la nube.
- Filtrado de resultados en motores de busqueda internos: dado un conjunto de candidatos, el modelo puntua cada par y descarta los que caen por debajo de un umbral configurable.
- Prototipado rapido de pipelines de recuperacion: su tamano reducido permite iterar sobre plantillas de instruccion y umbrales en un portatil antes de escalar a un reranker mayor.
- Deduplicacion y seleccion de contexto en asistentes conversacionales: reordenar memorias o documentos recuperados para maximizar la relevancia del contexto inyectado al LLM.
- Evaluacion offline de calidad de recuperacion: usar las puntuaciones como metrica para comparar indices, embeddings o estrategias de chunking en experimentos de investigacion.
- Despliegue en el borde con restricciones de memoria: entornos con menos de 1 GB de RAM disponible para el componente de ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,3-0,5 GB con cuantizacion 4-bit (pesos ~331 MB mas overhead de activaciones y tokenizador).
- GPU recomendadas: no aplica GPU CUDA; el formato es MLX y esta pensado para Apple Silicon (serie M1, M2, M3, M4).
- Cabe en GPU consumer: si, en cualquier Mac con chip Apple Silicon; tambien podria ejecutarse en CPU mediante conversion, aunque no es el formato soportado de forma nativa.
- Opciones de despliegue: mlx-lm (Python), Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python), servidor REST mediante `basalt serve --rest`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-Reranker-0.6B-4bit | 595.776.512 | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B (base) | 0,6B | no disponible | safetensors (fp) | apache-2.0 | Hugging Face |
| mlx-community/Qwen3-Reranker-0.6B-4bit | 0,6B | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento para contrastar con rerankers de otras familias (por ejemplo, bge-reranker o Cohere Rerank). No se han publicado resultados de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Solo puntua relevancia; no genera texto ni razona. No debe usarse como LLM generativo.
- La cuantizacion a 4 bits puede degradar ligeramente la calibracion de las puntuaciones frente al modelo en punto flotante; no se han publicado metricas de esa perdida.
- La plantilla de prompt es estricta: cambiar el formato de `<Instruct>`, `<Query>` o `<Document>` altera las puntuaciones.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado por la model card.
- Riesgo de sesgo y alucinacion heredado del modelo base Qwen3, no evaluado en esta version cuantizada.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Reranker-0.6B.
- El formato MLX limita el despliegue a Apple Silicon; para CUDA o CPU convencional hay que usar el modelo base o convertirlo.
- El repositorio tiene pocas descargas (135) y cero likes; no hay evidencia de validacion comunitaria extensa.
- La fecha de creacion indicada (2026-11-15) es la reportada por Hugging Face; verificar su coherencia antes de citarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3-Reranker-0.6B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Origen de la conversion MLX: https://huggingface.co/mlx-community/Qwen3-Reranker-0.6B-4bit
- Repositorio Basalt: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Demo web Basalt: https://bas-alt.vercel.app
- Lanzador Basalt en Hugging Face Spaces: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3-Reranker-0.6B-4bit&role=rerank
