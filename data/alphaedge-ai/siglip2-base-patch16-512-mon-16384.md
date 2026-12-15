# alphaedge-ai/siglip2-base-patch16-512-mon-16384

## Resumen

`siglip2-base-patch16-512-mon-16384` es una versión podada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google, adaptada específicamente al idioma mongol mediante reducción de vocabulario. Lo publica el usuario `alphaedge-ai` y deriva de `google/siglip2-base-patch16-512`, un modelo de la familia SigLIP 2 presentada en el paper arXiv:2502.14786.

El modelo reduce el vocabulario original de 256.000 tokens a 16.384 (una reducción del 93,60%), lo que rebaja el número de parámetros de 375.823.874 a 191.798.786 (48,97% menos) y el tamaño del repositorio a 0,8 GB. Está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en mongol, con una huella de memoria notablemente menor que el modelo original.

Es relevante porque muestra una técnica práctica de compresión de modelos multimodales: recortar el vocabulario a los tokens realmente útiles para un idioma concreto permite desplegar codificadores visión-lenguaje en entornos con recursos limitados, a costa de degradar el rendimiento en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de doble torre) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | mongol (mn) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`, un codificador de doble torre con parches de 16x16 y resolución de entrada de 512 píxeles. SigLIP 2 introduce mejoras sobre SigLIP en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

El proceso de poda (trimming) reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens. Para seleccionar los tokens conservados se utilizaron 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, filtrando por frecuencia de uso en mongol. El modelo resultante se marca como `base_model_relation: quantized` en los metadatos, aunque la operación real es una reducción de vocabulario y de la matriz de embeddings asociada. No se dispone de información sobre datos de entrenamiento adicionales, RLHF ni ajuste fino posterior a la poda.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en mongol.
- Generación de embeddings de imagen y de texto para cálculo de similitud texto-imagen.
- Recuperación multimodal (búsqueda de imágenes por texto y viceversa) en mongol.
- Integración con `sentence-transformers` para pipelines de embeddings.
- Integración con `transformers` mediante el pipeline `zero-shot-image-classification`.
- No es un modelo generativo: no produce texto libre, código ni razonamiento.
- No dispone de tool calling, agentes ni modo de razonamiento.
- Soporte multilingüe limitado al mongol; el rendimiento en otros idiomas puede degradarse por la eliminación de tokens.

## Casos de uso

- Clasificación automática de imágenes en mongol: el modelo permite etiquetar imágenes con categorías descritas en mongol sin entrenamiento supervisado, usando el pipeline `zero-shot-image-classification` con etiquetas candidatas.
- Búsqueda visual en catálogos en mongol: generando embeddings de imágenes y de consultas textuales en mongol, se puede construir un motor de búsqueda semántica texto-imagen con `sentence-transformers`.
- Moderación de contenido visual: clasificación zero-shot de imágenes en categorías definidas en mongol, útil en plataformas dirigidas a usuarios mongoloparlantes.
- Organización de archivos fotográficos: agrupación y etiquetado automático de imágenes mediante similitud de embeddings con descripciones en mongol.
- Sistemas de recomendación visual: cálculo de similitud entre imágenes y descripciones textuales en mongol para sugerir contenido relevante.
- Despliegue en entornos con recursos limitados: al reducir el tamaño en un 48,97% respecto al original, el modelo cabe en infraestructura modesta para tareas de clasificación e indexación de imágenes.
- Investigación en poda de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en modelos visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB en safetensors, por lo que la inferencia en precisión completa requiere aproximadamente 1 GB de VRAM más el espacio de activaciones para lotes de imágenes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo suficientemente pequeño para GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y potencialmente `vLLM` o `TGI` no están documentados para este modelo; `llama.cpp` y `Ollama` no son aplicables a un codificador visión-lenguaje de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-mon-16384 | 191.798.786 | 16.384 tokens | mongol | apache-2.0 |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 tokens | multilingüe | apache-2.0 |
| google/siglip2-base-patch16-384 | no disponible | no disponible | multilingüe | apache-2.0 |

El modelo podado reduce a la mitad los parámetros respecto al SigLIP 2 base original, a cambio de restringir el soporte lingüístico al mongol. Frente a variantes de menor resolución como `siglip2-base-patch16-384`, la diferencia principal es la resolución de entrada (512 frente a 384 píxeles) y el vocabulario reducido.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del mongol puede degradarse significativamente, ya que se eliminaron tokens no frecuentes en ese idioma.
- Al ser un modelo de embeddings y clasificación, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir clasificaciones erróneas en imágenes ambiguas o fuera de dominio.
- La poda de vocabulario puede afectar a la calidad de las representaciones textuales en mongol si el corpus de minería (200.000 textos) no cubre todo el vocabulario técnico o especializado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base de Google.
- No se han publicado benchmarks que validen el rendimiento tras la poda; el autor indica que "debería comportarse de forma similar al original", pero no lo cuantifica.
- El modelo tiene pocas descargas (27) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-mon-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
