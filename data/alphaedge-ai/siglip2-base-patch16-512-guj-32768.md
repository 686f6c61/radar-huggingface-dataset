# alphaedge-ai/siglip2-base-patch16-512-guj-32768

## Resumen

`siglip2-base-patch16-512-guj-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el número de parámetros de 375.823.874 a 204.381.698 (un 45,62% menos) y el tamaño del repositorio a unos 0,8 GB. El objetivo es especializar el modelo en guyaratí (código de idioma `gu`) manteniendo un comportamiento cercano al original en esa lengua con una huella de memoria mucho menor.

La poda se realizó con el método de trimming descrito por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del guyaratí y eliminar el resto del vocabulario. Al tratarse de un modelo SigLIP 2, su función principal es la clasificación de imágenes zero-shot y la generación de embeddings conjuntos imagen-texto, no la generación de texto.

Es relevante porque demuestra cómo adaptar codificadores multimodales multilingües a un idioma concreto reduciendo drásticamente los parámetros del vocabulario, algo útil para despliegues en entornos con recursos limitados y para aplicaciones de recuperación o clasificación visual en guyaratí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en transformer, patch size 16, resolución 512) |
| Parámetros totales | 204.381.698 (original: 375.823.874) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base aparece con relación `quantized` en los metadatos, pero no se detallan esquemas de cuantización) |
| Idiomas soportados | guyaratí (`gu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un codificador visión-lenguaje que combina un codificador de imágenes con un codificador de texto y se entrena con una función de pérdida sigmoidea sobre pares imagen-texto. La variante `base-patch16-512` procesa imágenes con parches de 16x16 píxeles a resolución 512. La innovación principal de esta ficha no está en la arquitectura, sino en la reducción del vocabulario: se pasa de 256.000 a 32.768 tokens, eliminando los tokens poco usados en guyaratí.

El proceso de trimming se apoyó en 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para determinar qué tokens conservar. No se detalla en la información disponible si hubo un reentrenamiento posterior de los embeddings de texto o si solo se recortaron las filas correspondientes de la matriz de embeddings. Tampoco se especifican el número de tokens de entrenamiento del modelo original, la composición del dataset de SigLIP 2 ni si se aplicaron técnicas de RLHF o DPO (en un codificador de este tipo no son habituales).

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en guyaratí.
- Generación de embeddings conjuntos imagen-texto para búsqueda y similitud semántica.
- Recuperación imagen-texto y texto-imagen (image-text retrieval) en guyaratí.
- Similitud coseno entre imágenes y textos mediante `sentence-transformers`.
- Integración con el pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingüe limitada: el modelo está optimizado para guyaratí y puede degradarse en otros idiomas.
- No es un modelo generativo de texto: no produce respuestas, código ni razonamiento textual.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en guyaratí: el modelo permite asignar categorías escritas en guyaratí a imágenes sin entrenamiento específico, usando el pipeline de zero-shot image classification.
- Búsqueda visual en catálogos en guyaratí: se generan embeddings de imágenes y de descripciones textuales en guyaratí para recuperar productos o contenidos por similitud semántica.
- Moderación de contenido visual con taxonomías en guyaratí: clasificación de imágenes en categorías predefinidas escritas en ese idioma.
- Organización de archivos fotográficos con etiquetas en guyaratí: agrupación y etiquetado automático de imágenes mediante similitud con descripciones textuales.
- Sistemas de accesibilidad y descripción visual en guyaratí: emparejamiento de imágenes con textos candidatos para aplicaciones de descripción o selección asistida.
- Despliegue en entornos con recursos limitados: al reducirse un 45,62% el número de parámetros y el repositorio a 0,8 GB, es adecuado para servidores modestos o inferencia en el borde con requisitos de memoria reducidos.
- Investigación en visión-lenguaje para lenguas de bajos recursos: sirve como base para estudiar el impacto del trimming de vocabulario en tareas multimodal en guyaratí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204,4 millones de parámetros en safetensors, la inferencia en precisión completa ronda los 0,8-1 GB de pesos, y en fp16 aproximadamente 0,4 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs consumer de gama media, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por el tamaño de parámetros (204,4 M), aunque no se detallan modelos concretos.
- Opciones de despliegue: Transformers (`pipeline`), `sentence-transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-guj-32768 | 204.381.698 | 32.768 | no disponible | Apache 2.0 | Especializado en guyaratí, podado |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | no disponible | Apache 2.0 | Modelo base multilingüe original |
| Otros SigLIP 2 trimmed para un idioma | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está optimizado para guyaratí; el propio autor advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en la lengua seleccionada.
- No es un modelo generativo: no puede producir texto, código ni razonamiento; solo embeddings y clasificación zero-shot.
- Riesgo de alucinación en el sentido de clasificaciones incorrectas cuando las etiquetas candidatas no se corresponden con el contenido de la imagen; no hay datos de evaluación que cuantifiquen este riesgo.
- No se han publicado benchmarks que confirmen el rendimiento tras el trimming; el autor afirma que "debería" comportarse de forma similar al original, pero no hay evidencia numérica en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.
- El repositorio tiene pocas descargas (28) y ningún "like", lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos específicos ni limitaciones de contexto o resolución más allá de la resolución 512 y el patch size 16 del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-guj-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
