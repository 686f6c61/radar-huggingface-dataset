# mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF es la distribucion en formato GGUF, con cuantizacion de tipo imatrix, del modelo Tenet-3B-Qwen2.5-Unslop-v1 desarrollado por mr-andrey-isachenko. Se trata de un ajuste fino sobre la base Qwen2.5 de 3B parametros, orientado explicitamente a casos de uso agenticos: tool calling, generacion de codigo, razonamiento multi-paso y consultas SQL. El autor de la cuantizacion es mradermacher, que publica el modelo con licencia Apache 2.0 y un amplio conjunto de variantes de cuantizacion.

El modelo resuelve el problema de desplegar un asistente agentico de 3B parametros en hardware modesto: al ofrecerse en GGUF con cuantizaciones desde IQ1_S (0,9 GB) hasta Q6_K (2,6 GB), permite ejecucion en CPU y en GPU de consumo. El entrenamiento declarado incluye tecnicas de GRPO y datasets propios orientados a "deslop" (eliminacion de respuestas genericas o de relleno), contraste con anclas triples y refuerzo sobre tareas de SQL e incidentes.

La relevancia actual radica en su combinacion de tamano reducido (3.085.938.688 parametros segun safetensors), licencia permisiva y soporte para despliegue en vLLM, llama.cpp y endpoints compatibles, ademas de su uso declarado en OpenRouter. El contexto maximo no se especifica en la informacion disponible, aunque al derivar de Qwen2.5 se espera compatibilidad con la ventana nativa de dicha familia, dato que no se confirma en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5), ajuste fino con GRPO |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; disponibles tambien cuantizaciones estaticas en el repo hermano |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2.5 con 3.085.938.688 parametros. Sobre esa base, el autor aplica un ajuste fino supervisado y refinamiento con GRPO (Group Relative Policy Optimization), una variante de RL que compara grupos de respuestas para optimizar la politica sin necesidad de un modelo critico separado. Los datasets declarados son Tenet-Contrast-TriAnchor (entrenamiento por contraste con anclas triples), Tenet-Unslop-Arena-Bench (evaluacion y entrenamiento orientado a eliminar respuestas genericas) y Tenet-Incident-SQL-RLVR (refuerzo verificable sobre tareas de SQL e incidentes).

La innovacion principal declarada es el enfoque "unslop": penalizar respuestas de relleno, evasivas o excesivamente genericas, y reforzar la concision y la utilidad directa. El modelo incluye etiquetas think para modos de razonamiento, segun los tags de la model card. La cuantizacion i1 utiliza una matriz de importancia (imatrix) generada a partir del modelo base para preservar mejor los pesos relevantes en cada nivel de compresion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento agentico y multi-paso, con soporte declarado de tool calling y function calling.
- Generacion de codigo y tareas de programacion.
- Consultas y razonamiento sobre SQL, con refuerzo especifico via RLVR.
- Modo de razonamiento con etiquetas think.
- Capacidades multilingues limitadas a ingles, chino y ruso segun metadatos.
- Integracion con vLLM y endpoints compatibles con la API de OpenAI.
- Uso declarado en OpenRouter.
- No se declara soporte de vision ni audio.

## Casos de uso

- Asistente de atencion al cliente: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, y su entrenamiento "unslop" reduce respuestas evasivas. Adecuado por su tamano reducido y bajo coste de inferencia.
- Generacion de codigo en pipelines de CI/CD: con soporte de function calling, puede integrarse en herramientas que invocan APIs de compilacion, tests o despliegue, y generar parches acotados.
- Agente de operaciones con SQL: el refuerzo especifico sobre Tenet-Incident-SQL-RLVR lo hace util para traducir preguntas en lenguaje natural a consultas SQL y diagnosticar incidentes en bases de datos.
- Razonamiento multi-paso en entornos con recursos limitados: su modo think permite cadenas de razonamiento en despliegues de 2-3 GB de VRAM, apto para edge computing o portatiles.
- Automatizacion de soporte tecnico en ruso y chino: al declarar soporte de en, zh y ru, sirve para helpdesks en esas comunidades sin necesidad de un modelo mayor.
- Prototipado rapido de agentes en local: con llama.cpp u Ollama y una cuantizacion Q4_K_M de 2,0 GB, permite iterar sobre prompts y herramientas en una GPU de consumo.
- Evaluacion comparativa de tecnicas de alineacion: util para investigadores que quieran reproducir el efecto de GRPO y del enfoque "unslop" sobre una base Qwen2.5 de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con IQ2/IQ3, 2,0-2,5 GB con Q4_K_M, 2,6-3,0 GB con Q6_K, mas overhead de contexto KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 para cuantizaciones altas; A100/H100 no necesarias pero validas para servir en vLLM con el modelo base en safetensors.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB e incluso en iGPU con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors o FP8), TGI y endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF | 3,09B | no disponible | Apache 2.0 | GGUF | Ajuste agentico con GRPO y "unslop" |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (nativo Qwen2.5) | Apache 2.0 | safetensors, GGUF | Base generalista, sin refuerzo especifico |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community | safetensors, GGUF | Mayor contexto, licencia mas restrictiva |
| Phi-3.5-mini-instruct | 3,82B | 131.072 tokens | MIT | safetensors, GGUF | Mayor contexto y licencia permisiva |

## Limitaciones y advertencias

- El contexto maximo no se especifica en la model card; no debe asumirse superior al de Qwen2.5 base sin verificacion.
- Soporte multilingue limitado a en, zh y ru; el castellano no figura entre los idiomas declarados.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en razonamiento multi-paso y SQL complejo.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El modelo base es un ajuste fino de un tercero; la trazabilidad de los datos de entrenamiento depende del autor original.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5.
- No se han publicado evaluaciones independientes de sesgos ni de robustez.
- El uso en produccion con tool calling requiere validacion de esquemas y manejo de errores, dado el tamano reducido del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085
