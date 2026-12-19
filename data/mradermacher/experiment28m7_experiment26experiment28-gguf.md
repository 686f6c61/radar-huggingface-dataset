# mradermacher/Experiment28M7_Experiment26Experiment28-GGUF

## Resumen

`mradermacher/Experiment28M7_Experiment26Experiment28-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `MaziyarPanahi/Experiment28M7_Experiment26Experiment28`, un modelo de lenguaje de aproximadamente 7.241 millones de parametros (7.241.732.096 pesos completos segun los metadatos del Hub). El autor de las cuantizaciones es mradermacher, un conocido generador de quants de la comunidad de Hugging Face, mientras que el modelo original procede de MaziyarPanahi, un desarrollador que habitualmente realiza merges y ajustes de modelos open source.

El modelo base es un merge (la etiqueta `merge` aparece explicitamente en los metadatos), lo que indica que se ha construido combinando pesos de otros modelos mediante tecnicas de model merging, no mediante un entrenamiento desde cero. La licencia es Apache 2.0 y el unico idioma declarado es ingles. El repositorio GGUF ocupa 63.9 GB en total, aunque cada archivo individual de cuantizacion pesa entre 2.8 GB (Q2_K) y 14.6 GB (f16), lo que permite desplegarlo en hardware muy diverso.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B en GPUs de consumo mediante llama.cpp u Ollama, con opciones de cuantizacion bien documentadas y tamanos concretos. Sin embargo, la informacion disponible sobre el modelo base es muy escasa: no hay datos de arquitectura detallados, contexto, entrenamiento ni benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base es un merge; etiquetas `transformers`, `merge`) |
| Parametros totales | 7.241.732.096 (~7.24B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el base model usa Safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base. Los metadatos indican que es un merge (`merge` en las etiquetas), lo que implica que los pesos se obtuvieron combinando dos o mas modelos preentrenados mediante alguna tecnica de fusion (por ejemplo, SLERP, TIES o DARE), en lugar de un entrenamiento convencional. El modelo base se distribuye en formato Safetensors y es compatible con `transformers` y `text-generation-inference`.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras. El proceso de cuantizacion realizado por mradermacher es estatico (no hay quants con imatrix ponderada disponibles segun la model card), y se ofrecen desde Q2_K hasta f16, cubriendo un rango de 2.8 GB a 14.6 GB por archivo.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Modelo de tipo decoder-only compatible con `transformers` y `text-generation-inference`, segun las etiquetas del Hub.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas), lo que sugiere soporte para despliegue como servicio.
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo de pensamiento en la informacion disponible.
- Al ser un merge de modelos base, las capacidades concretas dependen de los modelos fusionados, dato que no se proporciona.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizaciones Q4_K_M (4.5 GB) o Q4_K_S (4.2 GB) el modelo cabe en GPUs de 8 GB de VRAM, lo que permite ejecutar un modelo de ~7B en tarjetas como la RTX 3060 o RTX 4060 mediante llama.cpp u Ollama.
- Prototipado rapido de aplicaciones de generacion de texto: al ser compatible con `text-generation-inference` y GGUF, se puede integrar en pipelines de prueba sin necesidad de infraestructura dedicada.
- Experimentacion con tecnicas de model merging: al ser el resultado de un merge, sirve como caso de estudio para evaluar el efecto de la fusion de pesos en el rendimiento de modelos de ~7B.
- Despliegue en entornos con VRAM limitada: la disponibilidad de cuantizaciones desde Q2_K (2.8 GB) permite ejecutar el modelo en GPUs de 4 GB o incluso en CPU con llama.cpp, aunque con perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el rango de quants ofrecido (Q2_K a f16) permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion, siguiendo las graficas de referencia incluidas en la model card.
- Servicio de generacion de texto en ingles para tareas generales: al estar licenciado bajo Apache 2.0, puede usarse comercialmente en aplicaciones de generacion de texto en ingles, siempre que se valide su calidad con benchmarks propios dado que no hay datos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de archivo de la model card): Q2_K 2.8 GB, Q3_K_S 3.3 GB, Q3_K_M 3.6 GB, Q3_K_L 3.9 GB, IQ4_XS 4.0 GB, Q4_K_S 4.2 GB, Q4_K_M 4.5 GB, Q5_K_S 5.1 GB, Q5_K_M 5.2 GB, Q6_K 6.0 GB, Q8_0 7.8 GB, f16 14.6 GB. A estos valores hay que sumar el overhead de contexto y el runtime (tipicamente 1-2 GB adicionales).
- GPU recomendadas: para Q4_K_M (~4.5 GB) cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 12 GB; para Q8_0 (~7.8 GB) se recomienda RTX 4070 12 GB o superior; para f16 (~14.6 GB) se necesita una GPU de 16 GB o mas (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 8 GB o mas usando cuantizaciones Q4, y en GPU de 4-6 GB con Q2_K o Q3.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. El modelo base en Safetensors es compatible con `transformers` y `text-generation-inference`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de caracteristicas detalladas del modelo base que permitan una comparativa rigurosa. Como referencia estructural, se compara con otros modelos de ~7B en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment28M7_Experiment26Experiment28 (este) | ~7.24B | no disponible | Apache 2.0 | GGUF, Safetensors | Merge; solo ingles; sin benchmarks publicados |
| Mistral 7B | ~7.24B | 32K (segun documentacion del modelo original) | Apache 2.0 | GGUF, Safetensors | Modelo base ampliamente evaluado; multilingue |
| Llama 3.1 8B | ~8B | 128K | Llama 3.1 Community License | GGUF, Safetensors | Multilingue; benchmarks publicados |
| Qwen2.5 7B | ~7.6B | 128K | Apache 2.0 | GGUF, Safetensors | Multilingue; benchmarks publicados |

Nota: los datos de los modelos comparativos provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; se incluyen solo como orientacion estructural. El modelo de esta ficha no tiene benchmarks publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, por lo que no se puede verificar su calidad frente a alternativas.
- Modelo solo en ingles: el unico idioma declarado es `en`, lo que limita su uso en aplicaciones multilingues.
- Es un merge sin documentacion del proceso: se desconoce que modelos se fusionaron, con que metodo y con que hiperparametros, lo que dificulta evaluar su comportamiento y reproducibilidad.
- Sin datos de arquitectura ni contexto: no se conoce la longitud de contexto soportada, lo que impide planificar casos de uso que requieran ventanas largas.
- Riesgo de alucinacion: al no haber benchmarks ni evaluaciones de seguridad, no se puede descartar un comportamiento propenso a alucinaciones, especialmente en tareas factuales.
- Cuantizaciones estaticas sin imatrix: la model card indica que no hay quants ponderados con imatrix disponibles, lo que puede implicar mayor perdida de calidad en cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas con imatrix.
- Licencia Apache 2.0: permite uso comercial, pero al desconocerse los modelos fusionados no se puede garantizar que no haya obligaciones adicionales derivadas de los modelos originales.
- Repositorio con 0 likes y 113 descargas: indica un uso muy limitado por parte de la comunidad, lo que reduce la probabilidad de que existan evaluaciones independientes o soporte.
- Fecha de actualizacion futura (2026-12-19) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment28M7_Experiment26Experiment28-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28M7_Experiment26Experiment28
- Pagina de descargas del autor: https://hf.tst.eu/model#Experiment28M7_Experiment26Experiment28-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
