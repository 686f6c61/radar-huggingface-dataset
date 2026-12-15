# alphaedge-ai/siglip2-so400m-patch16-512-ron-32768

## Resumen

`siglip2-so400m-patch16-512-ron-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, conservando únicamente los tokens relevantes para el rumano, lo que se traduce en un 87,20 % menos de vocabulario y un 22,63 % menos de parámetros totales (de 1.136.555.698 a 879.392.434).

El modelo mantiene la tarea original de clasificación de imágenes zero-shot y la generación de embeddings texto-imagen, pero con una huella de memoria notablemente menor, lo que facilita su despliegue en entornos con recursos limitados. Es relevante para desarrolladores que necesitan un codificador SigLIP 2 compacto y especializado en rumano, aunque su rendimiento fuera de ese idioma se degrada al haberse eliminado tokens no rumanos del vocabulario.

La técnica de trimming aplicada sigue el método descrito en el blog de Hugging Face "Introduction to Trimming", usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens a conservar. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con integración en `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch16, resolución 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión-lenguaje, no de texto largo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | rumano (ro) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador SigLIP 2 de tipo vision-language, con parches de 16x16 y resolución de entrada de 512 píxeles. La arquitectura original de SigLIP 2 combina un codificador de visión y un codificador de texto entrenados conjuntamente con una función de pérdida sigmoidea, lo que permite obtener representaciones alineadas texto-imagen para tareas de clasificación zero-shot y similitud multimodal.

El proceso de trimming consistió en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en rumano. Para ello se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` como corpus de minería. El resultado es un modelo un 22,63 % más pequeño en parámetros y con un 87,20 % menos de vocabulario, manteniendo la arquitectura y los pesos del modelo base en el resto de componentes. No se dispone de información sobre el número de tokens de entrenamiento original ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas candidatas en rumano a una imagen sin entrenamiento específico.
- Generación de embeddings texto-imagen: utilizable con `sentence-transformers` para calcular similitudes entre imágenes y textos.
- Búsqueda multimodal: recuperación de imágenes a partir de descripciones textuales en rumano.
- Alineación visión-lenguaje: representaciones conjuntas para tareas de recuperación y clasificación.
- Soporte multilingüe limitado: el vocabulario recortado está optimizado para rumano; el rendimiento en otros idiomas puede degradarse.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni modos de "thinking".
- No se ha documentado soporte de audio ni de visión más allá de la codificación de imágenes.

## Casos de uso

- Clasificación automática de imágenes en rumano: el modelo puede etiquetar imágenes con categorías definidas por el usuario en rumano, útil en sistemas de moderación de contenido o catalogación de imágenes.
- Búsqueda semántica de imágenes: generar embeddings de imágenes y consultas textuales en rumano para construir un motor de búsqueda visual en aplicaciones de comercio electrónico o archivos digitales.
- Organización de bibliotecas de imágenes: agrupar y etiquetar automáticamente imágenes en repositorios con descripciones en rumano, reduciendo el trabajo manual.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones de productos en rumano para sugerir artículos relacionados.
- Accesibilidad: generar descripciones o etiquetas en rumano para imágenes en aplicaciones de lectura de pantalla o asistentes visuales.
- Análisis de contenido en redes sociales: clasificar imágenes publicadas en rumano según categorías predefinidas para monitorización de marca o análisis de tendencias.
- Integración en pipelines de visión por computador: usar los embeddings como características para modelos posteriores de clasificación o agrupamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 879 millones de parámetros; en precisión completa (fp32) requeriría aproximadamente 3,5 GB de VRAM, en fp16 unos 1,8 GB y en int8 unos 0,9 GB. No se especifican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; GPU de gama media como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegue en servidor, A100, H100 o L4 son adecuadas.
- Cabe en GPU de consumo: sí, en GPU consumer con 4 GB o más de VRAM en fp16.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers`, y potencialmente `vLLM` o `TGI` si se adapta, aunque no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-ron-32768 | 879.392.434 | no disponible | no disponible | apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | no disponible | no disponible | apache-2.0 | Hugging Face |
| SigLIP 2 base (otros tamaños) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

El modelo trimmed es un 22,63 % más pequeño que el original y está especializado en rumano. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El vocabulario recortado está optimizado para rumano; el rendimiento en otros idiomas puede degradarse significativamente al haberse eliminado tokens no rumanos.
- Riesgo de alucinación: como modelo de clasificación y embeddings, no genera texto libre, pero las etiquetas zero-shot pueden ser incorrectas si las categorías no están bien alineadas con el dominio.
- Limitaciones de contexto: no es un modelo de texto largo; su uso está orientado a imágenes y textos cortos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y del dataset de trimming.
- Caveat para producción: el modelo tiene pocas descargas (27) y no cuenta con validación comunitaria extensa; se recomienda evaluar en el dominio específico antes de desplegarlo.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-ron-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
