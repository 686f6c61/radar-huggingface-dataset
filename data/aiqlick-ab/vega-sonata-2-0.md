# aiqlick-ab/vega-sonata-2.0

## Resumen

Vega Sonata 2.0 es un modelo de lenguaje de 9B parámetros desarrollado por AIQLick AB, especializado en tareas de recursos humanos y reclutamiento en sueco e inglés. Se construye sobre Qwen3.5-9B-Base mediante un proceso de preentrenamiento continuado con LoRA (rango 256, fusionado) sobre casi un millón de anuncios de empleo, CVs y taxonomías, seguido de post-entrenamiento con razonamiento en cada fila de datos.

El modelo está diseñado para razonar antes de responder, usar herramientas (tool calling), redactar y revisar textos de RRHH, explicar rankings de candidatos y seguir instrucciones de formato y longitud. Es una release de archivo: el propio autor recomienda migrar a versiones posteriores (vega-symphony-3.0 o vega-sonata-2.6-awq) para trabajo nuevo.

Su relevancia radica en ser un modelo pequeño (9B) especializado en un dominio de alto riesgo regulado por la EU AI Act (empleo), con licencia Apache-2.0 y pesos en BF16, lo que facilita su despliegue en infraestructura propia con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B-Base) |
| Parametros totales | 9.409.813.744 (~9.4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (pesos publicados); existen builds AWQ y W4A16 en el repositorio de la familia |
| Idiomas soportados | Sueco (sv) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base y aplica un preentrenamiento continuado con LoRA de rango 256 (fusionado posteriormente) sobre 930.992 anuncios de empleo, CVs y taxonomías en sueco e inglés (2.49B caracteres), junto con estatutos laborales suecos y actos de RRHH de la UE. Este resultado constituye el modelo base vega-sonata-base-2.0.

Posteriormente se realiza un post-entrenamiento con LoRA de rango 256 sobre aproximadamente 296.000 filas, con razonamiento en cada fila: diálogos de agente contra esquemas de herramientas reales, conocimiento de RRHH, planes de entrevista, redacción, ranking, seguimiento de instrucciones, datos públicos multi-turno de tool-use (NVIDIA Nemotron-Agentic-v1, CC BY 4.0; Toucan, Apache-2.0) y matemáticas. Los profesores fueron modelos de pesos abiertos (Qwen3.8-27B, gpt-oss-120b). El modelo emplea etiquetas think para el razonamiento interno antes de responder.

## Capacidades

- Generación de texto en sueco e inglés con razonamiento previo a la respuesta (etiquetas think).
- Tool calling / function calling con esquemas de herramientas reales.
- Razonamiento multi-paso y comportamiento de agente en diálogos multi-turno.
- Redacción y revisión de textos de RRHH (anuncios, descripciones de puesto, comunicaciones).
- Explicación de rankings de candidatos.
- Seguimiento estricto de instrucciones de formato y longitud.
- Capacidades matemáticas básicas.
- Procesamiento de imagen y texto (pipeline image-text-to-text según los tags del Hub).

## Casos de uso

- Redacción de anuncios de empleo: el modelo puede generar descripciones de puesto en sueco o inglés a partir de requisitos estructurados, manteniendo formato y longitud solicitados gracias a su entrenamiento en IFEval e IFBench.
- Explicación de rankings de candidatos: dado un conjunto de CVs y criterios, el modelo puede justificar por qué un candidato ocupa una posición determinada, con razonamiento explícito (etiquetas think) que facilita la auditoría humana.
- Agente de RRHH con tool calling: integrado en un pipeline con esquemas de herramientas reales (búsqueda de candidatos, consulta de taxonomías, generación de planes de entrevista), el modelo puede orquestar múltiples llamadas a herramientas en diálogos multi-turno.
- Planificación de entrevistas: a partir de una descripción de puesto y un CV, el modelo genera planes de entrevista estructurados con preguntas y criterios de evaluación.
- Revisión y corrección de textos de RRHH: el modelo puede revisar comunicaciones internas o externas para detectar inconsistencias de formato o contenido, aprovechando su entrenamiento en seguimiento de instrucciones.
- Asistencia en consultas sobre normativa laboral sueca: el modelo fue entrenado con estatutos laborales suecos y actos de RRHH de la UE, por lo que puede responder preguntas sobre marcos normativos (siempre con validación humana).
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de CVs o documentos escaneados en combinación con texto.

## Benchmarks y rendimiento

| Benchmark | Vega Sonata 2.0 | Vega Sonata 2.1 |
|---|---|---|
| HR-Bench v1 (media de la familia) | 64.4 | 72.9 |
| IFEval (prompt-level strict) | 0.791 | 0.841 |
| IFBench (strict) | 0.427 | 0.500 |

Un build de 4 bits de esta versión obtuvo 58.4 en HR-Bench. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19-20 GB para los pesos (9.4B parámetros × 2 bytes), más overhead de contexto KV cache para 32.768 tokens.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24GB) para BF16 con contexto reducido; para contexto completo de 32K se recomienda A100 40GB o superior.
- Cabe en GPU consumer: sí, en RTX 4090 (24GB) con BF16 y contexto moderado, o en GPUs de 16GB usando builds cuantizados (AWQ, W4A16) disponibles en la familia.
- Opciones de despliegue: vLLM 0.28 o superior (recomendado por el autor: `vllm serve aiqlick-ab/vega-sonata-2.0 --max-model-len 32768`), con límite de tokens de razonamiento configurado en el servidor. También compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Vega Sonata 2.0 | 9.4B | 32.768 | Apache-2.0 | RRHH y reclutamiento (sv/en) | Hugging Face |
| Qwen3.5-9B-Base | ~9B | no disponible | Apache-2.0 | Propósito general | Hugging Face |
| Vega Sonata 2.1 | ~9B | no disponible | Apache-2.0 | RRHH y reclutamiento (sv/en) | Hugging Face |
| Vega Symphony 3.0 | no disponible | no disponible | no disponible | RRHH y reclutamiento (modelo actual) | Hugging Face |

