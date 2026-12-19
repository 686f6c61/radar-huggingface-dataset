# minor-inventions/embeddinggemma-2-mlx-8bit

## Resumen

EmbeddingGemma 2 MLX 8-bit es una conversión cuantizada del modelo de embeddings EmbeddingGemma 2 de Google DeepMind, publicada por el usuario minor-inventions. Se trata de un modelo de extracción de características (feature-extraction) multimodal que genera representaciones vectoriales para búsqueda semántica, y está empaquetado en el formato MLX de Apple para su ejecución en hardware de Apple Silicon, incluyendo MLX Swift.

La variante concreta que nos ocupa añade cuantización de 8 bits a 247 capas lineales adicionales del modelo base (134 de audio, 112 de visión y la proyección de embeddings de visión), usando cuantización afín en grupos de 64 con MLX 0.33.0. El modelo de texto, el tokenizador y la configuración de preprocesamiento no se han modificado respecto al modelo base. El repositorio ocupa 0,8 GB.

Su relevancia radica en que permite ejecutar un modelo de embeddings multimodal (texto, imagen y audio) en dispositivos Apple con requisitos de memoria reducidos, orientado a aplicaciones de búsqueda semántica local. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings basado en transformer, según modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affin, grupos de 64 (247 capas lineales adicionales); capa de proyección de parches de imagen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `mlx-community/embeddinggemma-2-8bit`, a su vez derivado de `google/embeddinggemma-2` de Google DeepMind. La model card no detalla la arquitectura interna, los datos de entrenamiento ni el proceso de alineación; remite al modelo original para esos detalles.

La innovación técnica de esta variante es la cuantización adicional: se convirtieron 247 capas lineales con cuantización afín de 8 bits en grupos de 64 usando MLX 0.33.0 sobre CPU. Estas capas incluyen 134 de audio, 112 de visión y la proyección de embeddings de visión. Los pesos y el índice de tensores cambiaron respecto al modelo base, pero el modelo de texto, el tokenizador y la configuración de preprocesamiento permanecen intactos. La proyección de entrada de parches de imagen se mantiene en BF16, y las capas de convolución, normalización y datos posicionales conservan su precisión original.

## Capacidades

- Generación de embeddings para búsqueda semántica a partir de texto, imagen y audio (modelo multimodal).
- Extracción de características (pipeline feature-extraction).
- Búsqueda de vídeo mediante embeddings de fotogramas muestreados y ventanas de audio procesadas por separado.
- Uso de task prompts específicos para consultas y documentos, necesarios para obtener buenos resultados.
- Ejecución en Apple Silicon mediante MLX y MLX Swift LM 3.33.0.
- No se documentan capacidades de generación de texto, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica local en aplicaciones macOS/iOS: el modelo puede generar embeddings de documentos y consultas en el dispositivo sin salida a la nube, aprovechando el formato MLX y la cuantización de 8 bits para reducir memoria.
- Búsqueda de vídeo por contenido: según la model card, Morse busca vídeos embebiendo fotogramas muestreados y ventanas de audio por separado, lo que permite localizar eventos por su representación visual o sonora.
- Recuperación aumentada (RAG) en entornos Apple: generar embeddings de fragmentos de texto para alimentar un índice vectorial local en una aplicación de escritorio.
- Indexación multimodal de archivos multimedia: combinar embeddings de imagen y audio para clasificar o recuperar archivos por similitud semántica.
- Búsqueda por similitud de imágenes en catálogos: usar la rama de visión (112 capas cuantizadas más la proyección de embeddings) para recuperar imágenes visualmente similares.
- Prototipado de motores de recomendación por contenido: calcular similitud entre ítems (texto, imagen, audio) en un dispositivo Apple sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible de forma explícita; el repositorio ocupa 0,8 GB, lo que da una cota superior aproximada del espacio en disco de los pesos.
- Hardware objetivo: Apple Silicon (MLX), con soporte específico para MLX Swift LM 3.33.0.
- Cabe en equipos Apple con memoria unificada moderada, dado el tamaño de 0,8 GB del repositorio, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: MLX y MLX Swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| minor-inventions/embeddinggemma-2-mlx-8bit | no disponible | no disponible | apache-2.0 | safetensors (MLX) | 247 capas lineales en 8-bit |
| mlx-community/embeddinggemma-2-8bit | no disponible | no disponible | apache-2.0 | safetensors (MLX) | Modelo base de esta conversión |
| google/embeddinggemma-2 | no disponible | no disponible | no disponible | no disponible | Modelo original de Google DeepMind |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings para búsqueda, no un modelo generativo; no debe usarse para generar texto.
- La cuantización puede alterar rankings y decisiones de umbral; se recomienda comparar con el modelo original en búsquedas representativas antes de desplegar.
- Hay que reconstruir los embeddings en caché cuando se cambie de revisión del modelo.
- En búsqueda de vídeo, el muestreo de fotogramas y ventanas de audio puede perder eventos cortos entre muestras; la marca de tiempo reportada corresponde al fotograma muestreado o al inicio de la ventana de audio coincidente.
- Es necesario usar task prompts que coincidan entre consultas y documentos.
- La proyección de entrada de parches de imagen permanece en BF16; usar BF16 para pesos no cuantizados.
- No se documentan sesgos, idiomas soportados ni límites de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original de Google DeepMind.

## Enlaces

- Hugging Face: https://huggingface.co/minor-inventions/embeddinggemma-2-mlx-8bit
- Modelo base MLX: https://huggingface.co/mlx-community/embeddinggemma-2-8bit
- Modelo original: https://huggingface.co/google/embeddinggemma-2
