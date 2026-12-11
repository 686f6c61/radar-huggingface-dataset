# mradermacher/ZAYA1.5-8B-Diffusion-abliterated-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-abliterated-GGUF es la version cuantizada en formato GGUF del modelo luvette/ZAYA1.5-8B-Diffusion-abliterated, publicada por mradermacher. Se trata de una variante "abliterated" (con las capas de rechazo suprimidas) de un modelo conversacional de aproximadamente 8.840 millones de parametros, etiquetado por el autor como basado en arquitectura de mezcla de expertos (MoE) y con un componente de difusion, aunque la model card no detalla la arquitectura interna. La licencia declarada es Apache 2.0 y el idioma soportado es unicamente el ingles.

El interes de esta ficha reside en que ofrece el modelo en cuantizaciones estaticas listas para usar con llama.cpp y herramientas compatibles, lo que reduce drasticamente los requisitos de VRAM frente a los pesos originales en precision completa. El repositorio ocupa 80,7 GB en total porque incluye todas las variantes de cuantizacion, pero cada archivo individual va desde 3,7 GB (Q2_K) hasta 17,9 GB (f16).

Es relevante para desarrolladores que quieran evaluar rapidamente un modelo sin censura en hardware de consumo, aunque conviene advertir que no hay datos publicados de benchmarks ni una descripcion tecnica detallada del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como mixture-of-experts y diffusion en los tags) |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q5_K_S, Q6_K, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, endpoints_compatible) |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna del modelo base luvette/ZAYA1.5-8B-Diffusion-abliterated. Los tags indican "mixture-of-experts" y "diffusion", pero no se especifica el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo exacto de difusion empleado. Tampoco se documentan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si hubo fases de RLHF o DPO.

El proceso de "abliteration" consiste en la supresion de las direcciones de activacion asociadas al rechazo, lo que produce un modelo "uncensored" que responde a practicamente cualquier peticion. El cuantizador mradermacher ha generado cuantizaciones estaticas (no ponderadas ni con imatrix, segun indica la propia model card) a partir de los pesos originales, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo "uncensored": el proceso de abliteration elimina los rechazos, por lo que el modelo responde a peticiones que otros modelos declinarian.
- Soporte de conversaciones multi-turno (tag "conversational").
- Posible componente de difusion segun los tags, aunque su funcionamiento concreto no esta documentado.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion de modelos sin censura en local: util para investigadores que estudian el comportamiento de modelos abliterated y comparan respuestas antes y despues de la supresion de rechazos, usando las cuantizaciones Q4_K_S o Q5_K_S en una GPU de consumo.
- Prototipado rapido de chatbots conversacionales en ingles: la cuantizacion Q4_K_S (5,4 GB) permite desplegar el modelo en una RTX 3060 o superior mediante llama.cpp u Ollama para pruebas de concepto.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido adulto donde los filtros de seguridad de modelos convencionales resultan limitativos, siempre que el usuario asuma la responsabilidad legal del contenido generado.
- Investigacion sobre sesgos y seguridad: analisis de como la abliteration afecta a la calidad, coherencia y seguridad de las respuestas, comparando las distintas cuantizaciones para medir la degradacion por compresion.
- Despliegue en entornos con recursos limitados: la variante Q2_K (3,7 GB) permite ejecutar el modelo en equipos con 8 GB de RAM o VRAM, util para demos offline o entornos embebidos.
- Fine-tuning experimental sobre el modelo cuantizado: aunque el GGUF no es ideal para entrenamiento, sirve como referencia para comparar con el modelo base en tareas de evaluacion especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,7 GB; Q3_K_S ~4,3 GB; Q3_K_M ~4,7 GB; Q3_K_L ~5,0 GB; Q4_K_S ~5,4 GB; Q5_K_S ~6,4 GB; Q6_K ~7,5 GB; f16 ~17,9 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para las cuantizaciones medias y altas; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q6_K) o incluso GPUs de 8 GB con Q3_K_S o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere uso via API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-abliterated-GGUF | 8,84 B | no disponible | Apache 2.0 | GGUF | Unico idioma: ingles; sin benchmarks |
| Modelo base luvette/ZAYA1.5-8B-Diffusion-abliterated | 8,84 B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Alternativas abliterated de ~8B (genericas) | ~8 B | variable | variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser "abliterated" y "uncensored", puede generar contenido ofensivo, ilegal o danino sin filtros; no es apto para produccion orientada al publico general sin moderacion externa.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que permitan estimar su fiabilidad factual.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable segun la propia model card (Q3_K_M marcada como "lower quality").
- No se dispone de informacion sobre la longitud de contexto real, lo que impide planificar casos de uso con documentos largos.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura conlleva riesgos legales y reputacionales que el desarrollador debe evaluar.
- No hay garantias de mantenimiento ni soporte por parte del cuantizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-abliterated-GGUF
- Modelo base: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ZAYA1.5-8B-Diffusion-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
