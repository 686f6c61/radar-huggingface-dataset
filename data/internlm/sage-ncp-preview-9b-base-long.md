# internlm/Sage-NCP-Preview-9B-Base-Long

## Resumen

Sage-NCP-Preview-9B-Base-Long es un modelo de lenguaje de 8.896.602.394 parámetros (8,90B) desarrollado por InternLM, publicado el 22 de diciembre de 2026 bajo licencia Apache 2.0. Se trata de una extension del checkpoint Base de la familia Sage-NCP-Preview-9B que amplia la ventana de contexto de 8.192 a 262.144 tokens mediante un entrenamiento continuado de 3.000 pasos con YaRN.

Su rasgo diferencial es la arquitectura Sage, que combina la prediccion clasica del siguiente token con Next Concept Prediction (NCP): cada concepto representa un bloque de cuatro tokens, que el predictor estima antes de que el decodificador genere esos cuatro tokens uno a uno. La arquitectura es hibrida, con capas Gated DeltaNet y Multi-head Latent Attention (MLA) intercaladas en bloques de cuatro.

Este checkpoint se utilizo para inicializar Base-Agentic y forma parte de una familia que incluye variantes Base, Instruct, Agent y Blender. Es relevante ahora porque combina contexto de 262.144 tokens con una arquitectura lineal-recurrente (Gated DeltaNet) en un modelo de 9B, un perfil adecuado para despliegue en entornos con requisitos de memoria moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (hibrida: Gated DeltaNet + MLA + Next Concept Prediction) |
| Parametros totales | 8.896.602.394 (8,90B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card solo documenta carga en FP32/BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 35,6 GB; pesos almacenados en FP32) |

Datos adicionales de arquitectura: dimension oculta 4.096, dimension feed-forward 12.288, 248.320 filas de embedding de tokens, 32 codebooks NCP de 128 vectores de 128 dimensiones cada uno, y codificacion posicional YaRN con escalado 32x desde 8.192 tokens.

## Arquitectura y entrenamiento

El modelo se compone de tres modulos: un codificador de tokens de 8 capas (un embedding por token), un predictor de conceptos de 16 capas (un estado pooled por cada cuatro tokens) y un decodificador de tokens de 8 capas que recibe tanto los estados de token como las predicciones de concepto alineadas causalmente. El predictor usa 32 codebooks con 128 vectores de 128 dimensiones; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada, cuya concatenacion produce un vector de concepto de 4.096 dimensiones. Cada bloque de cuatro capas consta de tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que transportan informacion del codificador y del predictor al decodificador. Gated DeltaNet usa 16 cabezas de query/key, 32 cabezas de valor y 128 dimensiones por cabeza; MLA usa 24 cabezas con rango de query 1.536 y rango de key/value 512.

El checkpoint Base combina los pesos de los pasos de mid-training 68.000, 76.000 y 92.000. Para el entrenamiento de contexto largo se aplico YaRN a las dimensiones rotatorias de las capas MLA con factor de escalado 32 y base RoPE de 10.000.000, durante 3.000 pasos, cada uno con 128 secuencias de 262.144 tokens, lo que supone 100,66 mil millones de posiciones de token procesadas (incluido padding). No se documenta en la informacion disponible el uso de RLHF, DPO ni datos especificos de composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento de contexto largo: ventana de 262.144 tokens, adecuada para documentos extensos, libros completos o conversaciones muy largas.
- Prediccion de conceptos a nivel de bloques de cuatro tokens como mecanismo interno de modelado; no es una capacidad de usuario directa sino un componente arquitectonico.
- Capacidades conversacionales: la etiqueta "conversational" aparece en los metadatos del modelo.
- Ejecucion multilingue limitada a ingles y chino (no se declaran otros idiomas).
- No se documenta soporte de tool calling, function calling, agentes, multimodalidad (vision/audio) ni modo de razonamiento explicito en la model card de este checkpoint; la variante Agent de la familia cubre escenarios agenticos.
- La model card no documenta etiquetas think ni modo thinking para este checkpoint.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar entradas de hasta 262.144 tokens, lo que permite tareas como resumen de libros completos, analisis de contratos largos o extraccion de informacion de repositorios de codigo en una sola pasada sin troceado.
- Generacion y continuacion de texto de dominio general en ingles y chino: util como modelo base para fine-tuning posterior o para tareas de completado de texto con prompts de contexto largo.
- Preparacion de datos y etiquetado de contexto largo: al dar cabida a documentos completos, sirve para clasificar, resumir o anotar corpus extensos en pipelines de preprocesamiento.
- Evaluacion e investigacion de arquitecturas hibridas: sirve como objeto de estudio de la combinacion Gated DeltaNet + MLA + Next Concept Prediction y del escalado de contexto con YaRN.
- Inicializacion de modelos especializados: el checkpoint Base-Long se uso para inicializar Base-Agentic, por lo que es punto de partida natural para el desarrollo de variantes agenticas o de chat.
- Preguntas y respuestas sobre conocimiento abierto en ingles: las evaluaciones del autor (NQ-Open con ventana de 8.192 tokens) muestran que el modelo puede responder preguntas factuales sin pasajes recuperados, aunque con un F1 orientativo de 26,51.
- Tareas de evaluacion academica en chino: C-Eval (70,88 de precision) indica un nivel razonable para tareas de conocimiento en chino a ventana corta.
- Despliegue con vLLM o LMDeploy: la model card documenta flujos de inferencia con estas herramientas, lo que permite integrarlo en servicios de generacion de texto con batching.

