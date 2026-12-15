# alphaedge-ai/siglip2-base-patch16-512-tel-32768

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-tel-32768` es una versión recortada (trimmed) del encoder visión-lenguaje `google/siglip2-base-patch16-512`, especializada en telugu (código ISO `te`). El autor, alphaedge-ai, aplica la técnica de trimming de vocabulario para reducir el vocabulario original de 256.000 tokens a 32.768, lo que rebaja el número de parámetros de 375,8 millones a 204,4 millones (un 45,62% menos) y reduce el tamaño del repositorio a 0,8 GB.

El modelo conserva la arquitectura SigLIP 2 base con parches de 16x16 y resolución de entrada de 512x512, y se publica en formato safetensors bajo licencia Apache 2.0. Su tarea principal es la clasificación de imágenes zero-shot y el cálculo de similitudes imagen-texto en telugu, por lo que resulta relevante para despliegues con recursos limitados que necesiten un encoder multimodal en ese idioma.

La ventaja práctica es directa: menor huella de memoria y menos parámetros manteniendo un rendimiento esperado similar al original en telugu, a costa de degradar el comportamiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer con parches 16x16) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embedding imagen-texto, sin ventana de contexto generativa declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-base-patch16-512`, un encoder visión-lenguaje de la familia SigLIP 2 con parches de 16x16 y entrada de 512x512 píxeles. SigLIP 2 introduce mejoras en comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786. El modelo base tiene 375.823.874 parámetros y un vocabulario de 256.000 tokens.

Sobre esa base, alphaedge-ai aplica trimming de vocabulario: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en telugu y se recorta el vocabulario a 32.768 tokens (reducción del 87,20%). Esto elimina los embeddings de tokens poco usados en telugu y reduce el total de parámetros un 45,62%. No se indica en la información disponible si hubo reentrenamiento adicional tras el recorte, ni detalles de RLHF/DPO (no aplica a un encoder de similitud).

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en telugu.
- Cálculo de similitud imagen-texto y generación de embeddings conjuntos (vía `sentence-transformers`).
- Recuperación multimodal imagen-texto en telugu.
- Integración con pipelines de `transformers` (`zero-shot-image-classification`) y con la librería `sentence-transformers`.
- Soporte multilingüe limitado al telugu; el resto de idiomas puede degradarse por el recorte de vocabulario.
- No dispone de generación de texto, tool calling, agentes ni modo de razonamiento (es un encoder, no un modelo generativo).

## Casos de uso

- Clasificación automática de imágenes en catálogos en telugu: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en telugu para etiquetar productos sin entrenamiento específico.
- Búsqueda multimodal en telugu: indexar imágenes y consultas textuales en telugu con `sentence-transformers` y recuperar por similitud coseno.
- Moderación de contenido visual con etiquetas en telugu: clasificar imágenes frente a categorías definidas en telugu en entornos con presupuesto de memoria reducido (0,8 GB de repo).
- Filtrado y curación de datasets: calcular similitud imagen-texto para descartar pares mal alineados en corpus en telugu.
- Sistemas de accesibilidad: describir o etiquetar imágenes para usuarios telugu-hablantes mediante etiquetas candidatas predefinidas.
- Despliegue en dispositivos con recursos limitados: al tener un 45,62% menos de parámetros que el original, es adecuado para entornos edge o contenedores pequeños donde el modelo completo no cabe.
- Anotación semiautomática: preetiquetar imágenes con categorías en telugu antes de revisión humana en flujos de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204,4 millones de parámetros en fp32 serían aproximadamente 0,8 GB de pesos, y en fp16/bf16 alrededor de 0,4 GB, más overhead de activaciones para imágenes de 512x512.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con al menos 4-8 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-tel-32768 | 204.381.698 | 32.768 | telugu | Apache 2.0 | no disponible |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingue | Apache 2.0 (modelo base) | no disponible |
| Otros recortes de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado directamente es su base `google/siglip2-base-patch16-512`: este recorte reduce parámetros un 45,62% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe fuera del telugu. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del telugu puede degradarse notablemente.
- Es un encoder de similitud imagen-texto, no un modelo generativo: no produce texto libre ni razonamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber clasificaciones erróneas en zero-shot si las etiquetas candidatas no están bien formuladas en telugu.
- No se han publicado benchmarks que confirmen el rendimiento real tras el trimming; la model card solo afirma que "debería" comportarse de forma similar al original.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- No hay información sobre cuantizaciones oficiales ni sobre latencia/throughput en producción.
- El modelo tiene muy pocas descargas (21) y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tel-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
