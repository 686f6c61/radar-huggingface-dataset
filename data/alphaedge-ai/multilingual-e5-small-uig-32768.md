# alphaedge-ai/multilingual-e5-small-uig-32768

## Resumen

`multilingual-e5-small-uig-32768` es una version recortada (trimmed) del modelo de embeddings de frases `intfloat/multilingual-e5-small`, publicada por el usuario `alphaedge-ai`. El recorte se ha realizado mediante reduccion del vocabulario del tokenizador, especializandolo para el idioma uigur (codigo `ug`), lo que reduce el tamano del modelo un 70,91 % respecto al original: pasa de 117.653.760 parametros a 34.222.464, y de un vocabulario de 250.037 tokens a 32.768.

El modelo conserva la arquitectura BERT del original y la tarea de similitud de frases (pipeline `sentence-similarity`), por lo que su proposito es generar embeddings de frases y documentos para tareas de recuperacion, busqueda semantica y ranking. La motivacion del recorte es reducir la huella de memoria y el coste de despliegue cuando solo se necesita el idioma uigur, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

El modelo se distribuye bajo licencia MIT, en formato safetensors, con la libreria `sentence-transformers`, e incluye soporte para `text-embeddings-inference` y endpoints compatibles. Es relevante para despliegues de bajo coste en uigur, un idioma de bajos recursos con escasa oferta de modelos de embeddings especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base del modelo `intfloat/multilingual-e5-small`) |
| Parametros totales | 34.222.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uigur (`ug`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT derivado de `intfloat/multilingual-e5-small` mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en reducir el vocabulario del tokenizador a 32.768 tokens y recortar en consecuencia las matrices de embeddings y de salida del modelo, eliminando los tokens que no son relevantes para el idioma objetivo. El modelo original tenia 250.037 tokens de vocabulario y 117.653.760 parametros; el recorte elimina el 86,89 % del vocabulario y el 70,91 % de los parametros.

La seleccion de tokens se realizo mediante mineria sobre 24.729 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. No se indica en la informacion disponible si hubo reentrenamiento posterior al recorte, ni datos sobre el numero de tokens de entrenamiento, composicion del dataset o uso de RLHF/DPO. El modelo base `intfloat/multilingual-e5-small` esta documentado en el informe tecnico "Multilingual E5 Text Embeddings: A Technical Report" (arXiv:2402.05672).

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y ranking.
- Recuperacion de informacion y busqueda semantica en uigur.
- Soporte de `encode_query` y `encode_document` mediante `sentence-transformers`, con prefijos de consulta y documento propios de la familia E5.
- Compatible con `text-embeddings-inference` y endpoints compatibles del Hub.
- Capacidad multilingue limitada: el vocabulario fue recortado para uigur, por lo que el rendimiento en otros idiomas puede degradarse.
- No se indica soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en uigur: indexar documentos en uigur y recuperar los mas relevantes para una consulta mediante similitud de embeddings, aprovechando que el vocabulario esta especializado en ese idioma.
- Sistemas de pregunta-respuesta extractiva (RAG) en uigur: generar embeddings de fragmentos de documentos para alimentar un pipeline de recuperacion aumentada por generacion.
- Clasificacion y agrupacion de textos en uigur: usar los embeddings como caracteristicas para clustering o clasificacion de documentos y noticias.
- Deduplicacion de contenidos en uigur: comparar embeddings de documentos para detectar duplicados o near-duplicates en corpus.
- Despliegue en entornos con memoria limitada: al tener 34,2 millones de parametros y un repo de 0,1 GB, es adecuado para servidores modestos o contenedores con restricciones de RAM.
- Filtrado y moderacion de contenido en uigur: calcular similitud frente a listas de referencia para detectar contenido proximo a categorias definidas.
- Motor de recomendacion basado en contenido: representar articulos o publicaciones en uigur como vectores y recomendar items similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 34,2 millones de parametros en safetensors (repo de 0,1 GB), la inferencia en precision completa ocupa del orden de 0,14 GB de pesos; con overhead de activaciones y tokenizador, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints compatibles del Hub. No se indica soporte explicito de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| `alphaedge-ai/multilingual-e5-small-uig-32768` | 34,2 M | 32.768 | no disponible | uigur | MIT |
| `intfloat/multilingual-e5-small` | 117,7 M | 250.037 | no disponible | multilingue | MIT |
| `intfloat/multilingual-e5-base` | no disponible en la informacion | no disponible | no disponible | multilingue | MIT |

El modelo recortado es un 70,91 % mas pequeno que su base `intfloat/multilingual-e5-small` y reduce el vocabulario un 86,89 %, lo que se traduce en menor huella de memoria y despliegue mas ligero, a cambio de perder cobertura en idiomas distintos del uigur. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario degrada el rendimiento en idiomas distintos del uigur, ya que se eliminaron tokens no frecuentes en el idioma objetivo.
- No se han publicado resultados de benchmarks que validen la calidad de los embeddings tras el recorte.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperacion dependera de la representacion semantica, que puede ser inferior a la del modelo original.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia MIT: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base `intfloat/multilingual-e5-small` por si hubiera requisitos adicionales.
- El modelo tiene muy pocas descargas (35) y 0 likes, por lo que su validacion en produccion es limitada.
- El modelo esta especializado en un unico idioma (`ug`); no debe usarse como modelo multilingue general.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-uig-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Multilingual E5: https://arxiv.org/abs/2402.05672
