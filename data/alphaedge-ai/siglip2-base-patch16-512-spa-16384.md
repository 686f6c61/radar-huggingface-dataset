# alphaedge-ai/siglip2-base-patch16-512-spa-16384

## Resumen

`siglip2-base-patch16-512-spa-16384` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador original de 256.000 a 16.384 tokens mediante la tecnica de trimming, lo que rebaja el numero de parametros de 375,8 millones a 191,8 millones (un 48,97% menos) y reduce el tamano del repositorio a 0,8 GB.

El objetivo es disponer de un SigLIP 2 base mucho mas ligero y especializado en espanol, manteniendo el comportamiento del modelo original para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. Es relevante porque permite desplegar un codificador vision-lenguaje de calidad en entornos con memoria limitada, a costa de perder cobertura multilingue: los tokens poco frecuentes en espanol fueron eliminados del vocabulario.

El modelo se distribuye en formato `safetensors`, con licencia Apache 2.0, y se integra con `transformers` y `sentence-transformers`. Su uso principal es la clasificacion zero-shot de imagenes con etiquetas en espanol y la generacion de embeddings conjuntos de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT base con patch 16 y resolucion 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | es (espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: un codificador de vision tipo ViT con parches de 16x16 y resolucion de entrada de 512, emparejado con un codificador de texto, entrenado con una funcion de perdida sigmoidea sobre pares imagen-texto. El modelo original tiene 375.823.874 parametros y un vocabulario de 256.000 tokens.

La modificacion aplicada por `alphaedge-ai` es un trimming de vocabulario: se seleccionaron 16.384 tokens relevantes para espanol a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se recortaron las filas correspondientes de la matriz de embeddings del codificador de texto. Esto reduce el vocabulario un 93,60% y el total de parametros un 48,97%. No se documenta reentrenamiento adicional ni ajuste fino posterior al recorte; segun la model card, el modelo podado deberia comportarse de forma similar al original en espanol, pero puede degradarse en otros idiomas.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas en espanol.
- Generacion de embeddings de imagen y de texto en un espacio compartido para calcular similitud texto-imagen.
- Recuperacion de imagenes por descripcion textual en espanol (image-text retrieval).
- Similitud semantica entre imagenes y textos mediante `SentenceTransformer.similarity`.
- Integracion con los pipelines de `transformers` (`zero-shot-image-classification`) y con `sentence-transformers`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada: el vocabulario recortado esta optimizado para espanol y puede degradarse en otros idiomas.

## Casos de uso

- Clasificacion automatica de imagenes en espanol: usar el pipeline `zero-shot-image-classification` con etiquetas en castellano para categorizar fotos de producto, documentos escaneados o imagenes de redes sociales sin entrenar un clasificador especifico.
- Moderacion de contenido visual: comparar imagenes con etiquetas descriptivas en espanol para filtrar contenido no deseado en plataformas con usuarios hispanohablantes, aprovechando el menor consumo de memoria del modelo podado.
- Busqueda multimodal en espanol: indexar un catalogo de imagenes con embeddings del modelo y permitir consultas en lenguaje natural en castellano, recuperando las imagenes mas similares por similitud coseno.
- Organizacion de archivos fotograficos: generar embeddings de imagenes y etiquetas textuales para agrupar automaticamente fotos por tematica en aplicaciones de gestion documental o galerias personales.
- Etiquetado asistido en comercio electronico: clasificar imagenes de productos con etiquetas de categoria en espanol para completar metadatos de fichas de producto de forma semiautomatica.
- Sistemas de accesibilidad: describir o clasificar imagenes con etiquetas en castellano para ayudar en la generacion de alternativas textuales en aplicaciones con usuarios hispanohablantes.
- Despliegue en entornos con recursos limitados: al ocupar 0,8 GB en safetensors y tener la mitad de parametros que el original, es adecuado para servicios en CPU o GPU de gama media que necesiten un codificador vision-lenguaje en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" en espanol, sin cifras concretas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 191,8 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,77 GB de pesos, y en fp16 alrededor de 0,38 GB, mas el coste de activaciones para imagenes de 512x512.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060 o superiores son adecuados. En GPU de centro de datos (A100, H100) el modelo queda muy sobredimensionado para su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, y tambien en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un codificador de embeddings de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-spa-16384 | 191,8 M | 16.384 | es | Apache 2.0 | Version podada para espanol |
| google/siglip2-base-patch16-512 | 375,8 M | 256.000 | multilingue | Apache 2.0 | Modelo original completo |
| google/siglip2-base-patch16-384 | no disponible | no disponible | multilingue | Apache 2.0 | Variante con resolucion 384 del mismo familia |

El modelo podado ofrece la mitad de parametros que el original a cambio de perder cobertura multilingue y de una posible degradacion en idiomas distintos del espanol. Frente a la variante de 384 pixeles, la de 512 conserva mayor resolucion de entrada, lo que suele favorecer tareas de clasificacion y recuperacion con detalles finos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en espanol, por lo que el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo original.
- No se han publicado evaluaciones cuantitativas que confirmen que el rendimiento en espanol se mantiene igual que en el original; la afirmacion de la model card es cualitativa.
- Al ser un modelo de embeddings y no generativo, no puede producir descripciones textuales ni responder preguntas; solo calcula similitudes y clasificaciones.
- Riesgo de sesgos heredados del modelo base SigLIP 2 y de los datos de entrenamiento originales, no evaluados en esta version podada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribucion del modelo base de Google.
- El modelo tiene muy pocas descargas (22) y ningun like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- No se documentan tipos de cuantizacion ni versiones GGUF/ONNX; el despliegue en entornos sin PyTorch requerira conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-spa-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
