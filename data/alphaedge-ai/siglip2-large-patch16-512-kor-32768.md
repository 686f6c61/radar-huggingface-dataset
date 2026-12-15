# alphaedge-ai/siglip2-large-patch16-512-kor-32768

## Resumen

`siglip2-large-patch16-512-kor-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-large-patch16-512` de Google, publicada por alphaedge-ai. El modelo aplica la tecnica de trimming de vocabulario para reducir el tokenizador de 256.000 a 32.768 tokens, especializandolo en coreano. El resultado es un modelo un 25,91% mas pequeno en parametros (653,7 M frente a 882,3 M) y con una huella de memoria notablemente menor, manteniendo el mismo pipeline de clasificacion de imagenes zero-shot y similitud texto-imagen.

El modelo esta pensado para tareas de vision-lenguaje en coreano: clasificacion zero-shot de imagenes, recuperacion imagen-texto y generacion de embeddings multimodales. Al eliminar los tokens poco frecuentes en coreano, el modelo pierde cobertura multilingue, por lo que no es adecuado para otros idiomas. Su licencia Apache 2.0 y su formato safetensors lo hacen directamente desplegable con `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-large-patch16-512`, un codificador vision-lenguaje de la familia SigLIP 2 con parches de 16x16 y resolucion de entrada de 512x512. SigLIP 2 introduce mejoras sobre SigLIP original en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786. El modelo base fue entrenado por Google con objetivos de contraste imagen-texto y datos multilingues.

La adaptacion de alphaedge-ai consiste en un trimming de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en coreano y se recorto el vocabulario de 256.000 a 32.768 tokens (una reduccion del 87,20%). Esto elimina las filas correspondientes de la matriz de embeddings, reduciendo el numero de parametros en un 25,91%. No se documenta reentrenamiento adicional ni ajuste fino tras el recorte; el modelo conserva los pesos del original para los tokens retenidos.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en coreano.
- Generacion de embeddings de imagen y de texto para similitud texto-imagen.
- Recuperacion imagen-texto y texto-imagen en coreano.
- Comprension semantica multimodal (caracteristicas densas y localizacion, heredadas de SigLIP 2).
- Integracion con `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers` (`encode`, `similarity`).
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en coreano: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en coreano para etiquetar productos, fotos o contenido sin entrenamiento especifico.
- Busqueda semantica multimodal en coreano: generar embeddings de imagenes y de consultas textuales con `sentence-transformers` para construir un indice de recuperacion imagen-texto.
- Moderacion de contenido visual: puntuar imagenes frente a categorias definidas en coreano para filtrar contenido no deseado en plataformas coreanas.
- Organizacion de bibliotecas de medios: agrupar imagenes por similitud semantica usando los embeddings generados, reduciendo el coste de almacenamiento del modelo frente al original.
- Sistemas de recomendacion visual: calcular similitudes entre imagenes de catalogo y descripciones en coreano para sugerir productos relacionados.
- Etiquetado de datasets: preetiquetar grandes volumenes de imagenes con categorias en coreano antes de una revision humana, aprovechando el menor consumo de memoria del modelo recortado.
- Despliegue en entornos con recursos limitados: al ser un 25,91% mas pequeno que el original, encaja mejor en infraestructura con VRAM o RAM restringida para inferencia de embeddings a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 653,7 M de parametros; en fp32 ocupa aproximadamente 2,6 GB de pesos, en fp16/bf16 unos 1,3 GB. La memoria total depende del tamano de lote y de la resolucion de imagen (512x512).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16 con lotes pequenos; A100, H100 o RTX 4090 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070 o superiores; en GPUs de 4-6 GB funciona con lotes reducidos.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y exportacion a otros formatos no documentada en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-kor-32768 | 653,7 M | 32.768 | coreano | Apache 2.0 | Version recortada, 25,91% menor |
| google/siglip2-large-patch16-512 | 882,3 M | 256.000 | multilingue | Apache 2.0 | Modelo base original |
| google/siglip2-base-patch16-512 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Variante base de la familia SigLIP 2 |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en coreano; el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen que el rendimiento en coreano se mantiene respecto al modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Es un modelo de embeddings y clasificacion, no generativo: no sirve para generacion de texto, razonamiento ni agentes.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento originales de SigLIP 2.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google.
- El modelo tiene pocas descargas (21) y ningun "like", por lo que su validacion en produccion es limitada.
- No se documenta cuantizacion ni formatos alternativos (GGUF, ONNX), lo que puede limitar el despliegue en algunos entornos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-kor-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
