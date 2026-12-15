# alphaedge-ai/siglip2-giant-opt-patch16-384-swe-32768

## Resumen

`siglip2-giant-opt-patch16-384-swe-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384`, publicada por `alphaedge-ai`. El ajuste reduce el vocabulario de 256.000 a 32.768 tokens (un 87,20% menos) mediante la técnica de trimming, lo que rebaja el total de parámetros de 1.871.885.426 a 1.614.722.162 (un 13,74% menos) y el tamaño del repositorio a 6,5 GB. El resultado es un modelo más ligero pensado para su uso en sueco (`sv`) en tareas de clasificación de imágenes zero-shot y similitud texto-imagen.

El modelo mantiene la arquitectura SigLIP 2 (parcheado 16×384) y se distribuye en formato safetensors, con soporte para `sentence-transformers` y el pipeline `zero-shot-image-classification` de Transformers. Es relevante para equipos que despliegan clasificación visual multilingüe en entornos con memoria limitada y cuyo dominio principal es el sueco, ya que permite ahorrar huella de memoria a costa de perder cobertura léxica en otros idiomas.

La licencia es Apache 2.0 y el modelo está etiquetado con `region:eu`. El recorte se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch 16, resolucion 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos completos); no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | sueco (`sv`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-giant-opt-patch16-384`, un codificador visión-lenguaje SigLIP 2 con parches de 16×16 y resolución de entrada 384×384. SigLIP 2 introduce mejoras sobre SigLIP en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786. La variante `opt` corresponde al checkpoint optimizado de Google.

El ajuste de `alphaedge-ai` no reentrena el modelo desde cero: aplica trimming de vocabulario, es decir, elimina del vocabulario del tokenizador los tokens poco frecuentes en sueco y remapea los embeddings de texto en consecuencia. El proceso se guió con 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y redujo el vocabulario de 256.000 a 32.768 tokens. No se documentan detalles sobre datos de entrenamiento originales, uso de RLHF/DPO ni innovaciones adicionales más allá del propio recorte.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en sueco.
- Similitud texto-imagen mediante embeddings conjuntos (uso con `sentence-transformers`).
- Generación de embeddings de imagen y de texto en el mismo espacio vectorial.
- Localización y características densas heredadas de SigLIP 2 (según el paper base).
- Soporte multilingüe limitado al sueco tras el recorte de vocabulario.
- No dispone de tool calling, agentes ni razonamiento multi-paso (es un codificador, no un modelo generativo de texto).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en catálogos suecos: el modelo permite asignar etiquetas textuales en sueco a imágenes sin entrenamiento específico, usando el pipeline `zero-shot-image-classification`.
- Búsqueda semántica texto-imagen en sueco: generando embeddings de imágenes y consultas con `SentenceTransformer`, se puede construir un índice vectorial para recuperación de imágenes por descripción textual.
- Moderación de contenido visual con etiquetas en sueco: clasificación zero-shot de imágenes frente a categorías definidas por el equipo de moderación, aprovechando la reducción de memoria para despliegue en servidores modestos.
- Etiquetado de datasets de imágenes para sueco: generación automática de etiquetas candidatas en sueco para conjuntos no anotados, útil como preetiquetado antes de revisión humana.
- Sistemas de recomendación visual con descripciones en sueco: similitud entre imágenes de producto y descripciones textuales en sueco para ranking de resultados.
- Filtrado de imágenes en pipelines de datos: clasificación rápida de imágenes por categoría en un pipeline de ingesta, con un modelo de 1,6B parámetros y 6,5 GB de pesos que cabe en GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,2 GB de pesos más activaciones (el repositorio ocupa 6,5 GB, lo que sugiere pesos en fp32 o mixtos; en bf16 serían unos 3,2 GB).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX A6000 para inferencia de alta capacidad.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 o GPUs con 8 GB o más en bf16; en fp32 necesitaría unos 6,5 GB.
- Opciones de despliegue: `sentence-transformers`, pipeline de `transformers`, y servidores de inferencia compatibles con modelos de embeddings (por ejemplo, TGI o vLLM no están documentados para este modelo concreto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-swe-32768` | 1.614.722.162 | no disponible | sueco | apache-2.0 | Hugging Face |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | no disponible | multilingüe | apache-2.0 (según modelo base) | Hugging Face |
| `google/siglip2-base-patch16-384` | no disponible en la información | no disponible | multilingüe | apache-2.0 (según modelo base) | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo recortado reduce parámetros y vocabulario respecto al original, pero no se han publicado métricas comparativas de rendimiento.

## Limitaciones y advertencias

- El recorte de vocabulario está optimizado para sueco; el rendimiento en otros idiomas puede degradarse notablemente al haberse eliminado tokens poco frecuentes en sueco.
- Riesgo de alucinación en etiquetas: al ser un modelo de clasificación zero-shot, puede asignar etiquetas incorrectas ante imágenes o etiquetas fuera de dominio.
- No se han publicado benchmarks que validen la pérdida de rendimiento frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/siglip2-giant-opt-patch16-384`.
- El modelo es un codificador visión-lenguaje, no un generador de texto: no debe usarse para tareas de generación, razonamiento o agentes.
- La longitud de contexto y los detalles de cuantización no están documentados; en producción conviene validar el comportamiento con el tokenizador recortado.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-swe-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
