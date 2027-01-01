# mradermacher/Cydonia-Small-24B-v1-bf16-i1-GGUF

## Resumen

Cydonia-Small-24B-v1-bf16-i1-GGUF es una cuantizacion en formato GGUF del modelo Cydonia-Small-24B-v1-bf16, desarrollado originalmente por Yrkelia y cuantizado por mradermacher con metodo imatrix (i1). El modelo base cuenta con 23.572.403.200 parametros y esta orientado a conversacion en ingles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 24.000 millones de parametros en hardware de consumo mediante cuantizaciones que van desde 5,4 GB (IQ1_S) hasta 19,4 GB (Q6_K), facilitando despliegue local con llama.cpp y Ollama sin necesidad de GPU de datacenter.

La licencia apache-2.0 y la disponibilidad de 25 variantes de cuantizacion hacen de este repositorio una opcion practica para experimentar con el modelo base en entornos con recursos limitados de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix/i1) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix i1); modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base (transformer, MoE, SSM o hibrida), ni el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los metadatos del Hub indican 23.572.403.200 parametros totales y pipeline no disponible.

El proceso de cuantizacion realizado por mradermacher emplea tecnicas de imatrix (importance matrix) con la variante i1, que genera cuantizaciones ponderadas de mayor calidad que las estaticas equivalentes en tamano. El autor proporciona tambien cuantizaciones estaticas en un repositorio separado. El repo ocupa 253,6 GB en total, lo que refleja la inclusion de las 25 variantes mas el fichero imatrix.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Los tags del Hub no indican capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- Soporte multilingue limitado al ingles segun los metadatos.
- No se ha documentado modo de razonamiento extendido, vision, audio ni capacidades de function calling en la informacion disponible.

## Casos de uso

- Chat local en estaciones de trabajo: con cuantizaciones Q4_K_M (14,4 GB) el modelo cabe en GPUs de 16-24 GB de VRAM y permite conversacion interactiva offline sin servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: el tag "conversational" y la licencia apache-2.0 facilitan integrar el modelo en demos y entornos de desarrollo.
- Despliegue en CPU con llama.cpp: la variante IQ3_S (10,5 GB) o Q4_K_S (13,6 GB) permite inferencia en servidores sin GPU para prototipos y validacion.
- Investigacion comparativa de cuantizaciones: el repositorio ofrece 25 variantes que permiten medir el impacto de cada tipo de cuantizacion en perplejidad y calidad.
- Fine-tuning posterior y destilacion: el modelo base en bf16 (Yrkelia/Cydonia-Small-24B-v1-bf16) se puede usar para ajuste fino y luego cuantizar a GGUF para distribucion.
- Generacion creativa y redaccion en ingles: el uso conversacional es el escenario principal declarado por los metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun la cuantizacion, desde 5,4 GB (IQ1_S) hasta 19,4 GB (Q6_K). Para uso práctico se recomienda Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB) para equilibrio calidad/recursos.
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con contexto moderado; A100/H100 para bf16 o contextos largos; GPUs de 8-12 GB solo alcanzan variantes IQ2_*/IQ3_* de menor calidad.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 8-12 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatibile con GGUF (los tags indican endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de listado de modelos comparables en la informacion proporcionada. La unica comparacion objetiva posible es con el propio modelo base Yrkelia/Cydonia-Small-24B-v1-bf16, del que esta ficha es una cuantizacion GGUF. No se han identificado en los metadatos modelos alternativos de la misma categoria para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles: no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados que permitan estimarlo.
- La cuantizacion IQ1_* y Q2_* puede degradar significativamente la calidad (el propio autor las etiqueta como "desperate", "very low quality" o "lower quality").
- Restricciones de licencia: apache-2.0 permite uso comercial; aplicar los requisitos de atribucion y conservacion de avisos.
- No hay informacion sobre sesgos del modelo base.
- La informacion sobre arquitectura, contexto y entrenamiento esta ausente, lo que limita evaluar su idoneidad para tareas de razonamiento, codigo o agentes.
- El repo ocupa 253,6 GB; descargar solo la variante necesaria y el fichero imatrix si se van a crear cuantizaciones propias.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Cydonia-Small-24B-v1-bf16-i1-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Cydonia-Small-24B-v1-bf16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Cydonia-Small-24B-v1-bf16-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Cydonia-Small-24B-v1-bf16-i1-GGUF
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio de nethype GmbH: https://www.nethype.de/
