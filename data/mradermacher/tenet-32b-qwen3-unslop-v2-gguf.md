# mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un modelo de lenguaje de 32.762 millones de parametros derivado de la familia Qwen3, afinado por mr-andrey-isachenko y cuantizado a formato GGUF por mradermacher. El modelo base incorpora tecnicas de entrenamiento orientadas a razonamiento (GRPO), uso de herramientas (tool-use), comportamiento agentico y generacion de codigo, segun los metadatos declarados por el autor. Su licencia Apache 2.0 y su publicacion en GGUF lo hacen directamente desplegable en entornos locales.

La relevancia de esta ficha radica en que el repositorio corresponde a la version cuantizada estaticamente del modelo original, con un conjunto de cuantizaciones que van desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB), lo que permite ajustar el equilibrio entre calidad y consumo de memoria en funcion del hardware disponible. El modelo declara soporte para ingles, chino y ruso, e incluye modos de razonamiento con etiquetas think.

El autor del modelo original publica tres datasets asociados (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR) que sugieren un entrenamiento centrado en contraste de respuestas, evaluacion tipo arena y generacion de SQL para incidentes. No obstante, no se dispone de detalles tecnicos sobre la composicion exacta del dataset ni de resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), segun tags del repositorio |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio i1 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Qwen3 de 32B parametros, segun los tags del repositorio (qwen3, reasoning, thinking, grpo, agentic, tool-use, coding). La model card no detalla la arquitectura interna mas alla de la referencia a Qwen3, por lo que se asume una arquitectura transformer densa con atencion estandar, aunque no se confirma explicitamente el numero de capas, dimensiones ocultas ni mecanismos de atencion especificos.

El entrenamiento declarado incluye GRPO (Group Relative Policy Optimization) como tecnica de refinamiento por refuerzo, junto con tres datasets propios: Tenet-Contrast-TriAnchor (probablemente contraste de respuestas con triple ancla), Tenet-Unslop-Arena-Bench (evaluacion tipo arena) y Tenet-Incident-SQL-RLVR (generacion de SQL para incidentes con RLVR). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de SFT, DPO o RLHF adicionales. La etiqueta "unslop" sugiere un proceso de limpieza o depuracion de respuestas genericas, pero no se aportan detalles tecnicos.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento en modo thinking con etiquetas think, segun los tags reasoning y thinking.
- Generacion de codigo, con enfasis declarado en coding.
- Uso de herramientas y function calling (tag tool-use).
- Comportamiento agentico y razonamiento multi-paso (tag agentic).
- Generacion de SQL orientada a resolucion de incidentes (dataset Tenet-Incident-SQL-RLVR).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Inferencia optimizada para vLLM (tag vllm) y despliegue en OpenRouter (tag openrouter).
- Soporte de cuantizacion FP8 en el modelo base (tag fp8).

## Casos de uso

- Asistente de codigo en IDE: el modelo puede integrarse en extensiones tipo Continue o Cursor mediante servidor local con llama.cpp u Ollama, aprovechando su capacidad de generacion de codigo y tool calling para autocompletar, explicar y refactorizar fragmentos en ingles y chino.
- Generacion de SQL para diagnostico de incidentes: gracias al dataset Tenet-Incident-SQL-RLVR, el modelo es adecuado para traducir descripciones de incidentes en consultas SQL de diagnostico, integrandose en pipelines de observabilidad o runbooks automatizados.
- Agente multi-paso para tareas de investigacion: con soporte de tool calling y comportamiento agentico, puede orquestar llamadas a APIs, busquedas y ejecucion de comandos en flujos de automatizacion, siempre con supervision humana por el riesgo de alucinacion.
- Atencion al cliente multilingue: el soporte de en, zh y ru permite desplegar un chatbot en esos tres idiomas con cuantizacion Q4_K_M (19,9 GB) en una unica GPU de 24 GB, reduciendo costes frente a APIs propietarias.
- Razonamiento asistido en documentacion tecnica: el modo thinking permite generar explicaciones paso a paso para articulos, tutoriales o respuestas de foro, con la posibilidad de ocultar las etiquetas think al usuario final.
- Procesamiento por lotes en local: la disponibilidad de cuantizaciones desde Q2_K (12,4 GB) permite ejecutar el modelo en estaciones de trabajo con GPU consumer para tareas de clasificacion, resumen o extraccion de datos sin conexion.
- Evaluacion comparativa interna: al estar disponible en GGUF y con licencia Apache 2.0, puede usarse como baseline en pruebas A/B frente a otros modelos de 32B en tareas de codigo y SQL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~12,4 GB.
  - Q3_K_M: ~16,1 GB.
  - Q4_K_M: ~19,9 GB.
  - Q5_K_M: ~23,3 GB.
  - Q6_K: ~27,0 GB.
  - Q8_0: ~34,9 GB.
- GPU recomendadas:
  - Q4_K_M o Q5_K_M en RTX 4090 (24 GB) o RTX 3090 (24 GB).
  - Q6_K o Q8_0 en A100 40 GB, L40S 48 GB o H100 80 GB.
  - Q2_K o Q3_K_S en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con cuantizaciones Q2/Q3 y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors o FP8), TGI (modelo base), y endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 (este) | 32,76B | no disponible | Apache 2.0 | GGUF, safetensors | Afinado con GRPO, orientado a agentes y SQL |
| Qwen3-32B (referencia de familia) | ~32B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | safetensors, GGUF | Modelo base de la familia; sin el afinado Tenet |
| Modelos densos de 30-34B de otras familias | ~30-34B | variable | variable | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo verificados para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a Qwen3-32B u otros modelos de tamano similar es desconocido.
- El modelo esta afinado principalmente para en, zh y ru; el rendimiento en castellano no esta documentado y podria ser inferior.
- Riesgo de alucinacion inherente a modelos de 32B, especialmente en tareas de codigo y SQL donde los errores sintacticos o semanticos pueden pasar desapercibidos.
- La model card del repositorio cuantizado no detalla sesgos conocidos; se recomienda evaluacion especifica antes de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets asociados deben verificarse por separado para confirmar compatibilidad.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El modo thinking con etiquetas think requiere gestion en el post-procesado para no exponer razonamiento interno al usuario final.
- No se especifica la longitud de contexto soportada, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- El repositorio tiene 0 likes y 2320 descargas en el momento de la consulta, lo que sugiere adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
