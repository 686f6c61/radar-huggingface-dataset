# Khalilbraham/cell2text-fuse-weights

## Resumen

`cell2text-fuse-weights` es un repositorio de pesos publicado por el usuario Khalilbraham en Hugging Face, etiquetado bajo la librería `cell2text` y orientado a la anotación de tipos celulares a partir de datos de secuenciación de célula única (single-cell), combinando componentes derivados de Geneformer con un modelo de generación de texto. El repositorio ocupa 4,4 GB en formato safetensors y su pipeline declarado es `text-generation`, lo que sugiere un modelo de lenguaje acoplado a un codificador biológico para traducir perfiles de expresión génica en descripciones textuales de tipos celulares.

Por su naturaleza, se trata de un artefacto de investigación experimental: no presenta descargas ni likes, no declara idiomas soportados y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. La licencia declarada es compuesta (`llama3.2-and-apache-2.0`), lo que implica que los pesos derivan parcialmente de Llama 3.2 (licencia comunitaria de Meta) y parcialmente de componentes Apache 2.0, con las obligaciones de atribución y uso aceptable que ello conlleva.

Es relevante ahora porque la intersección entre modelos de lenguaje y biología computacional (cell2text, Geneformer, anotación automática de clusters celulares) está ganando tracción como alternativa a los pipelines clásicos de anotación manual con marcadores, y este repositorio ejemplifica ese patrón de fusión de pesos entre un codificador de expresión génica y un decodificador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas indican Geneformer + text-generation; fusión de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2-and-apache-2.0 (compuesta, acceso restringido) |
| Formato de pesos | safetensors (repo de 4,4 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Las etiquetas del repositorio (`geneformer`, `cell2text`, `single-cell`, `cell-type-annotation`, `text-generation`) apuntan a un esquema de fusión de pesos en el que un codificador tipo Geneformer —un transformer entrenado sobre perfiles de expresión génica de célula única— se combina con un modelo de lenguaje generativo (probablemente de la familia Llama 3.2, dada la licencia) para producir anotaciones textuales de tipos celulares. El nombre `fuse-weights` refuerza que se trata de un checkpoint resultante de fusionar pesos de dos modelos preentrenados, no de un entrenamiento desde cero.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Cualquier afirmación al respecto sería especulativa.

## Capacidades

- Generación de texto condicionada a representaciones de expresión génica de célula única (anotación de tipos celulares en formato textual).
- Codificación de perfiles de expresión génica mediante un componente tipo Geneformer.
- Anotación de clusters celulares y etiquetado de tipos celulares en pipelines de single-cell RNA-seq.
- Generación de descripciones textuales de poblaciones celulares a partir de embeddings biológicos.
- Capacidades de tool calling, agentes, razonamiento multi-paso o multilingüismo: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Anotación automática de clusters en scRNA-seq: el modelo recibe perfiles de expresión génica agregados por cluster y genera etiquetas textuales de tipo celular, reduciendo el trabajo manual de revisión de genes marcadores.
- Enriquecimiento de pipelines de análisis single-cell: integrado como paso de anotación tras el clustering (Leiden/Louvain), produce anotaciones legibles por humanos que pueden almacenarse en el objeto AnnData.
- Generación de informes biológicos descriptivos: a partir de embeddings de poblaciones celulares, el modelo produce descripciones en lenguaje natural útiles para documentación experimental.
- Búsqueda semántica sobre tipos celulares: al mapear perfiles de expresión a texto, permite indexar y recuperar poblaciones celulares mediante consultas en lenguaje natural.
- Prototipado de investigación en biología computacional: útil para explorar la fusión de codificadores biológicos con LLM en tareas de anotación, dado que el checkpoint es público (bajo acceso restringido).
- Evaluación comparativa de enfoques cell2text: sirve como referencia experimental frente a anotadores basados en marcadores o clasificadores supervisados.
- Integración en flujos de análisis reproducibles: al estar en safetensors y con librería `cell2text`, puede cargarse en scripts de Python para anotación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 4,4 GB en safetensors, lo que sugiere que la inferencia en fp16 requiere del orden de 8-10 GB de VRAM como mínimo, aunque la arquitectura exacta no está confirmada.
- GPU recomendadas: no disponibles; por tamaño del checkpoint, GPU con 16 GB o más (RTX 4090, A100, H100) serían el escenario razonable, pero no hay datos oficiales.
- ¿Cabe en consumer GPU?: probablemente sí en GPUs de 12-24 GB con cuantización, pero no confirmado.
- Opciones de despliegue: no disponibles; la librería declarada es `cell2text`, por lo que la carga probablemente requiera esa librería específica en lugar de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cell2text-fuse-weights | No disponible | No disponible | Anotación cell2text | llama3.2-and-apache-2.0 | Gated |
| Geneformer (original) | No disponible en esta ficha | No disponible | Codificación de expresión génica | Apache 2.0 (según repo original) | Público |
| Llama 3.2 (base) | No disponible en esta ficha | No disponible | Generación de texto | Llama 3.2 Community | Público |

La comparativa es limitada porque no se dispone de especificaciones detalladas de este checkpoint ni de benchmarks que permitan comparar rendimiento. No se identifican alternativas cell2text directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso inmediato.
- Licencia compuesta (`llama3.2-and-apache-2.0`): el uso comercial está sujeto a la licencia comunitaria de Llama 3.2, que impone restricciones de uso aceptable y obligaciones de atribución.
- Ausencia total de documentación técnica: no hay model card con arquitectura, datos de entrenamiento ni evaluación, lo que impide validar su fiabilidad en producción.
- Riesgo de alucinación en anotaciones biológicas: al combinar un LLM generativo, las etiquetas de tipo celular podrían ser plausibles pero incorrectas; se recomienda validación con marcadores conocidos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en anotación celular.
- Idiomas no declarados: no se garantiza el comportamiento multilingüe.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de mantenimiento.
- Fecha de creación futura en los metadatos (2026-12-22): posible inconsistencia en la información del repositorio que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Khalilbraham/cell2text-fuse-weights
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
