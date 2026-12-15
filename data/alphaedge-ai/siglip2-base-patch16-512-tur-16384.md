# alphaedge-ai/siglip2-base-patch16-512-tur-16384

## Resumen

`siglip2-base-patch16-512-tur-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, especializada en turco y publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384, lo que disminuye el número de parámetros de 375,8 millones a 191,8 millones (un 48,97% menos) y el tamaño del repositorio a 0,8 GB. Está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen mediante `sentence-transformers`.

La relevancia práctica de esta variante es el ahorro de memoria y almacenamiento en despliegues orientados únicamente a turco, manteniendo el comportamiento del modelo base en ese idioma. El recorte se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos turcos del conjunto `lbourdois/fineweb-2-trimming` para determinar qué tokens conservar. Al eliminar los tokens poco frecuentes en turco, el modelo pierde cobertura multilingüe y no se recomienda para otros idiomas.

La arquitectura subyacente es SigLIP 2, un codificador visión-lenguaje con atención por parches de 16x16 y resolución de 512 píxeles, distribuido bajo licencia Apache 2.0. No es un modelo generativo: produce embeddings de imagen y texto para comparación semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de doble torre) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; no aplica ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-base-patch16-512`: un codificador de visión y un codificador de texto entrenados conjuntamente con pérdida sigmoidea, que procesa imágenes en parches de 16x16 a 512 píxeles de resolución. SigLIP 2 introduce mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

La modificación respecto al original es exclusivamente de vocabulario: se aplicó la técnica de trimming para reducir el vocabulario de 256.000 a 16.384 tokens (reducción del 93,60%), seleccionando los tokens relevantes para turco a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se documenta un reentrenamiento adicional ni ajuste fino posterior al recorte; la model card indica que el modelo recortado debería comportarse de forma similar al original en turco. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO (no aplica a un codificador de embeddings).

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en turco.
- Generación de embeddings de imagen y de texto para cálculo de similitud texto-imagen.
- Recuperación multimodal (búsqueda de imágenes por descripción textual en turco y viceversa).
- Comprensión semántica de imágenes con localización y características densas heredadas de SigLIP 2.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco; el recorte de vocabulario degrada el rendimiento en otros idiomas.
- Capacidades especiales: no dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación automática de imágenes en catálogos turcos: el modelo permite etiquetar productos o fotografías con categorías en turco sin entrenamiento supervisado, usando `zero-shot-image-classification` con etiquetas candidatas.
- Moderación de contenido visual en plataformas turcas: comparación de imágenes contra descripciones textuales de contenido no permitido mediante similitud de embeddings.
- Búsqueda visual en comercio electrónico: indexación de embeddings de imagen y recuperación por consultas en turco, aprovechando el menor tamaño del modelo (0,8 GB) para despliegues con recursos limitados.
- Organización de archivos multimedia: agrupación y etiquetado semántico de imágenes en repositorios turcos mediante similitud texto-imagen con `sentence-transformers`.
- Filtrado de datasets de visión en turco: uso de embeddings para deduplicar o seleccionar imágenes relevantes en pipelines de datos, con menor huella de memoria que el modelo base.
- Sistemas de accesibilidad: generación de descripciones alternativas aproximadas mediante recuperación de etiquetas candidatas en turco para imágenes en aplicaciones.
- Clasificación en dispositivos con GPU de gama media: el recorte del 48,97% en parámetros facilita la inferencia en entornos con VRAM reducida frente al modelo original de 375,8 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 191,8 millones de parámetros en safetensors (aproximadamente 0,8 GB en fp32), la inferencia en fp16/bf16 requiere del orden de 0,4-0,5 GB de pesos, más memoria para activaciones de imagen a 512 píxeles.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en consumer GPU: sí, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un codificador de embeddings).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-tur-16384` | 191,8 M | 16.384 | Turco | Apache 2.0 | no aplica | Versión recortada, 48,97% menor |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | Multilingüe | Apache 2.0 | no aplica | Modelo base original |
| SigLIP 2 base (otras variantes) | no disponible | no disponible | Multilingüe | Apache 2.0 | no aplica | Familia SigLIP 2 de Google |

La ventaja del modelo recortado es el menor tamaño y huella de memoria para turco; su desventaja es la pérdida de cobertura multilingüe frente al modelo base.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en turco, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas si las candidatas no cubren el contenido de la imagen.
- Sesgos conocidos: no disponible; hereda los sesgos del modelo base y de los datos de minería en turco.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveats para producción: la model card advierte explícitamente de que el modelo puede no funcionar bien en otros idiomas; no se han publicado benchmarks que validen la degradación exacta tras el recorte.
- No se documentan variantes cuantizadas (GGUF, INT8) ni soporte para despliegue en motores de inferencia de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tur-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
