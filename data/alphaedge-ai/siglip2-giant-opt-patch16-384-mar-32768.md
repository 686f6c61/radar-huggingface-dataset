# alphaedge-ai/siglip2-giant-opt-patch16-384-mar-32768

## Resumen

`siglip2-giant-opt-patch16-384-mar-32768` es una versión podada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google, adaptada específicamente al idioma maratí (código `mr`). El autor, alphaedge-ai, ha reducido el vocabulario original de 256.000 tokens a 32.768 tokens mediante la técnica de trimming, lo que reduce el número de parámetros un 13,74 % (de 1.871.885.426 a 1.614.722.162) y disminuye la huella de memoria del modelo. La poda se realizó con 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`.

El modelo mantiene la arquitectura SigLIP 2 con parches de 16x16 y resolución de entrada de 384x384, y se distribuye bajo licencia Apache 2.0 en formato safetensors, compatible con las librerías `transformers` y `sentence-transformers`. Su tarea principal es la clasificación de imágenes con etiquetas candidatas (zero-shot image classification) y el cálculo de similitud texto-imagen, pero el recorte del vocabulario lo hace adecuado únicamente para maratí: los tokens eliminados corresponden a otros idiomas, por lo que el rendimiento fuera del maratí puede degradarse.

La relevancia de esta ficha radica en que muestra una estrategia práctica para desplegar modelos de visión-lenguaje en entornos con recursos limitados cuando el dominio lingüístico está acotado, sacrificando cobertura multilingüe a cambio de menor tamaño y menor consumo de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer con parches de 16x16 y resolución 384) |
| Parámetros totales | 1.614.722.162 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio contiene safetensors en precisión completa; no se indican variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Maratí (`mr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6,5 GB |
| Biblioteca | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Relación con el modelo base | quantized (podado) |
| Vocabulario | 32.768 tokens (frente a 256.000 del original; reducción del 87,20 %) |
| Dataset de poda | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un codificador visión-lenguaje que combina un codificador de imágenes basado en transformer con parches de 16x16 a resolución 384x384 y un codificador de texto, entrenado con una función de pérdida sigmoidea (SigLIP) en lugar del contraste softmax clásico. La variante "giant-opt" corresponde al tamaño mayor de la familia SigLIP 2. El modelo original fue entrenado por Google con datos multilingües y publicado en el artículo arXiv:2502.14786.

Sobre ese modelo base, alphaedge-ai aplicó la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes para el maratí y se recortó el vocabulario de 256.000 a 32.768 tokens. Al reducir el vocabulario, se eliminan las filas correspondientes de la matriz de embeddings del codificador de texto, lo que reduce el total de parámetros en 257.163.264 (13,74 %). No se indica en la información disponible si hubo reentrenamiento posterior a la poda ni qué datos adicionales se usaron.

## Capacidades

- Clasificación de imágenes zero-shot: asigna una imagen a etiquetas candidatas expresadas en maratí.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers`.
- Recuperación multimodal: búsqueda de imágenes a partir de descripciones textuales en maratí y viceversa.
- Codificación de imágenes a resolución 384x384 con parches de 16x16.
- Capacidad multilingüe limitada: el vocabulario recortado está optimizado para maratí; el rendimiento en otros idiomas no está garantizado.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni modos de "thinking".

## Casos de uso

- Clasificación automática de imágenes en aplicaciones para el mercado maratí: el modelo permite etiquetar fotografías con categorías en maratí sin necesidad de entrenamiento específico, usando el pipeline `zero-shot-image-classification`.
- Moderación de contenido visual con etiquetas locales: se pueden definir etiquetas candidatas en maratí para filtrar imágenes en plataformas dirigidas a hablantes de esa lengua.
- Búsqueda semántica de imágenes en catálogos: generando embeddings de imagen y de texto en maratí, se puede implementar un buscador que recupere productos o documentos visuales a partir de consultas escritas.
- Organización de archivos fotográficos en instituciones locales: el modelo permite agrupar y etiquetar grandes volúmenes de imágenes con descripciones en maratí, reduciendo el trabajo manual.
- Sistemas de recomendación visual: comparando embeddings de imágenes de usuario con embeddings de texto de catálogo, se pueden sugerir contenidos relevantes en maratí.
- Accesibilidad y descripción de imágenes: combinado con un generador de texto en maratí, el codificador puede servir como componente de recuperación para sistemas que describan imágenes a personas con discapacidad visual.
- Investigación en visión-lenguaje para lenguas de bajos recursos: el modelo sirve como base para experimentos de adaptación de codificadores SigLIP 2 a idiomas con pocos datos, aprovechando la reducción de tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,5 GB en safetensors; en precisión completa (fp32) se requieren aproximadamente 6,5 GB de VRAM solo para los pesos, más memoria para activaciones y el codificador de imagen. En fp16/bf16 se estima alrededor de 3,3 GB para los pesos.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs con al menos 8 GB de VRAM en fp16 (por ejemplo, RTX 3070/4060 Ti o superiores), y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs consumer con 8 GB o más en fp16; no se dispone de datos confirmados de latencia.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification) y `sentence-transformers`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-mar-32768 | 1.614.722.162 | 32.768 | Maratí | Apache 2.0 | No disponible | Versión podada del SigLIP 2 giant |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | Multilingüe | Apache 2.0 | No disponible | Modelo base original |
| Otros modelos SigLIP 2 podados por idioma | No disponible | No disponible | Según idioma | Apache 2.0 | No disponible | Familia de variantes trimmed publicadas por la comunidad |

La comparativa se limita al modelo base y a la familia de variantes podadas; no se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el modelo puede degradarse significativamente fuera del maratí.
- No se han publicado benchmarks que confirmen que el rendimiento en maratí sea equivalente al del modelo original; la model card afirma que "debería" comportarse de forma similar, pero no lo demuestra con métricas.
- Riesgo de alucinación en la clasificación: al tratarse de un modelo de similitud, las etiquetas candidatas mal formuladas o ambiguas pueden producir asignaciones incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de poda pueden tener sus propias condiciones; conviene revisar la licencia de `lbourdois/fineweb-2-trimming`.
- No se dispone de información sobre sesgos conocidos, latencia en producción ni requisitos exactos de hardware.
- El modelo tiene pocas descargas (30) y ningún "like", lo que sugiere que no ha sido ampliamente validado por la comunidad.
- No se indica soporte para cuantización GGUF ni para despliegue en llama.cpp u Ollama, lo que limita su uso en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-mar-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Artículo SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de poda: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
