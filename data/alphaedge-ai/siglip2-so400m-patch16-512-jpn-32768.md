# alphaedge-ai/siglip2-so400m-patch16-512-jpn-32768

## Resumen

`siglip2-so400m-patch16-512-jpn-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens, seleccionados específicamente para japonés, lo que disminuye el número de parámetros un 22,63 % (de 1.136.555.698 a 879.392.434) y reduce el espacio en memoria del repositorio a 3,5 GB.

La poda se realizó con el método *trimming* documentado por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en japonés. El resultado es un modelo de clasificación de imágenes zero-shot y de similitud texto-imagen con una huella mucho menor, pensado para despliegues en japonés donde el vocabulario multilingüe completo es innecesario.

Es relevante porque demuestra una vía práctica de compresión de modelos SigLIP 2 sin reentrenamiento completo: se mantiene la arquitectura y los pesos del codificador, pero se recorta la matriz de embeddings y la capa de proyección de texto, lo que abarata la inferencia y el almacenamiento en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de doble torre) |
| Parámetros totales | 879.392.434 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo no declara variantes GGUF ni cuantizadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 3,5 GB, pipeline `zero-shot-image-classification`, librería `sentence-transformers`, modelo base `google/siglip2-so400m-patch16-512`, relación con el base `quantized` (poda de vocabulario).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google: un codificador de imágenes tipo ViT con parches de 16×16 y resolución de entrada de 512×512 (según el sufijo `so400m-patch16-512`), emparejado con un codificador de texto, entrenados con la función de pérdida sigmoidea de SigLIP en lugar de softmax contrastivo. El modelo original fue entrenado con datos multilingües y mejoras de comprensión semántica, localización y características densas descritas en el paper de SigLIP 2 (arXiv:2502.14786).

La modificación respecto al modelo base es exclusivamente de vocabulario: se recortan los embeddings de tokens del codificador de texto de 256.000 a 32.768 entradas, conservando los tokens más frecuentes en japonés según el análisis de 200.000 textos de `lbourdois/fineweb-2-trimming`. No se documenta reentrenamiento adicional ni ajuste fino tras la poda; el autor indica que el modelo podado debería comportarse de forma similar al original en japonés, pero puede degradarse en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado. No se especifican datos de RLHF/DPO (no aplica a un modelo de embeddings).

## Capacidades

- Clasificación de imágenes zero-shot mediante similitud texto-imagen con etiquetas candidatas en japonés.
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Cálculo de similitud coseno entre imágenes y textos (vía `sentence-transformers`).
- Comprensión semántica y características densas heredadas de SigLIP 2 (localización y representaciones densas según el paper base).
- Soporte de pipeline `zero-shot-image-classification` en Transformers.
- Capacidad multilingüe limitada: el vocabulario podado está optimizado para japonés; el rendimiento en otros idiomas no está garantizado.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Clasificación automática de imágenes en catálogos japoneses: etiquetar productos o fotos con categorías en japonés sin entrenamiento específico, usando el pipeline zero-shot con listas de etiquetas candidatas.
- Moderación de contenido visual en plataformas japonesas: comparar imágenes contra etiquetas textuales en japonés para detectar categorías no deseadas, con un modelo de 879 M de parámetros y 3,5 GB de repo.
- Búsqueda multimodal en japonés: indexar imágenes y consultas textuales en japonés con embeddings de `sentence-transformers` y recuperar por similitud coseno.
- Sistemas de recomendación visual: generar embeddings de imágenes de producto y emparejarlos con descripciones textuales en japonés para ranking.
- Etiquetado asistido de datasets: preanotar imágenes con etiquetas candidatas en japonés antes de revisión humana, reduciendo el coste frente a un modelo multilingüe completo.
- Despliegue en entornos con memoria limitada: al ser un 22,63 % más pequeño que el SigLIP 2 base, encaja mejor en servidores con GPU modestas o en inferencia por lotes en CPU/GPU de gama media para tareas de similitud imagen-texto en japonés.
- Verificación de coincidencia imagen-texto: comprobar si una imagen y una descripción en japonés son coherentes, útil en control de calidad de contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 879 M de parámetros en fp32 serían aproximadamente 3,5 GB de pesos, y en fp16/bf16 alrededor de 1,8 GB, más memoria para activaciones y el codificador de imagen a 512×512.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060/4060 (8-12 GB) en fp16, y en GPUs de datacenter (A100, H100) para inferencia por lotes.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más en fp16, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto / tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-jpn-32768` | 879.392.434 | 32.768 | japonés | Apache 2.0 | zero-shot image classification / embeddings |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 (según modelo base) | zero-shot image classification / embeddings |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base de Google: el podado reduce parámetros un 22,63 % y vocabulario un 87,20 %, a cambio de perder cobertura multilingüe fuera del japonés. No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario reducido a 32.768 tokens está optimizado para japonés; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens poco usados en el idioma seleccionado.
- No se han publicado benchmarks que confirmen que el rendimiento en japonés iguala al del modelo base; el autor solo afirma que "debería" comportarse de forma similar.
- Es un modelo de embeddings/clasificación, no generativo: no sirve para generación de texto, razonamiento, código ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en zero-shot cuando las etiquetas candidatas son ambiguas o el dominio está poco representado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del dataset de minería (`lbourdois/fineweb-2-trimming`).
- El repositorio tiene pocas descargas (58) y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.
- No se documentan requisitos de hardware ni latencias oficiales; las estimaciones de VRAM son aproximadas.
- La resolución de entrada de 512×512 implica mayor coste computacional que variantes de 224 o 384 si se usa en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-jpn-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
