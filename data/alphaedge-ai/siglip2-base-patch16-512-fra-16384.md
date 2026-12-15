# alphaedge-ai/siglip2-base-patch16-512-fra-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-fra-16384` es un encoder vision-lenguaje derivado de `google/siglip2-base-patch16-512` mediante la técnica de *trimming* de vocabulario, especializado en francés. Reduce el vocabulario original de 256.000 tokens a 16.384 (un 93,60% menos) y el total de parámetros de 375.823.874 a 191.798.786 (un 48,97% menos), manteniendo la arquitectura SigLIP 2 y la resolución de parche 16 con entrada de 512 píxeles.

El modelo está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en francés, con una huella de memoria sensiblemente menor que el original. Es relevante para despliegues en producción donde el coste de almacenamiento e inferencia importa y el dominio lingüístico está acotado al francés, ya que el recorte de vocabulario elimina tokens poco frecuentes en ese idioma.

Publicado por `alphaedge-ai` bajo licencia Apache 2.0, se distribuye en formato safetensors y es compatible con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers. El repositorio ocupa 0,8 GB y registra 27 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje, patch 16, entrada 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` indica que es una versión recortada del original) |
| Idiomas soportados | fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: un encoder de imágenes con parches de 16x16 sobre entradas de 512 píxeles y un encoder de texto acoplado mediante pérdida sigmoide, orientado a representaciones conjuntas texto-imagen. No es un modelo generativo, sino un modelo de embeddings y clasificación.

El proceso de *trimming* consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings del encoder de texto. Según la model card, se emplearon 200.000 textos en francés del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens conservar. El resultado es un vocabulario de 16.384 tokens frente a los 256.000 originales. No se detalla en la información disponible si hubo reentrenamiento posterior, ajuste fino o calibración adicional tras el recorte.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en francés.
- Generación de embeddings de imagen y de texto para similitud texto-imagen.
- Recuperación y ranking imagen-texto en dominio francés.
- Integración con `sentence-transformers` (`encode`, `similarity`).
- Integración con el pipeline `zero-shot-image-classification` de Transformers.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso (es un encoder, no un LLM).
- Capacidad multilingüe limitada: el recorte de vocabulario degrada el rendimiento fuera del francés.

## Casos de uso

- Moderación de contenido visual en plataformas francófonas: clasificar imágenes contra etiquetas candidatas en francés sin entrenamiento específico, aprovechando la reducción de memoria para desplegar en instancias modestas.
- Búsqueda semántica de imágenes en catálogos en francés: indexar embeddings de imagen y consultar con descripciones textuales mediante `sentence-transformers`, con un coste de almacenamiento de embeddings menor al del modelo original.
- Etiquetado automático de activos digitales en francés: asignar categorías zero-shot a imágenes de archivo o bibliotecas corporativas sin anotación previa.
- Filtrado de imágenes en pipelines de datos: descartar o priorizar imágenes según similitud con descripciones textuales en francés antes de alimentar otros modelos.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones de producto en francés para ranking y recuperación.
- Verificación de consistencia imagen-texto: detectar desajustes entre una imagen y su pie o descripción en francés mediante puntuaciones de similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" y que puede rendir peor en otros idiomas, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 191,8 M de parámetros en fp32 serían aproximadamente 0,77 GB de pesos, y en fp16 aproximadamente 0,38 GB, más overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-fra-16384` | 191.798.786 | 16.384 | fr | Apache 2.0 | Versión recortada para francés |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingüe | no disponible en la información | Modelo base original |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en francés; el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen la equivalencia de rendimiento frente al modelo original.
- Al ser un modelo de embeddings y clasificación, no genera texto ni mantiene conversaciones; no debe usarse como LLM.
- Riesgo de sesgos heredados del modelo base y del dataset de minería (`lbourdois/fineweb-2-trimming`), no evaluado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución del modelo base y de los datasets empleados.
- El tag `base_model:quantized` sugiere que se trata de una versión derivada; no se detalla el método exacto de cuantización ni su impacto en precisión.
- El modelo fue creado en 2026-03-05 y actualizado en 2026-12-14; conviene revisar la model card por si cambian los detalles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-fra-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
