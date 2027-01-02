# hanzoai/zen-reranker-8B-GGUF

## Resumen

Zen Reranker 8B GGUF es un modelo de reranking basado en cross-encoder, publicado en formato GGUF y distribuido por Hanzo AI como edicion empresarial derivada del modelo canonico `zenlm/zen-reranker-8B-GGUF`. Lo desarrollan conjuntamente Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una entidad sin animo de lucro 501(c)(3), dentro de la familia Zen LM. Resuelve el problema de la puntuacion de relevancia de alta precision en pipelines de recuperacion y RAG: dado un par consulta-documento, devuelve una puntuacion que permite reordenar los resultados recuperados antes de pasarlos al generador.

El modelo cuenta con 8.188.548.096 parametros en pesos completos (aproximadamente 8,19 mil millones) y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las condiciones de la propia licencia. El repositorio ocupa 5,0 GB y se etiqueta con los idiomas ingles y chino. Su relevancia actual radica en que ofrece un reranker de 8B en un formato cuantizado y portable (GGUF), compatible con despliegues locales y con la plataforma Hanzo Cloud (`api.hanzo.ai` y `hanzo-engine`), lo que facilita integrarlo en arquitecturas RAG sin depender de servicios propietarios.

No se ha publicado informacion detallada sobre la arquitectura interna, la longitud de contexto o los datos de entrenamiento en la model card disponible; los datos que figuran a continuacion se limitan a los metadatos del Hub y al contenido de dicha card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `qwen3` en los tags del Hub; no se detalla en la model card) |
| Parametros totales | 8.188.548.096 (aproximadamente 8,19 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en formato GGUF; no se enumeran niveles concretos) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo como un cross-encoder de reranking para puntuacion de recuperacion de alta precision en pipelines RAG. El pipeline declarado en el Hub es `text-classification`, coherente con un cross-encoder que puntua pares consulta-documento y devuelve una puntuacion de relevancia. Entre los tags del Hub aparece `qwen3`, lo que sugiere que la arquitectura subyacente deriva de la familia Qwen 3, aunque la documentacion disponible no detalla el tipo de transformer, la atencion empleada ni la configuracion de capas.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. El modelo se presenta como un finetune (`base_model_relation: finetune`) del modelo canonico `zenlm/zen-reranker-8B-GGUF`, y esta distribucion de Hanzo AI se describe como una edicion empresarial y agentica derivada de ese master canonico para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder para puntuacion de relevancia.
- Clasificacion de texto (`pipeline_tag: text-classification`) orientada a scoring de recuperacion.
- Integracion en pipelines RAG para reordenar candidatos recuperados antes de la generacion.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`) y con la herramienta `hanzo-engine` para servir el modelo.
- Capacidad conversacional segun los tags del Hub (`conversational`), aunque no se documenta su uso en ese modo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reranking en pipelines RAG empresariales: el modelo puntua pares consulta-documento recuperados por un retriever vectorial o hibrido y reordena los candidatos para que el LLM generador reciba los fragmentos mas relevantes, reduciendo ruido en la respuesta.
- Busqueda documental interna: en un buscador sobre corpus corporativos en ingles o chino, el cross-encoder actua como segunda etapa tras la recuperacion inicial para mejorar la precision de los primeros resultados.
- Atencion al cliente con base de conocimiento: se usa para seleccionar los articulos o pasajes mas relevantes ante la consulta de un usuario antes de que el sistema generativo componga la respuesta.
- Evaluacion y filtrado de sintesis de datos: el reranker permite puntuar pares generados durante la creacion de datasets de entrenamiento o evaluacion, descartando candidatos de baja relevancia.
- Servicio local o en borde mediante GGUF: al distribuirse en formato GGUF, puede desplegarse con herramientas compatibles en infraestructura propia sin exponer datos a terceros, algo relevante en entornos con requisitos de privacidad.
- Integracion en Hanzo Cloud y `hanzo-engine`: el modelo esta pensado para servirse con `hanzo-engine serve -m hanzoai/zen-reranker-8B-GGUF`, por lo que encaja en despliegues ya construidos sobre la plataforma de Hanzo AI.
- Recuperacion bilingue ingles-chino: al declarar soporte para ambos idiomas, es adecuado para sistemas de busqueda o RAG que operan sobre corpus mixtos en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 8,19 mil millones de parametros en GGUF requiere del orden de 5 GB en cuantizacion de 4 bits y en torno a 8-9 GB en cuantizacion de 8 bits, mas la memoria de contexto y overhead del runtime; el repositorio publicado ocupa 5,0 GB.
- GPU recomendadas: no disponible en la documentacion. Por tamano, el modelo cabe en GPUs de consumo con 8-12 GB de VRAM en cuantizaciones bajas y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM en cuantizacion de 4 bits, aunque no hay confirmacion oficial de niveles de cuantizacion ni de requisitos minimos.
- Opciones de despliegue: `hanzo-engine serve` (segun la model card), runtimes compatibles con GGUF como llama.cpp u Ollama, y servidores de inferencia que soporten GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio modelo base canonico `zenlm/zen-reranker-8B-GGUF` es la alternativa directa mas cercana, del que esta distribucion es un finetune.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-reranker-8B-GGUF | 8,19 mil millones | no disponible | Apache-2.0 | GGUF | Hugging Face, Hanzo Cloud |
| zenlm/zen-reranker-8B-GGUF (master canonico) | no disponible | no disponible | no disponible | GGUF | Hugging Face |
| Otras alternativas de reranking | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo entrenado sobre datos no descritos, no puede descartarse sesgo de dominio o de idioma.
- Riesgo de alucinacion: al ser un cross-encoder de clasificacion, no genera texto libre, pero puede asignar puntuaciones erroneas a documentos ambiguos o fuera de dominio; no se han publicado metricas de calibracion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de la licencia (incluir aviso de copyright y licencia); deben consultarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- Caveats para produccion: la model card no detalla arquitectura, datos de entrenamiento, benchmarks ni requisitos de hardware, por lo que cualquier despliegue en produccion deberia acompanarse de una evaluacion propia sobre el corpus objetivo. El modelo se distribuye como edicion derivada de un master canonico, lo que implica una dependencia de mantenimiento respecto a `zenlm/zen-reranker-8B-GGUF`. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que no permite inferir madurez ni adopcion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen-reranker-8B-GGUF
- Modelo base canonico: https://huggingface.co/zenlm/zen-reranker-8B-GGUF
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Hanzo Cloud / API: https://api.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Script de instalacion de Hanzo: https://hanzo.sh
