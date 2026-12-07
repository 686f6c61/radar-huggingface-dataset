# mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un modelo de lenguaje de 8.030 millones de parametros afinado por mr-andrey-isachenko sobre la base de Llama 3.1 8B. El modelo se presenta como un ajuste orientado a casos de uso agenticos, tool calling y generacion de codigo, segun las etiquetas declaradas en su model card (agentic, tool-use, coding, grpo). La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que facilita la ejecucion local en CPU y GPU de consumo mediante llama.cpp y formatos derivados.

La relevancia de esta ficha reside en que se trata de un modelo pequeno (8B) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y con un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta f16) que cubren desde entornos con poca memoria hasta despliegues de alta fidelidad. El autor declara soporte para ingles, chino y ruso, y menciona tecnicas de entrenamiento como GRPO y datasets propios orientados a contraste, evaluacion de calidad y tareas SQL.

No obstante, la informacion publica disponible es limitada: el repositorio GGUF no incluye resultados de benchmarks, no detalla la composicion exacta del dataset de entrenamiento ni la longitud de contexto efectiva del modelo afinado, y la model card del cuantizador se limita a listar los ficheros generados. Cualquier evaluacion en produccion deberia complementarse con pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.1 8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 3.1 soporta 128k, pero no se confirma en el modelo afinado) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre Llama 3.1 8B, un transformer decoder-only con atencion por cabezas agrupadas (GQA) y tokenizador BPE. El autor del modelo base (mr-andrey-isachenko) indica en sus etiquetas el uso de GRPO (Group Relative Policy Optimization) como tecnica de ajuste, lo que sugiere un entrenamiento por refuerzo sobre preferencias o recompensas, en linea con las practicas actuales para mejorar razonamiento y adherencia a instrucciones. Tambien se declaran tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que apuntan a tareas de contraste, evaluacion comparativa y generacion SQL en contexto de incidentes.

La model card del cuantizador no aporta detalles sobre el numero de tokens de entrenamiento, la mezcla exacta del dataset ni si hubo fases de SFT, DPO o RLHF adicionales. Tampoco se especifica si se aplicaron innovaciones como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta es la lista de cuantizaciones generadas y la referencia a un grafico comparativo de perplejidad entre tipos de cuantizacion (enlace externo en la model card). Cualquier afirmacion sobre el proceso de entrenamiento mas alla de lo citado seria especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational.
- Tool calling y function calling, segun las etiquetas tool-use y agentic.
- Razonamiento agentico multi-paso, inferido de la etiqueta agentic y del uso declarado de GRPO.
- Generacion de codigo, segun la etiqueta coding.
- Generacion de SQL en contextos de incidentes, a partir del dataset Tenet-Incident-SQL-RLVR.
- Capacidades multilingues en ingles, chino y ruso.
- Compatibilidad con vLLM y OpenRouter (etiquetas fp8, vllm, openrouter), lo que sugiere despliegue en servidores de inferencia estandar.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino o ruso, y su tamano de 8B permite desplegarlo en una unica GPU para responder con baja latencia en entornos de soporte.
- Agentes de automatizacion con tool calling: gracias a las etiquetas agentic y tool-use, puede integrarse en flujos que requieran invocar APIs, consultar bases de datos o encadenar pasos, aunque conviene validar el comportamiento real con pruebas propias.
- Generacion de codigo en pipelines de CI/CD: la etiqueta coding y el soporte de vLLM permiten usarlo como asistente de codigo en revisiones automatizadas o generacion de parches, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Generacion de SQL para diagnostico de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para escribir consultas SQL en contextos operativos, util en herramientas de observabilidad y respuesta a incidentes.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) caben en GPUs de consumo con 8 GB de VRAM, lo que permite prototipado y uso personal sin infraestructura cloud.
- Evaluacion comparativa interna: el dataset Tenet-Unslop-Arena-Bench sugiere que el modelo fue disenado para ser evaluado en formato arena, por lo que puede usarse como candidato en pruebas A/B de calidad de respuesta frente a otros modelos de 8B.
- Procesamiento multilingue de documentos: con soporte declarado para en, zh y ru, puede emplearse en tareas de resumen o extraccion en esos idiomas, aunque la calidad fuera de ingles no esta documentada con benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y el repositorio base no aporta cifras en la informacion proporcionada. No deben asumirse rendimientos concretos sin evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; IQ4_XS ~4,6 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto utilizada.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 son suficientes. Para Q8_0 o f16 se recomienda RTX 4090 24 GB, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones Q4 o Q5; las cuantizaciones Q2 y Q3 permiten incluso GPUs de 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base tambien declara compatibilidad con vLLM y OpenRouter (formato safetensors/fp8).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 (este) | 8,03B | no disponible | Apache 2.0 | GGUF, safetensors | Afinado agentico/tool-use/coding con GRPO |
| Llama 3.1 8B Instruct | 8,03B | 128k | Llama 3.1 Community License | safetensors, GGUF | Base oficial de Meta, licencia con restricciones de uso |
| Qwen2.5 7B Instruct | 7,6B | 128k | Apache 2.0 | safetensors, GGUF | Alternativa Apache 2.0 con buen soporte multilingue |
| Mistral 7B Instruct v0.3 | 7,2B | 32k | Apache 2.0 | safetensors, GGUF | Referencia de 7B con licencia permisiva |

La comparativa se basa en caracteristicas publicas de los modelos citados; no se dispone de benchmarks del modelo Tenet para comparar rendimiento real. La ventaja principal de Tenet frente a Llama 3.1 8B Instruct es la licencia Apache 2.0, que elimina las restricciones de la licencia comunitaria de Meta, y su ajuste declarado hacia tareas agenticas.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en tareas agenticas, tool calling y codigo no esta verificado en la informacion disponible.
- La longitud de contexto efectiva del modelo afinado no se especifica; no debe asumirse que herede los 128k de Llama 3.1 sin confirmacion.
- El soporte multilingue declarado se limita a ingles, chino y ruso; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de razonamiento complejo o generacion SQL sin validacion.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para uso rapido.
- Aunque la licencia es Apache 2.0, el modelo base Llama 3.1 tiene su propia licencia comunitaria; conviene revisar la cadena de licencias antes de un despliegue comercial.
- No se documentan sesgos especificos ni evaluaciones de seguridad; se recomienda auditoria propia antes de produccion.
- El repositorio GGUF no incluye informacion sobre el proceso de cuantizacion mas alla de la lista de ficheros; para cuantizaciones ponderadas con imatrix existe un repositorio separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
