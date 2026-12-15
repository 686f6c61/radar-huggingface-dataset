# alphaedge-ai/siglip2-base-patch16-512-tat-32768

## Resumen

`siglip2-base-patch16-512-tat-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens, seleccionando los tokens más relevantes para el tártaro (`tt`) mediante técnicas de minería de vocabulario sobre un corpus de 27.911 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 45,62% más pequeño en parámetros (204,4 millones frente a 375,8 millones) y con una huella de memoria notablemente inferior.

La arquitectura subyacente es SigLIP 2, un codificador visión-lenguaje multimodal con atención tipo transformer y parches de 16x16 sobre imágenes de 512x512 píxeles. El modelo se distribuye en formato `safetensors` y es compatible con `sentence-transformers` y con el pipeline de `zero-shot-image-classification` de Transformers. Su relevancia radica en que permite desplegar clasificación de imágenes zero-shot y búsqueda multimodal texto-imagen en tártaro con un coste de memoria mucho menor que el modelo original, a cambio de sacrificar cobertura lingüística fuera de ese idioma.

Es importante señalar que se trata de un modelo de representación (embedding) visión-lenguaje, no de un modelo generativo de texto: produce embeddings de imagen y texto para calcular similitudes y clasificar, pero no genera respuestas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer visión-lenguaje, parches 16x16, resolución 512x512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,8 GB) |
| Idiomas soportados | tártaro (`tt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un codificador visión-lenguaje que combina un codificador de imágenes basado en ViT con parches de 16x16 a resolución 512x512 y un codificador de texto, entrenados de forma conjunta con una función de pérdida sigmoidea sobre pares imagen-texto. SigLIP 2 introduce mejoras en comprensión semántica, localización y características densas respecto a SigLIP original, según el paper asociado (arXiv:2502.14786).

La modificación respecto al modelo base consiste en un proceso de *trimming* de vocabulario: se minaron 27.911 textos en tártaro del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes y relevantes en ese idioma, y se recortó el vocabulario de 256.000 a 32.768 tokens (una reducción del 87,20%). Esto elimina los embeddings de tokens poco usados en tártaro, reduciendo el tamaño del modelo un 45,62%. No se dispone de información sobre el número total de tokens de entrenamiento del modelo original ni sobre si hubo fases de ajuste adicional tras el trimming.

## Capacidades

- Clasificación de imágenes zero-shot: dado un conjunto de etiquetas candidatas en tártaro, el modelo asigna probabilidades a cada etiqueta para una imagen dada.
- Similitud texto-imagen: genera embeddings conjuntos de imágenes y textos que permiten calcular similitudes coseno para búsqueda y recuperación multimodal.
- Representación de imágenes: codifica imágenes de 512x512 en vectores densos utilizables para tareas de recuperación y clustering.
- Soporte multilingüe limitado al tártaro: el vocabulario recortado está optimizado para `tt`, por lo que el rendimiento en otros idiomas puede degradarse.
- Integración con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes en tártaro: el modelo permite etiquetar imágenes con categorías definidas en tártaro sin necesidad de entrenamiento supervisado adicional, usando el pipeline `zero-shot-image-classification` con etiquetas candidatas.
- Búsqueda multimodal texto-imagen en tártaro: generando embeddings de imágenes y consultas textuales en tártaro, se puede construir un motor de recuperación que devuelva imágenes relevantes para una descripción escrita.
- Moderación de contenido visual con etiquetas en tártaro: clasificación zero-shot de imágenes frente a categorías predefinidas para filtrar contenido en plataformas que operan en tártaro.
- Organización de archivos fotográficos: agrupación y etiquetado automático de colecciones de imágenes mediante similitud de embeddings, con etiquetas en tártaro.
- Sistemas de recomendación visual: cálculo de similitud entre imágenes y descripciones textuales en tártaro para sugerir contenido relacionado.
- Despliegue en entornos con recursos limitados: al ser un 45,62% más pequeño que el modelo base, es adecuado para servidores con poca VRAM o para inferencia en CPU en aplicaciones de clasificación de imágenes en tártaro.
- Investigación en visión-lenguaje para lenguas de bajos recursos: sirve como punto de partida para experimentos de adaptación de modelos multimodales al tártaro con menor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en safetensors, por lo que la inferencia en precisión completa requiere aproximadamente 1-2 GB de VRAM, incluyendo overhead de activaciones para imágenes de 512x512.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; GPU de gama alta como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y potencialmente exportación a ONNX para inferencia optimizada; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos generativos y no aplican directamente a un codificador SigLIP).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-tat-32768` | 204,4 M | 32.768 | tártaro | Apache 2.0 | no disponible |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingüe | Apache 2.0 | no disponible |
| SigLIP 2 base (otras variantes trimmed) | variable | variable | según idioma | Apache 2.0 | no disponible |

El modelo comparado más directo es su base `google/siglip2-base-patch16-512`: misma arquitectura y licencia, pero con vocabulario completo (256.000 tokens) y 375,8 millones de parámetros. La versión podada sacrifica cobertura multilingüe a cambio de un 45,62% menos de parámetros y menor huella de memoria. No se dispone de datos de rendimiento comparativo entre ambas versiones en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera del tártaro: el vocabulario recortado elimina tokens poco usados en tártaro, por lo que el modelo puede funcionar mal en otros idiomas.
- No es un modelo generativo: no puede producir texto, responder preguntas ni ejecutar razonamiento multi-paso; solo genera embeddings y clasificaciones.
- Riesgo de sesgo: al estar especializado en tártaro y entrenado sobre un corpus limitado (27.911 textos para la minería), puede heredar sesgos del dataset y tener cobertura desigual de dominios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset utilizado.
- Caveat para producción: el proceso de trimming puede afectar a la calidad de los embeddings en dominios no representados en el corpus de minería; se recomienda validar en el caso de uso concreto antes de desplegar.
- Longitud de contexto no documentada: no se especifica el límite de tokens de texto que el codificador de texto puede procesar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tat-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
