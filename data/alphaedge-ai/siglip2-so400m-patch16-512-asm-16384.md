# alphaedge-ai/siglip2-so400m-patch16-512-asm-16384

## Resumen

`siglip2-so400m-patch16-512-asm-16384` es una version podada (trimmed) del modelo multimodal `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai`. Se trata de un encoder vision-lenguaje SigLIP 2 especializado en el idioma asames (codigo `as`) mediante reduccion del vocabulario de 256.000 a 16.384 tokens, lo que reduce el numero total de parametros un 24,29% (de 1.136.555.698 a 860.518.066) y el tamano del repositorio a 3,4 GB.

El modelo conserva la funcionalidad del original: clasificacion de imagenes zero-shot y calculo de similitud texto-imagen mediante embeddings, pero con una huella de memoria notablemente menor. Es relevante para despliegues en entornos con recursos limitados que necesiten procesar contenido visual con etiquetas en asames, aunque pierde cobertura para otros idiomas al eliminar tokens de su vocabulario.

La poda se realizo con el metodo trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del idioma objetivo. La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors con soporte para `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje, ViT con patch size 16 y resolucion 512) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con librerias estandar) |
| Idiomas soportados | as (asames) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de SigLIP 2, una familia de encoders vision-lenguaje presentada en el paper arXiv:2502.14786. La arquitectura combina un vision transformer (ViT) con patch size 16 y resolucion de entrada 512x512 con un encoder de texto, entrenados conjuntamente con una funcion de perdida sigmoidea (SigLIP) en lugar de softmax contrastivo. Esta variante `so400m` corresponde a la configuracion "shape-optimized" de 400 millones de parametros del backbone visual.

El proceso de trimming consistio en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens (una reduccion del 93,60%) y recortar las filas correspondientes de la matriz de embeddings del encoder de texto. Para seleccionar los tokens conservados se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` centrados en asames. El resultado es un modelo con 860.518.066 parametros frente a los 1.136.555.698 del original, una reduccion del 24,29%. No se realizo reentrenamiento adicional tras la poda; el modelo hereda los pesos del original en las dimensiones conservadas.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en asames.
- Calculo de embeddings de imagen y de texto para similitud texto-imagen.
- Recuperacion multimodal (image-text retrieval) mediante espacios de embedding alineados.
- Procesamiento de imagenes a resolucion 512x512 con patch size 16.
- Integracion con `sentence-transformers` para pipelines de similitud y busqueda semantica.
- Integracion con el pipeline `zero-shot-image-classification` de `transformers`.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en asames: el modelo permite etiquetar imagenes con categorias descritas en asames sin entrenamiento especifico, usando el pipeline `zero-shot-image-classification` con listas de etiquetas candidatas.
- Moderacion de contenido visual con etiquetas en asames: se pueden definir categorias de contenido no deseado en asames y puntuar imagenes entrantes por similitud, aprovechando la reduccion de memoria para desplegar en servidores modestos.
- Busqueda semantica de imagenes por consulta textual en asames: generando embeddings de imagen y texto con `sentence-transformers` y calculando similitudes, se construye un indice vectorial para recuperacion de imagenes a partir de descripciones en asames.
- Organizacion de catalogos visuales: en comercio electronico o archivos fotograficos con metadatos en asames, el modelo permite agrupar y etiquetar imagenes automaticamente por similitud con descripciones textuales.
- Sistemas de accesibilidad: generacion de descripciones o etiquetas en asames para imagenes, integrando el modelo como componente de un pipeline mayor que traduzca o sintetice texto a partir de las etiquetas recuperadas.
- Filtrado de datasets multimodales: el modelo puede puntuar pares imagen-texto en asames para detectar desalineaciones o duplicados antes de entrenar otros modelos, gracias a su capacidad de calcular similitud texto-imagen.
- Despliegue en entornos con recursos limitados: al requerir un 24,29% menos de parametros que el original, es adecuado para inferencia en GPU de gama media o en CPU con cuantizacion, en aplicaciones donde el idioma principal sea el asames.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y del encoder visual; en torno a 4-5 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 1,7-2 GB para pesos, con overhead adicional; en torno a 2,5-3 GB en total.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 0,9-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16, como RTX 3050, RTX 3060, RTX 4060 o superiores; para cargas por lotes, A10, L4, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en fp16, y en 2 GB o mas con cuantizacion de 8 bits.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embeddings; no se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-asm-16384 | 860.518.066 | no disponible (embeddings) | as | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | no disponible (embeddings) | multilingue | Apache 2.0 | Hugging Face |
| SigLIP 2 base (variantes de menor tamano) | no disponible | no disponible (embeddings) | multilingue | Apache 2.0 | Hugging Face |

El modelo podado ofrece un 24,29% menos de parametros que el original de Google, a costa de perder cobertura multilingue y quedarse solo en asames. Frente a otras variantes de SigLIP 2 de menor tamano, no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens elimina tokens no usados en asames; el rendimiento en otros idiomas puede degradarse severamente, segun advierte la propia model card.
- No es un modelo generativo: no puede producir texto, codigo ni razonamiento; solo genera embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas erroneas cuando las categorias candidatas no se corresponden con el contenido visual.
- La poda no incluye reentrenamiento; el rendimiento en asames puede diferir del original aunque la model card indica que "deberia comportarse de forma similar".
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Google tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (30) y ningun like en el momento de la consulta, lo que limita la evidencia empirica de su calidad en produccion.
- No se documentan resultados de benchmarks que respalden las afirmaciones de rendimiento.
- El idioma asames tiene una comunidad de usuarios limitada; verificar la calidad del tokenizador para dominios tecnicos o vocabulario especializado antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-asm-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadisticas del modelo: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-so400m-patch16-512-16384.png
