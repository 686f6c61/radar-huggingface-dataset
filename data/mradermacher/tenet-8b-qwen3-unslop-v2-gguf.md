# mradermacher/Tenet-8B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-8B-Qwen3-Unslop-v2 es un modelo de lenguaje de 8.190 millones de parametros derivado de la familia Qwen3 y afinado por mr-andrey-isachenko, que mradermacher distribuye aqui en formato GGUF para inferencia local. El modelo se presenta como un ajuste orientado a razonamiento (modo thinking), uso agéntico, tool calling y generacion de codigo, con un proceso de "unslop" destinado a reducir respuestas genericas y verbosas, y con variantes "abliterated"/uncensored que eliminan parte de los rechazos del modelo base. La ficha que sigue describe la version cuantizada GGUF, que mantiene la licencia Apache 2.0 del modelo original.

El repositorio contiene un conjunto de cuantizaciones estaticas (de Q2_K a f16) generadas con llama.cpp, pensadas para ejecucion en CPU, GPU consumer y servidores modestos. El modelo base esta publicado por mr-andrey-isachenko y entrenado con tecnicas de RL (GRPO) sobre datasets propios de contraste, evaluacion tipo arena y tareas SQL, segun los metadatos de la model card.

Es relevante ahora porque combina un tamano de 8B (manejable en hardware consumer) con capacidades de razonamiento y agentes, y porque su licencia Apache 2.0 permite uso comercial sin las restricciones de otros modelos de la misma categoria. No obstante, la documentacion tecnica publicada es escasa: no hay model card detallada del autor original en la informacion disponible ni resultados de benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3; detalles no disponibles) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); variantes imatrix en repositorio i1-GGUF |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8,19B parametros derivado de Qwen3, segun indican los tags y el nombre. La model card del repositorio GGUF no aporta detalles sobre numero de capas, dimensiones ocultas, atencion (MHA/GQA), tipo de normalizacion ni funcion de activacion; esa informacion no esta disponible en la documentacion proporcionada.

En cuanto al entrenamiento, los metadatos indican el uso de GRPO (Group Relative Policy Optimization, una variante de RL) y de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El nombre "Unslop" sugiere un proceso de ajuste para eliminar respuestas genericas y plantillas repetitivas, y los tags "abliterated" y "uncensored" indican que se ha reducido la tendencia del modelo a rechazar peticiones. No se especifica el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo fases de SFT, DPO o RLHF adicionales. Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento con modo thinking (etiquetas think) segun los tags del modelo.
- Generacion de codigo y tareas de programacion (tag "coding").
- Tool calling y function calling (tag "tool-use").
- Uso agéntico y razonamiento multi-paso (tag "agentic").
- Capacidades de razonamiento matematico y logico derivadas del entrenamiento con RL/GRPO (inferido de los tags, sin datos verificables).
- Comportamiento "abliterated"/uncensored: menor tasa de rechazos ante peticiones sensibles.
- Compatibilidad con endpoints y despliegue en vLLM/OpenRouter (tags "vllm", "openrouter", "endpoints_compatible").
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de codigo en local: con 8B parametros y cuantizacion Q4_K_M (5,1 GB), puede ejecutarse en una GPU consumer de 8-12 GB y asistir en autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Agentes autonomos con tool calling: el tag "agentic" y "tool-use" sugieren integracion en pipelines de agentes que invocan APIs, ejecutan comandos o consultan bases de datos en varios pasos.
- Atencion al cliente multilingue: soporta en, zh y ru, lo que permite desplegar un chatbot en esos mercados con una sola instancia cuantizada.
- Generacion de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR apunta a entrenamiento especifico en consultas SQL y diagnostico de incidentes, util para asistentes de operaciones o BI.
- Razonamiento con modo thinking para tareas de analisis: util en entornos donde se quiere trazabilidad del razonamiento (logs de las etiquetas think) para depuracion o auditoria.
- Despliegue en CPU o hardware modesto: las cuantizaciones Q2_K (3,4 GB) y Q3_K_S (3,9 GB) permiten ejecucion en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Experimentacion en investigacion: al ser Apache 2.0 y estar disponible en GGUF, sirve como base para estudios de alineacion, abliteration y evaluacion de sesgos sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,4 GB
  - Q3_K_S: ~3,9 GB
  - Q3_K_M: ~4,2 GB
  - Q3_K_L: ~4,5 GB
  - IQ4_XS: ~4,7 GB
  - Q4_K_S: ~4,9 GB
  - Q4_K_M: ~5,1 GB
  - Q5_K_S: ~5,8 GB
  - Q5_K_M: ~6,0 GB
  - Q6_K: ~6,8 GB
  - Q8_0: ~8,8 GB
  - f16: ~16,5 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 no son necesarias para 8B, pero permiten mayor throughput y contexto.
- Cabe en GPU consumer: si, desde Q2_K hasta Q8_0 en tarjetas de 8-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (para el modelo base en safetensors o FP8), TGI (modelo base). El repositorio incluye variantes imatrix en un repositorio i1-GGUF separado.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 (este) | 8,19B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste agéntico/uncensored sobre Qwen3 |
| Qwen3-8B (base de referencia) | ~8B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba; sin ajuste "unslop" ni abliteration |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Restricciones de licencia para uso comercial a gran escala |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Menor numero de parametros; sin modo thinking nativo |

La comparacion con Qwen3-8B es la mas directa por herencia, pero los datos de contexto y benchmarks del modelo base no estan disponibles en la informacion proporcionada. Las cifras de Llama 3.1 y Mistral 7B se incluyen como referencia de categoria y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 8B, puede generar informacion falsa con seguridad; no hay evaluaciones publicadas de tasa de alucinacion.
- Sesgos: el proceso "abliterated"/uncensored reduce los rechazos, lo que puede aumentar la probabilidad de contenido ofensivo, inseguro o no alineado con politicas de produccion. No se documentan evaluaciones de sesgo.
- Idiomas: solo se declaran en, zh y ru; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: no se especifica la longitud de contexto soportada; no se debe asumir la del Qwen3 original sin verificacion.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets pueden tener condiciones adicionales no detalladas; conviene revisar el repositorio original.
- Documentacion escasa: no hay model card tecnica del autor original en la informacion disponible, ni benchmarks, ni detalles de entrenamiento; el uso en produccion requiere evaluacion propia.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El tag "fp8" sugiere una variante en FP8 para vLLM, pero no se detalla su disponibilidad en este repositorio GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-8B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
