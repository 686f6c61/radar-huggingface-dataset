# mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF

## Resumen

Tenet-12B-Nemo-Unslop-v1-i1-GGUF es la version cuantizada en formato GGUF del modelo Tenet-12B-Nemo-Unslop-v1, desarrollado originalmente por mr-andrey-isachenko y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 12.250 millones de parametros, construido sobre una base tipo Nemo y afinado mediante tecnicas de RL (GRPO) y datasets propios orientados a razonamiento agentico, uso de herramientas y generacion de codigo. La version aqui descrita emplea cuantizacion con imatrix (i1), lo que permite ejecutar el modelo en hardware de consumo con perdidas de calidad controladas.

El modelo resulta relevante porque combina un tamano manejable (12B) con capacidades orientadas a agentes y tool calling, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La disponibilidad de hasta 24 variantes de cuantizacion (desde IQ1_S de 3,1 GB hasta Q6_K de 10,2 GB) permite desplegarlo tanto en GPUs de gama alta como en equipos con recursos limitados mediante llama.cpp u Ollama.

La ficha se centra en la version GGUF cuantizada; los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base tipo Nemo; detalles no disponibles) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de 12B parametros con base tipo Nemo. Los tags de la model card indican el uso de GRPO (Group Relative Policy Optimization) como tecnica de ajuste por refuerzo, orientada a mejorar capacidades agenticas, uso de herramientas y generacion de codigo. Tambien aparecen referencias a FP8 y vLLM, lo que sugiere que el modelo base se distribuye o se ha probado en formatos de precision reducida para inferencia eficiente.

El entrenamiento se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El nombre de este ultimo sugiere un enfoque RLVR (Reinforcement Learning with Verifiable Rewards) aplicado a tareas de SQL e incidentes. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. La cuantizacion i1 emplea un fichero imatrix para ponderar la importancia de los tensores durante la conversion, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento agentico y multi-step reasoning, segun los tags del modelo.
- Tool calling y function calling, orientado a integraciones con agentes.
- Generacion de codigo y tareas de programacion.
- Capacidades de SQL y resolucion de incidentes, derivadas del dataset Tenet-Incident-SQL-RLVR.
- Ajuste mediante GRPO para alineamiento en tareas verificables.
- Compatibilidad con endpoints y despliegue en vLLM y OpenRouter (segun tags).
- No se ha confirmado soporte de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes autonomos de codigo: el modelo puede integrarse en pipelines de CI/CD para generar parches, revisar diffs y ejecutar tool calling contra repositorios, aprovechando su entrenamiento en tareas agenticas y GRPO.
- Asistente de operaciones SQL: gracias al dataset Tenet-Incident-SQL-RLVR, es adecuado para diagnosticar incidentes, generar consultas de remediacion y validar resultados en entornos de bases de datos.
- Atencion al cliente multilingue: soporta conversaciones en ingles, chino y ruso, lo que permite desplegar un chatbot multi-turno para mercados de habla inglesa, china y rusa.
- Generacion de codigo en produccion: con cuantizacion Q4_K_M (7,6 GB) puede ejecutarse en una RTX 4090 para autocompletado y generacion de funciones en IDE, con latencia aceptable para uso interactivo.
- Automatizacion de tareas con herramientas: su soporte de tool calling permite orquestar llamadas a APIs, busquedas y calculadoras dentro de flujos de agentes.
- Despliegue en hardware de consumo: las variantes IQ3_S (5,7 GB) e IQ4_XS (6,8 GB) permiten ejecutar el modelo en GPUs de 8 GB o en CPU con llama.cpp, util para prototipado y entornos sin GPU dedicada.
- Evaluacion de razonamiento en entornos controlados: la disponibilidad de cuantizaciones de distinta precision permite medir el impacto de la cuantizacion en tareas de razonamiento y SQL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - IQ1_S: ~3,1 GB
  - IQ2_M: ~4,5 GB
  - IQ3_S: ~5,7 GB
  - IQ4_XS: ~6,8 GB
  - Q4_K_M: ~7,6 GB
  - Q5_K_M: ~8,8 GB
  - Q6_K: ~10,2 GB
- GPU recomendadas:
  - RTX 4090 (24 GB): Q6_K o Q5_K_M con contexto amplio.
  - RTX 4080 / 4070 Ti (12-16 GB): Q5_K_M o Q4_K_M.
  - RTX 3060 (12 GB) o RTX 4060 Ti (16 GB): Q4_K_M o IQ4_XS.
  - GPUs de 8 GB (RTX 3070, RTX 4060): IQ3_S o IQ4_XS con contexto reducido.
  - A100 / H100: modelo base en FP8 o safetensors para maxima calidad.
- Cabe en GPU de consumo: si, en la mayoria de modelos desde 8 GB con cuantizaciones IQ3/IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (modelo base en FP8/safetensors), TGI (modelo base), endpoints compatibles con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1-i1-GGUF | 12,25B | no disponible | Apache 2.0 | GGUF (24 cuants) | Hugging Face |
| Modelo base Tenet-12B-Nemo-Unslop-v1 | 12,25B | no disponible | Apache 2.0 | safetensors / FP8 | Hugging Face |
| Alternativas de 12-14B (p. ej. Mistral-Nemo-12B, Qwen2.5-14B) | 12-14B | 32K-128K (segun modelo) | Apache 2.0 en su mayoria | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad. Las alternativas citadas son referencias genericas de la misma categoria de tamano y no se han evaluado contra este modelo en la informacion disponible.

## Limitaciones y advertencias

- Idiomas limitados a ingles, chino y ruso; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de 12B, especialmente en tareas de razonamiento complejo y SQL.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets asociados deben verificarse por separado.
- El modelo base esta fechado en 2026 y su ecosistema (vLLM, OpenRouter) puede requerir versiones recientes de las herramientas.
- No se ha confirmado la longitud de contexto soportada; para produccion conviene validarla empiricamente.
- El repositorio GGUF ocupa 141,9 GB en total por incluir todas las variantes; la descarga debe hacerse seleccionando el fichero concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
