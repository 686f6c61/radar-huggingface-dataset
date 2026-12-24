# internlm/Sage-NCP-Preview-9B-Base-Agentic

## Resumen

Sage-NCP-Preview-9B-Base-Agentic es un modelo base de 8,90 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory) con una arquitectura propia denominada Sage, que combina la prediccion clasica del siguiente token con una innovacion llamada Next Concept Prediction (NCP). En NCP, cada concepto agrupa bloques de cuatro tokens: un codificador resume los estados ocultos de tokens 1-4 y un predictor estima la representacion conceptual de los tokens 5-8, que el decodificador utiliza para generar esos cuatro tokens uno a uno.

El checkpoint parte de Sage-NCP-Preview-9B-Base-Long (paso 3.000) y se entrena durante 19.000 pasos adicionales sobre una mezcla de trayectorias de agentes y conocimiento general, alcanzando el paso 22.000. Conserva la ventana de contexto de 262.144 tokens y la configuracion YaRN del modelo Base-Long, lo que lo hace adecuado para tareas de contexto largo y flujos agénticos de varios pasos.

Su relevancia actual radica en ser una de las primeras implementaciones publicadas de prediccion multi-token por conceptos sobre una arquitectura hibrida de Gated DeltaNet y Multi-head Latent Attention (MLA), distribuida con licencia Apache 2.0. No obstante, el propio autor documenta una ligera degradacion en tareas de conocimiento (C-Eval y NQ-Open) respecto a Base-Long tras el entrenamiento con trayectorias de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sage con Next Concept Prediction (NCP): encoder de 8 capas, predictor de conceptos de 16 capas y decoder de 8 capas; bloques de 3 capas Gated DeltaNet + 1 capa Multi-head Latent Attention (MLA) |
| Parametros totales | 8,90 mil millones (8.896.602.394 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (YaRN con escalado 32x desde 8.192 tokens) |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en FP32; el ejemplo oficial usa BF16) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 35,6 GB), requiere `trust_remote_code` |

Datos arquitectonicos adicionales: dimension oculta 4.096, dimension feed-forward 12.288, Gated DeltaNet con 16 cabezas de query/key, 32 cabezas de valor y 128 dimensiones por cabeza, MLA con 24 cabezas con rango de query 1.536 y rango de key/value 512, 248.320 filas en el embedding de tokens, y 32 codebooks de 128 vectores de 128 dimensiones para el predictor de conceptos. La clase de arquitectura es `SageNCPForCausalLM`.

## Arquitectura y entrenamiento

Sage fusiona dos mecanismos de prediccion. Por un lado, la prediccion clasica del siguiente token; por otro, NCP, en la que el encoder promedia los estados ocultos de cada bloque de cuatro tokens para formar un concepto y el predictor estima la representacion del siguiente bloque. El predictor emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones, y una cabeza separada puntua los vectores de cada codebook para calcular una suma ponderada; la concatenacion de las 32 sumas produce un vector conceptual de 4.096 dimensiones. El decoder combina los estados de los tokens con las predicciones conceptuales alineadas causalmente.

La arquitectura hibrida intercala tres capas Gated DeltaNet (un modelo de espacio de estados con decaimiento) por cada capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y el predictor al decoder. El modelo parte de un preentrenamiento de 20 billones de tokens, seguido de un ajuste con mayor proporcion de codigo, matematicas y preguntas cientificas, del que se promediaron tres checkpoints intermedios para obtener la version Base. Posteriormente se aplico YaRN para extender el contexto a 262.144 tokens y, finalmente, 19.000 pasos adicionales sobre trayectorias de agentes hasta el paso 22.000. El autor no indica si hubo RLHF o DPO en este checkpoint base; las etiquetas de la model card solo mencionan preentrenamiento continuado y contexto largo.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 262.144 tokens.
- Prediccion de conceptos por bloques de cuatro tokens mediante NCP, integrada en el proceso generativo.
- Soporte de trayectorias agénticas: el prompt puede incluir acciones y observaciones previas para continuar un flujo, con la aplicacion anfitriona ejecutando las llamadas a herramientas y devolviendo los resultados.
- Razonamiento de varios pasos orientado a agentes, dado su entrenamiento sobre trayectorias de agentes.
- Capacidades multilingues limitadas a ingles y chino.
- Conocimiento general, codigo, matematicas y preguntas cientificas reforzados en el ajuste intermedio (segun el autor).
- No se documentan capacidades de vision, audio, modo thinking ni function calling nativo con formato especifico; el soporte de herramientas se plantea a nivel de prompt.
- Descodificacion greedy soportada; el autor no menciona decodificacion especulativa ni modos de thinking.

## Casos de uso

- Agentes autonomos de varios pasos en contexto largo: el modelo puede mantener una trayectoria con acciones y observaciones previas dentro de los 262.144 tokens de contexto y proponer la siguiente accion, con el anfitrion ejecutando la herramienta y realimentando el resultado.
- Investigacion sobre prediccion multi-token: sirve como referencia reproducible en Apache 2.0 para experimentar con NCP y comparar frente a transformers clasicos en la misma tarea.
- Analisis de documentos extensos en ingles o chino: la ventana de 262.144 tokens permite procesar contratos, informes o codigo fuente largo sin troceado agresivo.
- Asistentes tecnicos bilingues EN/ZH: util para bases de conocimiento y atencion tecnica en chino e ingles en una misma sesion, limitado a esos dos idiomas.
- Generacion de codigo y asistencia en matematicas: el ajuste intermedio incrementa la proporcion de codigo y matemáticas, por lo que es viable como base para tareas de programacion y calculo simbólico con prompts estructurados.
- Punto de partida para ajuste fino (SFT/DPO): al ser un checkpoint base con licencia Apache 2.0 y `trust_remote_code`, un equipo puede derivar un modelo instruct o de agente propio sin coste de licencia.
- Evaluacion de modelos hibridos DeltaNet/MLA en produccion: util para benchmarking de throughput y memoria frente a transformers densos en despliegues con peticiones de contexto muy largo.

