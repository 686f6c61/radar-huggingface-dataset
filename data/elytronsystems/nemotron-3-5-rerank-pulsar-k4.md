# ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4

## Resumen

Nemotron-3.5-Rerank-pulsar-k4 es un contenedor listo para servir del reranker multimodal Nemotron-3.5-Rerank-8B de NVIDIA, publicado por ElytronSystems para su motor de inferencia pulsar. Incorpora el tronco de texto cuantizado a EXL3 de 4,0 bits por peso (bpw) y mantiene la cabeza de puntuacion (score head), las normas y el modulo de vision en BF16 tal como los distribuye NVIDIA. El repositorio ocupa 10,5 GB en disco y los pesos de texto pesan unos 5,7 GB.

El modelo resuelve la segunda fase del pipeline de recuperacion (reranking): dado un conjunto de candidatos obtenidos por busqueda hibrida o vectorial, reordena documentos de texto, imagenes o combinaciones imagen-texto segun su relevancia respecto a una consulta textual. Es relevante porque permite ejecutar un reranker de 8,38 mil millones de parametros en GPU Turing (sm_75), un hardware que normalmente queda fuera del alcance de modelos de este tamano sin cuantizacion agresiva.

La ficha corresponde a una version beta de motor (pulsar v0.5.9-beta.3 o superior) y a una licencia OpenMDW-1.1. Su utilidad practica se demuestra en la propia model card: el reordenamiento de los 30 mejores resultados de una busqueda hibrida elevo el MRR de documentos de 0,80 a 0,93 en un conjunto de prueba de 22 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + torre de vision), base mistral3; tronco de texto en EXL3 4,0 bpw con cabeza de puntuacion en BF16 |
| Parametros totales | 8,38 mil millones (segun el autor; el recuento automatico de Hugging Face es 4.678.965.248 porque cuenta los bytes empaquetados de EXL3 como parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | hasta 16.384 tokens por par consulta-documento |
| Tipos de cuantizacion | EXL3 4,0 bpw en las lineales del decodificador (codigo `mul1`, calibracion con 250 x 2048 filas de exllamav3 1.6.4); BF16 en cabeza de puntuacion, embeddings, normas, torre de vision y proyector multimodal |
| Idiomas soportados | no disponible (los metadatos del Hub no declaran idiomas) |
| Licencia | OpenMDW-1.1 (con avisos adicionales: el modelo base Ministral-3-8B-Instruct-2512 es Apache-2.0) |
| Formato de pesos | safetensors empaquetados en contenedor propio de pulsar (libreria `pulsar`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un reranker derivado de nvidia/Nemotron-3.5-Rerank-8B-BF16, cuyo tronco procede de Ministral-3-8B-Instruct-2512. La arquitectura combina un decodificador de texto tipo transformer con una torre de vision y un proyector multimodal, mas una cabeza de puntuacion que produce un logit por par consulta-documento. Dicho logit se expone como `relevance_score` aplicando una sigmoide, o como puntuacion en bruto si se solicita `raw_scores: true`.

No es un modelo entrenado desde cero por ElytronSystems: la unica transformacion aplicada es la cuantizacion del tronco de texto. Los pesos EXL3 se generaron con exllamav3 1.6.4 usando 250 filas de calibracion de 2048 elementos con el libro de codigos `mul1`, y se reempaquetaron byte a byte en el contenedor de pulsar. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si NVIDIA aplico RLHF o DPO sobre el modelo original; todos esos datos corresponden al modelo base y no estan disponibles en esta ficha. El repositorio incluye un fichero `SHA256SUMS` que cubre todos los archivos.

## Capacidades

- Reranking de texto: puntua pares consulta-documento y devuelve los resultados ordenados de mayor a menor relevancia.
- Reranking multimodal: un documento puede ser una imagen (PNG o JPEG en base64 inline) o imagen acompanada de texto; la consulta es siempre textual.
- Servicio HTTP compatible con la forma de Cohere y Jina a traves de `POST /v1/rerank`, con parametros `top_n` y `raw_scores`.
- Gestion de hasta 16.384 tokens por par consulta-documento.
- Hasta 128 imagenes por peticion, una por documento.
- Modo sin vision (`--no-vision`) para omitir la torre y reducir huella de memoria.
- No es un modelo generativo: no produce texto, codigo ni razonamiento abierto; su salida es una puntuacion de relevancia.

## Casos de uso

- Reranking en pipelines RAG: tras una busqueda hibrida o vectorial, reordenar los 20-50 candidatos para seleccionar los fragmentos que se pasan al LLM generador. La ventana de 16.384 tokens por par permite incluir fragmentos largos sin trocearlos.
- Atencion al cliente sobre base de conocimiento: recuperar y ordenar articulos, politicas o manuales antes de que un modelo de chat redacte la respuesta, reduciendo respuestas basadas en documentos irrelevantes.
- Busqueda empresarial multimodal: indexar documentos que mezclan texto e imagenes (informes, fichas tecnicas, capturas) y reordenar resultados frente a consultas textuales.
- Verificacion de evidencia para analisis documental: dado un expediente y una afirmacion, puntuar que pasajes la respaldan mejor, con un score interpretable (sigmoide del logit).
- Filtrado de candidatos en sistemas de preguntas y respuestas sobre legislacion o documentacion tecnica: reordenar los resultados de recuperacion para priorizar las fuentes normativas correctas.
- Evaluacion y ajuste de umbrales en entornos de bajo presupuesto de GPU: al ser ejecutable en tarjetas Turing (por ejemplo Quadro RTX 5000), permite pruebas de calidad de recuperacion en estaciones de trabajo sin acceleradores de gama alta.
- Prototipado de agentes de busqueda: el endpoint `/v1/rerank` se integra directamente en orquestadores que ya hablan la API de Cohere o Jina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. El autor si publica mediciones internas de fidelidad de la cuantizacion y de calidad en recuperacion:

| Prueba | Referencia | Resultado |
|---|---|---|
| Texto, 17 pares consulta-documento de hasta 5.100 tokens | Mismos pesos EXL3 en f32 sobre CPU | Diferencia maxima de puntuacion 0,0029; orden sin cambios |
| Texto, mismo conjunto | Modelo BF16 original en f32 | Diferencia entre -0,006 y +0,032; orden sin cambios |
| Imagenes, 12 documentos (6 imagenes, solas y con texto) | Modelo original en f32 con el codigo de NVIDIA | Diferencia maxima en puntuacion bruta 0,022; orden sin cambios |
| Busqueda hibrida sobre documentos de la empresa (22 preguntas) | Sin reranking | MRR 0,80 frente a MRR 0,93 con reordenamiento de los 30 mejores resultados |

## Requisitos de hardware

- Peso en disco del repositorio: 10,5 GB; los pesos de texto cuantizados ocupan unos 5,7 GB. La cabeza de puntuacion, las normas, los embeddings, la torre de vision y el proyector permanecen en BF16 y requieren memoria extra proporcional a esos modulos.
- VRAM estimada: no disponible de forma exacta; los pesos de texto EXL3 de 4,0 bpw mas los modulos BF16 deben caber en memoria junto con la cache de contexto (hasta 16.384 tokens por par).
- GPU probadas por el autor: Quadro RTX 5000 (Turing, sm_75). La documentacion menciona compilacion para sm_86 (RTX A6000) y sm_120f (DGX Spark).
- Cabe en GPUs de consumo y profesionales de generaciones Turing, Ampere, Ada y Blackwell, siempre que la memoria total sea suficiente para los pesos mas el contexto.
- Despliegue: exclusivamente mediante el motor pulsar (v0.5.9-beta.3 o superior, que rechaza el contenedor en versiones anteriores). Se compila con `make pulsar-server CUDA_ARCH=<arch>` y se sirve con `pulsar-server -m <ruta> --host 0.0.0.0 --port 8400`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, dado que los pesos usan EXL3 empaquetado en el contenedor de pulsar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-pulsar-k4 (este) | 8,38B (tronco EXL3 4,0 bpw) | 16.384 tokens por par | Si (imagen y texto) | OpenMDW-1.1 | pulsar (exclusivo) | Contenedor cuantizado; fidelidad medida frente al original |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8,38B | 16.384 tokens por par (segun la model card del contenedor) | Si | OpenMDW-1.1 | Segun el ecosistema de NVIDIA | Pesos BF16 sin cuantizar; requiere mas memoria |
| Ministral-3-8B-Instruct-2512-BF16 | 8B (no es reranker) | No disponible en esta ficha | Si | Apache-2.0 | Varios | Es el modelo base generativo; no expone cabeza de reranking |
| Otros rerankers de la misma categoria (modelos de 0,5B a 8B) | Variable | Variable | Mayoritariamente solo texto | Variable | Varios | No disponibles datos concretos en la informacion proporcionada |

La ventaja diferencial del contenedor es el empaquetado EXL3 y la compatibilidad con pulsar, que reduce la huella de memoria manteniendo el orden de resultados del modelo original en las pruebas del autor. La desventaja es la dependencia de un motor en estado beta y la ausencia de benchmarks publicos comparables con rerankers de terceros.

## Limitaciones y advertencias

- Calibracion de umbrales: las puntuaciones de la sigmoide salen bajas (0,06-0,17 para pasajes relevantes y aproximadamente 0,02 para los no relacionados). Un umbral importado de otro reranker, por ejemplo 0,1, descarta la mayoria de los resultados buenos. Hay que recalibrar con `raw_scores: true`.
- Requiere pulsar v0.5.9-beta.3 o posterior; las versiones previas rechazan el contenedor. Es un motor en beta y el soporte de despliegue fuera de pulsar no esta documentado.
- La cuantizacion EXL3 introduce desviaciones acotadas pero no nulas: hasta 0,032 en texto y 0,022 en imagenes frente al modelo BF16 en f32, sin cambios en el orden observado.
- La evaluacion de calidad en recuperacion se hizo con solo 22 preguntas sobre documentos internos del autor: es un conjunto pequeno y no es generalizable sin una evaluacion propia.
- La consulta es obligatoriamente textual; no se puede reordenar imagenes contra una consulta compuesta solo por imagen.
- Limite de 128 imagenes por peticion y formato PNG o JPEG en base64 inline.
- El recuento automatico de parametros del Hub (4,678 mil millones) no coincide con el real (8,38B) porque cuenta los bytes empaquetados de EXL3 como parametros: hay que tenerlo en cuenta en herramientas de inventario o dimensionamiento.
- Licencia OpenMDW-1.1 con avisos adicionales (`NOTICE`, `THIRD_PARTY_NOTICES.md`); el modelo base Ministral-3-8B-Instruct-2512 es Apache-2.0. Hay que revisar ambas antes de un uso comercial en produccion.
- Sesgos e idiomas: los metadatos del Hub no declaran idiomas soportados y no hay documentacion sobre sesgos en la informacion disponible.
- Riesgo de alucinacion: al no ser un modelo generativo, no produce texto; el riesgo se limita a ordenaciones erroneas en casos limite, no a fabricacion de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Modelo generativo subyacente: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
