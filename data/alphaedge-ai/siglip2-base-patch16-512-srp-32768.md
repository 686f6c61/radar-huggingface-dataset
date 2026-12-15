# alphaedge-ai/siglip2-base-patch16-512-srp-32768

## Resumen

`siglip2-base-patch16-512-srp-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens (una reducción del 87,20 %) mediante la técnica de trimming, lo que rebaja el número de parámetros de 375.823.874 a 204.381.698 (un 45,62 % menos) y el tamaño del repositorio a 0,8 GB.

El modelo está optimizado para serbio (`sr`) y mantiene la tarea de clasificación de imágenes zero-shot y la generación de embeddings texto-imagen. La poda del vocabulario elimina los tokens poco frecuentes en serbio, por lo que el rendimiento fuera de ese idioma puede degradarse. Es relevante porque permite desplegar un codificador SigLIP 2 con una huella de memoria notablemente menor en entornos con recursos limitados y para aplicaciones centradas en serbio.

La arquitectura subyacente es SigLIP 2 (vision-language encoder con emparejamiento sigmoideo), con parches de 16x16 y resolución de entrada de 512x512. El modelo se distribuye en formato safetensors y es compatible con las librerías `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch 16, resolucion 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | serbio (`sr`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión podada de `google/siglip2-base-patch16-512`, un codificador visión-lenguaje de la familia SigLIP 2. La arquitectura emplea parches de 16x16 sobre imágenes de 512x512 y una función de pérdida de emparejamiento sigmoideo (sigmoide en lugar de softmax) para alinear representaciones de imagen y texto. El modelo original tiene 375.823.874 parámetros y un vocabulario de 256.000 tokens; esta versión reduce el vocabulario a 32.768 tokens, lo que elimina los tokens menos frecuentes en serbio y reduce el tamaño total en un 45,62 %.

El proceso de trimming se realizó utilizando 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en serbio. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO. La innovación principal es la reducción de vocabulario específica para un idioma, que disminuye la huella de memoria manteniendo (según el autor) un rendimiento similar al original en serbio.

## Capacidades

- Clasificación de imágenes zero-shot: permite clasificar una imagen entre etiquetas candidatas en serbio sin entrenamiento adicional.
- Generación de embeddings texto-imagen: produce representaciones vectoriales para calcular similitud entre imágenes y textos.
- Emparejamiento imagen-texto: adecuado para tareas de recuperación y búsqueda multimodal.
- Soporte multilingüe limitado: optimizado para serbio; el rendimiento en otros idiomas puede degradarse por la poda del vocabulario.
- No es un modelo generativo de texto: no soporta generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.
- No dispone de modo de pensamiento (thinking mode), visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en serbio: el modelo puede etiquetar imágenes con categorías predefinidas en serbio mediante zero-shot image classification, útil para moderación de contenido o catalogación en plataformas serbias.
- Búsqueda multimodal en serbio: usando embeddings texto-imagen, se puede implementar un motor de búsqueda que recupere imágenes a partir de consultas en serbio, con una huella de memoria reducida.
- Organización de archivos fotográficos: clasificación de imágenes en categorías serbias para sistemas de gestión documental o archivos fotográficos.
- Filtrado de contenido en redes sociales: detección zero-shot de contenido no deseado con etiquetas en serbio, aprovechando el menor tamaño del modelo para despliegue en edge.
- Recomendación visual: cálculo de similitud entre imágenes y descripciones en serbio para sistemas de recomendación de productos o contenidos.
- Anotación asistida de datasets: generación de etiquetas preliminares en serbio para conjuntos de imágenes, acelerando el etiquetado manual posterior.
- Despliegue en entornos con recursos limitados: al reducir el tamaño en un 45,62 %, es adecuado para servidores con VRAM modesta o dispositivos edge donde el modelo original no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204.381.698 parámetros en precisión completa (fp32) serían aproximadamente 0,8 GB de pesos, y en fp16 aproximadamente 0,4 GB, más el overhead de activaciones para imágenes de 512x512.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4070 o superiores, así como en A100, H100 y L4.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se especifica oficialmente.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification) y `sentence-transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-srp-32768 | 204.381.698 | 32.768 | no disponible | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | no disponible | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-384 | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

El modelo comparado principal es su base original `google/siglip2-base-patch16-512`, del que hereda arquitectura y licencia pero con un 45,62 % menos de parámetros y un vocabulario reducido al 12,80 % del original. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar podado para serbio, puede presentar sesgos derivados del conjunto de datos de minería (`lbourdois/fineweb-2-trimming`).
- Riesgo de alucinación: no aplica directamente al ser un modelo de clasificación y embeddings, no generativo; sin embargo, las clasificaciones zero-shot pueden ser incorrectas en imágenes ambiguas.
- Limitaciones de contexto o idioma: optimizado exclusivamente para serbio; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en serbio.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft; no se documentan restricciones adicionales.
- Caveats para producción: el modelo tiene 25 descargas y 0 likes, lo que indica poca validación comunitaria; no se han publicado benchmarks que confirmen el rendimiento tras la poda. El autor indica que "debería" comportarse de forma similar al original, pero no lo garantiza. No se documentan opciones de cuantización ni despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-srp-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
