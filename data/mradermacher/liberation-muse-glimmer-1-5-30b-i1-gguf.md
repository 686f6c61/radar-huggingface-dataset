# mradermacher/Liberation-Muse-Glimmer-1.5-30B-i1-GGUF

## Resumen

Liberation-Muse-Glimmer-1.5-30B-i1-GGUF es una cuantizacion en formato GGUF del modelo TeskesLab/Liberation-Muse-Glimmer-1.5-30B, publicada por mradermacher. Se trata de un modelo de 27.854.794.240 parametros (etiquetado comercialmente como 30B) que combina capacidades multimodales (vision), razonamiento y generacion conversacional, con un proceso de abliteration que elimina las capas de rechazo del modelo original. La ficha corresponde exclusivamente a la variante cuantizada con metodo imatrix (prefijo i1), no a los pesos originales.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de casi 28.000 millones de parametros en hardware de consumo mediante cuantizaciones que van desde 10,8 GB (i1-Q2_K) hasta formatos de mayor calidad como Q6_K e IQ4_XS. El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y soporta ingles, portugues y chino como idiomas declarados.

La ventana de contexto, la composicion exacta del dataset y los resultados de benchmarks no estan documentados en la informacion disponible; esta ficha los marca como no disponibles en lugar de estimarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capacidades de razonamiento (detalles especificos no disponibles) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M, i1-Q4_K_S y el conjunto completo de quants del repositorio: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | ingles (en), portugues (pt), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo original esta en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base TeskesLab/Liberation-Muse-Glimmer-1.5-30B emplea una arquitectura transformer con soporte multimodal (proyeccion de vision via archivos mmproj) y capacidad de razonamiento, segun las etiquetas del repositorio (multimodal, reasoning, muse-glimmer-1.5). La variante "Liberation" indica un proceso de abliteration: una intervencion sobre los pesos que suprime la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a solicitudes que el modelo original tenderia a declinar.

La cuantizacion publicada por mradermacher es de tipo i1 (imatrix), un metodo que calcula una matriz de importancia para ponderar el error de cuantizacion por capa y mejorar la fidelidad respecto a cuantizaciones uniformes del mismo tamano. El proceso se documento como quantize_version 2 y convert_type hf; los tensores se cuantizan de forma selectiva. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos datos constan como no disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, portugues y chino.
- Razonamiento y modo de pensamiento (etiquetas think mencionadas en las etiquetas del modelo, aunque no documentadas en detalle).
- Capacidades multimodales: procesamiento de imagenes mediante archivos mmproj, que se distribuyen en el repositorio estatico complementario (Liberation-Muse-Glimmer-1.5-30B-GGUF).
- Generacion de codigo (no hay benchmarks que lo confirmen).
- Compatibilidad con endpoints: el repositorio esta marcado como endpoints_compatible.
- Comportamiento sin restricciones de rechazo (abliteration), pensado para evitar bloqueos en contenido legitimo.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Ejecucion local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q2_K (10,8 GB) e i1-IQ3_M (12,9 GB) permiten cargar el modelo en GPUs de 12-16 GB, util para prototipado e investigacion sin infraestructura de servidor.
- Servidores con GPU de 24 GB: la cuantizacion i1-Q4_K_S (16,2 GB, descrita como optima en relacion tamano/velocidad/calidad) cabe en RTX 3090 o RTX 4090, adecuada para generacion conversacional asistida en local.
- Analisis de imagenes orientado a investigacion sin filtros: el soporte multimodal via mmproj permite describir, clasificar y extraer informacion de imagenes en entornos de investigacion donde se requiere ausencia de rechazo.
- Generacion de texto creativo y editorial en portugues o chino: los tres idiomas declarados permiten usarlo en flujos de traduccion, redaccion y correccion; la licencia Apache 2.0 autoriza su uso comercial.
- Base para cuantizaciones propias: el repositorio incluye el archivo imatrix (0,1 GB) y documenta la generacion de quants personalizados, util a distribuidores e investigadores que quieran ajustar el equilibrio calidad/tamano.
- Evaluacion de seguridad de modelos abliterados: permite estudiar el efecto del proceso de abliteration sobre la tasa de respuestas no seguras, comparandolo con el modelo base TeskesLab/Liberation-Muse-Glimmer-1.5-30B.
- Despliegue en flujos de integracion continua: la compatibilidad con transformers y el formato GGUF permiten integrarlo en pipelines via llama.cpp u Ollama para tareas de generacion de pruebas o documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-Q2_K ~10,8 GB, i1-IQ3_M ~12,9 GB, i1-Q4_K_S ~16,2 GB; las cuantizaciones superiores (Q5_K_M, Q6_K, IQ4_XS) implican mas de 16 GB, con margen para el contexto y el proyector de vision.
- GPU recomendadas para las cuantizaciones de calidad media: RTX 3090, RTX 4090, L40S con 24 GB; para las de menor tamano, RTX 3060 12 GB o RTX 4070 Ti 16 GB.
- GPU de datacenter para alta concurrencia: A100 40/80 GB, H100 80 GB.
- Caben en GPU de consumo: si, las cuantizaciones Q2_K, IQ3_M y Q4_K_S caben en GPUs de 12-16 GB; las cuantizaciones de mayor calidad requieren 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con GGUF; la variante original de transformers puede servirse con vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Liberation-Muse-Glimmer-1.5-30B-i1-GGUF (este) | 27,85B (etiquetado 30B) | no disponible | no disponible | apache-2.0 | GGUF |
| TeskesLab/Liberation-Muse-Glimmer-1.5-30B (base) | 27,85B (etiquetado 30B) | no disponible | no disponible | apache-2.0 | transformers/safetensors |
| mradermacher/Liberation-Muse-Glimmer-1.5-30B-GGUF (quants estaticos) | 27,85B (etiquetado 30B) | no disponible | no disponible | apache-2.0 | GGUF estatico |

Nota: las tres entradas comparten pesos y arquitectura; las diferencias se limitan al formato y al metodo de cuantizacion. No se dispone de modelos comparables externos con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es resultado de un proceso de abliteration y se etiqueta explicitamente como uncensored: puede generar contenido que otros modelos rechazarian, con implicaciones legales y reputacionales en produccion.
- Riesgo de alucinacion no cuantificado: no hay datos de benchmarks ni de evaluacion de factualidad.
- La cuantizacion introduce perdida de calidad respecto a los pesos originales; las cuantizaciones de menor tamano (Q2_K, IQ1, IQ2) degradan notablemente la fidelidad.
- Idiomas limitados a ingles, portugues y chino: no hay soporte declarado de castellano.
- La ventana de contexto no esta documentada, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Los archivos mmproj para vision estan en el repositorio estatico, no en este repositorio imatrix: es necesario descargarlos por separado para usar la modalidad visual.
- Aunque la licencia es Apache 2.0, el uso del modelo debe cumplir las leyes aplicables y las politicas de los proveedores de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-i1-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B
- Repositorio con quants estaticos y mmproj: https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Liberation-Muse-Glimmer-1.5-30B-i1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
