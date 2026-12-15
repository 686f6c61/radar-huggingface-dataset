# alphaedge-ai/siglip2-giant-opt-patch16-384-tgk-32768

## Resumen

SigLIP 2 Giant Opt Patch16-384 TGK-32768 es una versión recortada (trimmed) del codificador visión-lenguaje google/siglip2-giant-opt-patch16-384, optimizada específicamente para tayiko (tg) mediante la reducción del vocabulario de tokens. Lo publica el usuario alphaedge-ai y se distribuye bajo licencia Apache 2.0. El modelo conserva la arquitectura SigLIP 2 de Google (codificador dual imagen-texto con atención optimizada y patch de 16x16 a resolución 384) pero con un vocabulario reducido de 256.000 a 32.768 tokens, lo que se traduce en una reducción del 87,20% en vocabulario y del 13,74% en parámetros totales (de 1.871.885.426 a 1.614.722.162).

La relevancia de este modelo radica en su huella de memoria reducida (repo de 6,5 GB) y en que permite tareas de clasificación de imágenes zero-shot y similitud imagen-texto con etiquetas en tayiko, un idioma con recursos limitados en modelos multimodal. Al truncar el vocabulario a los tokens más frecuentes del idioma objetivo, se elimina capacidad para otros idiomas pero se gana eficiencia en el despliegue. Es una pieza útil para pipelines de visión por computador en contextos de habla tayika donde no se dispone de modelos específicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual visión-lenguaje, transformer) |
| Parámetros totales | 1.614.722.162 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, sin ventana de generación) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización GGUF/ONNX no publicada) |
| Idiomas soportados | tayiko (tg) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google descrita en el paper arXiv:2502.14786: un codificador dual que proyecta imágenes y textos a un espacio de embeddings común mediante funciones de pérdida sigmoideas, con atención optimizada y procesamiento de parches de 16x16 a 384 píxeles de resolución. SigLIP 2 añade mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, y está entrenado de forma multilingüe.

Sobre esa base, alphaedge-ai aplica el método de trimming documentado en el blog de Hugging Face: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en tayiko, y se recortó el vocabulario de 256.000 a 32.768 tokens. El resultado conserva los pesos del codificador visual y de texto del modelo original, pero con una matriz de embeddings reducida. No se ha publicado información sobre reentrenamiento adicional, ajuste fino ni datos de RLHF/DPO específicos para esta versión recortada.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en tayiko.
- Similitud imagen-texto mediante embeddings (encode de imágenes y textos por separado).
- Búsqueda y recuperación multimodal en tayiko (texto-imagen e imagen-texto).
- Generación de embeddings densos para imágenes y textos.
- Integración con sentence-transformers y con el pipeline de transformers para zero-shot-image-classification.
- Soporte multilingüe limitado al tayiko; el vocabulario recortado degrada el rendimiento en otros idiomas.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes en tayiko: etiquetar fotografías con categorías descritas en tayiko sin necesidad de entrenamiento supervisado, usando el pipeline zero-shot-image-classification con listas de etiquetas candidatas.
- Búsqueda visual en aplicaciones de habla tayika: indexar un catálogo de imágenes y recuperarlas a partir de consultas textuales en tayiko calculando similitudes entre embeddings de imagen y texto.
- Moderación de contenido visual con etiquetas tayikas: filtrar imágenes por categorías descritas en tayiko (por ejemplo, contenido sensible) mediante clasificación zero-shot, aprovechando la reducción de memoria del modelo recortado.
- Organización de archivos fotográficos en contextos tayikos: agrupar y etiquetar grandes volúmenes de imágenes con etiquetas generadas en tayiko, usando el modelo como extractor de embeddings para clustering.
- Sistemas de accesibilidad y descripción visual: generar embeddings de imágenes para emparejarlas con descripciones textuales en tayiko en aplicaciones de lectura asistida.
- Investigación en visión-lenguaje para lenguas de bajos recursos: servir como base para experimentos de adaptación de SigLIP 2 al tayiko, con una huella de memoria un 13,74% menor que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,5 GB en safetensors; en precisión completa (fp32) la inferencia requiere aproximadamente 6,5 GB de VRAM, y en fp16/bf16 alrededor de 3,3 GB.
- GPU recomendadas: A100, H100 o L40S para cargas de producción con lotes grandes; RTX 4090 o RTX A6000 para inferencia de un solo lote en fp16.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en fp16 (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090); en cuantización de 8 bits podría caber en GPUs de 6 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: sentence-transformers, transformers (pipeline zero-shot-image-classification), y servidores de embeddings compatibles con sentence-transformers; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de generación de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-tgk-32768 | 1.614.722.162 | 32.768 | tayiko | Apache 2.0 | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingüe | Apache 2.0 | Hugging Face |
| SigLIP 2 base/so400m (variantes de Google) | no disponible en la información | no disponible | multilingüe | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo original es el vocabulario reducido (87,20% menos) y la menor huella de parámetros (13,74% menos), a cambio de perder cobertura multilingüe. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens elimina tokens de otros idiomas; el rendimiento fuera del tayiko puede degradarse notablemente.
- Al ser un modelo de embeddings y clasificación, no genera texto ni mantiene conversaciones; no sirve para tareas generativas.
- Riesgo de alucinación limitado en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas cuando las etiquetas candidatas no se corresponden con el contenido visual.
- No se han publicado benchmarks que validen el rendimiento tras el recorte; la afirmación de que "debería rendir de forma similar al original" es una expectativa del autor, no un dato verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/siglip2-giant-opt-patch16-384 y del dataset de minería lbourdois/fineweb-2-trimming.
- El modelo tiene pocas descargas (35) y ningún like en el momento de la consulta; su madurez y soporte comunitario son limitados.
- No se publican pesos cuantizados ni instrucciones de despliegue en servidores de alto rendimiento, lo que puede complicar la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-tgk-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
