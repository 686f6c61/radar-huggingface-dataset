# mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un modelo de lenguaje de 8.030.261.312 parametros (~8B) desarrollado por mr-andrey-isachenko y distribuido en formato GGUF por mradermacher. Se construye sobre la arquitectura de Llama 3.1 y ha sido afinado mediante tecnicas de alineacion que el autor etiqueta como "unslop", "abliterated" y "uncensored", orientadas a reducir comportamientos de rechazo excesivo y respuestas genericas. El modelo incorpora capacidades declaradas de uso agentico, tool calling y generacion de codigo, junto con un modo de razonamiento basado en etiquetas think.

La relevancia de esta ficha radica en que el repositorio es una distribucion de cuantizaciones estaticas (GGUF) del modelo base, generada con la herramienta de mradermacher, lo que permite ejecutar un modelo de 8B en hardware de consumo. El modelo base se entreno con tecnicas de RL (GRPO) sobre datasets propios del autor, incluyendo un conjunto de contraste de tres anclas, un benchmark de arena "unslop" y un dataset de RLVR orientado a incidentes SQL.

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el caracter "abliterated" y "uncensored" implica que las salvaguardas de seguridad estandar de Llama 3.1 han sido modificadas o eliminadas, un aspecto critico para despliegues en produccion. El modelo declara soporte para ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); variantes i1 con imatrix en repo separado |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Llama 3.1, con 8.030.261.312 parametros totales. El autor no detalla en la informacion disponible la configuracion exacta de capas, dimensiones ocultas ni cabezas de atencion, mas alla de la herencia de la familia Llama 3.1. El proceso de entrenamiento incluye una fase de RL con GRPO (Group Relative Policy Optimization) y un dataset de RLVR (Reinforcement Learning with Verifiable Rewards) centrado en "incidentes SQL", segun las etiquetas y datasets declarados.

Los datasets de entrenamiento declarados son Tenet-Contrast-TriAnchor (contraste de tres anclas), Tenet-Unslop-Arena-Bench (evaluacion tipo arena para reducir "slop") y Tenet-Incident-SQL-RLVR (RL con recompensas verificables sobre SQL). El modelo ha sido sometido a un proceso de "abliteration", que tipicamente elimina o modifica direcciones de activacion asociadas a rechazos, y a un afinamiento "unslop" para reducir respuestas genericas o evasivas. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del corpus.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think).
- Generacion de codigo y tareas de programacion.
- Tool calling / function calling (etiqueta "tool-use").
- Uso agentico y razonamiento multi-paso (etiqueta "agentic").
- Capacidades multilingues en ingles, chino y ruso.
- Comportamiento "uncensored" / "abliterated": menor tendencia al rechazo de peticiones.
- Especializacion declarada en tareas SQL mediante RLVR.
- Inferencia compatible con vLLM y OpenRouter (etiquetas del autor).

## Casos de uso

- Asistencia en desarrollo de software: el modelo puede generar y revisar codigo en pipelines de CI/CD, apoyandose en su capacidad de tool calling para invocar linters o ejecutar tests.
- Automatizacion de operaciones con bases de datos: su entrenamiento con RLVR sobre incidentes SQL lo hace adecuado para generar consultas, diagnosticar errores y proponer correcciones en entornos de datos.
- Agentes autonomos multi-paso: la etiqueta "agentic" y el soporte de function calling permiten integrarlo en frameworks de agentes que requieran planificacion y ejecucion de herramientas.
- Atencion al cliente automatizada: puede gestionar conversaciones multi-turno en ingles, chino y ruso, aunque la longitud de contexto no esta documentada y debe validarse.
- Generacion de contenido sin filtros editoriales: el caracter "unslop" reduce respuestas evasivas, util para borradores y lluvia de ideas en entornos controlados.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) permiten ejecutar el modelo en GPUs de gama media mediante llama.cpp u Ollama.
- Procesamiento de texto en ruso y chino: cubre casos de traduccion, resumen o extraccion de informacion en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un dataset denominado Tenet-Unslop-Arena-Bench, pero no se proporcionan puntuaciones numericas (MMLU, HumanEval, GSM8K u otras) en la model card consultada.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_S ~4,8 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB.
- GPU recomendadas: para Q4_K_M y Q5_K_M basta una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB; para Q8_0 se recomienda RTX 4070 Ti Super o superior; para f16, A100 40 GB, H100 o RTX 4090 con 24 GB (ajustado).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 con GPUs de 8-12 GB o superiores; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para pesos safetensors del modelo base), TGI y servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 | 8,03B | no disponible | Apache 2.0 | GGUF + safetensors | Abliterated, unslop, agentic |
| Llama 3.1 8B Instruct | 8,03B | 128K (segun Meta) | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial con salvaguardas |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa europea sin abliteration |
| Qwen2.5 7B Instruct | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue amplio, con alineacion estandar |

La comparativa se limita a parametros y licencia, ya que no hay benchmarks publicados para Tenet en la informacion disponible. Las cifras de contexto de los modelos alternativos corresponden a sus fichas oficiales y no se han verificado en este repositorio.

## Limitaciones y advertencias

- El proceso de "abliteration" y el caracter "uncensored" eliminan o reducen las salvaguardas de seguridad de Llama 3.1, lo que implica riesgo de generar contenido danino, ofensivo o ilegal sin filtros.
- Riesgo de alucinacion inherente a los modelos de 8B, agravado por la falta de datos de evaluacion publicados.
- La longitud de contexto no esta documentada; no debe asumirse la ventana de 128K de Llama 3.1 sin verificacion.
- El soporte multilingue se limita a ingles, chino y ruso; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin salvaguardas.
- El repositorio es una distribucion de cuantizaciones de terceros (mradermacher); la calidad de las cuantizaciones IQ y K-quants puede degradar el rendimiento respecto al modelo base en f16.
- No hay informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento, lo que dificulta la auditoria.
- El modelo no incluye pipeline declarado en Hugging Face, lo que puede complicar su uso directo con la libreria transformers sin configuracion manual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
