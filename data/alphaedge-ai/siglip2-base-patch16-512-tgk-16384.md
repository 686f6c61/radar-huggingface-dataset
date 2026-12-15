# alphaedge-ai/siglip2-base-patch16-512-tgk-16384

## Resumen

`siglip2-base-patch16-512-tgk-16384` es una versión "trimmed" (podada en vocabulario) de `google/siglip2-base-patch16-512`, un codificador visión-lenguaje de la familia SigLIP 2 de Google. Lo publica el usuario `alphaedge-ai` y está optimizado específicamente para el idioma tayiko (código `tg`), reduciendo el vocabulario original de 256.000 tokens a 16.384 tokens mediante la técnica de trimming documentada por Hugging Face.

El resultado es un modelo un 48,97% más pequeño en parámetros (191.798.786 frente a 375.823.874 del original) y con un tamaño de repositorio de 0,8 GB, pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen con un menor consumo de memoria. La reducción de vocabulario se apoya en 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en tayiko.

Es relevante porque demuestra una vía práctica de adaptación de encoders multimodales a idiomas de bajos recursos: mantener la arquitectura y el conocimiento visual del modelo base mientras se recorta drásticamente el coste de memoria asociado al vocabulario. La contrapartida es que el rendimiento fuera del tayiko puede degradarse al haberse eliminado tokens poco frecuentes en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder visión-lenguaje basado en transformer, patch size 16, resolución 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de embeddings; no se especifica ventana de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tayiko (`tg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un codificador de imágenes con parches de 16x16 a resolución 512 y un codificador de texto acoplado mediante una función de pérdida sigmoidea (SigLIP), diseñado para producir embeddings alineados de imagen y texto. SigLIP 2 introduce mejoras sobre SigLIP en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

No se ha realizado un reentrenamiento completo: la adaptación consiste en una reducción del vocabulario (trimming) de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el número de parámetros en un 48,97%. La selección de tokens se apoya en el análisis de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al tayiko. No se documentan detalles sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas más allá del propio procedimiento de trimming.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas textuales candidatas a una imagen sin entrenamiento específico.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers`.
- Búsqueda y recuperación multimodal: al producir embeddings alineados, sirve para indexar y recuperar imágenes a partir de consultas textuales.
- Procesamiento de texto en tayiko: el vocabulario está optimizado para este idioma.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de chat).
- No se documentan capacidades de visión generativa, audio ni modo "thinking".

## Casos de uso

- Clasificación automática de imágenes en tayiko: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en tayiko para categorizar imágenes en catálogos, archivos o flujos de moderación sin entrenar un clasificador específico.
- Búsqueda visual en aplicaciones en tayiko: indexar un corpus de imágenes con `SentenceTransformer.encode` y recuperar las más relevantes ante consultas textuales en tayiko mediante similitud coseno.
- Etiquetado de datasets para idiomas de bajos recursos: aplicar clasificación zero-shot para preetiquetar imágenes con descripciones en tayiko y acelerar la construcción de corpus anotados.
- Moderación de contenido visual: filtrar imágenes por categorías predefinidas en tayiko con un modelo de 0,8 GB desplegable en infraestructura modesta.
- Sistemas de recomendación multimodal: calcular similitud entre descripciones textuales en tayiko y elementos visuales para ordenar resultados en un catálogo.
- Prototipado en entornos con memoria limitada: al reducir parámetros casi a la mitad respecto al original, permite experimentar con SigLIP 2 en GPU de gama media o en CPU para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el modelo "debería comportarse de forma similar al original" en tayiko, pero no aporta métricas cuantitativas (por ejemplo, precisión zero-shot en ImageNet u otros conjuntos) que permitan verificar esa afirmación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 191,8 M de parámetros en safetensors (0,8 GB de repositorio), la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, incluyendo activaciones y buffers.
- GPU recomendadas: no se especifican; por tamaño, el modelo es apto para GPU consumer (RTX 3060, RTX 4090) y para GPU de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, según la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-tgk-16384` | 191,8 M | No disponible | No disponible (sin benchmarks) | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` (base) | 375,8 M | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP 2 trimmed para otros idiomas | No disponible | No disponible | No disponible | Apache 2.0 (previsiblemente) | Hugging Face |

La comparativa principal es frente al modelo base: el trimmed reduce parámetros un 48,97% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe fuera del tayiko. No se dispone de datos de rendimiento comparado con alternativas de la misma categoría (por ejemplo, CLIP o SigLIP originales) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera del tayiko: al eliminar tokens poco frecuentes en ese idioma, el modelo "puede no funcionar bien para otros idiomas", según advierte la propia model card.
- Riesgo de alucinación en clasificación: como todo modelo zero-shot, puede asignar etiquetas incorrectas con alta confianza cuando las categorías candidatas no se ajustan al contenido de la imagen.
- Sesgos: no se documentan sesgos específicos, pero hereda los del modelo base SigLIP 2 y los de los datos de minería (`lbourdois/fineweb-2-trimming`).
- Limitaciones de contexto: no se especifica la longitud máxima de texto soportada por el codificador de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribución.
- Caveat para producción: el modelo tiene 26 descargas y 0 likes en el Hub, sin validación comunitaria ni benchmarks publicados; se recomienda evaluar en el dominio concreto antes de desplegarlo.
- No es un modelo generativo: no produce texto ni respuestas conversacionales; solo embeddings y puntuaciones de similitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tgk-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