El modelo base Qwen3.5-9B-Base es el punto de partida sin especialización en RRHH; Vega Sonata 2.1 y Symphony 3.0 son versiones posteriores de la misma familia con mejores resultados en HR-Bench e IFEval/IFBench.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha realizado evaluación de equidad demográfica; el modelo refleja el lenguaje, formato y estereotipos de los CVs, anuncios y salidas de profesores presentes en los datos de entrenamiento.
- Riesgo de alucinación: puede afirmar hechos que no están en la entrada; es necesario validar la salida contra la fuente.
- Inyección de prompts: los textos de CVs, correos y anuncios son escritos por terceros y pueden contener instrucciones; nunca permitir que la salida del modelo ejecute acciones sin validación y aprobación.
- Limitaciones de idioma: solo sueco e inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el reclutamiento es un área de alto riesgo bajo la EU AI Act (empleo); el modelo es un componente, no un tomador de decisiones. No usar para rankear, rechazar o valorar a una persona solo a partir de su salida; mantener supervisión humana y registros. Las obligaciones de proveedor y desplegador recaen en el usuario.
- Privacidad: los datos de entrenamiento no se publican y pueden contener datos personales reales (nombres, correos, teléfonos). El modelo no ha sido probado para extracción de datos de entrenamiento; no usarlo para intentar recuperar datos personales.
- Fuera de alcance: decisiones automatizadas sobre personas, asesoramiento legal o médico, otros idiomas y chat público sin supervisión.
- Release de archivo: el autor recomienda usar vega-symphony-3.0 o vega-sonata-2.6-awq para trabajo nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.0
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-base-2.0
- Versión actual recomendada: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Última release 2.x (4-bit): https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- Build AWQ de 2.0: https://huggingface.co/aiqlick-ab/vega-sonata-2.0-awq
- Build W4A16 de 2.0: https://huggingface.co/aiqlick-ab/vega-sonata-2.0-w4a16
