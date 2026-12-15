# alphaedge-ai/siglip2-base-patch16-512-deu-32768

## Resumen

`siglip2-base-patch16-512-deu-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens, conservando únicamente los tokens más relevantes para el alemán, lo que disminuye el número de parámetros un 45,62 % (de 375.823.874 a 204.381.698) y el tamaño del repositorio hasta unos 0,8 GB.

La tarea principal es la clasificación de imágenes zero-shot y la similitud texto-imagen mediante embeddings, usando la librería `sentence-transformers` o el pipeline de `zero-shot-image-classification` de Transformers. Al ser un modelo SigLIP 2 de tipo dual-encoder, no genera texto: produce representaciones vectoriales alineadas de imágenes y textos.

Su relevancia actual radica en que permite desplegar un codificador multimodal en entornos con memoria limitada y para un único idioma (alemán), manteniendo el rendimiento esperado del modelo original a cambio de perder cobertura multilingüe. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (dual-encoder visión-lenguaje, ViT con patch size 16 y resolución 512) |
| Parámetros totales | 204.381.698 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posterior del usuario) |
| Idiomas soportados | alemán (de) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un codificador de imágenes ViT con patches de 16x16 a resolución 512 y un codificador de texto que se entrenan de forma conjunta para alinear embeddings de imagen y texto en un espacio común. Es un modelo de tipo encoder, sin cabeza generativa.

El proceso de trimming consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens (una reducción del 87,20 %) y recortar las filas correspondientes de la matriz de embeddings del codificador de texto. La selección de tokens se realizó mediante minería sobre 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para el alemán. No se ha realizado un reentrenamiento completo del modelo tras el recorte; el autor indica que el modelo recortado debería comportarse de forma similar al original en alemán.

No se dispone de información sobre el número total de tokens de entrenamiento original de SigLIP 2, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (en un modelo de embeddings no son aplicables del mismo modo).

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en alemán.
- Generación de embeddings de imagen y de texto para búsqueda y similitud multimodal.
- Recuperación texto-imagen y imagen-texto (image-text retrieval).
- Similitud semántica entre imágenes y descripciones en alemán.
- No soporta generación de texto ni razonamiento generativo.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.
- Capacidad multilingüe limitada al alemán tras el recorte de vocabulario.

## Casos de uso

- Clasificación automática de imágenes en catálogos alemanes: el modelo permite etiquetar productos con categorías definidas en alemán sin entrenamiento específico, usando el pipeline de clasificación zero-shot.
- Búsqueda visual en alemán: indexar un corpus de imágenes y recuperar las más relevantes a partir de consultas textuales en alemán gracias a los embeddings alineados.
- Moderación de contenido con etiquetas en alemán: clasificar imágenes frente a un conjunto de etiquetas candidatas definidas por el equipo de confianza y seguridad.
- Organización de archivos fotográficos: agrupar y etiquetar imágenes por similitud semántica con descripciones en alemán.
- Filtrado de datasets para entrenamiento: usar el modelo para puntuar la relevancia de pares imagen-texto en alemán y descartar los de baja similitud.
- Sistemas de recomendación visual: calcular similitud entre la imagen de un producto y descripciones textuales en alemán para sugerir artículos relacionados.
- Anotación asistida: preetiquetar imágenes en alemán antes de la revisión humana en pipelines de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica que el modelo recortado "debería comportarse de forma similar al original" en alemán, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB de pesos (204 M de parámetros). En fp16/bf16, alrededor de 0,4 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en CPU para volúmenes moderados.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4; para uso ligero, RTX 4090 o RTX 3090.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y servidores de embeddings compatibles con `sentence-transformers`. No se ha documentado soporte específico en vLLM, llama.cpp u Ollama (el modelo no es generativo y no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-deu-32768` | 204.381.698 | 32.768 | alemán | apache-2.0 |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingüe | apache-2.0 |
| `google/siglip2-base-patch16-256` | no disponible en la información | no disponible | multilingüe | apache-2.0 |

La ventaja del modelo recortado es su menor huella de memoria (45,62 % menos parámetros) y su especialización en alemán. La desventaja es la pérdida de cobertura multilingüe y de cualquier token fuera del vocabulario reducido.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en alemán; el rendimiento en otros idiomas puede degradarse significativamente.
- El modelo no ha sido reentrenado tras el recorte; puede haber una ligera pérdida de calidad frente al modelo base.
- Al ser un modelo de embeddings, puede producir similitudes poco fiables en dominios muy alejados de los datos de entrenamiento.
- No es un modelo generativo: no debe usarse para tareas de generación de texto ni de razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original y de los datasets utilizados.
- El modelo solo está validado para alemán; su uso en producción con otros idiomas requiere evaluación previa.
- No se han publicado benchmarks que respalden el rendimiento tras el recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-deu-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
