# mradermacher/Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un modelo de lenguaje de gran escala publicado por mr-andrey-isachenko y cuantizado a formato GGUF por mradermacher. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) construido sobre la familia Qwen3, con 179.551.050.368 parametros totales en pesos safetensors y una designacion comercial de 125B con 6B de parametros activos por token (A6B). Incorpora tecnicas de ajuste fino con GRPO, decodificacion especulativa mediante multi-token prediction (MTP) y variantes "abliterated" y "uncensored" que reducen los rechazos del modelo.

El modelo esta orientado a casos de uso agenticos: soporte de tool calling, razonamiento multi-paso y generacion de codigo. Los tags de la model card mencionan compatibilidad con vLLM, OpenRouter y endpoints compatibles, asi como el uso de FP8 y safetensors como formatos de referencia. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion.

La relevancia actual del modelo radica en su combinacion de tamano (125B nominales, 6B activos) con una ventana de contexto presumiblemente amplia heredada de Qwen3, y en la disponibilidad de cuantizaciones GGUF que van desde 81,7 GB (Q2_K) hasta 170,1 GB (Q6_K), lo que permite desplegarlo en infraestructuras con distintos presupuestos de memoria. La fecha de creacion del repositorio (29 de noviembre de 2026) y su actualizacion el 1 de diciembre de 2026 lo sitúan como un lanzamiento reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen3, transformer decoder con MTP (multi-token prediction) |
| Parametros totales | 179.551.050.368 (pesos safetensors) |
| Parametros activos | 6B (designacion A6B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y F16 |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo base), GGUF (esta version cuantizada) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 179.551.050.368 parametros totales y aproximadamente 6B activos por token, lo que lo situa en la categoria de modelos dispersos de gran capacidad pero coste de inferencia contenido. La designacion "Qwen3.8" sugiere una base derivada de la familia Qwen3, aunque la model card no detalla la configuracion exacta de expertos, numero de capas ni dimension del hidden state. Incorpora multi-token prediction (MTP) para decodificacion especulativa, una tecnica que permite predecir varios tokens por paso y acelerar la generacion.

El entrenamiento incluye ajuste con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo usado para mejorar el razonamiento y la adherencia a instrucciones. Los datasets referenciados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que indica un enfasis en contraste de respuestas, evaluacion tipo arena y tareas de SQL e incidentes. Las variantes "abliterated" y "uncensored" implican que se han eliminado o reducido los mecanismos de rechazo del modelo base, y "unslop" sugiere un ajuste para reducir respuestas genericas o de baja calidad. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento multi-paso y modo agentico, con soporte para cadenas de herramientas y planificacion.
- Tool calling y function calling, orientado a integracion con frameworks de agentes.
- Generacion de codigo, con enfasis en tareas de SQL segun el dataset Tenet-Incident-SQL-RLVR.
- Capacidades multimodales: el repositorio incluye archivos mmproj (Q8_0 y F16), lo que indica soporte de entrada de vision.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Modo "uncensored"/"abliterated": menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Compatibilidad con vLLM, OpenRouter y endpoints compatibles con la API de OpenAI.
- Etiquetas think mencionadas en los tags del modelo (modo de razonamiento explicito).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos (pedidos, incidencias, estado de cuenta) y mantener contexto a lo largo de la interaccion.
- Generacion de codigo en produccion: su soporte de function calling y su entrenamiento en tareas SQL lo hacen adecuado para pipelines de CI/CD que generen migraciones, consultas o revisiones de codigo automatizadas.
- Agentes autonomos de resolucion de incidencias: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en diagnosis de incidentes y consultas SQL, util para agentes de operaciones que diagnostiquen fallos en bases de datos.
- Asistente de analisis de datos: con vision (mmproj) y generacion de SQL, puede procesar capturas de dashboards o tablas y generar consultas para reproducir el analisis.
- Despliegue en infraestructura propia con vLLM: la disponibilidad de pesos safetensors y FP8 permite servir el modelo con throughput alto en GPUs de datacenter, con decodificacion especulativa MTP para reducir latencia.
- Evaluacion de modelos y benchmarking: los datasets Tenet-Unslop-Arena-Bench y Tenet-Contrast-TriAnchor permiten reproducir evaluaciones comparativas tipo arena para medir calidad de respuesta.
- Traduccion y localizacion tecnica entre ingles, chino y ruso en documentacion de producto o soporte.
- Experimentacion en investigacion de alineamiento: la variante abliterated permite estudiar el comportamiento del modelo sin los rechazos del base, util para analisis de sesgos y robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion GGUF:
  - Q2_K: 81,7 GB.
  - Q3_K_S: 90,1 GB; Q3_K_M: 95,7 GB; Q3_K_L: 98,3 GB.
  - IQ4_XS: 100,0 GB.
  - Q4_K_S: 113,5 GB; Q4_K_M: 121,2 GB.
  - Q5_K_S: 129,7 GB; Q5_K_M: 136,4 GB.
  - Q6_K: 170,1 GB.
  - mmproj (vision): 0,7 GB (Q8_0) o 1,0 GB (F16), adicional.
