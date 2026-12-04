# ChangyuLiu/minicpmv4_7-vision

## Resumen

MiniCPM-V 4.7 Vision es un codificador de imágenes independiente extraído del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B y publicado por el usuario ChangyuLiu en Hugging Face. No se trata de un modelo generativo completo, sino del componente de visión (vision encoder) empaquetado de forma autónoma para que pueda cargarse como `MiniCPMV4_7VisionModel` en Transformers y utilizarse como extractor de características de imagen.

El modelo consta de 27 capas transformer con parches de 14 × 14 píxeles y devuelve características de 1152 dimensiones. Incorpora un merger de atención de ventana 2 × 2 que reduce la secuencia de tokens manteniendo un token por bloque de parches, lo que reduce el coste computacional en etapas posteriores. Con 522.299.312 parámetros en BF16 y un repositorio de 1,0 GB, es un componente ligero en comparación con el modelo multimodal del que procede.

Su relevancia es práctica: permite reutilizar el codificador visual de MiniCPM-V 4.7 de forma aislada en pipelines de extracción de características, sistemas de recuperación multimodal, clasificación de imágenes o como base para fine-tuning específico, sin necesidad de cargar el modelo completo de 35B parámetros. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer, 27 capas, parches 14 × 14, merger de atención de ventana 2 × 2 |
| Parametros totales | 522.299.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del número de parches de la imagen de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (modelo de visión, no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un vision transformer de 27 capas que procesa imágenes en parches de 14 × 14 píxeles y produce representaciones de 1152 dimensiones. Incluye un mecanismo de merger basado en atención de ventana 2 × 2 que agrupa cada bloque de parches en un único token; este comportamiento puede desactivarse pasando `use_vit_merger=False` en la llamada al modelo para conservar todos los tokens de parche. La salida principal es `last_hidden_state`, con forma `(num_tokens, feature_dim)` para una imagen individual.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens de imagen utilizados, la composición de los datos ni si hubo etapas de alineación o ajuste fino adicionales. El modelo es un recorte del codificador visual de openbmb/MiniCPM-V-4.7-35B-A3B, por lo que hereda las características de entrenamiento de ese modelo base, pero la model card no documenta detalles al respecto.

## Capacidades

- Extracción de características de imagen: genera embeddings de 1152 dimensiones por token a partir de una imagen RGB.
- Procesamiento con resolución variable: el procesador admite `slice_mode` y `target_sizes`, lo que permite adaptar el número de tokens de salida al tamaño de la imagen.
- Reducción de tokens configurable: el merger 2 × 2 puede activarse o desactivarse según la necesidad de granularidad.
- Integración nativa con Transformers mediante `AutoImageProcessor` y `AutoModel`.
- No genera texto, no procesa lenguaje natural y no soporta tool calling ni razonamiento multi-paso.
- No soporta agentes, audio ni modo de razonamiento (thinking).

## Casos de uso

- Extracción de embeddings para búsqueda visual: el modelo produce vectores de 1152 dimensiones que pueden indexarse en bases vectoriales para recuperación de imágenes por similitud, aprovechando la reducción de tokens del merger para almacenar representaciones más compactas.
- Clasificación de imágenes por transferencia: congelando el encoder y entrenando una cabeza lineal sobre `last_hidden_state`, se puede construir un clasificador específico de dominio sin cargar el modelo multimodal completo.
- Preprocesamiento en pipelines multimodales propios: si se desarrolla un sistema VLM a medida, este encoder puede actuar como extractor visual y conectarse a un LLM de texto independiente.
- Detección de duplicados y near-duplicates en catálogos de imágenes: los embeddings permiten comparar imágenes mediante distancia coseno en flujos de moderación o deduplicación de datasets.
- Fine-tuning de tareas visuales específicas: al ser un componente aislado de 522M parámetros, es viable ajustarlo con recursos moderados para dominios como imágenes médicas, satelitales o industriales.
- Investigación en alineación visión-lenguaje: sirve como bloque visual reproducible para experimentos que estudien cómo distintas proyecciones afectan al rendimiento de un VLM, usando el mismo encoder que MiniCPM-V 4.7.
- Extracción de características en producción con requisitos de latencia: al ser un modelo pequeño y en BF16, puede desplegarse en GPU de gama media para tareas de inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,1 GB solo para pesos, más memoria para activaciones según el número de parches procesados.
- VRAM estimada en FP16: similar a BF16, en torno a 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para imágenes de tamaño moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers con PyTorch es la vía documentada; no se indica soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/minicpmv4_7-vision | 522M | Vision encoder | no disponible | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM-V-4.7-35B-A3B | 35B (MoE, A3B) | VLM completo | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 | ~428M | Vision encoder | 77 tokens de texto | MIT (segun variante) | Hugging Face |
| SigLIP ViT-SO400M | ~877M | Vision encoder | no disponible | Apache 2.0 (segun variante) | Hugging Face |

La comparación con CLIP y SigLIP es aproximada: son encoders visuales de propósito general con proyección a espacio texto-imagen, mientras que este modelo es un recorte del encoder de un VLM y no incluye proyección multimodal ni torre de texto. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo devuelve características visuales.
- No se documentan sesgos específicos, pero al heredar el entrenamiento de MiniCPM-V 4.7 puede reproducir sesgos presentes en los datos originales del modelo base.
- Riesgo de alucinación no aplicable directamente al no generar texto, pero los embeddings pueden no representar fielmente conceptos ausentes en el dominio de entrenamiento.
- No hay información sobre idiomas ni sobre el rendimiento en dominios especializados (médico, satelital, etc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base openbmb/MiniCPM-V-4.7-35B-A3B antes de uso comercial, ya que el autor no la documenta explícitamente.
- El uso de `slice_mode` y `target_sizes` requiere familiaridad con el procesador; una configuración incorrecta puede alterar el número de tokens y romper pipelines posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangyuLiu/minicpmv4_7-vision
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B/tree/98e79ba972b586ac6146d3505771ce1467e199ba
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
