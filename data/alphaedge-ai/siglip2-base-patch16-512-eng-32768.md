# alphaedge-ai/siglip2-base-patch16-512-eng-32768

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-eng-32768` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai` bajo licencia Apache 2.0. El modelo reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens (un 87,20% menos) mediante la tecnica de trimming descrita en el blog de Hugging Face, lo que deja el numero de parametros en 204.381.698 frente a los 375.823.874 del original, es decir, un 45,62% mas pequeno. El repositorio ocupa 0,8 GB en formato safetensors y se distribuye con la libreria `sentence-transformers`.

El proposito del modelo es la clasificacion de imagenes zero-shot y el calculo de similitud texto-imagen, tareas para las que SigLIP 2 esta disenado. Al eliminar los tokens menos frecuentes en ingles, se obtiene una huella de memoria notablemente menor y, en teoria, un rendimiento equivalente al original en tareas en ingles, con la contrapartida de perder cobertura multilingue. Es relevante ahora porque permite desplegar un codificador vision-lenguaje de calidad en entornos con VRAM o almacenamiento limitados, a costa de restringir el uso a textos en ingles.

El modelo hereda la arquitectura SigLIP 2 con parches de 16x16 y resolucion de entrada de 512x512, y su tokenizador queda limitado a 32.768 tokens tras el proceso de minado sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT patch16 a 512x512 con torre de texto) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version podada de `google/siglip2-base-patch16-512`, un codificador vision-lenguaje de la familia SigLIP 2 presentada en el paper arXiv:2502.14786 ("SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features"). La arquitectura combina una torre de vision tipo ViT con parches de 16x16 sobre imagenes de 512x512 y una torre de texto, entrenadas de forma conjunta para alinear representaciones imagen-texto. El modelo original soporta multiples idiomas, pero esta variante ha sido optimizada exclusivamente para ingles.

El proceso de trimming reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que elimina el 87,20% de las entradas y reduce el numero de parametros en un 45,62% (de 375.823.874 a 204.381.698). Para decidir que tokens conservar se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se documenta en la informacion disponible si hubo reentrenamiento adicional, fine-tuning o ajuste de pesos tras el podado; la model card indica que el modelo podado "deberia comportarse de forma similar al original" en ingles. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificacion de imagenes zero-shot: permite etiquetar imagenes contra una lista de etiquetas candidatas en ingles sin entrenamiento especifico.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables para recuperacion y ranking multimodal.
- Recuperacion multimodal: busqueda de imagenes a partir de descripciones textuales en ingles.
- Codificacion de imagenes a 512x512 con parches de 16x16.
- Soporte de la libreria `sentence-transformers` y del pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingue: no disponible; el modelo esta optimizado solo para ingles y puede degradarse en otros idiomas.
- Tool calling, agentes, razonamiento multi-paso, generacion de texto libre, vision generativa, audio o modo thinking: no disponibles; es un codificador, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos de producto: se pasan las imagenes y una lista de etiquetas candidatas en ingles al pipeline `zero-shot-image-classification` para asignar categorias sin entrenar un clasificador especifico, aprovechando el menor tamano del modelo para desplegarlo en servidores modestos.
- Busqueda semantica de imagenes en una biblioteca digital: se generan embeddings de imagenes y de consultas textuales en ingles con `SentenceTransformer` y se ordenan por similitud coseno, lo que permite recuperar imagenes relevantes sin etiquetas manuales.
- Moderacion de contenido visual: se compara cada imagen contra etiquetas de categorias sensibles en ingles para marcar contenido que requiera revision humana, con un coste de memoria inferior al del SigLIP 2 original.
- Organizacion automatica de archivos fotograficos: se clasifican lotes de imagenes por temas (paisajes, personas, comida, etc.) en pipelines batch, usando el menor tamano del modelo para procesar volumenes grandes en CPU o GPU consumer.
- Filtrado de datasets de vision: se usa como modelo de puntuacion para etiquetar o descartar imagenes de un corpus segun su similitud con descripciones textuales en ingles, integrandose en pipelines de preparacion de datos.
- Sistemas de recomendacion visual: se calculan embeddings de imagenes de catalogo y de descripciones de usuario para recomendar articulos similares, aprovechando la reduccion de parametros para servir el modelo junto a otros componentes en la misma GPU.
- Anotacion asistida en investigacion: se emplea para preetiquetar imagenes en estudios con presupuesto de anotacion limitado, revisando despues las etiquetas propuestas por el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta las estadisticas de podado (vocabulario de 256.000 a 32.768 tokens, reduccion del 87,20%; parametros de 375.823.874 a 204.381.698, reduccion del 45,62%) y afirma que el modelo podado "deberia comportarse de forma similar al original" en ingles, sin cifras de MMLU, ImageNet u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 204.381.698 parametros en safetensors, los pesos en FP32 ocupan aproximadamente 0,82 GB y en FP16/BF16 unos 0,41 GB, a lo que hay que sumar activaciones y memoria del tokenizador y del procesador de imagenes.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 en FP16, y en GPUs de datacenter como A100 o H100 para inferencia por lotes.
- Cabe en GPU consumer: si, por el reducido numero de parametros (204 millones), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un codificador de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-eng-32768 | 204.381.698 | no disponible | en | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | 375.823.874 | no disponible | multilingue (segun model card original) | apache-2.0 | Hugging Face |
| Otros modelos de la familia SigLIP 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el modelo base `google/siglip2-base-patch16-512`: la variante podada reduce parametros un 45,62% y vocabulario un 87,20%, pero restringe el soporte a ingles. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado solo para ingles; los tokens no frecuentes en ingles fueron eliminados del vocabulario, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un codificador y no un modelo generativo, no produce texto libre ni responde instrucciones; solo genera embeddings y puntuaciones de similitud.
- No se han publicado benchmarks que verifiquen que el rendimiento en ingles se mantiene respecto al original; la afirmacion de la model card es una expectativa, no un resultado medido.
- Riesgo de sesgo: al derivar de SigLIP 2 y filtrar el vocabulario con textos de FineWeb-2 en ingles, puede heredar sesgos del modelo base y del corpus de minado; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las etiquetas zero-shot pueden ser incorrectas cuando las clases candidatas no cubren bien el contenido de la imagen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/siglip2-base-patch16-512` y del dataset `lbourdois/fineweb-2-trimming`.
- Caveat para produccion: el proceso de trimming no documenta si hubo reentrenamiento posterior; en tareas sensibles conviene validar el modelo contra el original en el dominio concreto antes de desplegarlo.
- El repositorio tiene pocas descargas (24) y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-eng-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadisticas del podado: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-base-patch16-512-32768.png
