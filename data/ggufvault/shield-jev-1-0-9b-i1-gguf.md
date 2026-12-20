# ggufvault/Shield-Jev-1.0-9B-i1-GGUF

## Resumen

Shield-Jev-1.0-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo Shield-Jev-1.0-9B, desarrollado por ant-intl y cuantizado por ggufvault. Se trata de un modelo de generacion de texto de aproximadamente 9.000 millones de parametros orientado a tareas de gestion de riesgos, cumplimiento normativo y toma de decisiones, segun las etiquetas de la model card. La cuantizacion emplea el metodo iMatrix con el perfil IQ4_XS, pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Qwen3_5 (arquitectura `Qwen3_5ForConditionalGeneration`) y su linaje upstream es `baselabs/elephant-1`. La cuantizacion protege las capas de salida y de embedding con Q8_0 y se ha calibrado con un corpus hibrido multi-dominio (chat, tool calling, codigo y cadena de pensamiento), lo que busca preservar el rendimiento del modelo original tras la compresion.

Es relevante para desarrolladores que necesitan ejecutar un modelo de 9B en hardware de consumo o en servidores modestos sin renunciar a capacidades de razonamiento y tool calling, ya que el formato GGUF permite inferencia en CPU y GPU con herramientas ampliamente adoptadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 8.953.803.264 (metadatos Hub); 9,41B segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer autoregresivo de la familia Qwen3.5. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base `ant-intl/Shield-Jev-1.0-9B`, cuyo linaje upstream es `baselabs/elephant-1`.

La cuantizacion se realizo con llama.cpp mediante el metodo iMatrix (perfil `kaggle_27b_q8`), con proteccion Q8_0 en los tensores de salida y de embedding. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, function/tool calling, matematicas con cadena de pensamiento y fragmentos de codigo. La plantilla de chat es ChatML (Qwen / Thinking-Ready), compatible con `--jinja`, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de modo de razonamiento (etiquetas think).
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Razonamiento multi-paso y cadena de pensamiento, reforzado por el corpus de calibracion que incluye GSM8K.
- Generacion de codigo, con calibracion sobre instrucciones de Python.
- Capacidades orientadas a gestion de riesgos, cumplimiento y modelos de decision, segun las etiquetas del modelo.
- Soporte multilingue limitado al ingles.
- La plantilla Jinja2 embebida incluye manejo de imagenes y video (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque no se confirma que el modelo tenga vision operativa.

## Casos de uso

- Evaluacion de riesgos y cumplimiento normativo: el modelo puede analizar politicas, contratos o informes y emitir recomendaciones estructuradas, aprovechando su orientacion a risk management y compliance.
- Asistentes de toma de decisiones en entornos empresariales: integrado via Ollama o llama.cpp, permite consultas locales sobre documentacion sensible sin enviar datos a la nube.
- Automatizacion de flujos con tool calling: el soporte de `<tool_call>` permite conectar el modelo a APIs internas para consultar bases de datos, generar tickets o ejecutar validaciones.
- Generacion y revision de codigo en pipelines de desarrollo: su calibracion con instrucciones de Python lo hace adecuado para tareas de autocompletado, revision y generacion de scripts.
- Atencion al cliente automatizada en ingles: gestiona conversaciones multi-turno con plantilla ChatML; la longitud de contexto no esta documentada, por lo que conviene validarla antes de produccion.
- Despliegue en estaciones de trabajo sin GPU dedicada: al estar en GGUF IQ4_XS, puede ejecutarse en CPU con llama.cpp o en GPUs de consumo mediante LM Studio o Jan.
- Analisis de documentacion tecnica y generacion de informes: el modo de razonamiento con etiquetas think permite obtener explicaciones paso a paso antes de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye imagenes de referencia del modelo base (`overview_paradigm.png`, `cmda_framework.png`, `grc_9b_dual.png`) pero no tablas con cifras comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 5-6 GB para los pesos, mas overhead de contexto (el repo ocupa 6,1 GB en total).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia comoda; A100 o H100 si se requiere alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en IQ4_XS; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shield-Jev-1.0-9B-i1-GGUF | 9,41B (8,95B en metadatos) | no disponible | other | GGUF en Hugging Face |
| Shield-Jev-1.0-9B (base) | 9,41B | no disponible | other | safetensors en Hugging Face |
| Shield-Jev-1.0-9B-GGUF (K-Quants) | 9,41B | no disponible | other | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| baselabs/elephant-1 (upstream) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La licencia es "other": es necesario revisar los terminos del modelo base `ant-intl/Shield-Jev-1.0-9B` antes de uso comercial.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base; conviene validar tareas criticas contra la version sin cuantizar.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con entradas largas.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en dominios regulatorios donde se requiere verificacion humana.
- La plantilla incluye manejo de imagenes y video, pero no se confirma soporte real de vision; no asumir capacidades multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Linaje upstream: https://huggingface.co/baselabs/elephant-1
- Variante K-Quants: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
