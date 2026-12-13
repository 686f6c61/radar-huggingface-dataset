# mradermacher/Lythri-Gala-7B-Uncensored-i1-GGUF

## Resumen

Lythri-Gala-7B-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo zaakirio/Lythri-Gala-7B-Uncensored, publicada por mradermacher. Se trata de un modelo de lenguaje de 7.463.013.674 parametros (aproximadamente 7,5 mil millones) orientado a conversacion, escritura creativa y uso como companion, derivado de la familia Gemma y sometido a un proceso de abliteration/decensoring que elimina las capas de rechazo del modelo original. La model card lo etiqueta como heretic, abliterated, decensored y uncensored.

El repositorio no contiene pesos completos, sino una coleccion de cuantizaciones en formato GGUF generadas con el metodo imatrix de mradermacher, pensadas para ejecucion local en CPU y GPU de consumo mediante llama.cpp y derivados. El tamano del repo es de 33,5 GB e incluye desde cuantizaciones agresivas de baja calidad hasta versiones Q4 y Q5 mas equilibradas.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura de un modelo Gemma de 7B, un nicho con demanda en escritura creativa y roleplay; por otro, sirve de ejemplo de la practica de cuantizacion imatrix, que permite desplegar modelos de este tamano en hardware modesto. La informacion tecnica disponible en la model card es muy limitada: no se detallan datos de entrenamiento, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Gemma, segun el tag gemma4); detalles no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ3_XXS, i1-Q2_K, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M (y otras variantes listadas en la model card: Q5_K_S, Q5_K_M, Q6_K, IQ4_XS, IQ2_M, IQ2_XS, IQ2_S, IQ1_M, IQ1_S, IQ3_XS, IQ3_S, Q4_0, Q4_1, Q3_K_S, Q3_K_L, Q2_K_S, IQ2_XXS) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que el modelo base pertenece a la familia Gemma (tag gemma4 en la model card) y que se distribuye como transformer de aproximadamente 7,5 mil millones de parametros. El modelo base zaakirio/Lythri-Gala-7B-Uncensored ha sido sometido a un proceso de abliteration o decensoring, que consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo para reducir la negativa del modelo a responder a ciertas peticiones.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. Esta ficha documenta la cuantizacion imatrix de mradermacher, que aplica una matriz de importancia (imatrix) para asignar bits de forma no uniforme y mejorar la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas tradicionales.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogo y companion.
- Escritura creativa: relatos, ficcion, roleplay y continuaciones narrativas.
- Modo sin censura (uncensored/decensored): responde a peticiones que el modelo original rechazaria, segun la model card.
- Capacidad multilingue limitada al ingles segun el campo language.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: la model card menciona que el modelo base es un modelo de vision y que los archivos mmproj estarian en el repositorio estatico, pero no se confirma su disponibilidad en este repositorio.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa asistida: el modelo puede generar ficcion, dialogos y continuaciones narrativas con un tono conversacional, aprovechando su orientacion a creative-writing y su ausencia de filtros de rechazo para tramas adultas o controvertidas.
- Roleplay y companion virtual: adecuado para personajes conversacionales de larga duracion, aunque el contexto maximo no esta documentado y debe validarse en despliegue.
- Generacion de borradores sin restricciones tematicas: util para guionistas e investigadores que necesitan explorar escenarios sensibles sin que el modelo se niegue, siempre con revision humana posterior.
- Prototipado local en hardware de consumo: las cuantizaciones Q4_K_S y Q4_K_M (5,3-5,4 GB) permiten ejecutar el modelo en GPUs de 8 GB o en CPU con llama.cpp, ideal para pruebas de concepto sin coste de API.
- Investigacion sobre alineacion y abliteration: permite comparar el comportamiento del modelo censurado frente al decensored en tareas de evaluacion de sesgos y rechazo.
- Despliegue en entornos air-gapped: al ser GGUF y de licencia Apache 2.0, puede ejecutarse en infraestructura sin conexion para tareas de generacion de texto internas.
- Base para fine-tuning ligero: el modelo base en safetensors puede adaptarse con LoRA para dominios concretos antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB con i1-IQ3_XXS, 5,3 GB con i1-Q4_K_S, 5,4 GB con i1-Q4_K_M y en torno a 6-7 GB con cuantizaciones Q5/Q6 (estimacion a partir de los tamanos de archivo publicados; no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_S o Q4_K_M; en 6 GB con IQ3_XXS o Q3_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF; los tags indican endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Gala-7B-Uncensored-i1-GGUF | 7,46 B | no disponible | Apache 2.0 | GGUF | Variante decensored de Gemma 7B, cuantizada con imatrix |
| Lythri-Gala-7B-Uncensored-GGUF (mradermacher) | 7,46 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo modelo base |
| Modelo base zaakirio/Lythri-Gala-7B-Uncensored | 7,46 B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Gemma 7B (Google) | 7 B | 8.192 tokens (segun documentacion publica de Gemma) | Gemma Terms of Use | safetensors, GGUF | Modelo original con alineacion y filtros de rechazo |

La comparativa con alternativas de la misma categoria (por ejemplo, otros modelos 7B decensored como Dolphin o variantes abliterated de Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration/decensoring elimina filtros de seguridad: el modelo puede generar contenido ofensivo, ilegal o danino sin restricciones, lo que exige supervision humana y politicas de uso claras.
- Sesgos conocidos: no documentados en la model card; al derivar de Gemma, es probable que herede sesgos del corpus original, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no cuantificado; como modelo de 7B sin benchmarks publicados, se recomienda validacion en tareas factuales.
- Limitacion de idioma: el campo language solo declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto maximo no documentado: debe probarse empiricamente antes de usarlo en conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base declara license_link a un archivo LICENSE de Lythri; conviene verificar la compatibilidad antes de produccion.
- La cuantizacion introduce perdida de calidad, especialmente en IQ2/IQ3; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lythri-Gala-7B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Lythri-Gala-7B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Lythri-Gala-7B-Uncensored-i1-GGUF
- Licencia del modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B/blob/main/LICENSE
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
