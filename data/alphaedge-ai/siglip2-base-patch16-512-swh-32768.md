# alphaedge-ai/siglip2-base-patch16-512-swh-32768

## Resumen

`siglip2-base-patch16-512-swh-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El proceso de trimming reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, seleccionando los más relevantes para el suajili (swh) mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 45,62% más pequeño en parámetros (204.381.698 frente a 375.823.874) y con un vocabulario un 87,20% menor.

El modelo mantiene la arquitectura SigLIP 2 (encoder de visión y texto con patch size 16 y resolución 512) y está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en suajili. Al reducir el vocabulario, disminuye la huella de memoria y el tamaño del repositorio (0,8 GB), a costa de perder cobertura léxica en otros idiomas. Es relevante para despliegues en entornos con recursos limitados que necesiten recuperación o etiquetado multimodal específicamente en suajili.

La ficha se basa únicamente en los metadatos del Hub y en la model card proporcionada; no se dispone de resultados de benchmarks ni de detalles adicionales de entrenamiento más allá de los indicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder visión-lenguaje, patch size 16, resolución 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se marca como quantized en metadatos) |
| Idiomas soportados | suajili (swh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-base-patch16-512`, un encoder visión-lenguaje de la familia SigLIP 2 descrita en el paper arXiv:2502.14786. La arquitectura combina un encoder de imágenes con patch size 16 a resolución 512 y un encoder de texto, entrenados de forma conjunta para alinear representaciones imagen-texto. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovación principal de esta variante es el trimming del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens más relevantes para el suajili, eliminando el resto del vocabulario original de 256.000 tokens. Según la model card, el modelo podado debería comportarse de forma similar al original en suajili, pero puede rendir peor en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado. No se indica si se realizó un ajuste fino posterior al trimming.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en suajili.
- Similitud texto-imagen y generación de embeddings de imagen y de texto (vía `sentence-transformers`).
- Recuperación multimodal (image-text retrieval) en suajili.
- Soporte de pipeline `zero-shot-image-classification` en Transformers.
- Capacidades multilingües limitadas al suajili; el rendimiento en otros idiomas puede degradarse por la reducción de vocabulario.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificación automática de imágenes en suajili: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en suajili para etiquetar catálogos, contenidos o inventarios sin entrenamiento específico.
- Búsqueda multimodal en suajili: indexar imágenes y consultas textuales mediante embeddings de `sentence-transformers` para construir un buscador texto-imagen en ese idioma.
- Moderación de contenido visual con etiquetas en suajili: clasificar imágenes frente a categorías definidas por el operador en suajili, aprovechando la reducción de memoria para desplegar en servidores modestos.
- Filtrado y curación de datasets: calcular similitudes texto-imagen para depurar colecciones de imágenes con descripciones en suajili.
- Sistemas de accesibilidad o descripción de imágenes en suajili: emparejar imágenes con descripciones candidatas para asistir en tareas de etiquetado asistido.
- Despliegue en entornos con recursos limitados: el modelo pesa 0,8 GB y tiene 204 millones de parámetros, lo que facilita su ejecución en CPU o GPUs consumer para tareas de inferencia por lotes.
- Prototipado de aplicaciones de visión para mercados de África Oriental: usar el modelo como base para clasificación y recuperación en suajili antes de invertir en modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204 millones de parámetros en safetensors (0,8 GB de repositorio), la inferencia en fp32 rondaría los 0,8 GB de pesos y en fp16/bf16 aproximadamente 0,4 GB, más overhead de activaciones y del encoder de imagen a resolución 512.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se han publicado cifras oficiales.
- Opciones de despliegue: Transformers (`pipeline`), `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-swh-32768 | 204.381.698 | 32.768 | suajili | apache-2.0 | no disponible |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingüe | no disponible en la informacion | no disponible |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | según idioma | no disponible | no disponible |

La comparativa principal es frente al modelo base `google/siglip2-base-patch16-512`: esta variante reduce parámetros un 45,62% y vocabulario un 87,20%, a cambio de especializarse en suajili y perder cobertura en otros idiomas. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El trimming elimina tokens poco usados en suajili; el rendimiento en otros idiomas puede degradarse significativamente.
- No hay benchmarks publicados que validen la degradación o la equivalencia de rendimiento frente al modelo original.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al derivar de un modelo entrenado con datos web, puede heredar sesgos del dataset original.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minería.
- La model card no detalla la longitud de contexto ni el proceso exacto de selección de tokens más allá del dataset y el número de textos.
- El modelo está orientado a tareas de clasificación y similitud; no es un modelo generativo y no debe usarse para generación de texto.
- El repositorio tiene muy pocas descargas (5) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-swh-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
