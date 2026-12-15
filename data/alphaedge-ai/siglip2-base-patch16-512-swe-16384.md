# alphaedge-ai/siglip2-base-patch16-512-swe-16384

## Resumen

`siglip2-base-patch16-512-swe-16384` es una variante podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384, seleccionando los tokens más relevantes para el sueco mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 48,97% más pequeño en parámetros (191.798.786 frente a 375.823.874) y con un repositorio de 0,8 GB.

La poda del vocabulario afecta únicamente a la torre de texto del codificador SigLIP 2, por lo que el modelo mantiene la arquitectura y el pipeline de clasificación zero-shot de imágenes (`zero-shot-image-classification`) y de similitud texto-imagen vía `sentence-transformers`. Es relevante para despliegues en sueco donde el ahorro de memoria y el tamaño del repositorio importan, a costa de perder cobertura multilingüe.

Se distribuye bajo licencia Apache 2.0, en formato `safetensors`, y está etiquetado con el idioma `sv`. El modelo base es SigLIP 2, presentado en el paper arXiv:2502.14786.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en transformer, patch 16, resolución 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repositorio ocupa 0,8 GB) |
| Idiomas soportados | sueco (sv) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un codificador de imágenes con parches de 16x16 a resolución 512 y una torre de texto, entrenados con la función de pérdida sigmoide de SigLIP. La modificación respecto al original es exclusivamente de vocabulario: se ha aplicado la técnica de trimming descrita en el blog de Hugging Face, reduciendo el vocabulario de 256.000 a 16.384 tokens (una reducción del 93,60%) y, con ello, los parámetros totales de 375.823.874 a 191.798.786 (reducción del 48,97%).

La selección de tokens se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al sueco. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste fino o RLHF en esta variante podada. La innovación técnica destacable es el propio proceso de trimming: eliminar tokens poco frecuentes en el idioma objetivo para reducir el tamaño del modelo y la huella de memoria manteniendo un rendimiento cercano al original en ese idioma.

## Capacidades

- Clasificación zero-shot de imágenes: asigna etiquetas candidatas en sueco a una imagen dada.
- Similitud texto-imagen: genera embeddings de imágenes y de textos para calcular similitudes coseno mediante `sentence-transformers`.
- Codificación de imágenes a resolución 512 con parches de 16x16.
- Recuperación multimodal texto-imagen en sueco (búsqueda y ranking).
- Capacidades multilingües limitadas: el vocabulario podado está optimizado para sueco, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generación de texto, razonamiento, tool calling ni modo de pensamiento: es un codificador, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en sueco: el modelo permite etiquetar imágenes con categorías candidatas escritas en sueco sin entrenamiento adicional, usando el pipeline `zero-shot-image-classification`.
- Moderación de contenido visual: clasificar imágenes en categorías definidas por el equipo en sueco (por ejemplo, contenido sensible) sin necesidad de un clasificador específico entrenado.
- Búsqueda visual en catálogos: indexar imágenes de productos y recuperarlas a partir de consultas textuales en sueco mediante embeddings de `sentence-transformers`.
- Organización de archivos multimedia: agrupar y etiquetar automáticamente imágenes en repositorios o DAM (gestión de activos digitales) con etiquetas en sueco.
- Filtrado de datasets de visión: clasificar y depurar grandes colecciones de imágenes según criterios textuales en sueco antes de usarlas en entrenamiento.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones textuales en sueco para sugerir contenido relacionado.
- Despliegue con restricciones de memoria: al ser un 48,97% más pequeño que el original, es adecuado para entornos con VRAM o almacenamiento limitados donde solo se necesita sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 191.798.786 parámetros en safetensors (0,8 GB de repositorio), la inferencia en precisión completa requiere aproximadamente 0,8 GB de pesos más las activaciones de imagen a 512x512.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para lotes grandes.
- Cabe en GPU de consumo: sí, por el tamaño de pesos (0,8 GB), aunque la resolución 512 y el tamaño de lote determinan la VRAM real.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-swe-16384 | 191.798.786 | 16.384 | no disponible | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | no disponible | apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el modelo base `google/siglip2-base-patch16-512`: esta variante reduce parámetros un 48,97% y vocabulario un 93,60%, a cambio de especializarse en sueco y perder cobertura en otros idiomas. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; hereda los sesgos del modelo base SigLIP 2 y del dataset de minería `lbourdois/fineweb-2-trimming`.
- Riesgo de degradación en idiomas distintos del sueco: los tokens poco frecuentes en sueco fueron eliminados del vocabulario, por lo que el rendimiento en otros idiomas puede ser pobre.
- Limitaciones de contexto: no disponible; es un codificador, no un modelo generativo, por lo que no aplica ventana de contexto de texto generativo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets asociados.
- Es un modelo de codificación/embeddings: no genera texto ni responde instrucciones; su uso está limitado a tareas de similitud y clasificación visión-lenguaje.
- El número de descargas (20) y likes (0) indica un uso muy limitado; no hay validación comunitaria amplia publicada.
- Advertencia de producción: al ser un modelo podado, conviene validar su rendimiento en el dominio concreto antes de desplegarlo, ya que no se han publicado benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-swe-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
