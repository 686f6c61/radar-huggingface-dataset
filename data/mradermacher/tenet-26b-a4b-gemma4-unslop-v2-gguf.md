# mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por mr-andrey-isachenko y cuantizado a formato GGUF por mradermacher. Con 25.233.142.046 parametros totales (aproximadamente 25,2 mil millones) y una designacion A4B que sugiere unos 4 mil millones de parametros activos por token, el modelo se presenta como una variante afinada de la familia Gemma 4 orientada a tareas agenticas, uso de herramientas (tool use) y generacion de codigo. La nomenclatura "Unslop" alude a un proceso de refinamiento destinado a reducir respuestas genericas y verbosas, mientras que "Tenet" y "Lancet" aparecen como marcas propias del autor.

El modelo base es mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2, del que esta ficha constituye la version cuantizada estatica publicada por mradermacher. La model card declara entrenamiento con GRPO (Group Relative Policy Optimization) y el uso de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que apunta a un enfasis en razonamiento contrastivo, evaluacion de calidad conversacional y generacion de SQL para incidentes. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado para uso con transformers, vLLM y OpenRouter.

La relevancia de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones GGUF (desde Q2_K hasta Q8_0, con tamanos de 10,7 GB a 27,0 GB) que permiten desplegar un modelo de 25 mil millones de parametros en hardware de consumo, ademas de un modulo multimodal mmproj en Q8_0 y f16. No obstante, la informacion publica disponible es limitada: no se detallan la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) derivada de Gemma 4, segun la designacion del nombre; detalles no disponibles |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones (inferido de la designacion "A4B"; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; modulo multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) segun la model card; el campo de idiomas de Hugging Face solo lista ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es una variante MoE de la familia Gemma 4, con 25,2 mil millones de parametros totales y una designacion A4B que sugiere aproximadamente 4 mil millones de parametros activos por token. No se detallan en la model card el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion exacta del corpus de preentrenamiento. La presencia de un modulo mmproj en las cuantizaciones confirma capacidades multimodales (entrada de imagen), aunque no se especifica la resolucion ni el codificador visual empleado.

