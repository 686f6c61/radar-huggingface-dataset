# alphaedge-ai/siglip2-base-patch16-512-pan-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-pan-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512` de Google, especializada en el idioma punyabí (código ISO `pa`). El autor, alphaedge-ai, aplica la técnica de trimming descrita en el blog de Hugging Face para reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, lo que recorta el número de parámetros un 48,97% (de 375.823.874 a 191.798.786) y el tamaño del repositorio hasta 0,8 GB.

El modelo conserva la tarea original de clasificación de imágenes zero-shot y la generación de embeddings conjuntos imagen-texto, por lo que sigue siendo compatible con `transformers` y `sentence-transformers`. Su relevancia radica en que permite desplegar un codificador SigLIP 2 en entornos con memoria limitada y con foco exclusivo en contenido en punyabí, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

La ficha se basa únicamente en los metadatos del Hub y en la model card proporcionada; no se han publicado resultados de benchmarks ni detalles adicionales de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje transformer con atención sigmoidea), base, patch 16, resolución 512 |
| Parametros totales | 191.798.786 (frente a 375.823.874 del modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings imagen-texto; no aplica ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no declara cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | punyabí (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,8 GB |
| Vocabulario | 16.384 tokens (reducción del 93,60% respecto a 256.000) |
| Tarea (pipeline) | zero-shot-image-classification |
| Libreria | sentence-transformers |
| Modelo base | google/siglip2-base-patch16-512 |
| Dataset de minado | lbourdois/fineweb-2-trimming (26.653 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-base-patch16-512`: un codificador de imágenes con parches de 16x16 a resolución 512 y un codificador de texto entrenados conjuntamente con una función de pérdida sigmoidea (en lugar del softmax contrastivo clásico de CLIP). SigLIP 2 incorpora mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

El proceso de trimming consiste en seleccionar los tokens del vocabulario más relevantes para el idioma objetivo (punyabí) a partir de un corpus de minado de 26.653 textos del dataset `lbourdois/fineweb-2-trimming`, y recortar las filas correspondientes de la matriz de embeddings del tokenizador y de la capa de proyección. No se especifica en la información disponible si hubo reentrenamiento posterior, ajuste fino o calibración tras el recorte, ni el número de tokens de entrenamiento originales de SigLIP 2.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en punyabí.
- Generación de embeddings conjuntos imagen-texto para búsqueda y similitud semántica.
- Recuperación imagen-texto y texto-imagen (image-text retrieval) en el espacio de embeddings compartido.
- Procesamiento de imágenes a resolución 512 con parches de 16x16.
- Soporte multilingüe limitado al punyabí (los tokens de otros idiomas fueron eliminados).
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión generativa, audio ni capacidades de agente.

## Casos de uso

- Moderación de contenido visual con etiquetas en punyabí: el modelo permite clasificar imágenes contra un conjunto de etiquetas candidatas definidas por el operador, útil para filtrar contenido en plataformas que operan en ese idioma.
- Búsqueda semántica de imágenes en catálogos: generando embeddings de imagen y de consultas textuales en punyabí, se puede construir un índice vectorial para recuperación por similitud.
- Organización automática de archivos multimedia: etiquetado zero-shot de fotografías en bibliotecas o repositorios con descripciones en punyabí, sin necesidad de entrenar un clasificador específico.
- Filtrado de datasets para entrenamiento: uso del modelo para puntuar pares imagen-texto en punyabí y descartar ejemplos de baja similitud antes de entrenar otros modelos.
- Accesibilidad y descripción de imágenes: generación de etiquetas candidatas que luego un sistema de plantillas convierte en descripciones breves en punyabí.
- Despliegue en entornos con recursos limitados: al ocupar 0,8 GB y 191,8 M de parámetros, cabe en GPUs de consumo y en servidores de borde para inferencia de clasificación a baja latencia.
- Análisis de contenido en redes sociales: clasificación rápida de imágenes publicadas en punyabí contra categorías predefinidas (por ejemplo, tipo de producto o escena) para analítica agregada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de compresión (tamaño de vocabulario y número de parámetros) y no incluye evaluaciones de precisión zero-shot, recall de recuperación ni comparativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB de pesos más activaciones; en fp16/bf16 alrededor de 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; RTX 3060, RTX 4090, A100 o H100 son válidas, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1660, RTX 3050, RTX 4060 o superiores, siempre que se procesen lotes moderados de imágenes a 512x512.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de embeddings compatibles con sentence-transformers como TEI (Text Embeddings Inference) o el propio pipeline de Hugging Face. No se declaran pesos GGUF para llama.cpp ni soporte en Ollama.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-pan-16384 | 191,8 M | 16.384 | pa | Apache 2.0 | zero-shot image classification / embeddings |
| google/siglip2-base-patch16-512 | 375,8 M | 256.000 | multilingüe | Apache 2.0 | zero-shot image classification / embeddings |
| SigLIP 2 base (otras variantes podadas) | variable | variable | según poda | Apache 2.0 | zero-shot image classification / embeddings |

La comparativa principal es frente al modelo original: el podado reduce parámetros un 48,97% y vocabulario un 93,60%, manteniendo la licencia Apache 2.0 y la tarea, pero perdiendo cobertura multilingüe. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del punyabí puede degradarse significativamente.
- No se han publicado evaluaciones que confirmen que el rendimiento en punyabí sea equivalente al del modelo original; la model card solo afirma que "debería" comportarse de forma similar.
- Riesgo de sesgo heredado del corpus de entrenamiento de SigLIP 2 y del dataset de minado `lbourdois/fineweb-2-trimming`.
- No es un modelo generativo: no debe usarse para tareas de descripción libre, diálogo ni razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del dataset de minado.
- El modelo tiene muy pocas descargas (31) y ningún like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su calidad en producción.
- No se declaran cuantizaciones alternativas ni formatos GGUF, lo que limita su despliegue en stacks basados en llama.cpp u Ollama.
- La información de la model card no detalla si hubo ajuste fino tras el trimming, por lo que la calibración de los embeddings podría diferir de la del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-pan-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
