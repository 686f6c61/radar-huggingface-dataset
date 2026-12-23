# goodmai/Qwen3-Embedding-0.6B-8bit

## Resumen

`goodmai/Qwen3-Embedding-0.6B-8bit` es una conversion al formato MLX, cuantizada a 8 bits, del modelo de embeddings `Qwen/Qwen3-Embedding-0.6B` de Alibaba Qwen. Se trata de un modelo de extraccion de caracteristicas y similitud semantica de frases, pensado para generar representaciones vectoriales de texto en lugar de texto generativo. La conversion la firma el usuario `goodmai` y esta orientada al ecosistema Apple Silicon, con soporte para la libreria `mlx` y el servidor `text-embeddings-inference`.

El modelo resuelve tareas de recuperacion de informacion, busqueda semantica, clustering y RAG, ofreciendo una alternativa ligera (en torno a 0,6 GB de pesos en el repositorio) que puede ejecutarse en hardware Apple Silicon sin Python mediante la aplicacion Basalt. Su relevancia actual radica en que permite desplegar embeddings de calidad en portatiles y equipos de sobremesa con chip Apple, reduciendo la dependencia de GPUs dedicadas o servicios en la nube.

La ficha se basa en la informacion publica disponible del repositorio; los datos no presentes en la model card se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Embedding-0.6B); detalles internos no disponibles |
| Parametros totales | 0,6B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint `Qwen/Qwen3-Embedding-0.6B` al formato MLX, realizada con la libreria `mlx-embeddings` a partir de la version `mlx-community/Qwen3-Embedding-0.6B-8bit`. La arquitectura subyacente corresponde a la familia Qwen3 en su variante de embeddings, un transformer encoder que produce vectores de representacion para tareas de similitud semantica y extraccion de caracteristicas. La cuantizacion a 8 bits reduce el espacio de almacenamiento y el consumo de memoria en comparacion con el checkpoint original en precision completa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de la conversion (como decodificacion especulativa o atencion lineal) en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para similitud semantica entre frases.
- Extraccion de caracteristicas (`feature-extraction`), adecuada para pipelines de recuperacion.
- Soporte de busqueda semantica y ranking por similitud coseno.
- Integracion con `text-embeddings-inference` para servir embeddings via API.
- Ejecucion nativa en Apple Silicon mediante MLX y la aplicacion Basalt.
- Exposicion de endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP mediante `basalt serve --mcp`.
- Capacidades multilingues: no disponibles (no se especifican idiomas).

## Casos de uso

- Busqueda semantica en aplicaciones locales: el modelo genera embeddings para indexar documentos y consultas, permitiendo recuperar resultados por similitud en equipos Apple Silicon sin depender de la nube.
- Sistemas RAG (generacion aumentada por recuperacion): se usa como componente de recuperacion para alimentar a un LLM generativo con fragmentos relevantes de una base documental.
- Clustering y agrupacion de textos: los vectores generados permiten agrupar noticias, tickets o comentarios por tematica mediante tecnicas como k-means.
- Duplicados y deduplicacion: comparacion de embeddings para detectar documentos o registros casi identicos en bases de datos.
- Clasificacion zero-shot por similitud: asignar etiquetas a textos comparando su embedding con el de descripciones de categoria.
- Servidor de embeddings local en macOS: despliegue mediante `basalt serve --model goodmai/Qwen3-Embedding-0.6B-8bit --rest` para ofrecer una API local compatible con OpenAI a otras aplicaciones.
- Recomendacion de contenido: calcular similitud entre items (articulos, productos) para generar recomendaciones basadas en contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa aproximadamente 0,6 GB; con cuantizacion de 8 bits el consumo de memoria en inferencia deberia situarse en el orden de 1 GB o inferior, aunque no se proporciona una cifra oficial.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no se documenta soporte para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se especifican modelos concretos de GPU NVIDIA.
- Opciones de despliegue: libreria `mlx`, `mlx-embeddings`, `text-embeddings-inference`, aplicacion Basalt (macOS 27+, Swift 6.4, sin Python) y `basalt serve --rest` / `--mcp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-Embedding-0.6B-8bit | 0,6B (no verificado) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-Embedding-0.6B-8bit | 0,6B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |

El modelo de `goodmai` es una redistribucion de la version de `mlx-community`, que a su vez deriva del checkpoint original de Qwen. Las diferencias entre las tres versiones se limitan al empaquetado y al ecosistema de despliegue, no a la arquitectura.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3-Embedding-0.6B hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero la calidad de la recuperacion depende del dominio y del idioma de los datos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; cada repositorio de Basalt mantiene su propia licencia de pesos.
- Caveats para produccion: la cuantizacion a 8 bits puede introducir una ligera perdida de precision en los embeddings frente al modelo original; el despliegue esta orientado a Apple Silicon y no se documenta soporte para CUDA.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-Embedding-0.6B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Conversion upstream: https://huggingface.co/mlx-community/Qwen3-Embedding-0.6B-8bit
- Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador: https://goodmai-run-with-basalt.static.hf.space/
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
