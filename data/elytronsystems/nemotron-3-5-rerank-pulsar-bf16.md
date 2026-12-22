# ElytronSystems/Nemotron-3.5-Rerank-pulsar-bf16

## Resumen

ElytronSystems/Nemotron-3.5-Rerank-pulsar-bf16 es un contenedor de inferencia para el motor pulsar que empaqueta el modelo de reranking nvidia/Nemotron-3.5-Rerank-8B-BF16 en precision BF16, sin cuantizacion ni redondeo. El modelo base lo desarrolla NVIDIA y esta disenado para tareas de text-ranking en pipelines de recuperacion de informacion (RAG), con capacidad multimodal: acepta documentos que pueden ser texto o imagenes con texto, y devuelve una puntuacion de relevancia por par consulta-documento.

El contenedor ocupa 16,8 GB en disco y una cantidad equivalente de memoria de GPU, orientado a tarjetas con tensor cores BF16 (Ampere sm_80 y posteriores). Requiere pulsar v0.5.9-beta.3 o superior. La arquitectura declarada es mistral3 (transformer decoder) con una cabeza de scoring y una torre de vision, y el modelo base es Ministral-3-8B-Instruct-2512 (Apache-2.0), sobre el que NVIDIA entreno el reranker y ElytronSystems empaqueto el contenedor bajo licencia OpenMDW-1.1.

