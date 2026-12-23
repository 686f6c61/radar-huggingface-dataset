# mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF

## Resumen

Nanbeige4.3-3B-SCA-heresy-GGUF es la version cuantizada en formato GGUF del modelo MuXodious/Nanbeige4.3-3B-SCA-heresy, una variante "abliterated" (sin censura) del modelo base Nanbeige 4.3 de 3B parametros. La cuantizacion la realiza mradermacher, un publicador habitual de versiones GGUF para llama.cpp y Ollama, y ofrece 12 variantes de cuantizacion que van desde Q2_K (1,9 GB) hasta f16 (8,4 GB).

El modelo cuenta con 4.169.800.704 parametros segun los metadatos del Hub (cerca de 4,2B, pese al "3B" del nombre) y esta orientado a casos de uso conversacionales y de agentes, con soporte para ingles y chino. Su relevancia radica en que permite ejecutar un modelo de ~4B en hardware de consumo mediante cuantizacion agresiva, manteniendo el comportamiento "uncensored/abliterated" que busca un subconjunto de la comunidad para tareas sin filtros de contenido.

La informacion disponible sobre arquitectura, entrenamiento, contexto y benchmarks es muy limitada: la model card del cuantizador solo documenta el proceso de cuantizacion, no las caracteristicas tecnicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como llm/transformers, sin detalle de capas) |
| Parametros totales | 4.169.800.704 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (tambien disponibles quants ponderados/imatrix en repo i1) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en transformers/safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Nanbeige 4.3: la model card del repositorio cuantizado no describe numero de capas, mecanismo de atencion, dimensiones de embedding ni si emplea tecnicas como GQA o atencion lineal. Los tags indican que es un modelo de tipo transformer para generacion de texto conversacional ("llm", "conversational").

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO o proceso de destilacion. El sufijo "heresy" y los tags "uncensored", "decensored" y "abliterated" indican que el modelo base ha sido modificado mediante tecnicas de abliteration (eliminacion de la direccion de rechazo en los pesos) para reducir los filtros de contenido, pero no se documenta la metodologia concreta ni el impacto en capacidades. El cuantizador mradermacher solo aplica cuantizacion estatica sobre el modelo ya modificado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Orientado a casos de uso de agentes (tag "agent").
- Comportamiento "uncensored/abliterated": menor rechazo ante peticiones sensibles o controvertidas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible.
- Capacidades de vision, audio o multimodal: no disponible.
- Capacidades de codigo y matematicas: no disponible explicitamente.

## Casos de uso

- Ejecucion local en portatiles y equipos de consumo: con cuantizaciones Q4_K_M (2,7 GB) o Q4_K_S (2,6 GB) el modelo cabe en GPUs de 4-6 GB de VRAM o incluso en CPU con llama.cpp, permitiendo un asistente conversacional offline.
- Prototipado rapido de agentes: el tag "agent" sugiere uso en pipelines de agentes; su tamano reducido permite iterar rapido en entornos de desarrollo sin coste de API.
- Aplicaciones multilingues ingles-chino: util para traduccion, atencion al cliente o generacion de contenido en ambos idiomas.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin filtros de rechazo y medir el efecto de la abliteration en calidad y sesgos.
- Generacion de contenido creativo sin restricciones editoriales: escritura de ficcion o guiones donde los filtros estandar resultan demasiado restrictivos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local (Ollama, llama.cpp), los datos no salen del dispositivo, adecuado para procesar informacion sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,5 GB; Q4_K_M ~3,5 GB; Q8_0 ~5 GB; f16 ~9 GB (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 6 GB o mas para cuantizaciones Q4/Q5; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para mayor velocidad y contexto; A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 6 GB o mas; las cuantizaciones Q2/Q3 pueden caber en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-SCA-heresy-GGUF | ~4,2B | no disponible | apache-2.0 | GGUF | Variante abliterated, en/zh |
| Modelo base Nanbeige4.3-3B-SCA-heresy | ~4,2B | no disponible | apache-2.0 | safetensors | Sin cuantizar, mismo comportamiento |
| Quants imatrix (mradermacher/Nanbeige4.3-3B-SCA-heresy-i1-GGUF) | ~4,2B | no disponible | apache-2.0 | GGUF | Misma base, cuantizacion ponderada de mayor calidad |

No se dispone de datos de rendimiento para comparar contra alternativas de la misma categoria (otros modelos de ~3-4B como Qwen, Phi o Llama de tamano similar) porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades de razonamiento, seguir instrucciones y coherencia; no hay evaluaciones que cuantifiquen este impacto.
- Al eliminar filtros de rechazo, el modelo puede generar contenido inapropiado, ofensivo o peligroso; no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion no evaluado; al ser un modelo de ~4B, es esperable una tasa mayor que en modelos grandes.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones largas.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- La model card no documenta el proceso de cuantizacion mas alla de la lista de ficheros; no hay garantias de reproducibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/Nanbeige4.3-3B-SCA-heresy
- Quants imatrix (i1): https://huggingface.co/mradermacher/Nanbeige4.3-3B-SCA-heresy-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nanbeige4.3-3B-SCA-heresy-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