## Benchmarks y rendimiento

| Checkpoint | C-Eval (accuracy) | NQ-Open (F1) |
|---|---:|---:|
| Base-Long | 70,88 | 26,51 |
| Base-Agentic | 69,02 | 23,39 |

Condiciones de evaluacion indicadas por el autor: ambas tareas se ejecutaron con ventana de 8.192 tokens, BF16, cinco ejemplos por prompt, escala 0-100. C-Eval cubre 1.346 preguntas de validacion en 52 materias (se elige la letra de respuesta mas probable, desempates por orden de opcion). NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy y limite de 256 tokens generados; se puntua la primera linea no vacia y se toma el mayor F1 normalizado por token entre las respuestas de referencia.

No se han publicado resultados de benchmarks de contexto largo ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB solo para pesos (8,896B x 2 bytes), mas overhead de activaciones y cache de estado; con contexto de 262.144 tokens el consumo de memoria asociado al estado/KV puede ser elevado, aunque Gated DeltaNet reduce el coste respecto a atencion completa clásica. No hay cifras oficiales de VRAM total en la informacion disponible.
- En FP32 los pesos ocupan aproximadamente 35,6 GB, coincidiendo con el tamano del repositorio.
- GPU recomendadas: no se especifican en la model card; por tamano encajan GPU de 24 GB o 48 GB en BF16 (por ejemplo A6000, L40S, A40) y GPU de centro de datos (A100, H100) para contexto largo o FP32.
- Cabe en GPU de consumo en BF16 en tarjetas de 24 GB (por ejemplo RTX 4090), con margen ajustado para contexto reducido; no cabe en tarjetas de 16 GB sin cuantizacion adicional.
- Opciones de despliegue documentadas: Transformers (con trust_remote_code y recomputacion completa del prefijo en cada paso de decodificacion, sin cache), LMDeploy y vLLM. Las etiquetas de cuantizacion no estan documentadas en la informacion disponible.
- La implementacion de Transformers espera entradas sin padding y llama a `use_cache=False` en el ejemplo de la model card.
- Dependencias indicadas: Python 3.12, torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1. Requiere GPU CUDA con soporte BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Publicacion |
|---|---:|---|---|---|
| Sage-NCP-Preview-9B-Base-Long | 8,90B | 262.144 | Apache 2.0 | Dic 2026 |
| Sage-NCP-Preview-9B-Base | no disponible en esta ficha | 8.192 | Apache 2.0 | no disponible |
| Sage-NCP-Preview-9B-Base-Agentic | no disponible en esta ficha | no disponible | Apache 2.0 | no disponible |

La model card menciona tambien variantes Instruct, Agent y Blender de la misma familia, pero no se dispone de sus especificaciones en la informacion proporcionada. No se documentan comparativas con modelos de otros autores. Comparativa con modelos de terceros: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado predominantemente en ingles y chino, es esperable un rendimiento inferior en otros idiomas, aunque esto no se cuantifica en la informacion disponible.
- Riesgo de alucinacion: no se documenta evaluacion de alucinacion; como modelo Base (no Instruct) no incorpora alineacion conversacional, por lo que su uso directo en tareas de respuesta requiere prompts adecuados o fine-tuning.
- Idiomas: solo en y zh; no se garantiza comportamiento correcto en castellano.
- Licencia: Apache 2.0, permite uso comercial con las condiciones habituales de atribucion y aviso de cambios; no se indican restricciones adicionales especificas.
- Requiere `trust_remote_code=True` por el codigo personalizado (SageNCPForCausalLM), lo que implica ejecutar codigo del autor y revisarlo antes en produccion.
- La implementacion de Transformers recomputa el prefijo completo en cada paso y desactiva la cache en el ejemplo, por lo que la generacion es lenta con Transformers; para produccion se recomienda LMDeploy o vLLM.
- Los pesos se almacenan en FP32 (35,6 GB), lo que eleva el requisito de almacenamiento en disco.
- El cambio de comportamiento introducido por YaRN a factor 32 puede degradar el rendimiento en tareas de ventana corta respecto al checkpoint Base; hay que validar el rendimiento en la longitud de contexto real de cada aplicacion.
- Los benchmarks publicados solo cubren ventana corta (8.192 tokens); no hay datos de rendimiento en contexto de 262.144 tokens.
- La model card no documenta cuantizaciones oficiales, lo cual limita el despliegue en GPU de menor memoria.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Base-Agentic: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- requirements.txt: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long/blob/main/requirements.txt
- Paper (arXiv): 2609.10715 (no se proporciona URL directa en la informacion disponible)
