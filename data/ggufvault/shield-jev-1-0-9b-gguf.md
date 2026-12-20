# ggufvault/Shield-Jev-1.0-9B-GGUF

## Resumen

Shield-Jev-1.0-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Shield-Jev-1.0-9B, desarrollado por ant-intl y distribuida por ggufvault. Se trata de un modelo de 9.410 millones de parametros (los metadatos del Hub reportan 8.953.803.264 pesos) basado en la arquitectura Qwen3_5ForConditionalGeneration, orientado a tareas de gestion de riesgos, cumplimiento normativo (compliance) y toma de decisiones asistida, segun las etiquetas de la model card.

El modelo acepta entradas de texto e imagen (pipeline image-text-to-text) y se distribuye en tres cuantizaciones estaticas K-Quant: Q6_K, Q5_K_M y Q4_K_M, generadas con llama.cpp. Su relevancia practica reside en que permite desplegar localmente un modelo multimodal de casi 9B en hardware de consumo mediante Ollama, LM Studio, llama.cpp o Jan, sin depender de APIs en la nube. El repositorio ocupa 22,0 GB e incluye los ficheros mmproj necesarios para el procesamiento de vision.

La model card indica que el modelo base proviene de la linea upstream baselabs/elephant-1 y que la cuantizacion se realizo con un corpus de calibracion hibrido (bartowski_v6) que combina chat multi-turno, tool calling, razonamiento matematico y codigo. La licencia es "other", lo que exige revisar los terminos del modelo original antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,41B (8.953.803.264 pesos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, una familia de transformers multimodales que procesa texto e imagen mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y tambien soporta video (`<|video_pad|>`) segun la plantilla Jinja2 embebida en el GGUF. El modelo base se presenta como un "decision model" con enfasis en risk management y compliance, y la model card hace referencia a un framework denominado CMDA y a resultados Grc 9B dual, sin detallar la composicion exacta del dataset de entrenamiento ni el numero de tokens.

Para la cuantizacion, ggufvault empleo el corpus de calibracion bartowski_v6, un mix hibrido que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus estratifica chat multi-turno, function/tool calling, chain-of-thought matematico y fragmentos de codigo, con el objetivo de preservar el comportamiento en esas cuatro areas tras la cuantizacion. No se describe el uso de RLHF o DPO en la informacion disponible. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con tokens de parada `<|im_end|>` y `<|im_start|>`, y es compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes (image-text-to-text) mediante ficheros mmproj; la plantilla tambien contempla entradas de video.
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON, documentado en la model card.
- Modo "thinking-ready" en la plantilla de chat (etiquetas think), orientado a razonamiento previo a la respuesta.
- Razonamiento matematico y resolucion de problemas tipo GSM8K, reforzado por el corpus de calibracion.
- Generacion y asistencia de codigo, con instrucciones de Python incluidas en el corpus de calibracion.
- Aplicaciones de analisis de riesgo, cumplimiento normativo y soporte a decisiones, segun las etiquetas del modelo.
- Capacidad multilingue limitada al ingles (unico idioma declarado).

## Casos de uso

- Revision de cumplimiento normativo asistida: el modelo puede analizar documentos y politicas en ingles, clasificar riesgos y proponer acciones correctivas, aprovechando su orientacion declarada a compliance y risk management.
- Analisis de imagenes para auditoria: gracias al soporte multimodal (mmproj), puede extraer informacion de capturas, formularios o diagramas y combinarla con texto para generar informes de evaluacion de riesgos.
- Asistente de toma de decisiones con tool calling: integrado en un flujo de agentes, el modelo puede invocar funciones JSON para consultar bases de datos de riesgos o sistemas de ticketing y devolver recomendaciones estructuradas.
- Chatbot interno de soporte en ingles: con la plantilla ChatML y el modo thinking, puede gestionar conversaciones multi-turno con razonamiento previo, adecuado para equipos de operaciones que necesitan respuestas justificadas.
- Generacion de codigo de automatizacion de controles: el corpus de calibracion incluye instrucciones de Python, por lo que el modelo puede redactar scripts de validacion o extraccion de datos en pipelines de auditoria.
- Despliegue local en estaciones de trabajo sin conexion: al estar en GGUF con cuantizaciones Q4_K_M a Q6_K, puede ejecutarse en Ollama o LM Studio en equipos con GPU de consumo, util en entornos con requisitos de confidencialidad.
- Prototipado de agentes de analisis documental: combinando vision y tool calling, se puede construir un agente que lea facturas o contratos escaneados y consulte APIs internas para verificar datos.

## Benchmarks y rendimiento

La model card del repositorio GGUF no publica tablas numericas de benchmarks; solo incluye imagenes de referencia copiadas del modelo base (overview_paradigm.png, cmda_framework.png y grc_9b_dual.png) sin cifras textuales. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de vision): Q6_K en torno a 7-8 GB, Q5_K_M en torno a 6-7 GB, Q4_K_M en torno a 5-6 GB; el repositorio completo ocupa 22,0 GB.
- GPU recomendadas: A100 o H100 para despliegue de mayor throughput; RTX 4090 (24 GB) para inferencia comoda en Q6_K; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M; en 12 GB o mas con Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield-Jev-1.0-9B-GGUF | 9,41B | no disponible | Si (imagen/video) | other | GGUF en HF |
| ant-intl/Shield-Jev-1.0-9B (base) | 9,41B | no disponible | Si | other | safetensors en HF |
| baselabs/elephant-1 (upstream) | no disponible | no disponible | no disponible | no disponible | HF |
| Qwen3 8B (referencia de familia) | ~8B | no disponible en esta ficha | no | no disponible | HF |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; los modelos comparables no estan documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso en castellano u otros idiomas degradara la calidad.
- La licencia "other" no especifica permisos de uso comercial en la informacion disponible; es obligatorio revisar los terminos del modelo base ant-intl/Shield-Jev-1.0-9B antes de desplegarlo en produccion.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en dominios regulados (compliance, risk management) donde las respuestas deben verificarse contra fuentes normativas.
- La cuantizacion K-Quant introduce perdida de precision frente al modelo base; Q4_K_M es la opcion mas agresiva y puede afectar a tareas de razonamiento y vision.
- No se documenta la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos sin validacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento de estas cuantizaciones.
- El soporte de video aparece en la plantilla pero no se detalla su calidad ni requisitos de memoria.
- La model card no incluye datos de sesgos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Linea upstream: https://huggingface.co/baselabs/elephant-1
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
