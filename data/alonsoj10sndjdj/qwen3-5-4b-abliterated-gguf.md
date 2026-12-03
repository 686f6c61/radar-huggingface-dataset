# alonsoj10sndjdj/Qwen3.5-4B-abliterated-GGUF

## Resumen

Qwen3.5-4B-abliterated-GGUF es una distribucion en formato GGUF del modelo Qwen3.5-4B-abliterated, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) derivado de la familia Qwen. El modelo base fue publicado por el usuario wangzhang en Hugging Face y esta etiquetado como "abliterated", una tecnica de modificacion de pesos que elimina direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo ante ciertas peticiones. Esta version concreta ha sido cuantizada y empaquetada en formato GGUF por el usuario alonsoj10sndjdj, aunque la model card indica que la cuantizacion fue realizada por mradermacher.

El interes practico de esta ficha reside en que ofrece un modelo conversacional de ~4,2B parametros con licencia Apache 2.0, disponible en multiples niveles de cuantizacion que van desde 1,9 GB (Q2_K) hasta 8,5 GB (f16), lo que permite desplegarlo en hardware de consumo. La etiqueta "endpoints_compatible" sugiere compatibilidad con infraestructuras de inferencia tipo API. No obstante, la informacion publicada es muy limitada: no se detallan datos de entrenamiento, arquitectura interna ni resultados de benchmarks.

La relevancia de esta ficha es acotada: se trata de un modelo derivado de un derivado, con cero descargas en el momento de la consulta y una unica interaccion registrada, lo que indica que no ha sido validado por la comunidad. La model card es una plantilla generica de cuantizacion de mradermacher, sin descripcion tecnica propia del modelo base ni del proceso de abliteration aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es de la familia Qwen; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base original) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la nomenclatura (Qwen3.5-4B) se infiere que pertenece a la familia Qwen, pero no se confirma en la model card si emplea un transformer denso convencional, atencion lineal, decodificacion especulativa u otras innovaciones. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El unico proceso tecnico documentado es la "abliteration", una modificacion post-entrenamiento que identifica y elimina direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, con el objetivo de reducir las negativas del modelo. Esta tecnica se aplica sobre el modelo base wangzhang/Qwen3.5-4B-abliterated, del cual esta version GGUF es una cuantizacion estatica (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1). No se documenta el metodo exacto de abliteration, el conjunto de datos de calibracion ni el impacto en la calidad respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Modo "uncensored" / "decensored": el proceso de abliteration reduce las negativas del modelo ante peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: unicamente se declara ingles; no se confirman otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos "uncensored" en entornos de investigacion: el modelo permite estudiar el efecto de la abliteration sobre el comportamiento conversacional en un tamano de ~4,2B parametros, desplegable en una sola GPU de consumo con cuantizacion Q4_K_M (2,8 GB).
- Prototipado rapido de chatbots en local: gracias a los ficheros GGUF y a su tamano reducido, se puede cargar en llama.cpp u Ollama en un portatil con 8 GB de RAM para pruebas de concepto de conversacion en ingles.
- Generacion de texto creativo sin restricciones tematicas: el caracter "decensored" lo hace adecuado para escribir ficcion o contenido narrativo donde el modelo original aplicaria filtros, siempre que el usuario asuma la responsabilidad legal y etica.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion (de Q2_K a f16), lo que permite medir el degradado de perplejidad y calidad entre niveles en un mismo modelo.
- Despliegue en entornos con recursos limitados: la version Q2_K (1,9 GB) puede ejecutarse en dispositivos con poca memoria, aunque con perdida notable de calidad; la Q4_K_S (2,7 GB) es la recomendada por el autor para velocidad.
- Integracion en pipelines de generacion de texto por lotes: al ser un modelo pequeno y compatible con endpoints, puede servir para tareas de reescritura, resumen o clasificacion simple en ingles donde no se requiera maxima precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): aproximadamente 2,5-3,5 GB con Q4_K_M, 3,5-4,5 GB con Q6_K, 5-6 GB con Q8_0 y 9-10 GB con f16.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070). Para f16 se recomienda una GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080).
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 8 GB o mas usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque no se confirma compatibilidad explicita.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated-GGUF (este) | ~4,2B | no disponible | apache-2.0 | GGUF | Cuantizacion de un modelo abliterated; sin benchmarks publicados |
| Qwen3.5-4B-abliterated (base) | ~4,2B | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar; sin benchmarks publicados |
| Qwen2.5-3B-Instruct | ~3,1B | 32.768 tokens | apache-2.0 | safetensors, GGUF | Alternativa oficial de la familia Qwen con contexto documentado |
| Llama-3.2-3B-Instruct | ~3,2B | 131.072 tokens | llama3.2 | safetensors, GGUF | Alternativa de Meta con contexto largo y amplia validacion comunitaria |

La comparativa es limitada porque no se dispone de datos de contexto ni de benchmarks del modelo evaluado. Los modelos alternativos citados cuentan con documentacion oficial y validacion comunitaria, a diferencia de este repositorio, que no ha sido contrastado.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que el rendimiento real es desconocido.
- Modelo derivado de un derivado: la cadena Qwen -> wangzhang/Qwen3.5-4B-abliterated -> esta cuantizacion introduce dos capas de modificacion no auditadas.
- Cero descargas y una unica interaccion en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de alucinacion: inherente a los modelos de ~4B parametros, agravado por la falta de documentacion sobre el entrenamiento.
- La abliteration puede degradar capacidades: al eliminar direcciones de activacion se puede afectar la coherencia, la utilidad y la seguridad del modelo; no se documenta el impacto.
- Idioma limitado al ingles: no se declaran capacidades multilingues; el uso en castellano no esta validado.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado por un modelo "uncensored" puede vulnerar normativas locales o terminos de servicio de plataformas; el usuario asume la responsabilidad.
- Model card generica: la documentacion es una plantilla de cuantizacion de mradermacher, sin informacion tecnica propia del modelo base ni del proceso de abliteration.
- Fecha de creacion futura (2026-12-03): el metadato del repositorio indica una fecha posterior a la actual, lo que sugiere posibles inconsistencias en el registro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alonsoj10sndjdj/Qwen3.5-4B-abliterated-GGUF
- Modelo base: https://huggingface.co/wangzhang/Qwen3.5-4B-abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-abliterated-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-4B-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
