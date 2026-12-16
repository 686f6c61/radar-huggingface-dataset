# AImused/r-de492cdbb7f82ac79bf4

## Resumen

d3-lite (Decision 3.0) es un modelo de lenguaje de aproximadamente 853 millones de parametros, publicado por el usuario AImused en Hugging Face bajo el identificador `AImused/r-de492cdbb7f82ac79bf4`. Segun su model card, se trata de pesos de lenguaje modificados orientados a tareas de decision ("decision tasks") y forma parte del proyecto vLLM Semantic Router Team (Copyright 2026). El modelo esta construido sobre la base de Qwen/Qwen3.5-0.8B, con licencia Apache-2.0, y deriva de una cadena de modelos intermedios del usuario joamCriff123 (zils-lite-l1125a y zils-lite-l1123q), que a su vez proceden de modelos upstream como newsbang/adjudex-0.8b-v7, malkolm777/zils-lite-l22-correct-attn y joamCriff123/zils-lite-l1121a.

Con un tamano de repositorio de 1,7 GB y pesos en formato safetensors, el modelo se posiciona en la categoria de modelos pequenos (sub-1B) aptos para inferencia en hardware modesto. Su relevancia actual radica en su proposito especifico: servir como componente de enrutamiento semantico o toma de decisiones dentro de pipelines de vLLM, un caso de uso donde los modelos pequenos y rapidos son preferibles a modelos generalistas de gran tamano.

La informacion disponible es limitada: no se publican detalles sobre arquitectura interna, datos de entrenamiento, idiomas soportados ni benchmarks, por lo que esta ficha refleja unicamente lo que puede verificarse en los metadatos del Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base declarada: Qwen/Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 (aproximadamente 853 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo, mas alla de indicar que esta construido sobre Qwen/Qwen3.5-0.8B. Al tratarse de una base Qwen de la generacion 3.5, es razonable esperar una arquitectura transformer decoder-only, pero este dato no aparece confirmado en la informacion proporcionada, por lo que no puede afirmarse con rigor.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o SFT. La model card unicamente indica que son "pesos de lenguaje modificados para tareas de decision" derivados de una cadena de modelos intermedios (zils-lite-l1125a, zils-lite-l1123q) y de modelos upstream (adjudex-0.8b-v7, zils-lite-l22-correct-attn, zils-lite-l1121a). No se especifica que innovacion tecnica concreta introduce respecto a sus predecesores.

## Capacidades

- Generacion de texto: capacidad heredada de la base Qwen3.5-0.8B, aunque no se detalla en la model card.
- Tareas de decision: proposito declarado del modelo ("decision tasks"), presumiblemente clasificacion o enrutamiento semantico en el contexto del vLLM Semantic Router Team.
- Razonamiento, codigo y matematicas: no disponible; no se documentan capacidades especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Enrutamiento semantico en vLLM: el modelo puede emplearse como clasificador de intencion o selector de ruta dentro de un router de peticiones LLM, dado su origen en el proyecto vLLM Semantic Router Team y su tamano reducido (853 M de parametros), que permite evaluarlo por peticion con baja latencia.
- Clasificacion de consultas en pipelines RAG: para decidir si una consulta requiere recuperacion documental, respuesta directa o derivacion a otro modelo, aprovechando su orientacion a "decision tasks".
- Filtrado previo de peticiones: como primera etapa de un sistema multi-modelo que decida que consultas van a un modelo grande y cuales a uno pequeno, reduciendo coste computacional.
- Moderacion o triaje de contenido: si el modelo ha sido ajustado para tareas de decision binaria o multietiqueta, podria usarse para prefiltrar solicitudes antes de procesarlas con modelos mayores. Esta aplicacion es hipotetica, ya que la model card no detalla las tareas de decision concretas.
- Evaluacion comparativa de modelos derivados: util como referencia para investigadores que estudien cadenas de modelos derivados (model lineage) y su efecto en tareas de decision, dado que la model card documenta explicitamente la genealogia.
- Despliegue en entornos con recursos limitados: con 853 M de parametros y pesos safetensors de 1,7 GB, puede ejecutarse en GPU de consumo o incluso CPU, lo que lo hace adecuado para prototipos y entornos edge donde no cabe un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en precision nativa (fp16/bf16, segun el tamano del repo de 1,7 GB); en cuantizacion de 8 bits rondaria 0,9 GB y en 4 bits aproximadamente 0,5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva; por ejemplo, RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 o H100 (estas dos ultimas sobredimensionadas para este tamano).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: vLLM (coherente con el origen del modelo), llama.cpp, Ollama o TGI, siempre que exista soporte para la arquitectura base Qwen3.5; no se documentan conversiones GGUF oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| d3-lite (Decision 3.0) | ~853 M | no disponible | Apache-2.0 | Hugging Face (AImused/r-de492cdbb7f82ac79bf4) |
| Qwen/Qwen3.5-0.8B (base declarada) | ~0,8 B | no disponible en esta ficha | Apache-2.0 (segun model card) | Hugging Face |
| newsbang/adjudex-0.8b-v7 (upstream) | ~0,8 B | no disponible | Apache-2.0 (segun model card) | Hugging Face |
| joamCriff123/zils-lite-l1125a (derivado intermedio) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la genealogia declarada en la model card; no hay datos de rendimiento que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 853 M ajustado para decisiones, su uso como generador abierto de texto libre no esta respaldado por datos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el campo de idiomas del Hub esta vacio.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; sin embargo, al derivar de varios modelos upstream, conviene verificar que todas las licencias de la cadena sean compatibles (la model card declara Apache-2.0 para los upstream citados).
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no cuenta con pipeline declarado en el Hub y su model card es minima; no se recomienda su uso en produccion sin evaluacion propia. El identificador del repositorio (`r-de492cdbb7f82ac79bf4`) sugiere un nombre generado automaticamente, lo que anade incertidumbre sobre su mantenimiento.
- Fecha de creacion declarada: 2026-12-16, lo que debe tenerse en cuenta al verificar la vigencia de los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/AImused/r-de492cdbb7f82ac79bf4
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Derivado intermedio: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Derivado intermedio: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Upstream: https://huggingface.co/newsbang/adjudex-0.8b-v7
- Upstream: https://huggingface.co/malkolm777/zils-lite-l22-correct-attn
- Upstream: https://huggingface.co/joamCriff123/zils-lite-l1121a
