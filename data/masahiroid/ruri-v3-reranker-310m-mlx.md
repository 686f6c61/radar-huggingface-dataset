# masahiroid/ruri-v3-reranker-310m-mlx

## Resumen

ruri-v3-reranker-310m-mlx es la conversion no oficial a MLX de `cl-nagoya/ruri-v3-reranker-310m`, un modelo de reranking para japones desarrollado por el proyecto Ruri (Universidad de Nagoya / cl-nagoya). El modelo original esta pensado para reordenar pares consulta-documento por relevancia semantica, una pieza habitual en pipelines de busqueda y RAG. Esta version, publicada por el usuario masahiroid, permite ejecutar el modelo de forma nativa en Apple Silicon sin depender de PyTorch ni de sentence-transformers.

Arquitectura ModernBERT con 315.203.329 parametros totales, distribuidos en un checkpoint de 0,6 GB en bfloat16 sin cuantizacion. La conversion se apoya en el paquete `mlx-embeddings` y mantiene la licencia Apache 2.0 del modelo base. El modelo esta orientado principalmente a japones, aunque la model card declara tambien ingles.

Su relevancia practica es acotada pero concreta: cubre el hueco de rerankers japoneses ejecutables en Mac con aceleracion Metal, algo util para prototipado local de sistemas de recuperacion de informacion sin GPU dedicada. No es un modelo generativo ni un LLM conversacional, sino un encoder de ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizacion (unico formato publicado) |
| Idiomas soportados | japones (ja); la model card declara tambien ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Framework de inferencia | MLX mediante `mlx-embeddings` |
| Tamano del repositorio | 0,6 GB |
| Pipeline | text-ranking |
| Modelo base | cl-nagoya/ruri-v3-reranker-310m |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base de cl-nagoya, un transformer encoder con atencion optimizada para secuencias largas y sesgos posicionales rotatorios. Al ser una conversion y no un reentrenamiento, los pesos son identicos a los del modelo original, unicamente serializados en el formato de MLX y en bfloat16. No se ha aplicado cuantizacion en esta publicacion.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si hubo fases de RLHF o DPO en el modelo original dentro de la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias de ModernBERT y de la conversion a MLX. El autor indica que el modelo ha sido auditado frente a su upstream con la herramienta model-audit-lite, verificando formato de pesos, codigo incluido y linaje legible por maquina (ML-BOM); los detalles y checksums estan en el fichero SECURITY.md del repositorio.

## Capacidades

- Ranking de pares consulta-documento: calcula similitud semantica entre una query y un pasaje para reordenar resultados de recuperacion.
- Extraccion de embeddings de frases: expone `text_embeds` mediante `mlx_embeddings.generate`, utilizables para similitud coseno.
- Procesamiento de texto en japones como idioma principal, con soporte declarado de ingles.
- Ejecucion nativa en Apple Silicon mediante MLX, con aceleracion Metal.
- Integracion con pipelines de sentence-similarity y feature-extraction.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Reranking en pipelines RAG en japones: tras una recuperacion inicial por busqueda vectorial o BM25, el modelo reordena los candidatos por relevancia real respecto a la consulta, mejorando la precision del contexto entregado al LLM generador.
- Busqueda documental interna en empresas japonesas: reordenar resultados de un buscador corporativo sobre manuales, actas o bases de conocimiento en japones, ejecutandolo en un Mac de sobremesa sin infraestructura GPU.
- Prototipado local en Apple Silicon: desarrolladores que trabajan en Mac pueden validar la calidad de un reranker japones antes de desplegarlo en servidor, sin instalar PyTorch ni CUDA.
- Evaluacion de sistemas de recuperacion: usar las puntuaciones del modelo como referencia para medir la calidad de un retriever o comparar estrategias de chunking en corpus japoneses.
- Filtrado de duplicados y near-duplicates: la similitud coseno entre embeddings permite agrupar pasajes semanticamente equivalentes en un corpus japones.
- Demo interactiva y docencia: el espacio Ruri Atlas permite explorar embeddings japoneses e ingleses en un mapa 3D en el navegador con WebGPU y observar donde cae un intento de prompt injection, util para formar equipos en seguridad de sistemas RAG.
- Clasificacion ligera por similitud: asignar consultas a categorias predefinidas comparando su embedding con el de descripciones de cada categoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 0,6-1 GB para los pesos en bfloat16, mas overhead de activaciones y tokenizador; en la practica cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX y Metal.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M; no esta pensado para GPUs NVIDIA o AMD con CUDA o ROCm.
- Opciones de despliegue: `mlx-embeddings` como via oficial de esta conversion; el modelo original puede ejecutarse con sentence-transformers o Transformers en PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Framework |
|---|---|---|---|---|---|
| ruri-v3-reranker-310m-mlx | 315 M | no disponible | ja, en | Apache 2.0 | MLX |
| cl-nagoya/ruri-v3-reranker-310m | no disponible | no disponible | ja, en | Apache 2.0 | PyTorch / Transformers |
| bge-reranker-v2-m3 | no disponible | no disponible | multilingue | no disponible | PyTorch / ONNX |
| jina-reranker-v2-base-multilingual | no disponible | no disponible | multilingue | no disponible | PyTorch |

La comparativa con alternativas multilingues se ofrece solo como referencia de categoria; los datos de parametros, contexto y rendimiento de esos modelos no estan en la informacion proporcionada y no se han verificado aqui. La diferencia principal de esta ficha frente al modelo base es el runtime: MLX nativo en Apple Silicon frente a PyTorch, con pesos identicos.

## Limitaciones y advertencias

- Conversion no oficial: no cuenta con el respaldo del equipo Ruri / cl-nagoya; para produccion conviene evaluar tambien el modelo original.
- Uso restringido a Apple Silicon: al depender de MLX, no se ejecuta en GPUs NVIDIA, AMD ni en CPU de forma practica.
- Solo se publica bfloat16: no hay versiones cuantizadas (4 bits, 8 bits) en el repositorio, lo que limita optimizaciones de memoria en despliegues masivos.
- Cobertura idiomatica limitada: el foco es japones; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de sesgo y alucinacion: como encoder de ranking, no genera texto, pero puede infravalorar documentos relevantes con vocabulario poco frecuente o dominios especializados; sus puntuaciones no son calibrables sin datos propios.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que obliga a validar empiricamente el truncado de pasajes largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa en la informacion disponible sobre su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar los avisos de atribucion al proyecto Ruri y revisar el fichero SECURITY.md para el linaje de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-reranker-310m-mlx
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Repositorio MLX: https://github.com/ml-explore/mlx
- Paquete mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Demo Ruri Atlas: https://huggingface.co/spaces/masahiroid/ruri-atlas
- Herramienta de auditoria model-audit-lite: https://github.com/masahiroid/model-audit-lite
