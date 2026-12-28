# Malte-Code/qwen3-reranker-recipe

## Resumen
Malte-Code/qwen3-reranker-recipe es una receta de despliegue para ai-stack que permite servir el modelo Qwen/Qwen3-Reranker-0.6B mediante vLLM. El repositorio no contiene pesos: solo aloja los ficheros de configuracion de la receta (version 1.0.0, etiquetada como recomendada) que automatizan la instalacion y el arranque del reranker, con instrucciones para su ejecucion en vLLM mediante `recipe.sh` y `serve.sh`.

El modelo subyacente, Qwen/Qwen3-Reranker-0.6B, es un reranker cross-encoder de 0.6B de parametros de Qwen, pensado para ordenar resultados de busqueda por relevancia junto a un modelo generador de mayor tamano. Segun la model card, la receta maneja consulta mas documento de hasta 2048 tokens y opera con aproximadamente 3 GiB de memoria en inferencia.

La relevancia de esta ficha es operativa: documenta una receta reproducible con fijacion de revision y checksums SHA-256, condiciones de hardware homologadas y mediciones de rendimiento reales en DGX Spark, lo que permite evaluar el coste de anadir un reranker a un pipeline RAG o de busqueda semantica.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3-Reranker-0.6B) |
| Parametros totales | 0.6B (segun nombre del modelo base; dato no detallado en la ficha) |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | hasta 2048 tokens (consulta + documento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (licencia de los pesos de Qwen/Qwen3-Reranker-0.6B; la receta en si no declara licencia propia en la informacion disponible) |
| Formato de pesos | no disponible (el repositorio no incluye pesos; ai-stack obtiene los pesos de origen) |

Especificaciones de la receta:

| Parametro | Valor |
|---|---|
| Nombre de receta | qwen3-reranker |
| Version | 1.0.0 (recomendada) |
| Motor de inferencia | vLLM (imagen `vllm-openai-local:v0.30.0-validated-20260926`, plan de build `openai-v0.30`) |
| Revision fijada de pesos | `e61197ed45024b0ed8a2d74b80b4d909f1255473` |
| ai-stack minimo | 0.2.0 o superior |
| Plataforma | aarch64, GB10, 1 nodo |
| Memoria del sistema (MemTotal) | al menos 115 GiB |
| Disco requerido | 35 GiB |
| Login requerido | no |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base Qwen3-Reranker-0.6B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo unico constatable es que se trata de un modelo reranker de 0.6B de parametros de la familia Qwen3, y que la receta lo sirve con vLLM exponiendo una API compatible con OpenAI.

La aportacion tecnica de esta pieza no esta en el modelo sino en el empaquetado: una receta de ai-stack que fija la revision exacta de los pesos, verificable mediante checksums SHA-256 de los ficheros `recipe.toml` (`51f524c8a2c7570d71e6f93743ef7348d6aec40ad2ca65ce0fa197e190e039c6`) y `config.toml` (`7296a043f4953342172e096281eedbd7062e3afa38c8bec0f71750d2bcaba99c`), y que permite instalar y arrancar el modelo en dos pasos separados (`install` no inicia nada; `serve.sh` lanza el servicio).

## Capacidades
- Reordenacion (reranking) de documentos por relevancia respecto a una consulta, con pares consulta-documento de hasta 2048 tokens.
- Integracion como segunda etapa en pipelines de recuperacion, a continuacion de un recuperador inicial, junto a un modelo generador de mayor tamano.
- Servicio via vLLM con API compatible con OpenAI, lo que facilita su uso desde clientes existentes.
- Procesamiento en paralelo: soporta al menos 8 peticiones concurrentes con buen rendimiento segun las mediciones.
- No constan capacidades de generacion libre, tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Reranking en un pipeline RAG: tras recuperar los N candidatos con un buscador vectorial o BM25, se envian al reranker para reordenarlos por relevancia real antes de pasarlos al LLM generador, reduciendo contexto irrelevante y coste de generacion.
- Busqueda documental interna: ordenar resultados de consultas en repositorios corporativos de hasta 2048 tokens por documento, con latencia de decenas de milisegundos (0.034 s por peticion en las condiciones medidas).
- Soporte a motores de busqueda: usar el reranker como etapa de refino de los resultados de un motor clasico para mejorar la prensa en la primera pagina sin cambiar la infraestructura de recuperacion.
- Filtrado de datos de entrenamiento o evaluacion: puntuar pares consulta-pasaje para priorizar ejemplos de mayor calidad en conjuntos de datos de dominio especifico.
- Sistemas de preguntas y respuestas sobre base de conocimiento: seleccionar los pasajes mas relevantes entre diez o mas candidatos antes de contestar, escenario concreto en el que se midio el modelo (una peticion ordena 10 documentos, unos 1870 tokens en total).
- Despliegue en arquitecturas Arm con GPU GB10: la receta esta validada en DGX Spark (GB10, 128 GB), por lo que "es la opcion documentada para entornos Arm con memoria unificada.
- Reproducibilidad de entornos de evaluacion: gracias a la revision fijada y los checksums, se puede auditar que version exacta de pesos y configuracion produce unos resultados de ranking determinados.

## Benchmarks y rendimiento
Mediciones proporcionadas por el autor de la receta (2026-12-27, DGX Spark GB10 con 128 GB, configuracion exacta de la receta):

| Metrica | Valor |
|---|---|
| Segundos por peticion | 0.034 |
| Peticiones por segundo, 8 en paralelo | 41.2 |

Condiciones: una peticion ordena 10 documentos, unos 1870 tokens en total; mediana de 30 peticiones individuales y despues 160 peticiones a 8 en paralelo; con un modelo generador cargado pero mayormente inactivo.

No se han publicado resultados de benchmarks de calidad (MMLU, BEIR u otros) en la informacion disponible.

## Requisitos de hardware
- Memoria en inferencia: aproximadamente 3 GiB para el modelo segun la model card.
- Memoria del sistema exigida por la receta: MemTotal de al menos 115 GiB.
- Disco: 35 GiB.
- Plataforma validada: aarch64, GB10 (DGX Spark con 128 GB), 1 nodo.
- GPU recomendadas: no se indican otras GPU en la informacion disponible; las mediciones se realizaron en GB10.
- Cabe en GPU de consumo: no disponible (no hay datos de validacion en RTX 4090 u otras).
- Despliegue: vLLM mediante ai-stack; no se documentan aqui opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: 0.034 s por peticion (10 documentos, ~1870 tokens) y 41.2 peticiones/s con 8 en paralelo en GB10.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos (por ejemplo, otros rerankers de la misma familia o tamano) que permitan una comparacion rigurosa.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no aplica directamente por ser un modelo de reranking, pero la puntuacion puede no correlacionarse con relevancia real fuera del dominio de entrenamiento; no hay benchmarks de calidad publicados en esta ficha.
- Limite de contexto: cada par consulta mas documento no puede exceder los 2048 tokens; documentos mas largos requeriran troceado.
- Idiomas: no se especifican los idiomas soportados por el modelo base.
- Licencia: los pesos son apache-2.0, lo que permite uso comercial con atribucion y cumplimiento de la licencia; la receta en si no declara licencia propia en la informacion disponible. La model card indica que se aplica la licencia de los pesos.
- El repositorio no contiene pesos y ai-stack no ejecuta nada del propio repositorio; la receta descarga los pesos de Qwen en la revision fijada.
- Los requisitos de la receta son exigentes: 115 GiB de memoria del sistema, 35 GiB de disco y arquitectura aarch64/GB10, por lo que no es directamente portable a cualquier maquina.
- Las mediciones de rendimiento corresponden a un unico entorno y configuracion; no hay datos de latencia en otros hardware.

## Enlaces
- Repositorio de la receta: https://huggingface.co/Malte-Code/qwen3-reranker-recipe
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Motor de inferencia vLLM: https://github.com/vllm-project/vllm
