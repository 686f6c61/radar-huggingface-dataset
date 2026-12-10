# mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. El nombre indica una arquitectura con 30 mil millones de parametros totales y 3 mil millones de parametros activos por token, aunque esta ficha se centra en la version GGUF distribuida por mradermacher a partir del modelo base. El modelo esta orientado a casos de uso agenticos, tool calling, generacion de codigo y conversacion, con soporte declarado para decodificacion especulativa mediante MTP (multi-token prediction) y etiquetas think.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones GGUF estaticas listas para ejecutar en llama.cpp y entornos compatibles, lo que permite desplegar un modelo de 31.221.488.576 parametros en hardware de consumo mediante cuantizaciones de 2 a 8 bits. La licencia Apache 2.0 facilita su uso comercial y la integracion en pipelines de produccion, y el modelo se distribuye con soporte declarado para vLLM y OpenRouter.

La informacion disponible sobre el modelo base es limitada: la model card del repositorio GGUF no incluye detalles sobre composicion del dataset de entrenamiento, numero de tokens, proceso de alineamiento ni resultados de benchmarks. Esta ficha refleja exclusivamente los datos verificables en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun el nombre del modelo (30B-A3B) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | 3 mil millones (segun el sufijo A3B del nombre; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; tambien disponible variante i1 con imatrix ponderada |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un MoE de 31.221.488.576 parametros totales con aproximadamente 3 mil millones de parametros activos por token, segun el patron de nomenclatura 30B-A3B. Los tags de la model card mencionan FP8, GRPO (Group Relative Policy Optimization), MTP (multi-token prediction) y decodificacion especulativa, lo que sugiere un proceso de entrenamiento con refuerzo y una cabeza de prediccion multi-token para acelerar la inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

Los datasets referenciados en los metadatos son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que apunta a un entrenamiento orientado a contraste, evaluacion de preferencias y razonamiento SQL sobre incidentes. No se detalla como se combinan estos datasets ni su volumen. La cuantizacion GGUF la realiza mradermacher con quants estaticos y una variante i1 con imatrix ponderada para mayor calidad.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento agentico y multi-step reasoning (tag agentic).
- Tool calling y function calling (tag tool-use).
- Generacion de codigo (tag coding).
- Razonamiento sobre SQL y datos estructurados (dataset Tenet-Incident-SQL-RLVR).
- Modo de razonamiento con etiquetas think (tag unslop, modo thinking declarado).
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Soporte multilingue limitado a en, zh y ru segun los metadatos.
- Compatibilidad declarada con vLLM y OpenRouter.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos; la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribucion adicionales.
- Generacion de codigo en produccion: el tag coding y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar parches o generar tests, con la ventaja de que las cuantizaciones Q4_K_M caben en GPUs de consumo.
- Agentes autonomos con llamadas a herramientas: el tag agentic y el modo thinking permiten construir agentes que planifican varios pasos, invocan APIs y verifican resultados intermedios.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico para diagnosticar incidentes y generar consultas SQL sobre registros, util en herramientas de observabilidad y SRE.
- Despliegue en local para desarrollo: las cuantizaciones Q2_K (11,6 GB) y Q4_K_S (17,9 GB) permiten ejecutar el modelo en estaciones de trabajo con una sola GPU de 24 GB o incluso en configuraciones con memoria unificada.
- Evaluacion comparativa de preferencias: el dataset Tenet-Unslop-Arena-Bench indica que el modelo se ha entrenado para tareas de arena y juicio de respuestas, util en sistemas de evaluacion automatica y ranking.
- Asistente multilingue en ingles, chino y ruso: para equipos que operan en esos tres idiomas, el modelo cubre conversacion y codigo sin necesidad de modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB con Q2_K (11,6 GB), 18 GB con Q4_K_S (17,9 GB), 19 GB con Q4_K_M (19,0 GB), 22 GB con Q5_K_M (22,3 GB), 26 GB con Q6_K (25,8 GB) y 33 GB con Q8_0 (33,3 GB). Los pesos FP8 del modelo base requieren del orden de 31 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_S; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q6_K y Q8_0; multiples GPUs para Q8_0 si se busca maxima calidad.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 24 GB o mas usando cuantizaciones Q4 o Q5. En GPUs de 16 GB solo caben Q3_K_M o inferiores, con perdida de calidad.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM para el modelo base en FP8; TGI no confirmado; OpenRouter segun el tag de la model card.
- Latencia y throughput estimados: no disponibles. El uso de MTP y decodificacion especulativa deberia reducir la latencia frente a un modelo denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2 B | ~3 B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen3-30B-A3B | 30,5 B | ~3,3 B | 32k-128k (segun variante) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7 B | ~12,9 B | 32k | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7 B | ~2,4 B | 32k | MIT | safetensors, GGUF |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria MoE; no se dispone de resultados de benchmarks del modelo Tenet para comparar rendimiento real. La ventaja principal del Tenet es su licencia Apache 2.0 combinada con cuantizaciones GGUF listas para usar, aunque la falta de datos de benchmarks impide validar su calidad frente a alternativas establecidas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no esta verificado.
- La model card no detalla la composicion del dataset de entrenamiento, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion no cuantificado; el modo thinking y el entrenamiento con GRPO no garantizan veracidad factual.
- Cobertura idiomatica limitada a ingles, chino y ruso; no se declara soporte de castellano.
- La longitud de contexto no esta disponible, lo que dificulta planificar casos de uso con documentos largos.
- El repositorio GGUF ocupa 212,4 GB en total por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets referenciados deben verificarse por separado para confirmar compatibilidad.
- El modelo tiene 0 likes y 19.363 descargas en el momento de la consulta, lo que indica adopcion limitada y poca validacion por parte de la comunidad.
- Las etiquetas FP8 y MTP aplican al modelo base; las cuantizaciones GGUF pueden no preservar la decodificacion especulativa en todos los backends.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Cuantizaciones i1 con imatrix: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
