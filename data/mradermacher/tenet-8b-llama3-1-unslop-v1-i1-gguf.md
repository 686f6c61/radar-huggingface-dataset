# mradermacher/Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF es la version cuantizada con imatrix del modelo Tenet-8B-Llama3.1-Unslop-v1, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de 8.030.261.312 parametros construido sobre la base de Llama 3.1, afinado mediante tecnicas de RL (GRPO) y orientado a uso agentico, tool calling y generacion de codigo, con el rasgo distintivo de estar "abliterated" y "uncensored", es decir, con las capas de rechazo atenuadas.

El modelo resuelve el problema de disponer de un asistente local de 8B con capacidades agenticas y de codigo sin las restricciones de rechazo tipicas de los modelos alineados de forma conservadora, manteniendo una licencia permisiva Apache 2.0. Su relevancia actual radica en que combina un tamano que cabe en GPU de consumo con soporte declarado para tool use, razonamiento multi-paso y despliegue en vLLM y OpenRouter, ademas de ofrecer cuantizaciones GGUF en un rango amplio de tamanos (desde 2,1 GB hasta 6,7 GB) que permiten ejecucion en hardware modesto.

Esta ficha cubre especificamente el repositorio de cuantizaciones i1 (imatrix) publicadas por mradermacher, que incluyen 27 variantes de cuantizacion estatica e IQ, ademas del fichero imatrix para generar cuantizaciones propias. El modelo base es de tipo transformer denso (no MoE) y esta etiquetado con los idiomas ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8.030 millones de parametros derivado de la familia Llama 3.1, segun indica el nombre del checkpoint. El autor declara un proceso de afinado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, y menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de preferencias, evaluacion tipo arena y refuerzo sobre tareas SQL e incidentes.

El rasgo tecnico mas destacable es la aplicacion de "abliteration" (atenuacion de direcciones de rechazo en el espacio de activaciones) combinada con el etiquetado "unslop", que en la practica reduce la verbosidad y los rechazos del modelo. El autor tambien menciona fp8 y compatibilidad con vLLM y OpenRouter en las etiquetas, aunque no se detalla en la model card el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de SFT y DPO adicionales. Esta ficha corresponde a la cuantizacion imatrix realizada por mradermacher, que aplica una matriz de importancia para preservar las capas mas sensibles durante la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas en varios pasos (agentic, multi-step reasoning).
- Generacion de codigo y tareas de programacion (etiqueta "coding").
- Tool calling y function calling (etiqueta "tool-use").
- Capacidades agenticas para pipelines automatizados.
- Soporte multilingue declarado en ingles, chino y ruso.
- Modo "uncensored" y "abliterated": respuestas sin las capas de rechazo habituales.
- Compatibilidad con vLLM y despliegue en OpenRouter segun etiquetas del autor.
- Capacidad de ejecucion en CPU/GPU mediante llama.cpp y derivados (formato GGUF).

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (5,0 GB) o Q5_K_M (5,8 GB) puede ejecutarse en una GPU de consumo de 8-12 GB y asistir en autocompletado, refactorizacion y explicacion de codigo sin depender de la nube.
- Agente autonomo con tool calling: el modelo declara soporte de function calling y razonamiento multi-paso, por lo que puede orquestar llamadas a APIs, busquedas y ejecucion de comandos en flujos de automatizacion.
- Generacion de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y resolucion de incidentes, util para asistentes de bases de datos y diagnostico operativo.
- Atencion al cliente automatizada: la ventana de contexto no esta documentada, pero al derivar de Llama 3.1 es previsible un contexto amplio (no confirmado en esta ficha); adecuado para conversaciones multi-turno con historial largo.
- Procesamiento de texto multilingue (en/zh/ru): traduccion, resumen y generacion en ingles, chino y ruso en entornos donde no se requiere castellano.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 (2,5-3,0 GB) permiten ejecucion en CPU o GPUs con 4 GB de VRAM, util para prototipos y pruebas offline.
- Investigacion sobre alineacion y rechazo: al ser "abliterated" y "uncensored", sirve como objeto de estudio para analizar el comportamiento de modelos sin capas de rechazo, siempre con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizaciones no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. El autor referencia el dataset Tenet-Unslop-Arena-Bench, pero no se aportan puntuaciones en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~2,1 GB; IQ2_M ~3,0 GB; IQ3_M ~3,9 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB. Anadir margen para KV cache y contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB para cuantizaciones altas con contexto largo; A100/H100 solo si se busca throughput elevado o servicio multi-usuario.
- Cabe en GPU de consumo: si, desde 4 GB de VRAM con cuantizaciones IQ2 y desde 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base declara compatibilidad con vLLM y OpenRouter (formato safetensors/fp8 en el modelo original).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF | 8,03B | no disponible | Apache 2.0 | GGUF (i1) | Abliterated/uncensored, agentico, tool-use |
| Llama 3.1 8B Instruct | 8,03B | 128K (segun Meta) | Llama 3.1 Community License | safetensors, GGUF | Alineado, con rechazos; ecosistema amplio |
| Qwen2.5 7B Instruct | 7,6B | 128K (segun Qwen) | Apache 2.0 | safetensors, GGUF | Multilingue amplio, buen rendimiento en codigo |
| Mistral 7B Instruct | 7,2B | 32K (segun Mistral) | Apache 2.0 | safetensors, GGUF | Referencia en 7-8B, sin abliteration |

Nota: los datos de contexto y licencia de los modelos comparados provienen de sus respectivas documentaciones publicas y no de la informacion proporcionada en esta ficha; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": no aplica las capas de rechazo habituales, por lo que puede generar contenido inapropiado, ofensivo o peligroso; requiere filtros externos en produccion.
- Riesgo de alucinacion: como todo modelo de 8B, puede inventar hechos, APIs o referencias; validar salidas en contextos criticos.
- Idiomas: solo se declaran en, zh y ru; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; no asumir 128K sin verificacion.
- Licencia: Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede implicar obligaciones de moderacion segun jurisdiccion y plataforma.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; el propio autor las marca como "for the desperate" o "very low quality".
- El repositorio de cuantizaciones no incluye model card detallada del afinado, por lo que la trazabilidad del entrenamiento es limitada.
- Sin datos de benchmarks publicados: no hay evidencia numerica de rendimiento frente a alternativas.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
