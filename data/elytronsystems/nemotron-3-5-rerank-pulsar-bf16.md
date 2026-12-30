# ElytronSystems/Nemotron-3.5-Rerank-pulsar-bf16

## Resumen
Nemotron 3.5 Rerank 8B pulsar bf16 es un contenedor de pesos en precision completa (BF16) del modelo reranker multimodal nvidia/Nemotron-3.5-Rerank-8B-BF16, empaquetado por ElytronSystems para su motor de inferencia pulsar. El modelo subyacente es un reranker de aproximadamente 8.38 mil millones de parametros construido sobre la familia Mistral 3 (Ministral-3-8B-Instruct-2512) con una cabeza de scoring y una torre de vision adicionales. Resuelve la reordenacion de candidatos en pipelines de recuperacion (RAG, busqueda semantica) puntuando pares consulta-documento, incluyendo documentos compuestos por texto, imagen o imagen con texto.

Es relevante porque mantiene los pesos exactamente como NVIDIA los publica, sin cuantizar ni redondear, lo que permite evaluar el comportamiento de referencia frente a variantes comprimidas (existe un contenedor hermano de 4 bits de 5.7 GB). El contenedor ocupa 16.8 GB en disco y aproximadamente lo mismo en VRAM, esta pensado para GPUs con tensor cores bf16 (Ampere sm_80 en adelante) y expone una API HTTP compatible con el esquema `/v1/rerank` de Cohere/Jina.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de tipo Mistral 3 (decoder linears de atencion y MLP) con cabeza de scoring y torre de vision multimodal |
| Parametros totales | 8.381.159.424 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens por par consulta-documento |
| Tipos de cuantizacion | BF16 sin cuantizar (contenedor de referencia); existe un contenedor 4-bit separado de 5.7 GB |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (formato nativo de pulsar, con `SHA256SUMS` para verificacion) |

## Arquitectura y entrenamiento
El modelo es un decoder transformer estilo Mistral 3 de ~8.38B parametros que conserva las linears de atencion (q/k/v/o) y de MLP (gate/up/down) de NVIDIA, junto con la cabeza de score, los embeddings de token, las normas, la torre de vision y el proyector multimodal, todos en BF16 tal como los publica NVIDIA. La salida es un logit por par consulta-documento que el servidor convierte en `relevance_score` mediante sigmoide (o devuelve en bruto con `raw_scores: true`).

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens o si se aplico RLHF/DPO en la informacion proporcionada. El modelo base declarado es nvidia/Nemotron-3.5-Rerank-8B-BF16, y el linaje instructivizado procede de Ministral-3-8B-Instruct-2512 (Apache-2.0). El empaquetado por ElytronSystems se limita a contenerizar los pesos para pulsar v0.5.9-beta.3 o posterior; el autor indica que cada tensor ha sido verificado byte a byte contra el checkpoint de NVIDIA, aunque el contenedor BF16 no se ha ejecutado aun en GPU.

## Capacidades
- Reranking de texto: puntuacion de pares consulta-documento con salida ordenada de mejor a peor.
- Reranking multimodal: cada documento puede ser una imagen (PNG o JPEG codificada en base64 inline) o una combinacion de imagen y texto; se admite una imagen por documento y hasta 128 por peticion.
- Consultas exclusivamente de texto.
- API compatible con el formato `/v1/rerank` de Cohere/Jina, con parametro `top_n` y opcion `raw_scores`.
- Exclusion de la torre de vision mediante el flag `--no-vision` para pipelines solo de texto.
- No se documentan capacidades de generacion libre, tool calling, agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso
- Recuperacion aumentada (RAG): reordenar los k documentos devueltos por un retriever vectorial o BM25 antes de pasarlos al generador, usando pares consulta-documento de hasta 16.384 tokens para pasajes largos.
- Busqueda empresarial sobre documentos mixtos: puntuar PDFs escaneados o articulos con imagenes gracias a la torre de vision, enviando la imagen inline en el campo `image`.
- Atencion al cliente con base de conocimiento multimodal: priorizar articulos, tablas o capturas relevantes para una pregunta concreta antes de construir la respuesta.
- Filtrado previo en pipelines de CI/CD de documentacion tecnica: comprobar que los resultados de una busqueda sobre el propio repositorio ordenan correctamente las guias relevantes.
- Evaluacion de sistemas de recuperacion: usar el contenedor BF16 como referencia de puntuacion al comparar retriever o reranker cuantizados, dado que los pesos no estan redondeados.
- Moderacion o clasificacion de prioridad de colas ticket-imagen: ordenar incidencias soportadas por capturas de pantalla respecto a la consulta del usuario.
- Servicio HTTP autoalojado con `pulsar-server` para exponer `/v1/rerank` a aplicaciones internas sin depender de un proveedor externo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 16.8 GB en BF16 (el peso del repo es de 32.7 GB, pero el autor indica 16.8 GB en disco y VRAM equivalentes para los pesos activos).
- GPUs recomendadas: tarjetas con tensor cores bf16, Ampere sm_80 (A100) o posteriores; se mencionan explicitamente sm_86 (p. ej. RTX 30/40) y sm_120f para DGX Spark.
- Cabe en GPU de consumo con >= 20 GB de VRAM efectiva (p. ej. series RTX 3090/4090 en BF16); en tarjetas con menos memoria o Turing se recomienda el contenedor 4-bit de 5.7 GB.
- Despliegue: servidor `pulsar-server` (motor propio) compilado por arquitectura, con endpoint `/v1/rerank`. Otros motores como vLLM, llama.cpp, Ollama o TGI no estan documentados para este contenedor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ElytronSystems/Nemotron-3.5-Rerank-pulsar-bf16 | 8.38B | 16.384 tokens por par | OpenMDW-1.1 | Contenedor BF16 sin cuantizar, multimodal |
| ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4 | No disponible | Hasta 16.384 tokens (heredado) | OpenMDW-1.1 | Contenedor 4-bit, 5.7 GB, vision incluida |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8.38B (pesos base) | Hasta 16.384 tokens (heredado) | OpenMDW-1.1 | Checkpoint original de NVIDIA, mismos pesos |
| Ministral-3-8B-Instruct-2512 | ~8B | No disponible | Apache-2.0 | Modelo instructivizado base, no reranker |

## Limitaciones y advertencias
- El contenedor BF16 no ha sido ejecutado aun en GPU por el autor; la ruta de imagen solo se valido con un tronco 4-bit en tarjeta Turing frente al codigo de NVIDIA en fp32.
- Requiere pulsar v0.5.9-beta.3 o posterior; versiones anteriores rechazan el contenedor.
- Las puntuaciones de relevancia son bajas por construccion: no reutilizar umbrales calibrados para otros rerankers.
- La consulta debe ser texto; no se admiten consultas con imagen.
- Un solo idioma no documentado: no hay lista de idiomas soportados en la informacion disponible.
- Licencia OpenMDW-1.1 (con base Apache-2.0 segun `NOTICE`): revisar terminos antes de uso comercial.
- Riesgo de alucinacion no documentado; al ser un reranker, la salida es una puntuacion, pero las puntuaciones dependen del checkpoint de NVIDIA y de su entrenamiento no descrito.
- El autor indica que el modelo incluye una cabeza de score y una torre de vision; desactivar `--no-vision` reduce memoria pero pierde capacidad multimodal.

## Enlaces
- Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-bf16
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Repositorio pulsar: https://github.com/tylerwagler/pulsar
- Contenedor 4-bit: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
- Modelo instructivizado base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