Es relevante porque ofrece un reranker de 8B en BF16 completo (incluida la torre de vision) con soporte nativo de documentos multimodales y contexto de hasta 16.384 tokens por par consulta-documento, lo que permite reordenar resultados de recuperacion en escenarios con imagenes sin sacrificar precision por cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (mistral3) con cabeza de scoring y torre de vision |
| Parametros totales | 8.381.159.424 (8,38B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens por par consulta-documento |
| Tipos de cuantizacion | BF16 sin cuantizar en este contenedor; existe variante 4-bit text-only (Nemotron-3.5-Rerank-pulsar-k4, 4,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (modelo base Apache-2.0) |
| Formato de pesos | safetensors (contenedor pulsar, custom_code) |
| Tamano en disco | 16,8 GB |
| Pipeline | text-ranking |
| Libreria | pulsar (requiere v0.5.9-beta.3 o superior) |
| Hardware minimo | Ampere (sm_80) o posterior con tensor cores BF16 |

## Arquitectura y entrenamiento

El modelo es un reranker basado en un decoder transformer mistral3 de 8,38B parametros. Incluye una cabeza de scoring que produce un logit por par consulta-documento, cuya sigmoid se expone como `relevance_score`, y una torre de vision con proyector multimodal que permite que los documentos sean imagenes PNG o JPEG (inline, una por documento, hasta 128 por peticion). La consulta es siempre texto. El contenedor conserva todos los tensores exactamente como NVIDIA los distribuye: lineales del decoder (atención q/k/v/o, MLP gate/up/down), cabeza de scoring, embeddings, normas, torre de vision y proyector, todo en BF16.

El modelo base es Ministral-3-8B-Instruct-2512 (Apache-2.0), sobre el que NVIDIA entreno el reranker. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor del contenedor indica que todos los tensores se verificaron byte a byte contra el checkpoint de NVIDIA (mediante `SHA256SUMS`), pero que el contenedor aun no se ha ejecutado en GPU; la ruta de imagen se valido con un tronco 4-bit en una tarjeta Turing frente al codigo de NVIDIA en fp32.

## Capacidades

- Reranking de documentos para consultas de texto: devuelve puntuaciones de relevancia ordenadas de mejor a peor.
- Reranking multimodal: los documentos pueden ser imagenes (PNG o JPEG) o imagenes con texto asociado; la consulta es solo texto.
- Puntuacion configurable: `relevance_score` como sigmoid del logit, o logit crudo con `"raw_scores": true`.
- API compatible con el formato Cohere / Jina mediante `POST /v1/rerank`.
- Contexto de hasta 16.384 tokens por par consulta-documento.
- Hasta 128 documentos por peticion.
- Modo sin vision mediante `--no-vision`, que omite la torre de vision.
- Integracion en pipelines de recuperacion (RAG) como etapa de reordenacion tras un retriever inicial.

## Casos de uso

- Reordenacion en pipelines RAG: tras una primera recuperacion densa o BM25, el modelo reordena los candidatos usando pares consulta-documento de hasta 16.384 tokens, mejorando la precision de los fragmentos que se pasan al generador.
- Busqueda empresarial multimodal: permite puntuar documentos que contienen capturas, diagramas o tablas como imagen junto a texto, util en repositorios de documentacion tecnica o manuales escaneados.
- Atencion al cliente con base de conocimiento: reordenar articulos y respuestas candidatas para una consulta del usuario antes de mostrar resultados o alimentar a un LLM.
- Filtrado de resultados de busqueda web: puntuar y ordenar paginas o fragmentos candidatos para una consulta, descartando resultados irrelevantes antes de la sintesis.
- Sistemas de soporte tecnico con imagenes: localizar el manual o la ficha correcta a partir de una consulta textual y fotografias del equipo o del error.
- Evaluacion y anotacion de conjuntos de datos: generar puntuaciones de relevancia para construir o validar datasets de entrenamiento de retrievers.
- Despliegue en servidor propio con pulsar-server: exponer el endpoint `/v1/rerank` en infraestructura con GPU Ampere o posterior para integrarlo en aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,8 GB para los pesos en BF16; se necesita margen adicional para activaciones y el contexto de hasta 16.384 tokens.
- GPU recomendadas: Ampere (sm_80) o posteriores con tensor cores BF16, como A100 (sm_80), tarjetas RTX 30/40 (sm_86) o DGX Spark (sm_120f).
- Tarjetas consumer: cabe en GPUs consumer Ampere o posteriores con al menos ~17-20 GB de VRAM (por ejemplo, RTX 3090/4090 de 24 GB). Para menos memoria existe la variante 4-bit text-only de 4,5 GB.
- Opciones de despliegue: motor pulsar (v0.5.9-beta.3 o superior) con `pulsar-server`, compilado para la arquitectura CUDA correspondiente (`CUDA_ARCH=sm_86`, `sm_80`, `sm_120f`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte de que el contenedor aun no se ha ejecutado en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| ElytronSystems/Nemotron-3.5-Rerank-pulsar-bf16 | 8,38B | 16.384 tokens por par | Texto + imagen en documentos | OpenMDW-1.1 | Contenedor BF16 para pulsar, sin cuantizar |
| ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4 | No disponible | No disponible | Texto (text-only) | OpenMDW-1.1 | Variante 4-bit de 4,5 GB |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8,38B | No disponible | Texto + imagen | OpenMDW-1.1 | Modelo base original de NVIDIA |
| Ministral-3-8B-Instruct-2512 | ~8B | No disponible | Texto | Apache-2.0 | Modelo base del que deriva el reranker; no es un reranker |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El contenedor no se ha ejecutado aun en GPU segun el autor; solo se verifico la integridad byte a byte de los tensores y se valido la ruta de imagen con un tronco 4-bit en Turing.
- Requiere pulsar v0.5.9-beta.3 o superior; versiones anteriores rechazan el contenedor.
- Las puntuaciones de relevancia tienden a ser bajas; no se debe reutilizar un umbral de corte ajustado para otro reranker.
- La consulta es solo texto; no se admite una consulta multimodal.
- Las imagenes deben enviarse inline (PNG o JPEG), una por documento, con un maximo de 128 documentos por peticion.
- La licencia OpenMDW-1.1 es "other" y no equivale a Apache-2.0; conviene revisar sus terminos para uso comercial. El modelo base es Apache-2.0, pero el modelo derivado de NVIDIA se distribuye bajo OpenMDW-1.1.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinacion no aplica directamente a un reranker, pero las puntuaciones pueden ser poco calibradas entre dominios.
- El tamano de 16,8 GB limita el despliegue a GPUs con suficiente VRAM; para entornos con menos memoria hay que usar la variante 4-bit text-only, que pierde la capacidad de vision.

## Enlaces

- Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-bf16
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Variante 4-bit text-only: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
- Modelo base de Ministral: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio del motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
