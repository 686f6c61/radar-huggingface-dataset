# alphaedge-ai/siglip2-large-patch16-512-bul-32768

## Resumen

`siglip2-large-patch16-512-bul-32768` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-large-patch16-512` de Google, publicada por `alphaedge-ai` y optimizada especificamente para el bulgaro. La poda consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en bulgaro, lo que reduce el numero de parametros del modelo un 25,91% (de 882.313.218 a 653.723.650) y disminuye de forma notable la huella de memoria.

El modelo mantiene la arquitectura SigLIP 2 original: un codificador de imagenes y otro de texto entrenados de forma conjunta con perdida sigmoide, pensados para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. Es relevante porque demuestra una tecnica de compresion sencilla y barata (poda de vocabulario) que permite desplegar modelos multimodales grandes en entornos con recursos limitados cuando el caso de uso esta acotado a un unico idioma.

El repositorio ocupa 2,6 GB, usa la libreria `sentence-transformers` y se distribuye bajo licencia Apache 2.0. El modelo base fue entrenado con datos multilingues; esta variante solo conserva el soporte efectivo para bulgaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual vision-lenguaje, transformer con atencion sigmoide) |
| Parametros totales | 653.723.650 (original: 882.313.218) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`, descrita en el paper arXiv:2502.14786. Se trata de un codificador dual con dos torres transformer, una para imagenes (parches de 16x16 a resolucion 512) y otra para texto, entrenadas conjuntamente con una funcion de perdida sigmoide en lugar de softmax contrastivo. SigLIP 2 anade a la version original mejoras de comprension semantica, localizacion y caracteristicas densas, asi como entrenamiento multilingue.

La modificacion de esta variante es exclusivamente de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en bulgaro y se recorto el vocabulario de 256.000 a 32.768 tokens (reduccion del 87,20%). Como consecuencia, la matriz de embeddings de texto y la cabeza de proyeccion se reducen, lo que explica la caida del 25,91% en parametros totales. No se ha realizado un reentrenamiento completo tras la poda segun la informacion disponible; el autor indica que el modelo deberia comportarse de forma similar al original en bulgaro.

## Capacidades

- Clasificacion de imagenes zero-shot: permite etiquetar imagenes contra un conjunto arbitrario de etiquetas candidatas en bulgaro.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables para busqueda y recuperacion multimodal.
- Comprension semantica de imagenes y localizacion de objetos (caracteristicas densas heredadas de SigLIP 2).
- Soporte multilingue limitado al bulgaro; el resto de idiomas puede degradarse por la poda de vocabulario.
- Integracion con la API de `sentence-transformers` (`encode`, `similarity`) y con el pipeline `zero-shot-image-classification` de Transformers.
- No incluye generacion de texto, tool calling, capacidades de agente ni modo de razonamiento; es un codificador, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en plataformas bulgaras: etiquetar fotos de producto, noticias o catalogos contra un conjunto de categorias definido en bulgaro, sin necesidad de entrenar un clasificador supervisado.
- Busqueda multimodal en bulgaro: indexar imagenes mediante embeddings y recuperarlas a partir de consultas de texto en bulgaro usando la similitud texto-imagen del modelo.
- Moderacion de contenido visual: filtrar imagenes contra etiquetas candidatas (por ejemplo, contenido sensible) en un pipeline de moderacion que solo opera en bulgaro.
- Organizacion de archivos y bibliotecas de imagenes: agrupar y etiquetar automaticamente imagenes en repositorios con metadatos en bulgaro.
- Clasificacion zero-shot en entornos con poca memoria: al reducir los parametros un 25,91%, el modelo cabe en GPUs mas modestas que el original, lo que facilita el despliegue en servidores de baja gama.
- Prototipado rapido de aplicaciones de vision en bulgaro: usar el pipeline de Transformers para validar ideas de producto sin entrenar modelos propios.
- Filtrado previo en pipelines de datos: descartar o etiquetar imagenes por tema antes de pasarlas a un modelo generativo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 653.723.650 parametros en precision completa (fp32) el modelo ronda los 2,6 GB de pesos, y en fp16/bf16 aproximadamente 1,3 GB, mas el coste de activaciones de las dos torres.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con al menos 4 GB de VRAM deberia poder cargarlo en fp16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: `sentence-transformers`, pipeline `zero-shot-image-classification` de Transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-bul-32768 | 653.723.650 | 32.768 | bulgaro | apache-2.0 |
| google/siglip2-large-patch16-512 (original) | 882.313.218 | 256.000 | multilingue | apache-2.0 |
| Otras variantes trimmed de SigLIP 2 | no disponible | no disponible | segun idioma | apache-2.0 (heredada) |

El modelo comparado directamente es el original de Google: esta variante es un 25,91% mas pequena en parametros y un 87,20% mas pequena en vocabulario, a cambio de perder soporte efectivo para idiomas distintos del bulgaro. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en bulgaro; el modelo puede degradarse de forma notable en otros idiomas, incluido el castellano.
- No se han publicado benchmarks que confirmen que el rendimiento en bulgaro iguala al del modelo original; el autor solo afirma que "deberia" comportarse de forma similar.
- Es un codificador, no un modelo generativo: no produce texto ni responde preguntas de forma abierta.
- La longitud de contexto y los detalles de cuantizacion no estan documentados en la model card.
- El modelo tiene muy poca traccion en el Hub (25 descargas, 0 likes) y fue actualizado por ultima vez en diciembre de 2026; conviene verificar su mantenimiento antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Google por si anaden requisitos adicionales.
- Al ser un modelo multimodal, puede heredar sesgos de los datos de entrenamiento de SigLIP 2 en la asociacion texto-imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-bul-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
