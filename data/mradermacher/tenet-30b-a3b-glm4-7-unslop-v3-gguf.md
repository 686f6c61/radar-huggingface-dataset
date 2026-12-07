# mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por mr-andrey-isachenko y publicado en Hugging Face bajo licencia Apache 2.0. El repositorio que nos ocupa, mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF, es una recopilacion de cuantizaciones estaticas en formato GGUF del modelo original, preparada por mradermacher (nethype GmbH) para su uso con llama.cpp y herramientas compatibles.

El modelo combina 31.221.488.576 parametros totales con una arquitectura MoE en la que, segun la nomenclatura A3B, se activan aproximadamente 3.000 millones de parametros por token. La model card lo etiqueta como orientado a uso agentico, tool-use, coding y conversacion, con soporte declarado de decodificacion especulativa (MTP) y tecnicas de entrenamiento como GRPO. Los idiomas declarados son ingles, chino y ruso.

La relevancia de esta ficha radica en que el repositorio GGUF permite ejecutar un modelo de 30B en hardware de consumo mediante cuantizaciones de 11,6 GB (Q2_K) a 33,3 GB (Q8_0), lo que lo hace accesible para despliegues locales sin GPU de datacenter. No obstante, la informacion publica disponible sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 31.221.488.576 |
| Parametros activos | Aproximadamente 3.000 millones por token (segun nomenclatura A3B; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones imatrix en repositorio i1-GGUF |
| Idiomas soportados | Ingles, chino, ruso (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card identifica el modelo como una arquitectura MoE con 31.221 millones de parametros totales y una denominacion A3B que sugiere activacion de aproximadamente 3.000 millones por token. Los tags incluyen referencias a MTP (multi-token prediction) y decodificacion especulativa, lo que indica que el modelo incorpora mecanismos de prediccion multi-token para acelerar la inferencia. Tambien aparece el tag fp8, lo que apunta a que el modelo base se distribuye o se entreno en precision de 8 bits en algun estadio.

En cuanto al entrenamiento, los datasets declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un pipeline de ajuste con datos de contraste, evaluacion tipo arena y refuerzo con verifiable rewards (RLVR) sobre tareas SQL. El tag GRPO indica uso de Group Relative Policy Optimization, una variante de RL para alineamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset base ni la existencia de fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones de atencion (linear attention, sliding window, etc.) mas alla de las ya mencionadas.

## Capacidades

- Generacion de texto conversacional multi-turno, segun los tags conversational del modelo.
- Razonamiento agentico y multi-step, con tag agentic explicito.
- Tool calling / function calling, con tag tool-use explicito.
- Generacion de codigo, con tag coding explicito.
- Capacidades multilingues limitadas a ingles, chino y ruso segun los metadatos.
- Soporte de decodificacion especulativa mediante MTP, lo que puede acelerar la generacion en implementaciones compatibles.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistentes de codigo en local: con cuantizaciones Q4_K_M (19 GB) el modelo cabe en una GPU de 24 GB o en configuraciones CPU+GPU, permitiendo autocompletado y generacion de codigo sin enviar datos a la nube.
- Pipelines de agentes con tool calling: el tag tool-use y el entrenamiento con GRPO/RLVR sugieren que el modelo puede invocar funciones y APIs en flujos multi-paso, integrandose en orquestadores tipo LangChain o similares.
- Analisis de incidencias con SQL: el dataset Tenet-Incident-SQL-RLVR apunta a un ajuste especifico para generar y depurar consultas SQL en contextos de incidentes, util en herramientas de observabilidad y SRE.
- Atencion al cliente multilingue (en/zh/ru): el modelo puede gestionar conversaciones multi-turno en esos tres idiomas, adecuado para empresas con clientela en esos mercados.
- Despliegue en hardware de consumo: con Q4_K_S (17,9 GB) o IQ4_XS (17,0 GB) puede ejecutarse en una RTX 4090 (24 GB) o en un Mac con memoria unificada de 32 GB, habilitando prototipado local.
- Evaluacion y benchmarking interno: la existencia de Tenet-Unslop-Arena-Bench sugiere que el modelo fue ajustado contra un banco de pruebas tipo arena, util para equipos que quieran replicar evaluaciones comparativas de calidad conversacional.
- Servicio de inferencia con vLLM: el tag vllm y el formato safetensors del modelo base permiten desplegar el modelo en servidores con vLLM para throughput alto en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 11,6 GB; Q3_K_S 13,7 GB; Q3_K_M 15,1 GB; Q3_K_L 16,3 GB; IQ4_XS 17,0 GB; Q4_K_S 17,9 GB; Q4_K_M 19,0 GB; Q5_K_S 21,6 GB; Q5_K_M 22,3 GB; Q6_K 25,8 GB; Q8_0 33,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; A100 40 GB o H100 para Q6_K y Q8_0; configuraciones multi-GPU para Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y en Mac con memoria unificada de 32 GB o superior para cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (formato GGUF); vLLM y TGI para el modelo base en safetensors; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. El soporte de decodificacion especulativa via MTP podria reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2B | ~3B (A3B) | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen1.5-MoE-A2.7B | 14,3B | 2,7B | 32K | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32K | DeepSeek License | safetensors |

La comparativa se limita a similitudes arquitectonicas (MoE con pocos parametros activos); no se dispone de datos de rendimiento del modelo Tenet para comparar calidad. Los modelos alternativos citados tienen contexto documentado y benchmarks publicos, a diferencia de Tenet.

## Limitaciones y advertencias

- Informacion publica muy escasa: no hay model card detallada del modelo base en la informacion proporcionada, ni benchmarks, ni documentacion de contexto.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni tecnicas de mitigacion.
- Sesgos desconocidos: no se publica informacion sobre composicion del dataset ni evaluaciones de sesgo.
- Cobertura idiomatica limitada a ingles, chino y ruso; el castellano no esta declarado como idioma soportado.
- Longitud de contexto no disponible, lo que impide garantizar ventanas largas en produccion.
- Aunque la licencia es Apache 2.0, conviene verificar la procedencia de los datos de entrenamiento y las licencias de los datasets derivados antes de uso comercial.
- El modelo base incluye tags fp8 y vllm; la cuantizacion GGUF puede degradar calidad respecto al original, especialmente en Q2_K y Q3_K_M (marcado como lower quality por el autor de las cuantizaciones).
- No se documentan limitaciones especificas de tool calling ni de agentes; el comportamiento en produccion debe validarse empiricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Pagina de resumen del autor de cuantizaciones: https://hf.tst.eu/model#Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
