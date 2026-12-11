# BidirLM/BidirLM-Omni-2.5B-Embedding-MLX-8bit

## Resumen

BidirLM-Omni-2.5B-Embedding-MLX-8bit es la conversion a 8 bits para Apple Silicon (formato MLX) del modelo de embeddings omnimodal BidirLM-Omni-2.5B-Embedding, desarrollado por BidirLM. Se trata de un encoder bidireccional de 2.500 millones de parametros que proyecta texto, imagenes y audio en un mismo espacio de representacion compartido de 2.048 dimensiones, lo que permite comparar y recuperar elementos de forma cruzada entre modalidades (por ejemplo, buscar una foto o una grabacion describiendola con texto).

El modelo original parte de la base Qwen3 y se entrena con aprendizaje contrastivo sobre el dataset BidirLM-Omni-Contrastive. Esta variante MLX elimina la dependencia de PyTorch y de pasos de compilacion, de modo que se ejecuta de forma nativa en chips de Apple. El repositorio incluye el script `omni_mlx.py` para invocar directamente las funciones de codificacion de texto, imagen y audio.

Su relevancia practica reside en habilitar busqueda semantica multimodal completamente local en un Mac: el modelo alimenta la aplicacion DocuFind, que permite localizar documentos, fotos y grabaciones describiendolos en lenguaje natural sin nube ni cuenta. Con cuantizacion 8-bit affine (group_size=64) el peso ocupa unos 2,4 GB en un unico fichero safetensors, y mantiene una concordancia coseno de 0,997 o superior frente al modelo original en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (base Qwen3) con proyeccion multimodal a 2.048 dimensiones |
| Parametros totales | 2.445.009.536 (2,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group_size=64 (proyecciones del transformer y embeddings de token); convoluciones, proyeccion de parches, embeddings posicionales y normalizaciones en precision completa |
| Idiomas soportados | mas de 119 idiomas (heredados de Qwen3 y reforzados con 87 idiomas en entrenamiento contrastivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico fichero de 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional derivado de Qwen3 que procesa las tres modalidades y las proyecta a un espacio comun de 2.048 dimensiones. La variante MLX aplica cuantizacion 8-bit affine con group_size=64 sobre las proyecciones del transformer y los embeddings de token, mientras que las convoluciones, la proyeccion de parches, los embeddings posicionales y las capas de normalizacion se mantienen en precision completa para preservar la fidelidad de las representaciones.

El entrenamiento se basa en aprendizaje contrastivo sobre el dataset BidirLM-Omni-Contrastive, que alinea texto, imagen y audio en el mismo espacio latente. El modelo hereda la cobertura multilingue de Qwen3 (mas de 119 idiomas) y la refuerza con 87 idiomas durante el entrenamiento contrastivo. La conversion a MLX conserva una concordancia coseno de 0,997 o superior frente al modelo original en bf16 PyTorch (0,9985 frente a bf16 MLX) en el mismo espacio de 2.048 dimensiones, y carga en aproximadamente 1,6 segundos en un Apple M4.

## Capacidades

- Generacion de embeddings de texto en mas de 119 idiomas, con procesamiento por lotes y longitud de secuencia dinamica.
- Generacion de embeddings de imagen para imagenes de cualquier tamano y relacion de aspecto (redimensionadas internamente).
- Generacion de embeddings de audio a partir de muestras mono float32 y frecuencia de muestreo (remuestreadas internamente a 16 kHz mediante soxr).
- Recuperacion cruzada entre modalidades: texto a imagen, texto a audio e imagen a audio en el mismo espacio vectorial.
- Similitud semantica multimodal, clustering y clasificacion sobre texto, imagen y audio.
- Ejecucion nativa en Apple Silicon sin PyTorch ni pasos de compilacion, mediante el script `omni_mlx.py`.
- Funcion de autocomprobacion (`self_check()`) para verificar la fidelidad de la cuantizacion frente al modelo de referencia.

## Casos de uso

- Busqueda semantica local de documentos en macOS: indexar el contenido textual de ficheros y recuperarlos describiendo lo que se busca, sin enviar datos a la nube; es el escenario que cubre DocuFind.
- Busqueda de fotos por descripcion: generar embeddings de imagenes de una fototeca y consultarlas con frases en lenguaje natural ("una imagen con fondo rojo"), aprovechando el espacio compartido texto-imagen.
- Busqueda de grabaciones por contenido sonoro o descripcion: indexar audio y recuperar clips mediante consultas textuales, gracias a la codificacion de audio a 16 kHz en el mismo espacio.
- Deduplicacion y clustering multimodal: agrupar documentos, imagenes y audios semanticamente similares para organizar archivos o detectar duplicados.
- Clasificacion zero-shot de contenido: usar la similitud entre embeddings de elementos y etiquetas textuales para categorizar material sin entrenamiento adicional.
- Sistemas de recomendacion y similitud: calcular vecinos mas cercanos sobre un corpus mixto de texto, imagen y audio para sugerir contenido relacionado.
- Asistentes de escritorio privados: integrar el modelo en aplicaciones de productividad en Mac que necesiten busqueda semantica offline y respetuosa con la privacidad.

## Benchmarks y rendimiento

La model card incluye una figura con resultados en MTEB Multilingual V2, MIEB (lite) y MAEB (beta), pero no se proporcionan los valores numericos en el texto disponible.

| Benchmark | Resultado |
|---|---|
| MTEB Multilingual V2 | no disponible (solo figura) |
| MIEB (lite) | no disponible (solo figura) |
| MAEB (beta) | no disponible (solo figura) |
| Concordancia coseno vs bf16 PyTorch | 0,997 o superior |
| Concordancia coseno vs bf16 MLX | 0,9985 |
| Tiempo de carga en Apple M4 | aproximadamente 1,6 s |

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 2,4 GB para los pesos en 8-bit; el uso total depende de los lotes y de las modalidades procesadas.
- Hardware objetivo: Apple Silicon (Mac con macOS 15 o posterior); probado en Apple M4.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta variante MLX; para esas plataformas habria que usar el modelo base en PyTorch.
- Cabe en equipos consumer de Apple con memoria unificada suficiente (a partir de 8 GB en adelante, segun el resto de la carga).
- Despliegue: libreria MLX con el script `omni_mlx.py` incluido en el repositorio; no requiere PyTorch ni Transformers.
- Latencia y throughput: no disponibles de forma detallada; solo se documenta el tiempo de carga (aproximadamente 1,6 s en M4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Plataforma |
|---|---|---|---|---|---|
| BidirLM-Omni-2.5B-Embedding-MLX-8bit | 2,5B | no disponible | Texto, imagen, audio | Apache 2.0 | Apple Silicon (MLX) |
| BidirLM-Omni-2.5B-Embedding | 2,5B | no disponible | Texto, imagen, audio | Apache 2.0 | PyTorch (bf16) |
| Modelos de embedding solo texto de tamano similar | no disponible | no disponible | Texto | variable | variable |

No se dispone de datos de benchmarks comparativos numericos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, codigo ni respuestas; solo representaciones vectoriales.
- La cuantizacion 8-bit introduce una pequena perdida de fidelidad (concordancia coseno de 0,997 frente a bf16), aceptable para recuperacion pero a tener en cuenta en tareas muy sensibles.
- Restringido a Apple Silicon y a la libreria MLX; no es portable directamente a CUDA ni a otras plataformas sin usar el modelo base.
- No se documentan resultados numericos de benchmarks ni el comportamiento por idioma, por lo que el rendimiento multilingue real no esta cuantificado.
- Riesgo de sesgos heredados de los datos de entrenamiento (Qwen3 y el dataset contrastivo); no se detallan evaluaciones de sesgo.
- La calidad de la recuperacion cruzada depende de la calidad de las representaciones y puede degradarse en dominios muy especializados no cubiertos por el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding-MLX-8bit
- Modelo base: https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding
- Dataset de entrenamiento: https://huggingface.co/datasets/BidirLM/BidirLM-Omni-Contrastive
- Paper en arXiv: https://arxiv.org/abs/2604.02045
- Repositorio DocuFind: https://github.com/Theodb/DocuFind
- Descarga de DocuFind para Mac: https://github.com/Theodb/DocuFind/releases/latest
