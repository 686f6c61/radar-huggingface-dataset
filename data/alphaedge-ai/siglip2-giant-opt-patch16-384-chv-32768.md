# alphaedge-ai/siglip2-giant-opt-patch16-384-chv-32768

## Resumen

`siglip2-giant-opt-patch16-384-chv-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador original de 256.000 a 32.768 tokens, conservando únicamente los tokens relevantes para el idioma chuvasio (código ISO `cv`). El resultado es un modelo un 13,74 % más pequeño en parámetros (1.614.722.162 frente a 1.871.885.426) y con una huella de memoria notablemente menor, sin cambiar la arquitectura subyacente.

El modelo se distribuye en formato `safetensors` con 6,5 GB de tamaño de repositorio y está pensado para tareas de clasificación de imágenes zero-shot y para calcular similitudes texto-imagen mediante `sentence-transformers`. La reducción del vocabulario se realizó mediante la técnica de *trimming* documentada por Hugging Face, usando 77.005 textos del conjunto `lbourdois/fineweb-2-trimming` para determinar qué tokens conservar.

Su relevancia radica en que permite desplegar un codificador SigLIP 2 de gama alta en entornos con restricciones de memoria para un idioma de bajos recursos como el chuvasio, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de dos torres) |
| Parámetros totales | 1.614.722.162 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | chuvasio (`cv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño de parche (patch) | 16 |
| Resolución de entrada | 384 |
| Tamaño de vocabulario | 32.768 tokens (original: 256.000) |
| Biblioteca | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-giant-opt-patch16-384 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2, un codificador visión-lenguaje de dos torres (una torre de visión y otra de texto) que produce embeddings conjuntos para imágenes y texto. La innovación de SigLIP 2 respecto a SigLIP original incluye mejoras en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786. El modelo base fue entrenado por Google; esta versión concreta no ha sido reentrenada, sino que es el resultado de aplicar la técnica de *trimming* al vocabulario del tokenizador.

El proceso de trimming consistió en identificar los tokens más relevantes para el chuvasio a partir de 77.005 textos del dataset `lbourdois/fineweb-2-trimming` y eliminar el resto del vocabulario (reducción del 87,20 % en tamaño de vocabulario). Los pesos de las capas de embedding correspondientes a los tokens eliminados se descartan, lo que explica la reducción del 13,74 % en parámetros totales. No se documenta en la información disponible si hubo ajuste fino posterior, RLHF, DPO ni detalles sobre el número total de tokens de entrenamiento del modelo base.

## Capacidades

- Clasificación de imágenes zero-shot: asignar etiquetas de texto candidatas a una imagen sin entrenamiento específico.
- Cálculo de similitud texto-imagen mediante embeddings conjuntos (sentence-transformers).
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Capacidades multilingües limitadas al chuvasio: el vocabulario reducido está optimizado para `cv`; otros idiomas pueden degradarse.
- No es un modelo generativo: no produce texto libre ni código; es un codificador.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en chuvasio: etiquetar fotografías con categorías descritas en chuvasio usando el pipeline `zero-shot-image-classification`, útil para archivos digitales o catálogos en esa lengua.
- Búsqueda multimodal en chuvasio: indexar imágenes y consultarlas mediante descripciones textuales en chuvasio calculando similitudes con `sentence-transformers`.
- Moderación de contenido visual con etiquetas en chuvasio: filtrar imágenes según categorías definidas por el operador en dicho idioma.
- Sistemas de accesibilidad para hablantes de chuvasio: generar descripciones o etiquetas de imágenes en su idioma para aplicaciones de lectura asistida.
- Investigación en visión-lenguaje para lenguas de bajos recursos: servir como punto de partida para experimentos de adaptación de SigLIP 2 al chuvasio con menor huella de memoria.
- Despliegue en entornos con VRAM limitada: al ser un 13,74 % más pequeño que el original, permite ejecutar un codificador SigLIP 2 giant en GPUs con menos memoria para tareas de clasificación y recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" para el idioma seleccionado, sin aportar métricas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.614.722.162 parámetros en precisión fp32 se requerirían aproximadamente 6,5 GB solo para pesos, más memoria para activaciones. En fp16/bf16 rondaría los 3,2 GB de pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos, cabría en GPUs con 8-12 GB en fp16, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-chv-32768 | 1.614.722.162 | 32.768 | chuvasio | Apache 2.0 | Versión trimmed del original |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingüe | Apache 2.0 | Modelo base original |
| Otros modelos SigLIP 2 trimmed | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens no frecuentes en chuvasio, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Es un codificador, no un modelo generativo: no produce texto, código ni respuestas conversacionales.
- No se han publicado benchmarks que confirmen el rendimiento real frente al modelo original.
- Riesgo de sesgos heredados del modelo base SigLIP 2 de Google, no evaluados en esta versión.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base.
- El modelo tiene pocas descargas (39) y ningún like, lo que indica escasa validación comunitaria.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en producción requiere pruebas propias.
- La fecha de creación (2026-06-05) y actualización (2026-12-14) son posteriores a la información de benchmarks disponible; no hay validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-chv-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
