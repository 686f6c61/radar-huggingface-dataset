# alphaedge-ai/siglip2-large-patch16-512-mkd-16384

## Resumen

`siglip2-large-patch16-512-mkd-16384` es una version recortada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, adaptada especificamente para el idioma macedonio. Lo publica la organizacion alphaedge-ai y se distribuye bajo licencia Apache 2.0. El modelo original tiene un vocabulario de 256.000 tokens; esta variante lo reduce a 16.384 tokens mediante la tecnica de trimming, lo que elimina el 93,60% de las entradas del vocabulario y reduce el numero total de parametros en un 27,81%.

El resultado es un modelo de 636.946.434 parametros frente a los 882.313.218 del original, con un tamano de repositorio de 2,5 GB. La reduccion de vocabulario esta orientada a macedonio: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes de ese idioma. El modelo conserva la tarea de clasificacion de imagenes zero-shot y la generacion de embeddings texto-imagen, pero pierde cobertura para otros idiomas.

Su relevancia practica reside en el ahorro de memoria y en la especializacion linguistica: para despliegues en macedonio permite servir un codificador SigLIP 2 con menor huella de parametros y un vocabulario mucho mas compacto, a costa de renunciar al multilingue amplio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, base `google/siglip2-large-patch16-512`, patch 16, resolucion 512) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` indica que es una version reducida del base) |
| Idiomas soportados | macedonio (mk) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un codificador vision-lenguaje que combina un encoder de vision con un encoder de texto y se entrena con una funcion de perdida sigmoidea sobre pares imagen-texto, en lugar del contraste softmax clasico de CLIP. El modelo base `google/siglip2-large-patch16-512` procesa imagenes con parches de 16x16 a resolucion 512 y esta descrito en el paper "SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features" (arXiv:2502.14786).

Sobre ese base se aplica el metodo de trimming documentado en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens, eliminando las entradas poco relevantes para macedonio, y se recortan las filas correspondientes de la matriz de embeddings de texto. Para seleccionar los tokens se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de ajuste adicionales tras el recorte.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en macedonio.
- Generacion de embeddings de imagen y de texto para similitud texto-imagen (interfaz `sentence-transformers`).
- Recuperacion y ranking imagen-texto dentro del dominio macedonio.
- Inferencia con la libreria `sentence-transformers` y con `transformers` (pipeline `zero-shot-image-classification`).
- Soporte linguistico limitado a macedonio; no se garantiza rendimiento en otros idiomas.
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Clasificacion automatica de imagenes en macedonio: el modelo permite etiquetar imagenes con categorias definidas en macedonio sin entrenamiento especifico, usando el pipeline de zero-shot image classification.
- Moderacion de contenido visual con etiquetas locales: se pueden definir etiquetas candidatas en macedonio para filtrar imagenes en plataformas dirigidas a ese mercado, aprovechando el vocabulario reducido y el menor consumo de memoria.
- Busqueda multimodal en macedonio: generando embeddings de imagen y de consultas textuales en macedonio se puede construir un indice de recuperacion texto-imagen con `sentence-transformers`.
- Organizacion de archivos fotograficos: clasificacion de imagenes por categorias en macedonio en aplicaciones de gestion de medios, con despliegue en hardware modesto gracias a la reduccion del 27,81% de parametros.
- Etiquetado de datasets para entrenamiento posterior: uso del modelo para preetiquetar imagenes con descripciones o clases en macedonio antes de una revision humana.
- Filtrado de catalogos de comercio electronico: asignacion de categorias visuales a productos con etiquetas en macedonio, integrable en pipelines de procesamiento por lotes.
- Clasificacion de imagenes medicas o industriales con taxonomias locales: cuando las etiquetas deben estar en macedonio y el despliegue debe caber en recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" con 16.384 tokens, sin aportar metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 636.946.434 parametros, en precision completa (fp32) serian aproximadamente 2,5 GB de pesos, y en fp16/bf16 alrededor de 1,3 GB, sin contar activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: por el tamano de pesos (1,3-2,5 GB segun precision) es plausible en GPUs de consumo con 4-8 GB de VRAM, aunque no se documenta soporte ni requisitos oficiales.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-mkd-16384` | 636.946.434 | 16.384 | macedonio | apache-2.0 | zero-shot image classification, embeddings |
| `google/siglip2-large-patch16-512` (base) | 882.313.218 | 256.000 | multilingue | no disponible en la informacion | zero-shot image classification, embeddings |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base: esta variante reduce parametros un 27,81% y vocabulario un 93,60%, pero restringe el soporte linguistico a macedonio.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el rendimiento fuera del macedonio puede degradarse notablemente, segun advierte la propia model card.
- No hay benchmarks publicados que confirmen la equivalencia de rendimiento frente al modelo base.
- Riesgo de alucinacion en la asignacion de etiquetas: como clasificador zero-shot, la calidad depende de las etiquetas candidatas y del dominio de las imagenes.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base SigLIP 2 y los del dataset de minado `lbourdois/fineweb-2-trimming`.
- Limitaciones de contexto: no se especifica la longitud de contexto del encoder de texto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes; no se indican restricciones adicionales.
- El modelo esta orientado a tareas de codificacion y similitud, no a generacion de texto ni a razonamiento; no debe usarse como sustituto de un LLM.
- El tag `base_model:quantized` indica que es una version reducida del base; conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mkd-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadisticas del recorte: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-large-patch16-512-16384.png
