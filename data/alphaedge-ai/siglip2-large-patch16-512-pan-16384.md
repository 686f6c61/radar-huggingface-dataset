# alphaedge-ai/siglip2-large-patch16-512-pan-16384

## Resumen

`siglip2-large-patch16-512-pan-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512`, publicada por alphaedge-ai y optimizada para el idioma punyabí (código ISO `pa`). El modelo aplica la técnica de trimming de vocabulario sobre el tokenizador original, reduciendo el vocabulario de 256.000 a 16.384 tokens (un 93,60% menos) y el número de parámetros de 882.313.218 a 636.946.434 (un 27,81% menos), lo que se traduce en una huella de memoria notablemente inferior con un comportamiento esperado similar al del modelo base en tareas de clasificación de imágenes zero-shot y similitud texto-imagen.

El modelo conserva la arquitectura SigLIP 2 (ViT con codificador de texto acoplado y función de pérdida sigmoidea) y se distribuye en formato safetensors bajo la librería `sentence-transformers`. Está pensado para pipelines de visión por computador en los que el texto asociado se expresa en punyabí, y su relevancia radica en que permite desplegar un codificador multimodal de calidad en entornos con restricciones de VRAM o de almacenamiento, sacrificando cobertura multilingüe fuera del idioma objetivo.

Es importante señalar que el recorte de vocabulario implica que los tokens poco frecuentes en punyabí fueron eliminados, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa respecto al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT + codificador de texto, pérdida sigmoidea) |
| Parámetros totales | 636.946.434 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings visión-lenguaje; no aplica ventana de contexto generativa) |
| Tipos de cuantización | no disponible (pesos en safetensors; el trimming no es una cuantización numérica) |
| Idiomas soportados | punyabí (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 2,5 GB |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Pipeline | zero-shot-image-classification |
| Librería | sentence-transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`, un codificador visión-lenguaje con parches de 16×16 y resolución de entrada de 512×512. SigLIP 2 sustituye la pérdida contrastiva softmax clásica por una pérdida sigmoidea por pares, lo que permite entrenar con lotes más pequeños y mejora la comprensión semántica, la localización y la extracción de características densas. El modelo base fue entrenado por Google con datos multilingües y publicado en el paper arXiv:2502.14786.

Sobre ese modelo base, alphaedge-ai aplicó el método de trimming descrito en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en identificar los tokens del vocabulario original que aparecen con frecuencia en un corpus del idioma objetivo y eliminar el resto, ajustando las matrices de embeddings y de proyección de salida en consecuencia. Para este modelo se utilizaron 26.653 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para minar los tokens relevantes en punyabí. El resultado es un vocabulario de 16.384 tokens y una reducción del 27,81% en parámetros. No se ha realizado un reentrenamiento completo del modelo, sino un recorte del vocabulario y un ajuste de las capas afectadas.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en punyabí.
- Generación de embeddings de imagen y de texto para calcular similitud texto-imagen.
- Recuperación y búsqueda multimodal (image-text retrieval) en punyabí.
- Extracción de características visuales densas (heredadas de SigLIP 2).
- Soporte de la API `pipeline` de Transformers para `zero-shot-image-classification`.
- Soporte de la API `SentenceTransformer` para codificación de imágenes y textos y cálculo de similitudes.
- Capacidad multilingüe limitada al punyabí; el resto de idiomas puede degradarse por el recorte de vocabulario.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni modo de pensamiento (es un codificador, no un modelo generativo).

## Casos de uso

- Clasificación automática de imágenes en catálogos con etiquetas en punyabí: se usa el pipeline `zero-shot-image-classification` pasando una lista de etiquetas candidatas en punyabí y el modelo devuelve la probabilidad de cada una, sin necesidad de reentrenar un clasificador específico.
- Búsqueda multimodal en aplicaciones de comercio electrónico: se codifican las imágenes de producto y las consultas de texto en punyabí con `SentenceTransformer` y se ordenan los resultados por similitud coseno, aprovechando la reducción de memoria para desplegar el índice en servidores modestos.
- Moderación de contenido visual con etiquetas en punyabí: el modelo permite filtrar imágenes por categorías definidas en tiempo de inferencia, útil en plataformas que operan en regiones punyabí-parlantes.
- Organización y etiquetado de archivos fotográficos: se generan embeddings de imagen y se agrupan por similitud o se asignan etiquetas textuales en punyabí para facilitar la búsqueda posterior.
- Sistemas de recomendación visual: se calcula la similitud entre la imagen consultada y descripciones textuales en punyabí para sugerir productos o contenidos relacionados.
- Investigación en visión-lenguaje para idiomas de bajos recursos: el modelo sirve como punto de partida para experimentos de trimming y evaluación de codificadores multimodales en punyabí, con menor coste computacional que el modelo original.
- Integración en pipelines de accesibilidad: descripción y clasificación de imágenes para usuarios punyabí-parlantes mediante etiquetas candidatas predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las estadísticas de reducción de vocabulario y parámetros (vocabulario de 256.000 a 16.384 tokens, reducción del 93,60%; parámetros de 882.313.218 a 636.946.434, reducción del 27,81%) y afirma que el modelo recortado "debería comportarse de forma similar al original" en el idioma objetivo, sin aportar métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,5 GB de pesos más overhead de activaciones; en fp16/bf16, alrededor de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16, como RTX 3060, RTX 4060 o superiores; para procesamiento por lotes grandes, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en fp16/bf16.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y exportación a ONNX o TensorRT para producción; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplican a un codificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto / uso |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-pan-16384` | 636.946.434 | 16.384 | punyabí | Apache 2.0 | Codificador visión-lenguaje, zero-shot |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | multilingüe | Apache 2.0 | Codificador visión-lenguaje, zero-shot |
| `google/siglip2-base-patch16-512` | no disponible | no disponible | multilingüe | Apache 2.0 | Codificador visión-lenguaje, zero-shot |
| `google/siglip2-so400m-patch14-384` | no disponible | no disponible | multilingüe | Apache 2.0 | Codificador visión-lenguaje, zero-shot |

El modelo recortado ofrece un 27,81% menos de parámetros que su base directo, a costa de perder cobertura multilingüe fuera del punyabí. Frente a las variantes base y so400m de SigLIP 2, el recorte permite un despliegue más ligero, pero no se dispone de datos comparativos de rendimiento en benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en punyabí, por lo que el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo original.
- No se han publicado benchmarks que validen la afirmación de que el modelo recortado mantiene un rendimiento similar al original en punyabí.
- Es un codificador visión-lenguaje, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo heredado del modelo base y de los datos de entrenamiento de SigLIP 2, no evaluado específicamente para el recorte.
- El conjunto de datos de minado tiene 26.653 textos, lo que puede no representar toda la diversidad léxica del punyabí.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- El modelo fue creado en marzo de 2026 y actualizado en diciembre de 2026; conviene verificar la versión de los pesos antes de usarlo en producción.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware validados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-pan-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
