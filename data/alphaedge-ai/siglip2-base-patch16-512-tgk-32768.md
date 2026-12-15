# alphaedge-ai/siglip2-base-patch16-512-tgk-32768

## Resumen

`siglip2-base-patch16-512-tgk-32768` es una versión recortada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google, publicada por `alphaedge-ai`. El modelo original `google/siglip2-base-patch16-512` se ha optimizado para el idioma tayiko (código ISO `tg`) mediante reducción del vocabulario: de 256.000 tokens a 32.768 tokens, lo que elimina el 87,20% de las entradas del vocabulario y reduce el número de parámetros un 45,62% (de 375.823.874 a 204.381.698).

El resultado es un modelo de embeddings multimodal (imagen-texto) mucho más ligero, pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en tayiko, con una huella de memoria considerablemente menor que el original. No es un modelo generativo: produce representaciones vectoriales compartidas para imágenes y texto, no texto libre.

Es relevante porque demuestra una técnica práctica de compresión de vocabulario para modelos multilingües de visión-lenguaje, permitiendo desplegar codificadores SigLIP 2 en entornos con recursos limitados cuando solo se necesita un idioma concreto. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer de doble torre) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,8 GB) |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-base-patch16-512`, un codificador visión-lenguaje de doble torre con parches de 16x16 y resolución de entrada de 512 píxeles. SigLIP 2 combina un codificador de imágenes y un codificador de texto entrenados con una función de pérdida sigmoidea sobre pares imagen-texto, lo que permite obtener embeddings alineados en un espacio compartido para tareas de clasificación zero-shot y recuperación multimodal.

La adaptación a tayiko se realizó mediante la técnica de *trimming*: se seleccionaron los tokens del vocabulario más relevantes para el idioma usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, y se recortó el vocabulario de 256.000 a 32.768 tokens. Esto reduce el tamaño de la matriz de embeddings y, por tanto, el número total de parámetros. No se indica en la información disponible si hubo reentrenamiento adicional tras el recorte ni detalles sobre el proceso de ajuste fino.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas candidatas en tayiko a una imagen dada.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `SentenceTransformer`.
- Recuperación multimodal imagen-texto en tayiko.
- Integración con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- Soporte exclusivo del idioma tayiko en la parte textual; el rendimiento en otros idiomas se degrada por la eliminación de tokens.
- No es un modelo generativo: no produce texto, razonamiento ni código.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en tayiko: usar el pipeline `zero-shot-image-classification` para etiquetar un catálogo de imágenes con categorías definidas en tayiko, sin necesidad de entrenamiento específico.
- Búsqueda visual en tayiko: indexar un archivo de imágenes con embeddings y recuperarlas mediante consultas de texto en tayiko usando la similitud coseno de `sentence-transformers`.
- Moderación de contenido con etiquetas locales: clasificar imágenes frente a categorías definidas en tayiko en entornos donde el vocabulario del modelo original sería innecesariamente grande.
- Despliegue en dispositivos con memoria limitada: al ocupar 0,8 GB el repositorio y 204 M de parámetros, es viable en GPUs de consumo y en entornos edge donde el SigLIP 2 completo no cabría.
- Filtrado de conjuntos de datos multimodales: etiquetar o filtrar imágenes de un corpus según descripciones en tayiko antes de un entrenamiento posterior.
- Sistemas de accesibilidad o catalogación regional: generar metadatos en tayiko para imágenes en aplicaciones dirigidas a hablantes de ese idioma.
- Prototipado de pipelines de visión-lenguaje: servir como base ligera para experimentar con embeddings multimodales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas de exactitud ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en precisión completa (fp32/fp16) según el tamaño del repositorio (0,8 GB) y los 204 M de parámetros; menos aún con cuantización, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y también en CPU para cargas ligeras.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo, por lo que estos motores no aplican de forma estándar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-tgk-32768 | 204.381.698 | 32.768 | tayiko | apache-2.0 | no aplica (embeddings) |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingüe | apache-2.0 | no aplica (embeddings) |
| Otros recortes de SigLIP 2 (p. ej. variantes por idioma del mismo autor) | no disponible | no disponible | según variante | apache-2.0 | no aplica (embeddings) |

La diferencia principal frente al original es el tamaño (45,62% menor) y el vocabulario (87,20% menor), a cambio de perder cobertura multilingüe fuera del tayiko. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens de otros idiomas; el modelo puede degradarse notablemente fuera del tayiko.
- No es un modelo generativo: no sirve para generación de texto, razonamiento, código ni diálogo.
- No se han publicado benchmarks que confirmen el rendimiento tras el recorte; la afirmación de que "debería comportarse de forma similar" no está cuantificada.
- Riesgo de sesgos heredados del modelo base y de los datos de minería (`fineweb-2-trimming`); no se documenta análisis de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El modelo tiene muy pocas descargas (25) y ningún "like", por lo que su validación en producción es escasa.
- No se documentan formatos cuantizados (GGUF, etc.) ni soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tgk-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
