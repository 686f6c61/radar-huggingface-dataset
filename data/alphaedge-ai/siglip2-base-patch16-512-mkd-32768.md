# alphaedge-ai/siglip2-base-patch16-512-mkd-32768

## Resumen

`siglip2-base-patch16-512-mkd-32768` es una version podada (trimmed) del encoder vision-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai` y optimizada para el idioma macedonio. El proceso de trimming reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que elimina el 87,20% de las entradas del vocabulario y reduce el numero de parametros del modelo de 375.823.874 a 204.381.698, es decir, un 45,62% menos. El resultado es un modelo de 0,8 GB de repositorio con una huella de memoria notablemente menor que la del original.

El modelo mantiene la tarea de `zero-shot-image-classification` y la API de `sentence-transformers` para calcular similitudes texto-imagen, pero su vocabulario esta especializado en macedonio, por lo que su rendimiento en otros idiomas puede degradarse. La poda se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del macedonio. La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje basado en transformer con atencion sigmoide) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | macedonio (mk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-base-patch16-512`: un encoder de vision con parches de 16x16 a resolucion 512 y un encoder de texto, entrenados conjuntamente con una funcion de perdida sigmoide en lugar de softmax. SigLIP 2 incorpora mejoras de comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, segun el paper arXiv:2502.14786.

Sobre ese checkpoint base se aplico el metodo de trimming: se analizaron 200.000 textos en macedonio del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario de 256.000 entradas son realmente utilizados en ese idioma, y se recorto el vocabulario a 32.768 tokens. Esto reduce tanto la matriz de embeddings del encoder de texto como el numero total de parametros. No se documenta un reentrenamiento completo ni ajuste fino adicional; el autor indica que el modelo podado deberia comportarse de forma similar al original en macedonio, con una huella de memoria mucho menor.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar una imagen a un conjunto de etiquetas candidatas en macedonio sin entrenamiento especifico.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers`, utiles para recuperacion y ranking multimodal.
- Comprension semantica multimodal en macedonio, heredada del encoder SigLIP 2 base.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder, no un modelo generativo.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades de audio ni modo de razonamiento (thinking).

## Casos de uso

- Clasificacion automatica de imagenes en macedonio: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en macedonio para categorizar fotos de producto, contenido editorial o imagenes de usuario sin entrenar un clasificador especifico.
- Recuperacion multimodal en macedonio: indexar imagenes con `SentenceTransformer.encode` y buscar por consultas textuales en macedonio mediante similitud coseno, por ejemplo en un buscador interno de una biblioteca o archivo digital.
- Moderacion de contenido visual: comparar imagenes subidas por usuarios contra etiquetas de categorias sensibles en macedonio para un filtrado preliminar de bajo coste.
- Etiquetado de datasets: generar etiquetas zero-shot para grandes lotes de imagenes en macedonio antes de un proceso de anotacion humana, reduciendo el trabajo manual.
- Sistemas de recomendacion visual: calcular embeddings de imagenes de catalogo y de descripciones en macedonio para recomendar productos similares en una tienda online regional.
- Despliegue en entornos con recursos limitados: al ocupar 0,8 GB y 204 millones de parametros, es adecuado para servicios de inferencia en CPU o GPU modestas donde el SigLIP 2 original de 375 millones de parametros no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta las metricas de reduccion de vocabulario (87,20%) y de parametros (45,62%), sin valores de exactitud, recall ni comparativas numericas frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,8-1 GB para los pesos, mas overhead de activaciones; en fp16/bf16 alrededor de 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y en CPU: por su tamano reducido es viable en inferencia CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers`, y servidores de inferencia compatibles con modelos transformers; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (estos ultimos orientados a modelos generativos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-mkd-32768` | 204.381.698 | 32.768 | macedonio | Apache 2.0 | zero-shot image classification |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | Apache 2.0 | zero-shot image classification |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el checkpoint base: el modelo podado reduce parametros un 45,62% y vocabulario un 87,20%, a cambio de perder cobertura multilingue y quedarse solo en macedonio. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- El vocabulario esta especializado en macedonio: el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens no frecuentes en macedonio.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo genera embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en zero-shot cuando las etiquetas candidatas no estan bien representadas en el vocabulario podado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones del modelo base `google/siglip2-base-patch16-512`.
- No se han publicado benchmarks que validen que el rendimiento en macedonio se mantenga respecto al original; el autor lo presenta como una expectativa, no como un resultado medido.
- El modelo tiene muy poca traccion en el Hub (27 descargas, 0 likes) y fue actualizado por ultima vez en diciembre de 2026, por lo que el soporte y la comunidad son limitados.
- No se documentan longitudes de contexto ni resolucion de imagen efectiva mas alla del patch 16x16 a 512 heredado del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-mkd-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
