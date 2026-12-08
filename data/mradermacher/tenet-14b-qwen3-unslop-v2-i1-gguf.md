# mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-14B-Qwen3-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-14B-Qwen3-Unslop-v2, un ajuste fino sobre la familia Qwen3 desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. El modelo parte de una base Qwen3 de aproximadamente 14,77 mil millones de parámetros y está orientado a tareas de razonamiento, uso de herramientas (tool calling), generación de código y flujos agénticos, con soporte declarado para modo thinking mediante etiquetas think.

La relevancia de esta ficha reside en que se trata de la distribución práctica del modelo: los pesos originales en safetensors no son accesibles para la mayoría de desarrolladores con hardware consumer, mientras que esta versión ofrece cuantizaciones con imatrix desde IQ1_S (3,7 GB) hasta Q6_K (12,2 GB), lo que permite desplegarlo en GPUs de gama alta consumer y en configuraciones de CPU con llama.cpp. El autor del modelo base documenta un pipeline de entrenamiento con GRPO y datasets propios orientados a razonamiento contrastivo, evaluación tipo arena y tareas SQL.

La licencia es Apache 2.0, lo que facilita el uso comercial. Los idiomas declarados en la model card son inglés, chino y ruso; el castellano no figura entre los idiomas soportados de forma explícita. La información técnica disponible es limitada: no se publican resultados de benchmarks ni detalles completos de la arquitectura más allá de su ascendencia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3); detalles completos no disponibles |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de la familia Qwen3, por lo que hereda la arquitectura transformer decoder-only característica de esa serie, con 14,77 mil millones de parámetros. La model card del cuantizador no reproduce los detalles arquitectónicos del modelo original (número de capas, dimensión oculta, cabezas de atención, tipo de atención), por lo que esos datos deben consultarse en la ficha del modelo base.

En cuanto al entrenamiento, las etiquetas y datasets asociados indican el uso de GRPO (Group Relative Policy Optimization) junto con tres conjuntos de datos propios: Tenet-Contrast-TriAnchor (razonamiento contrastivo con anclajes), Tenet-Unslop-Arena-Bench (evaluación tipo arena) y Tenet-Incident-SQL-RLVR (tareas SQL con refuerzo verificable). Las etiquetas mencionan también fp8, vllm y openrouter, lo que sugiere que el modelo se distribuye y evalúa en infraestructura de inferencia estándar. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset. La cuantización i1 utiliza un fichero imatrix generado por el cuantizador para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y razonamiento multi-paso.
- Generación y asistencia de código, con etiqueta específica de coding.
- Uso de herramientas y function calling (tool-use).
- Flujos agénticos (agentic) con planificación y ejecución de pasos.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Compatibilidad con endpoints estándar (endpoints_compatible) y despliegue en vLLM.
- Cuantizaciones disponibles para ejecución en CPU/GPU con llama.cpp y derivados.

## Casos de uso

- Asistente de código en IDE: el modelo puede completar funciones, explicar fragmentos y proponer refactorizaciones; su etiqueta de coding y su tamaño de 14 B permiten ejecutarlo en una RTX 4090 con cuantización Q4_K_M (9,1 GB) manteniendo calidad razonable.
- Agente de automatización con tool calling: integrado en un orquestador que exponga funciones como búsqueda web, ejecución de SQL o llamadas a APIs, el modelo puede encadenar pasos y decidir qué herramienta invocar en cada turno.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en tareas de diagnóstico y generación de consultas; útil para asistentes de operaciones que traducen lenguaje natural a SQL y explican resultados.
- Razonamiento asistido en documentación técnica: con modo thinking, el modelo puede descomponer problemas de arquitectura o depuración y mostrar el razonamiento intermedio antes de la respuesta final.
- Despliegue en local para privacidad de datos: las cuantizaciones IQ4_XS (8,2 GB) y Q4_K_S (8,7 GB) caben en GPUs consumer de 12-16 GB, lo que permite usar el modelo en entornos sin conexión o con datos sensibles.
- Evaluación comparativa interna: al estar disponible en múltiples cuantizaciones, sirve para medir el impacto de la precisión en tareas de razonamiento y código dentro de un pipeline de evaluación propio.
- Prototipado rápido con llama.cpp u Ollama: el formato GGUF y el fichero imatrix facilitan probar el modelo en portátiles y estaciones de trabajo sin GPU dedicada, a costa de latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4 GB con IQ1_S (3,7 GB de pesos) hasta ~13-14 GB con Q6_K (12,2 GB), añadiendo overhead de contexto KV.
- Cuantizaciones recomendadas para equilibrio calidad/tamaño: IQ4_XS (8,2 GB) y Q4_K_M (9,1 GB); el propio cuantizador marca Q4_K_M como "fast, recommended".
- GPU consumer: RTX 4090 (24 GB) puede ejecutar Q6_K con contexto amplio; RTX 4080/4070 Ti (16 GB) admiten Q5_K_M (10,6 GB); RTX 3060/4060 Ti (12 GB) admiten IQ4_XS o Q4_K_M con contexto moderado.
- GPU profesional: A100, H100 y L40S pueden ejecutar la versión fp8 del modelo base en vLLM; las cuantizaciones GGUF se benefician de llama.cpp con offload parcial.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM y TGI.
- Latencia y throughput: no disponibles; dependerán de la cuantización, el hardware y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 (este) | 14,77 B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste fino sobre Qwen3 con GRPO y datasets propios |
| Qwen3-14B | ~14 B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | safetensors, GGUF | Modelo base de referencia de la familia |
| Qwen2.5-14B-Instruct | ~14,7 B | 32.768 tokens (referencia habitual de la familia) | Apache 2.0 | safetensors, GGUF | Generación anterior, ampliamente desplegada |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica benchmarks del ajuste fino. La comparación con Qwen3-14B es la más directa por ascendencia, pero no se dispone de datos que permitan afirmar mejoras medibles.

## Limitaciones y advertencias

- No se han publicado benchmarks; no hay evidencia cuantitativa de que el ajuste fino supere al modelo base en tareas estándar.
- Idiomas declarados limitados a inglés, chino y ruso; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de 14 B, especialmente en modo thinking con cadenas de razonamiento largas.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; el propio cuantizador advierte que IQ1_S es "for the desperate" y Q2_K_S tiene "very low quality".
- El modo thinking puede incrementar la latencia y el consumo de tokens; conviene desactivarlo en tareas simples.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones del modelo base Qwen3 y de los datasets utilizados por el autor.
- El repositorio ocupa 170,7 GB por incluir todas las cuantizaciones; la descarga selectiva es imprescindible.
- La información sobre contexto máximo y arquitectura interna no está disponible en la ficha del cuantizador; verificar en el modelo base antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24705758