En cuanto al post-entrenamiento, la model card menciona GRPO como tecnica de optimizacion por refuerzo y lista tres datasets propios: Tenet-Contrast-TriAnchor (probablemente orientado a razonamiento contrastivo con anclas), Tenet-Unslop-Arena-Bench (evaluacion de calidad conversacional y eliminacion de respuestas genericas) y Tenet-Incident-SQL-RLVR (generacion de SQL en contextos de incidentes con RLVR, reinforcement learning with verifiable rewards). Tambien aparecen las etiquetas fp8, vllm y openrouter, lo que sugiere que el autor publico una version en FP8 optimizada para vLLM y desplegada en OpenRouter. No se especifica el volumen de tokens de entrenamiento ni la mezcla de datos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento agentico y multi-step reasoning, segun las etiquetas "agentic" y "grpo".
- Uso de herramientas y function calling (tool use), lo que permite integracion con APIs y orquestadores de agentes.
- Generacion de codigo y SQL, con enfasis declarado en escenarios de incidentes (dataset Tenet-Incident-SQL-RLVR).
- Capacidades multimodales de entrada de imagen, evidenciadas por los ficheros mmproj Q8_0 y f16.
- Modo de razonamiento con etiquetas think, segun la practica habitual en modelos afinados con GRPO (no confirmado explicitamente en la model card).
- Refinamiento "Unslop" orientado a reducir respuestas genericas y verbosas.
- Compatibilidad con vLLM y OpenRouter, segun las etiquetas del repositorio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar pedidos, estados de cuenta o bases de conocimiento, apoyandose en su entrenamiento agentico y en el refinamiento Unslop para evitar respuestas evasivas.
- Generacion de SQL en produccion: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico en consultas SQL para diagnosis de incidentes; el modelo puede integrarse en pipelines de observabilidad para traducir lenguaje natural a consultas sobre tablas de logs y metricas.
- Agentes autonomos de codigo: con soporte de tool use y razonamiento multi-paso, puede emplearse en flujos de CI/CD para interpretar fallos de tests, proponer parches y ejecutar comandos en sandbox.
- Asistente de documentacion tecnica multilingue: al cubrir ingles, chino y ruso, resulta adecuado para equipos distribuidos que necesitan resumir incidencias, generar runbooks o traducir documentacion interna.
- Analisis de capturas y diagramas: gracias al modulo mmproj, puede procesar imagenes de dashboards, diagramas de arquitectura o capturas de error y convertirlas en texto estructurado o en pasos de remediacion.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (16,9 GB) y Q4_K_S (15,6 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, habilitando prototipado local de agentes sin depender de la nube.
- Evaluacion de calidad conversacional: el dataset Tenet-Unslop-Arena-Bench sugiere que el modelo puede usarse como juez o generador en pruebas A/B de respuestas, comparando variantes y penalizando salidas genericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: aproximadamente 10,7 GB.
  - Q3_K_S: aproximadamente 12,3 GB.
  - IQ4_XS: aproximadamente 14,2 GB.
  - Q4_K_S: aproximadamente 15,6 GB.
  - Q4_K_M: aproximadamente 16,9 GB.
  - Q5_K_M: aproximadamente 19,2 GB.
  - Q6_K: aproximadamente 22,7 GB.
  - Q8_0: aproximadamente 27,0 GB.
  - Modulo multimodal mmproj: 0,9 GB (Q8_0) y 1,3 GB (f16), adicionales a los pesos.
- GPU recomendadas: para Q4_K_M en una sola GPU, RTX 4090 (24 GB) o RTX 3090 (24 GB); para Q8_0, A100 40 GB, H100 80 GB o dos GPU de 24 GB en paralelo. Para Q2_K y Q3_K_S, tarjetas de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 (Q3_K_S), y potencialmente en GPUs de 16 GB con Q2_K o Q3_K_S, aunque con posible offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la version base en safetensors es compatible con vLLM y transformers. La etiqueta "endpoints_compatible" indica compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 4 mil millones de parametros activos, se espera un throughput superior al de un modelo denso de 25 mil millones, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 (esta ficha) | 25,2 B | aprox. 4 B (inferido) | no disponible | Apache 2.0 | GGUF, safetensors |
| Gemma 2 27B | 27 B | denso | 8 K (ampliable) | Gemma license | safetensors, GGUF |
| Mixtral 8x7B | 46,7 B | aprox. 12,9 B | 32 K | Apache 2.0 | safetensors, GGUF |
| Qwen2.5 32B | 32,5 B | denso | 128 K | Apache 2.0 | safetensors, GGUF |

La comparativa se ofrece como referencia de categoria; no se dispone de resultados de benchmarks del modelo Tenet que permitan una comparacion cuantitativa de rendimiento. El modelo de esta ficha destaca por su menor numero de parametros activos frente a Mixtral 8x7B, lo que en teoria reduce el coste de inferencia, y por su licencia Apache 2.0, mas permisiva que la de Gemma 2.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas estandar (MMLU, HumanEval, GSM8K) es desconocido.
- La longitud de contexto no esta documentada; planificar el despliegue asumiendo un contexto conservador y verificar experimentalmente.
- El campo de idiomas de Hugging Face solo lista ingles, aunque la model card declara chino y ruso; la calidad en estos idiomas no esta verificada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el refinamiento Unslop puede reducir respuestas genericas pero no elimina errores factuales.
- El modelo base es un fine-tuning de Gemma 4; conviene revisar los terminos de la licencia Gemma original ademas de la Apache 2.0 declarada en este repositorio, ya que pueden aplicar restricciones adicionales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El modulo multimodal mmproj anade VRAM y puede no estar soportado por todos los backends; verificar compatibilidad con la version de llama.cpp u Ollama utilizada.
- El repositorio tiene 184,9 GB de tamano total y multiples ficheros; la descarga de cuantizaciones grandes requiere gestion de espacio en disco y, en algunos casos, concatenacion de partes.
- No hay informacion sobre sesgos demograficos, toxicidad o evaluaciones de seguridad realizadas por el autor.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
