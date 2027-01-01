# ggufvault/Shield-Jev-1.0-9B-GGUF

## Resumen

Shield-Jev-1.0-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Shield-Jev-1.0-9B, desarrollado por ant-intl y convertida por ggufvault mediante llama.cpp. El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, con 9,41B de parametros (8.953.803.264 pesos) y capacidad de procesar entradas de imagen y texto (pipeline image-text-to-text), orientado a tareas de gestion de riesgos, cumplimiento normativo y modelos de decision. La lineage upstream apunta a baselabs/elephant-1.

La relevancia de esta publicacion radica en ofrecer los pesos en cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en runtimes locales como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que reduce los requisitos de VRAM frente a los pesos completos. El repositorio incluye ademas el proyector multimodal (mmproj) y una plantilla de chat ChatML con soporte de tool calling y modo de razonamiento.

La distribucion se publico el 20 de diciembre de 2026, con actualizaciones el 29 de diciembre de 2026, y acumula 1.273 descargas y 1 like. El idioma declarado es unicamente ingles y la licencia es "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9,41B segun model card; 8.953.803.264 de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una variante de transformer multimodal que combina procesamiento de texto e imagen dentro de un mismo pipeline image-text-to-text. Los pesos fueron convertidos a GGUF con llama.cpp mediante cuantizacion K-Quant estatica, generando los niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M. La model card menciona una arquitectura CMDA (Cumulative Multi-Domain Architecture) documentada en las figuras del modelo base, que ilustra el paradigma y el entrenamiento, aunque los detalles tecnicos de dicha arquitectura no se especifican en la informacion disponible.

El corpus de calibracion empleado por ggufvault es "bartowski_v6 / GGUFVault v6 Hybrid", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla busca cubrir chat multi-turno, function calling, matematicas con cadena de pensamiento y fragmentos de codigo. No se especifican datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La plantilla de chat es ChatML con stop tokens `<|im_end|>` y `<|im_start|>`, y el tokenizador reconoce marcadores de vision especiales (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`).

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con soporte de tokens especiales para imagen y, segun la plantilla Jinja, tambien para video.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con formato JSON en la plantilla de chat.
- Modo de razonamiento (thinking-ready), con plantilla ChatML preparada para etiquetas think.
- Capacidades orientadas a gestion de riesgos, cumplimiento (compliance) y toma de decisiones, segun las etiquetas declaradas.
- Capacidades de codigo y matematicas heredadas de la mezcla de calibracion (gsm8k, python_code_instructions), no verificadas con benchmarks publicados en la informacion disponible.
- Soporte multilingue limitado al ingles declarado.

## Casos de uso

- Revision de documentos con imagenes en cumplimiento normativo: el modelo puede analizar capturas, formularios escaneados o graficos junto con instrucciones de compliance, inocente gracias a su soporte image-text-to-text y a su orientacion declarada a gestion de riesgos.
- Automatizacion de triaje de incidentes: integrado via llama.cpp u Ollama en un backend de soporte, permite clasificar tickets y proponer acciones con tool calling para consultar sistemas internos de riesgo.
- Evaluacion asistida de decisiones financieras o de gestion: el modelo puede generar analisis estructurados de opciones con justificacion, usando la plantilla ChatML y el modo de razonamiento cuando la tarea requiera cadena de pensamiento.
- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo multimodal de ~9B en equipos de sobremesa sin conexion a la nube, reduciendo la exposicion de datos sensibles de compliance.
- Analisis de imagenes tecnicas y diagramas con preguntas en lenguaje natural: el proyector mmproj incluido permite pasar imagenes a LM Studio o Open WebUI y formular consultas sobre esquemas o graficos.
- Generacion de codigo y scripts de validacion reglamentaria: con el ejemplos de calibracion en codigo Python, el modelo puede asistir en la redaccion de reglas y scripts de comprobacion automatizada dentro de flujos de CI.
- Integracion en asistentes con herramientas: la plantilla soporta bloques de herramientas en el prompt del sistema, adecuada para agentes que necesiten invocar APIs de riesgo o bases de conocimiento y encadenar varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card del modelo cuantizado remite a figuras del modelo base (overview_paradigm.png, cmda_framework.png, grc_9b_dual.png) con resultados GRC 9B, pero no proporciona cifras de MMLU, HumanEval, GSM8K ni otros benchmarks; por tanto, no se reportan numeros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; como referencia orientativa, un modelo de ~9B en Q4_K_M suele requerir del orden de 5-6 GB de memoria, Q5_K_M entorno a 6,5-7 GB y Q6_K alrededor de 7,5-8 GB, mas el proyector mmproj para vision; estos valores son estimaciones no publicadas por el autor.
- GPU recomendadas: no especificadas por el autor; en funcion del tamano, encajan GPUs consumer con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) segun la cuantizacion, y GPUs de datacenter (A100, H100) para mayor throughput o contextos largos.
- Cabe en GPU consumer: si, segun la cuantizacion elegida; no esta confirmado explicitamente en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien compatible con transformers en el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion disponible; tampoco la model card propone alternativas directas. La unica referencia cercana es el modelo base sin cuantizar ant-intl/Shield-Jev-1.0-9B, con los mismos parametros (9,41B) y licencia "other", y las variantes iQuant del mismo autor.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Shield-Jev-1.0-9B-GGUF | 9,41B (8,95B en pesos) | no disponible | no disponible | other | GGUF, K-Quants (Q4_K_M a Q8_0) |
| ant-intl/Shield-Jev-1.0-9B | 9,41B | no disponible | no disponible | other | Safetensors (base) |
| ggufvault/Shield-Jev-1.0-9B-i1-GGUF | 9,41B | no disponible | no disponible | other | GGUF, iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| baselabs/elephant-1 | no disponible | no disponible | no disponible | no disponible | Lineage upstream |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se ha cuantificado en la model card; al tratarse de un modelo de ~9B orientado a decisiones y cumplimiento, conviene validar la salida con revision humana.
- Idiomas: solo ingles declarado; no hay garantia de rendimiento en castellano u otros idiomas.
- Contexto: la longitud de ventana no se especifica; no debe asumirse un contexto largo.
- Licencia: "other"; es necesario revisar el texto de licencia del modelo base para determinar si el uso comercial esta permitido.
- Vision y video: la plantilla Jinja contempla imagenes y videos, pero la model card solo declara multimodalidad con imagen; el soporte de video no esta confirmado.
- Cuantizacion: las cifras publicadas son previas a la cuantizacion; los K-Quants pueden degradar ligeramente el rendimiento respecto al modelo base.
- Estado del repositorio: 1 like y 1.273 descargas en la fecha de consulta; el proyecto es reciente y no cuenta con validacion externa amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Variante iQuant: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Lineage upstream: https://huggingface.co/baselabs/elephant-1
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
