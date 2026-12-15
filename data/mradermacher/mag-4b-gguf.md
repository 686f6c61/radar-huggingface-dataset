# mradermacher/MAG-4B-GGUF

## Resumen

MAG-4B-GGUF es la version cuantizada en formato GGUF del modelo DeepLethe/MAG-4B, publicada por el usuario mradermacher. Se trata de un modelo de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) orientado especificamente a tareas de recuperacion de evidencia, RAG (retrieval-augmented generation) y razonamiento multi-hop, con capacidad declarada de actuar como reranker mediante interaccion tardia (late-interaction) y como agente. El modelo base esta entrenado sobre los conjuntos de datos musique, hotpotqa y 2wikimultihopqa, lo que lo vincula directamente a tareas de question answering sobre multiples saltos de razonamiento.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB) que permiten desplegar un modelo especializado en recuperacion y reranking en hardware de consumo, algo poco habitual en modelos de esta categoria. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales. El modelo esta etiquetado unicamente para ingles, lo que limita su aplicabilidad directa en entornos en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base DeepLethe/MAG-4B: no se especifica si es un transformer denso, MoE, hibrido u otra variante, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Los metadatos de la model card citan etiquetas como "retrieval", "rag", "multi-hop", "evidence-retrieval", "agent", "reranker" y "late-interaction", lo que sugiere que el modelo ha sido disenado o ajustado para producir representaciones utiles en tareas de recuperacion y puntuacion de evidencia, posiblemente con cabeceras o mecanismos de interaccion tardia entre consulta y documento.

El entrenamiento o ajuste se asocia a los datasets musique, hotpotqa y 2wikimultihopqa, todos ellos benchmarks de question answering multi-hop en ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras variantes de alineacion. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Recuperacion de evidencia (evidence retrieval) en contextos de RAG.
- Razonamiento multi-hop sobre documentos, orientado a preguntas que requieren encadenar informacion de varias fuentes.
- Funcion de reranker mediante interaccion tardia (late-interaction) entre consulta y pasajes.
- Soporte declarado para uso como agente (tag "agent").
- Capacidad conversacional segun los tags del Hub ("conversational").
- Procesamiento en ingles unicamente.
- La presencia de ficheros mmproj (multi-modal supplement) sugiere soporte multimodal en el modelo base, aunque no se detalla que modalidades cubre.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- RAG empresarial en ingles: el modelo puede integrarse como componente de recuperacion o reranking en pipelines RAG, puntuando pasajes candidatos mediante interaccion tardia antes de pasarlos a un LLM generador. Su tamano de 4,3B y las cuantizaciones Q4_K_M (2,9 GB) permiten desplegarlo en una unica GPU de consumo.
- Question answering multi-hop: para consultas que requieren combinar informacion de varios documentos (por ejemplo, comparar datos de dos entidades), el modelo esta ajustado sobre HotpotQA y 2WikiMultiHopQA, lo que lo hace adecuado para tareas de razonamiento encadenado sobre corpus documentales.
- Reranking de resultados de busqueda: en un motor de busqueda interno, el modelo puede reordenar los top-k documentos recuperados por un retriever denso o BM25, mejorando la precision antes de la generacion de respuesta.
- Agentes de investigacion documental: el tag "agent" indica que el modelo puede emplearse como subcomponente de un agente que decide que evidencia recuperar en cada paso, aunque la documentacion disponible no detalla el protocolo de actuacion.
- Evaluacion de evidencia en pipelines de verificacion: el modelo puede puntuar si un pasaje respalda una afirmacion, util en sistemas de fact-checking en ingles.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en portatiles o GPUs con 4 GB de VRAM, aunque con perdida de calidad; Q4_K_M (2,9 GB) es la opcion recomendada por el cuantizador para un equilibrio calidad/velocidad.
- Prototipado rapido con llama.cpp u Ollama: al estar en GGUF, el modelo puede cargarse en herramientas de inferencia local sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,5 GB; Q3_K_L ~2,7 GB; IQ4_XS ~2,7 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,9 GB; Q5_K_S ~3,2 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. A estas cifras hay que sumar el overhead de contexto KV y el fichero mmproj (0,5-0,8 GB) si se usa la parte multimodal.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores en cualquiera de las cuantizaciones; en GPUs de datacenter (A100, H100) sobra capacidad.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q2_K a Q4_K_M; para Q8_0 se recomienda al menos 6 GB y para f16 al menos 10 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) al estar en GGUF; el modelo base DeepLethe/MAG-4B puede cargarse con transformers. No se documenta compatibilidad con vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~4B en GGUF, pero sin datos de benchmarks la comparacion seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MAG-4B-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF | Especializado en retrieval, RAG y multi-hop; solo ingles |
| Modelos comparables de ~4B | no disponible | no disponible | no disponible | no disponible | No se proporcionan alternativas en la informacion disponible |

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles; su uso en castellano no esta soportado ni evaluado.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con documentos largos sin pruebas previas.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de retrieval o multi-hop no puede verificarse con datos objetivos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el cuantizador recomienda Q4_K_M o superiores.
- El modelo base es DeepLethe/MAG-4B, un modelo de autor independiente sin documentacion extensa disponible en la informacion proporcionada; el riesgo de comportamiento impredecible en produccion es mayor que con modelos de laboratorios consolidados.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la model card del modelo base por si hubiera condiciones adicionales no reflejadas en esta ficha.
- La presencia de ficheros mmproj sugiere capacidades multimodales, pero no se detalla su alcance ni calidad; no asumir soporte de vision sin validacion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MAG-4B-GGUF
- Modelo base: https://huggingface.co/DeepLethe/MAG-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MAG-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
