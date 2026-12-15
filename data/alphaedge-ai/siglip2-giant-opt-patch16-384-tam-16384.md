# alphaedge-ai/siglip2-giant-opt-patch16-384-tam-16384

## Resumen

`siglip2-giant-opt-patch16-384-tam-16384` es una version podada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, publicada por alphaedge-ai y especializada en tamil. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 (una reduccion del 93,60%) y el numero de parametros de 1.871.885.426 a 1.595.847.794 (14,75% menos), manteniendo la arquitectura SigLIP 2 con parches de 16x16 a resolucion 384.

La motivacion es reducir el coste de memoria y almacenamiento del modelo base para un unico idioma de destino, el tamil, eliminando los tokens de vocabulario poco relevantes para ese idioma. El modelo se distribuye en formato safetensors con licencia Apache 2.0 y se integra en el ecosistema `sentence-transformers` y en el pipeline `zero-shot-image-classification` de Transformers, por lo que puede usarse tanto para clasificacion de imagenes sin ejemplos como para similitud texto-imagen.

Es relevante para equipos que despliegan busqueda multimodal o clasificacion visual en tamil y necesitan un modelo de embeddings de imagen y texto mas ligero que el SigLIP 2 giant original, aceptando la perdida de cobertura multilingue a cambio de un ahorro de aproximadamente un 15% en parametros y de un vocabulario mucho mas compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje con atencion sigmoide), patch 16x16, resolucion 384 |
| Parametros totales | 1.595.847.794 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings; no es un modelo generativo con ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 6,4 GB) |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, descrita en el paper arXiv:2502.14786: un codificador de imagenes y un codificador de texto entrenados conjuntamente con una funcion de perdida sigmoide en lugar de softmax, lo que permite entrenar con pares imagen-texto sin normalizacion global sobre el lote. La variante giant usa parches de 16x16 y resuelve imagenes a 384 pixeles. El modelo base es `google/siglip2-giant-opt-patch16-384`, y el modelo publicado se marca como relacion `quantized` respecto a ese base.

El proceso de poda (trimming) sigue el metodo descrito en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para estimar la frecuencia de uso de los tokens del vocabulario en tamil, se seleccionan los 16.384 tokens mas relevantes y se recorta la matriz de embeddings de texto en consecuencia. No se indica en la informacion disponible si hubo reentrenamiento posterior a la poda, ni datos sobre el numero de tokens de entrenamiento del modelo base, ni si se aplico RLHF o DPO (no aplica a un codificador de embeddings).

## Capacidades

- Clasificacion de imagenes zero-shot: dado un conjunto de etiquetas candidatas en tamil, devuelve puntuaciones de pertenencia para cada una.
- Similitud texto-imagen: genera embeddings alineados de imagenes y textos, utiles para busqueda multimodal y recuperacion.
- Embeddings de imagen: codificacion de imagenes a vectores para indexacion y comparacion.
- Embeddings de texto en tamil: codificacion de descripciones y etiquetas en tamil.
- Integracion con `sentence-transformers` (`encode`, `similarity`) y con el pipeline `zero-shot-image-classification` de Transformers.
- No es un modelo generativo: no produce texto libre, no soporta tool calling, ni razonamiento multi-paso, ni modo thinking, ni audio.

## Casos de uso

- Clasificacion automatica de imagenes en tamil: etiquetar fotos de producto o contenido de redes con categorias escritas en tamil usando el pipeline zero-shot, sin necesidad de entrenar un clasificador especifico.
- Busqueda multimodal en tamil: indexar un catalogo de imagenes con embeddings y recuperar imagenes a partir de consultas textuales en tamil mediante similitud coseno.
- Moderacion de contenido visual: puntuar imagenes contra etiquetas de politicas escritas en tamil para filtrar contenido no deseado en plataformas dirigidas a ese idioma.
- Organizacion de archivos y fototecas: agrupar imagenes por similitud con descripciones en tamil para etiquetado y archivado automatico.
- Sistemas de recomendacion visual: generar embeddings de imagenes y textos en tamil para calcular afinidad entre publicaciones y preferencias del usuario.
- Accesibilidad: describir o etiquetar imagenes con categorias en tamil para lectores de pantalla o interfaces asistidas.
- Investigacion en vision-lenguaje para idiomas de bajos recursos: servir como punto de partida ligero para experimentos con tamil sin cargar el SigLIP 2 giant completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta las cifras de reduccion de vocabulario (93,60%) y de parametros (14,75%), y afirma que el modelo podado deberia rendir de forma similar al original en tamil, sin aportar metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,4 GB en safetensors; en precision completa (fp32) los 1.595.847.794 parametros ocupan aproximadamente 6,4 GB, en fp16/bf16 unos 3,2 GB, y en int8 alrededor de 1,6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para inferencia en produccion; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para fp16 con margen.
- Consumer GPU: cabe en GPUs de 8 GB o mas en fp16 si se procesan lotes pequenos, y en GPUs de 4-6 GB con cuantizacion int8.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y servidores de embeddings compatibles con sentence-transformers (por ejemplo, Text Embeddings Inference). No se dispone de informacion sobre soporte GGUF o llama.cpp para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-tam-16384` | 1.595.847.794 | 16.384 | Tamil | Apache 2.0 | Version podada para tamil |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | Multilingue | Apache 2.0 | Modelo base original |
| `google/siglip2-base-patch16-384` | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Variante base de SigLIP 2, mucho mas ligera |

La ventaja del modelo podado es un 14,75% menos de parametros y un vocabulario 93,60% menor, lo que reduce el coste de memoria de la matriz de embeddings de texto. La contrapartida es que pierde cobertura multilingue y solo es adecuado para tamil.

## Limitaciones y advertencias

- Cobertura linguistica restringida: al eliminar tokens no usados en tamil, el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- Riesgo de sesgo: hereda los sesgos del modelo base SigLIP 2 y de los datos de minado (`lbourdois/fineweb-2-trimming`), no evaluados en la informacion disponible.
- Alucinacion: al ser un codificador de embeddings y no un modelo generativo, no produce texto; el riesgo se traslada a etiquetas candidatas mal calibradas en clasificacion zero-shot.
- Sin benchmarks publicados: no hay metricas que confirmen que el rendimiento en tamil se mantiene respecto al original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Google y del dataset de minado.
- Caveat de produccion: el modelo esta especializado en tamil; si el sistema debe atender varios idiomas, es preferible el SigLIP 2 giant original o una variante multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-tam-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog Introduction to Trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
