# hulehule/DuoLM-Books

## Resumen

DuoLM-Books es un modelo de ranking de textos especializado en recomendacion personalizada de libros, desarrollado por el usuario hulehule. Se construye mediante destilacion de conocimiento sobre Qwen/Qwen3-0.6B-Base y Qwen/Qwen3-Embedding-0.6B, y se distribuye dentro de la libreria `duolm` con la tarea de pipeline `text-ranking`, pensada para puntuar y ordenar candidatos en sistemas de recomendacion.

El modelo resuelve un problema concreto: la fase de ranking de candidatos en un recomendador de libros, donde hay que puntuar miles de items por usuario con calidad superior a los clasicos modelos de factorizacion o retrievers bi-encoder. Adopta un enfoque de decodificacion dual (de ahi el nombre DuoLM) que combina el backbone de Qwen3 con una cabeza de embedding, lo que le permite aprovechar tanto representaciones densas como el conocimiento semantico del modelo base.

Con 1.191.827.456 parametros totales y un repo de 4,8 GB, es un modelo ligero orientado a despliegue en produccion. Su acceso esta restringido en Hugging Face (gated), por lo que es necesario aceptar las condiciones antes de descargarlo. La relevancia actual radica en que muestra como aplicar tecnicas de destilacion sobre un backbone pequeño (0,6B) para tareas de ranking que historicamente requerian modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (DuoLM, decodificacion dual con cabeza de ranking) |
| Parametros totales | 1.191.827.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DuoLM-Books parte de Qwen/Qwen3-0.6B-Base y Qwen/Qwen3-Embedding-0.6B como modelos base. La libreria `duolm` implementa un esquema de decodificacion dual que, en el contexto de ranking de candidatos, combina la generacion autorregresiva del backbone con una representacion de embedding del mismo backbone, aprovechando la informacion semantica aprendida durante el preentrenamiento de Qwen3. El resultado es un modelo de 1.191.827.456 parametros que se afina especificamente para la tarea `text-ranking` de recomendacion personalizada.

El entrenamiento se basa en destilacion de conocimiento (knowledge-distillation), segun las etiquetas del modelo. No consta informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de libros o si se aplicaron fases de RLHF o DPO. Tampoco hay datos publicados sobre innovaciones adicionales como decodificacion especulativa o attention lineal. El modelo esta etiquetado con `arxiv:2610.24481`, lo que sugiere que existe un articulo asociado con la metodologia.

## Capacidades

- Ranking de textos y candidatos: puntua y ordena libros u otros items textuales para recomendacion personalizada.
- Recomendacion personalizada end-to-end: se usa en la fase de candidate-ranking de un pipeline de recomendacion.
- Destilacion de conocimiento integrada: hereda capacidades semanticas de Qwen3-Embedding-0.6B.
- Ingles como unico idioma soportado segun metadatos.
- Inferencia en formato safetensors mediante la libreria `duolm`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Ranking de candidatos en un recomendador de libros: el modelo recibe una lista de libros candidatos generada por un retriever y devuelve puntuaciones para reordenarla, mejorando la precision frente a un bi-encoder puro.
- Recomendacion personalizada en tiendas de ebooks o catalogos bibliotecarios: puntuacion de items por usuario con un modelo de 1,19B parametros que puede servirse con baja latencia en produccion.
- Filtrado de resultados en motores de busqueda de libros: reordena los resultados de una busqueda textual segun su probabilidad de relevancia para el usuario.
- Sistemas de descubrimiento de libros en plataformas de lectura: generacion de listas personalizadas a partir de historial de lectura, aprovechando el puntuado sobre miles de items.
- Integracion en pipelines de recomendacion de dos fases: el modelo actua como "ranker" tras una fase de recuperacion barata (por embeddings o por reglas), ajustando el top-k final.
- Evaluacion comparativa de modelos de ranking: sirve como baseline ligero (1,19B) para experimentos de personalizacion frente a modelos de mayor tamano.
- Prototipado rapido en investigacion sobre recomendacion: al ser Apache 2.0 y de tamano reducido, facilita reproducir experimentos de destilacion de conocimiento en ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4,8 GB (1,19B parametros x 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 2,4 GB de pesos mas overhead de activaciones.
- VRAM estimada en cuantizacion int8: aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien cabe en GPUs de datacenter como A10, L4, A100 o H100 para alto throughput.
- Si cabe en consumer GPU: si, en GPUs consumer con 6 GB o mas (fp16) y con 4 GB o mas en cuantizacion int8.
- Opciones de despliegue: la libreria `duolm` es el formato nativo; no consta soporte confirmado para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoLM-Books | 1,19B | no disponible | Ranking personalizado | Apache 2.0 | Gated en HF |
| Qwen3-Embedding-0.6B | 0,6B | no disponible | Embeddings/retrieval | Apache 2.0 | Publico |
| Qwen3-0.6B-Base | 0,6B | no disponible | Generacion general | Apache 2.0 | Publico |
| Alternativas de ranking (BERT cross-encoder 0,3-0,6B) | ~0,3-0,6B | no disponible | Re-ranking | Apache 2.0/MIT | Publico |

La comparativa se limita a los modelos que aparecen como base y a alternativas genericas; no se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Qwen3-0.6B-Base y entrenarse sobre libros en ingles, puede heredar sesgos de ambos origenes; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: relevante en la fase de ranking; aunque la tarea es de puntuacion, el uso de un modelo generativo como backbone implica riesgos de puntuaciones no calibradas.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: Apache 2.0, permite uso comercial y modificacion, pero el acceso al modelo esta restringido (gated) en Hugging Face y requiere aceptar condiciones.
- Caveats de produccion: el modelo depende de la libreria `duolm`, poco extendida; no hay soporte confirmado de frameworks de inferencia estandar ni datos publicados de latencia, throughput o memoria.
- Longitud de contexto no disponible: limita el diseno de prompts largos o listas de candidatos muy extensas.
- No se dispone de benchmarks que validen su calidad frente a baselines, por lo que su uso en produccion requerira evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hulehule/DuoLM-Books
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base de embeddings: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Articulo referenciado (etiqueta arxiv:2610.24481): https://arxiv.org/abs/2610.24481
