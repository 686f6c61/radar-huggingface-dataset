# alphaedge-ai/siglip2-base-patch16-512-mon-32768

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-mon-32768` es una versión podada (trimmed) de `google/siglip2-base-patch16-512`, un codificador visión-lenguaje de tipo SigLIP 2 desarrollado originalmente por Google. El autor, alphaedge-ai, ha reducido el vocabulario del tokenizador de 256.000 a 32.768 tokens para optimizarlo en mongol, lo que disminuye el tamaño del modelo un 45,62% (de 375,8 M a 204,4 M de parámetros) y el espacio en disco del repositorio a 0,8 GB.

El modelo mantiene la arquitectura y el pipeline de clasificación de imágenes zero-shot y similitud texto-imagen del SigLIP 2 original, pero con una huella de memoria mucho menor. Utiliza parches de 16x16 a resolución 512 y se distribuye en formato safetensors bajo licencia Apache 2.0, integrable mediante `transformers` y `sentence-transformers`.

Es relevante porque muestra una técnica práctica de compresión de vocabulario para adaptar modelos multimodales grandes a idiomas con baja representación, reduciendo costes de despliegue sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, ViT con patch 16 a 512 px) |
| Parametros totales | 204.381.698 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Mongol (mn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-base-patch16-512`, un codificador SigLIP 2 con atención por parches de 16x16 sobre imágenes de 512x512, diseñado para producir embeddings alineados de imagen y texto. SigLIP 2 introduce mejoras sobre SigLIP original en comprensión semántica, localización y características densas, y está entrenado de forma multilingüe.

La adaptación consiste en una poda de vocabulario (trimming): se redujo el vocabulario de 256.000 a 32.768 tokens usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes en mongol. Esto elimina el 87,20% de las entradas del vocabulario y reduce el número de parámetros un 45,62%. No se indica si hubo reentrenamiento adicional de los pesos tras la poda; la model card afirma que el modelo podado debería rendir de forma similar al original en el idioma objetivo.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas en mongol.
- Similitud texto-imagen mediante embeddings (encode de imágenes y textos y cálculo de similitud).
- Recuperación y búsqueda multimodal (image-text retrieval) en mongol.
- Generación de embeddings de imagen y de texto alineados en el mismo espacio.
- Integración con pipelines de `transformers` (`zero-shot-image-classification`) y con `sentence-transformers`.
- No es un modelo generativo: no produce texto libre ni razonamiento; es un codificador.

## Casos de uso

- Clasificación automática de imágenes en catálogos con etiquetas en mongol: el modelo asigna probabilidades a etiquetas candidatas sin necesidad de entrenamiento específico, útil para moderación de contenido o etiquetado de productos.
- Búsqueda visual en aplicaciones en mongol: indexar imágenes como embeddings y consultar con descripciones textuales en mongol mediante similitud coseno.
- Moderación de contenido en plataformas locales: clasificación zero-shot de imágenes frente a categorías definidas por el operador, con bajo coste de memoria (0,8 GB de repo).
- Sistemas de recomendación visual: comparar embeddings de imágenes y textos en mongol para sugerir productos o contenido relacionado.
- Organización de archivos multimedia: agrupar y etiquetar imágenes automáticamente según descripciones textuales en mongol.
- Investigación en visión-lenguaje para idiomas de bajos recursos: servir como punto de partida para estudiar el impacto del trimming en el rendimiento multilingüe.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en GPU de consumo o incluso CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en FP32/FP16 para el modelo de 204 M de parámetros; menos de 1 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, GTX 1660) y en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers`, `sentence-transformers`, `vLLM` (no aplica para codificadores), `TGI` (soporte limitado para clasificación), `ONNX`/`Optimum`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-mon-32768` | 204,4 M | No disponible | Mongol | Apache 2.0 | Versión podada para mongol |
| `google/siglip2-base-patch16-512` | 375,8 M | No disponible | Multilingüe | Apache 2.0 | Modelo original, vocabulario de 256.000 tokens |
| `google/siglip-base-patch16-512` | No disponible | No disponible | Multilingüe | Apache 2.0 | Generación anterior de SigLIP |

El modelo podado reduce parámetros un 45,62% frente al original, a costa de perder cobertura de idiomas distintos del mongol.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens poco frecuentes en mongol; el rendimiento en otros idiomas puede degradarse notablemente.
- No es un modelo generativo: no puede responder preguntas ni generar texto.
- Riesgo de alucinación no aplica en el sentido generativo, pero la clasificación zero-shot puede ser imprecisa con etiquetas ambiguas o fuera de dominio.
- La model card no reporta métricas de evaluación tras el trimming; el rendimiento real en mongol no está cuantificado.
- Licencia Apache 2.0 permite uso comercial con atribución; revisar obligaciones de la licencia del modelo base.
- El modelo está etiquetado como `quantized` en relación al base, aunque los pesos son safetensors; verificar compatibilidad con pipelines de producción.
- Contexto y longitud de secuencia no disponibles; asumir límites típicos de SigLIP 2 (parches de 512 px).

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-mon-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