- Para pesos safetensors en FP16 se requiere aproximadamente el doble del tamano del modelo (unos 359 GB), por lo que se necesita un nodo multi-GPU.
- GPU recomendadas: para Q4_K_M (121,2 GB) se necesitan al menos 2x H100 80GB o 3x A100 80GB; para Q2_K (81,7 GB) cabe en 1x H100 80GB con margen ajustado o 2x A100 40GB. Para FP16 completo se recomienda un nodo de 4-8x H100 80GB.
- No cabe en GPUs consumer: incluso la cuantizacion mas pequena (81,7 GB) supera la VRAM de una RTX 4090 (24 GB). Se podria ejecutar con offloading a RAM/CPU en configuraciones con 128 GB o mas de RAM, con latencia muy alta.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM para safetensors y FP8 (tag explicito en la model card); TGI no confirmado; OpenRouter como servicio gestionado.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa MTP deberia mejorar el throughput respecto a un decoder estandar del mismo tamano, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 179,5B | 6B | no disponible | Apache 2.0 | Safetensors, GGUF |
| Qwen3-235B-A22B (referencia de familia) | 235B | 22B | no disponible | Apache 2.0 | Safetensors, GGUF |
| DeepSeek-V3 (referencia MoE similar) | 671B | 37B | no disponible | MIT | Safetensors |
| Mixtral 8x22B (referencia MoE) | 141B | 39B | no disponible | Apache 2.0 | Safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo Tenet para contrastar con estas alternativas. El Tenet destaca por su menor numero de parametros activos (6B) frente a Qwen3-235B-A22B (22B) y Mixtral 8x22B (39B), lo que sugiere un coste de inferencia menor, aunque a costa de capacidad total. La licencia Apache 2.0 es mas permisiva que la MIT de DeepSeek-V3 en cuanto a obligaciones de atribucion, y equivalente a la de Qwen3 y Mixtral.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3 y entrenarse con datasets propios, puede heredar sesgos de la familia base y de los datos de ajuste.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la variante "uncensored" puede aumentar la confianza en respuestas incorrectas al reducir los rechazos.
- Limitaciones de contexto e idioma: solo se declaran ingles, chino y ruso; no hay soporte declarado de castellano. La longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante "abliterated" puede generar contenido que viole politicas de plataformas o legislacion local; el despliegue en produccion requiere filtros adicionales.
- Caveats para produccion: el tamano minimo de 81,7 GB (Q2_K) implica que no es desplegable en hardware consumer; la calidad en Q2_K y Q3_K_M esta marcada como inferior por el cuantizador. No hay quants ponderados/imatrix disponibles, lo que puede afectar la calidad en cuantizaciones bajas.
- La fecha de creacion (2026) y la ausencia de likes y benchmarks publicos sugieren un modelo muy reciente y poco validado por la comunidad; se recomienda evaluacion propia antes de adoptarlo.
- El tag "endpoints_compatible" indica compatibilidad con la API de OpenAI, pero no se detalla la version ni las limitaciones de esa compatibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Pagina de overview del cuantizador: https://hf.tst.eu/model#Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
