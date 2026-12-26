# ggufvault/Shield-Jev-1.0-9B-i1-GGUF

## Resumen

Shield-Jev-1.0-9B-i1-GGUF es la cuantizacion en formato GGUF del modelo Shield-Jev-1.0-9B de ant-intl, publicada por ggufvault el 20 de diciembre de 2026 y actualizada el 24 del mismo mes. El modelo base es un transformer de 9.410 millones de parametros (8.953.803.264 segun los metadatos del Hub) con arquitectura `Qwen3_5ForConditionalGeneration`, orientado a generacion de texto en ingles y especializado en tareas de gestion de riesgos, cumplimiento normativo y modelos de decision, segun las etiquetas del repositorio.

La relevancia de esta publicacion es practica: los pesos originales se distribuyen en safetensors y no son directamente ejecutables en portatiles o entornos sin GPU. Esta edicion i1 aplica cuantizacion no lineal `IQ4_XS` con proteccion de tensores de salida y embedding en `Q8_0`, calibrada con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, codigo y chain-of-thought), lo que permite ejecutar el modelo en llama.cpp, Ollama, LM Studio y Jan con un consumo de memoria muy inferior al de los pesos en punto flotante.

El repo ocupa 6,1 GB e incluye la plantilla de chat ChatML copiada del modelo base, lista para invocacion con `--jinja`. No se han publicado resultados de benchmarks en la informacion disponible de este repositorio de cuantizacion; la model card remite a las figuras de rendimiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, licencia Qwen 3.5) |
| Parametros totales | 9,41 B (badge de la model card); 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` con tensores de salida y embedding en `Q8_0`; versiones alternativas `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` en ggufvault/Shield-Jev-1.0-9B-GGUF |
| Idiomas soportados | ingles (`en`) |
| Licencia | `other` (no se detallan condiciones comerciales) |
| Formato de pesos | GGUF (llama.cpp), plantilla Jinja2 ChatML embebida |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, es decir, la implementacion de Qwen 3.5 para generacion condicional. La model card menciona una linea ascendente baselabs/elephant-1 y un marco de entrenamiento denominado CMDA, ilustrado en las figuras de la ficha del modelo base, pero no describe en detalle la composicion del dataset ni el numero de tokens de entrenamiento. Tampoco especifica si hubo fases de RLHF o DPO.

El proceso de cuantizacion es el aspecto tecnico documentado con mayor detalle. ggufvault usa quantizacion no lineal `IQ*` (iMatrix) con un perfil de proteccion de tensores denominado `kaggle_27b_q8`, que mantiene en `Q8_0` los tensores de salida (`lm_head`) y de embedding para reducir la degradacion de calidad que habitualmente produce la cuantizacion agresiva en esas capas. La calibracion se realizo con el corpus `bartowski_v6`, una mezcla estratificada que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, function calling, matematicas con razonamiento paso a paso y fragmentos de codigo. Este perfil busca minimizar el error de cuantizacion en los dominios que el modelo base trata habitualmente.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Razonamiento orientado a gestion de riesgos, cumplimiento normativo y toma de decisiones, segun las etiquetas y el proposito declarado del modelo.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON, tal como documenta la model card.
- Compatibilidad con modo thinking: la plantilla de chat se describe como "Thinking-Ready" y usa el formato nativo de Qwen 3.5.
- Capacidad de codigo y matematicas heredada del modelo base, aunque la model card no detalla el alcance.
- Inferencia local en llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Plantilla `tokenizer.chat_template` juggable embebida que reconoce contenido de texto, imagen y video en el esquema de mensajes; esto es un artefacto del template heredado y no evidencia de capacidades de vision en estos pesos.

## Casos de uso

- **Evaluacion de riesgo de clientes en un flujo interno**: el modelo puede generar informes estructurados sobre expedientes con carpetas documentales cuando se le pasan como texto, mapeando los hechos a politicas de riesgo y produciendo recomendaciones trazables. Su orientacion a compliance reduce el prompt engineering necesario frente a un modelo generico.
- **Cumplimiento normativo asistido**: para generar borradores de evaluaciones de impacto, checklists de auditoria o resumenes de requisitos regulatorios, con la ventaja de que el modelo ha sido ajustado para este dominio y responde con estructuras de decision explicitas.
- **Asistentes documentales en local con datos sensibles**: al distribuirse en GGUF cuantizado de 6,1 GB, cabe en estaciones de trabajo sin GPU dedicada. Se puede desplegar en llama.cpp o Ollama dentro de la red corporativa para que los expedientes no salgan de la organizacion.
- **Automatizacion con tool calling**: la plantilla soporta bloques de llamada a funciones en JSON, por lo que el modelo puede encadenarse como planificador en un orquestador que consulte bases de datos de riesgo, motores de reglas o APIs de verificacion.
- **Analisis de codigo con fines de gobierno**: dado el corpus de calibracion incluye Python y el modelo base deriva de Qwen 3.5, se puede usar para revisiones de codigo en pipelines de CI donde se requiera un segundo modelo barato que comente el diff y detecte incumplimientos.
- **Generacion de explicaciones y documentacion de decisiones**: modelos orientados a decision generan justificaciones en lenguaje natural para auditorias internas; el perfil de cuantizacion calibrado con CoT matemático favorece este uso.
- **Prototipado en LM Studio o Jan**: para desarrolladores que necesitan probar el comportamiento del modelo en portatil con un solo comando, sin montar infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. La model card reenvia a las figuras publicadas en el modelo base ant-intl/Shield-Jev-1.0-9B (`overview_paradigm.png`, `cmda_framework.png`, `grc_9b_dual.png`), que no se transcriben en los metadatos proporcionados. No hay cifras de MMLU, HumanEval, GSM8K ni de ningun conjunto estandar para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para `IQ4_XS`: alrededor de 5,3-5,8 GB para los pesos, mas la cache KV. Con 4.096 tokens de contexto la cache anade poco; con 32.768 tokens puede superar 1-2 GB adicionales segun el tipo de KV y el uso de offload.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4090 (24 GB) con margen amplio para contextos largos.
- GPU profesionales recomendadas para produccion: A10G (24 GB), L4 (24 GB), L40S (48 GB), A100 y H100 si se ejecutan varias instancias por tarjeta.
- Tambien ejecutable en CPU con llama.cpp; con instrucciones AVX2 y 16 GB de RAM se obtienen velocidades interactivas aunque bajas.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con OpenAI (`endpoints_compatible`). vLLM y TGI no consumen GGUF de forma estandar; para esas plataformas habria que usar los safetensors del modelo base.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Shield-Jev-1.0-9B-i1-GGUF | 9,41 B | no disponible | GGUF IQ4_XS | other | Hugging Face |
| ggufvault/Shield-Jev-1.0-9B-GGUF | 9,41 B | no disponible | GGUF K-quant | other | Hugging Face |
| ant-intl/Shield-Jev-1.0-9B | 9,41 B | no disponible | safetensors | other | Hugging Face |
| baselabs/elephant-1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa mas directa es entre las tres variantes del mismo Shield-Jev: la i1 aporta `IQ4_XS` con capas de salida y embedding en `Q8_0`, la version GGUF separada ofrece K-quants estaticos y el repo original los safetensors para frameworks que no usan llama.cpp. No hay cifras de rendimiento comparativas publicadas.

## Limitaciones y advertencias

- Idioma: solo ingles; no hay evidencia de soporte multilingue ni de espanol. Usarlo en castellano degrada la calidad.
- Licencia `other`: no se especifican en la ficha las condiciones para uso comercial, redistribucion o modificacion. Convivir con la licencia del modelo base (ant-intl/Shield-Jev-1.0-9B) antes de desplegar en produccion.
- La cuantizacion `IQ4_XS` introduce perdida de precision frente a los safetensors; en tareas sensibles de cumplimiento conviene validar el comportamiento con pruebas propias o usar las variantes `Q6_K`/`Q8_0`.
- Riesgo de alucinacion no cuantificado: no hay datos publicados sobre la tasa de error del modelo base ni del cuantizado.
- La longitud de contexto no se documenta en la ficha; el chat template incluye marcadores de vision y video del esquema Qwen 3.5, pero estos pesos son solo de texto. No debe asumirse capacidad multimodal.
- El modelo esta orientado a decisiones de riesgo y cumplimiento: los dictamenes que produce deben tratarse como borradores sujetos a revision humana, no como salidas vinculantes.
- Al ser una cuantizacion de tercero (ggufvault), la ficha del autor original es la fuente de verdad para cambios de licencia o discontinuacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Cuantizaciones K-quant: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Linea ascendente: https://huggingface.co/baselabs/elephant-1
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagenes de referencia de la ficha: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B/resolve/main/assets/overview_paradigm.png
- Arquitectura y entrenamiento CMDA: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B/resolve/main/assets/cmda_framework.png
- Resultados 9B: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B/resolve/main/assets/grc_9b_dual.png