## Benchmarks y rendimiento

El autor publica dos resultados comparando Base-Long frente a Base-Agentic (ventana de 8.192 tokens, BF16, cinco ejemplos por prompt, escala 0-100):

| Checkpoint | C-Eval (accuracy) | NQ-Open (F1) |
|---|---:|---:|
| Base-Long | 70,88 | 26,51 |
| Base-Agentic | 69,02 | 23,39 |

C-Eval cubre las 1.346 preguntas de validacion de 52 asignaturas, eligiendo la letra mas probable y desempatando por orden de opcion. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy, limite de 256 tokens generados y F1 normalizado sobre la primera linea no vacia. El resultado muestra una caida de 1,86 puntos en C-Eval y 3,12 en NQ-Open tras el entrenamiento con trayectorias de agentes, lo que sugiere un compromiso entre capacidades agénticas y conocimiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~18 GB solo para pesos de un modelo de 8,9B (35,6 GB en el repo por estar almacenado en FP32); con cache y activaciones, un minimo realista de 24 GB para contextos cortos.
- Contexto largo: con 262.144 tokens la memoria de la cache crece notablemente; no se publican cifras de memoria por token, por lo que el despliegue en contexto maximo puede requerir GPU de 80 GB o paralelismo de tensor.
- GPU recomendadas: A100/H100 80 GB para contexto largo y produccion; RTX 4090 24 GB viable en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16/FP8; en tarjetas de 12-16 GB seria necesario cuantizar, aunque no se documentan checkpoints cuantizados oficiales.
- Opciones de despliegue: Transformers 5.18.0 con Python 3.12, `torch 2.9.1`, `accelerate 1.12.0`, `flash-linear-attention 0.5.1` y `fla-core 0.5.1`, con `trust_remote_code=True`; el autor incluye instrucciones para LMDeploy. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor advierte que la implementacion en Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de descodificacion, y el ejemplo usa `use_cache=False`, lo que reduce el rendimiento y dificulta el uso en tiempo real.
- Variables de entorno relevantes: el autor recomienda desactivar `SAGE_NCP_TE_RMS`, `TE_MLA_PROJ`, `GDN_TE_OUT_NORM`, `TE_MLP_FC1`, `MLA_TE_INPUT_NORM`, `TE_FINAL_NORM`, `FA3` y `COMPILE_CROSS_ROUTER` para usar las rutas PyTorch incluidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento publicado |
|---|---:|---|---|---|---|
| Sage-NCP-Preview-9B-Base-Agentic | 8,90B | 262.144 | Apache 2.0 | EN, ZH | C-Eval 69,02; NQ-Open 23,39 |
| Sage-NCP-Preview-9B-Base-Long | 8,90B | 262.144 | Apache 2.0 | EN, ZH | C-Eval 70,88; NQ-Open 26,51 |
| Sage-NCP-Preview-9B-Base | 8,90B | no disponible | Apache 2.0 | EN, ZH | no disponible |
| Sage-NCP-Preview-9B-Instruct | 8,90B | no disponible | Apache 2.0 | EN, ZH | no disponible |
| Sage-NCP-Preview-9B-Agent | 8,90B | no disponible | Apache 2.0 | EN, ZH | no disponible |

Todas las variantes comparten autor (InternLM) y familia; no se han facilitado comparativas frente a modelos de otros desarrolladores. No disponible para comparar con alternativas externas.

## Limitaciones y advertencias

- Degradacion documentada de conocimiento general tras el entrenamiento con trayectorias de agentes: C-Eval cae de 70,88 a 69,02 y NQ-Open de 26,51 a 23,39 frente a Base-Long.
- Cobertura lingüistica limitada a ingles y chino; no hay declaracion de soporte para castellano u otros idiomas.
- Es un checkpoint base, no un modelo alineado para instrucciones: no se documenta RLHF/DPO ni filtros de seguridad, por lo que el riesgo de alucinacion en uso conversacional es alto.
- La implementacion en Transformers recibe entradas sin padding y recalcula el prefijo en cada paso; sin cache de atencion, la latencia en contexto largo es elevada.
- Requiere `trust_remote_code` y codigo personalizado (`SageNCPForCausalLM`), con dependencias especificas (`flash-linear-attention`, `fla-core`), lo que complica la portabilidad a otros runtimes.
- Los pesos se almacenan en FP32 (35,6 GB), aunque el ejemplo oficial usa BF16; no hay cuantizaciones oficiales publicadas.
- El repositorio tiene solo 2 descargas y 0 likes en el momento de la consulta: es una preview, con posible inestabilidad de API y cambios futuros.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar en el momento del despliegue si el codigo remoto (`trust_remote_code`) incorpora licencias adicionales.

## Enlaces

- Modelo: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Base-Long: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic/blob/main/requirements.txt
- Paper: arXiv:2609.10715 (referenciado en las etiquetas del Hub; no se ha incluido URL directa en la informacion proporcionada)
