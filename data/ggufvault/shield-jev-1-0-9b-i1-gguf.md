# ggufvault/Shield-Jev-1.0-9B-i1-GGUF

## Resumen

Shield-Jev-1.0-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo Shield-Jev-1.0-9B, publicada por el usuario ggufvault a partir del modelo base ant-intl/Shield-Jev-1.0-9B. El modelo original esta orientado a generacion de texto en ingles con enfasis en informes tecnicos, gestion de riesgos, cumplimiento normativo (compliance) y toma de decisiones, segun las etiquetas declaradas por el autor. La arquitectura subyacente es Qwen3_5ForConditionalGeneration, con aproximadamente 9.410 millones de parametros segun la model card y 8.953.803.264 parametros de pesos completos segun los metadatos del Hub.

Esta variante concreta emplea cuantizacion no lineal compacta IQ4_XS generada con llama.cpp y calibracion con iMatrix (perfil tensor-protected `kaggle_27b_q8`, corpus de calibracion `bartowski_v6`), lo que reduce el peso del repositorio a unos 6,1 GB y permite su ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que ofrece una via de despliegue en hardware de consumo para un modelo de analisis de riesgos y cumplimiento, sin necesidad de GPU de datacenter.

El repositorio registra 966 descargas y 0 likes en el momento de la consulta, fue creado el 20 de diciembre de 2026 y actualizado el 22 de diciembre de 2026. La licencia es "other" (no estandar), lo que exige revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, segun metadatos de la model card) |
| Parametros totales | 9,41B (model card) / 8.953.803.264 pesos completos (metadatos Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil tensor-protected `kaggle_27b_q8`); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa transformers/safetensors |
| Tamano del repositorio | 6,1 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Modelo base | ant-intl/Shield-Jev-1.0-9B |
| Linaje upstream | baselabs/elephant-1 |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Qwen3_5ForConditionalGeneration, es decir, una familia de transformers de Qwen 3.5 adaptada a generacion condicional. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora atencion lineal o decodificacion especulativa. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La informacion disponible sobre entrenamiento corresponde exclusivamente al proceso de cuantizacion: se uso llama.cpp con cuantizacion no lineal IQ4_XS y proteccion de tensores de salida y embeddings en Q8_0. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La model card menciona un marco denominado CMDA y figuras de resultados por pilares (grc_9b_dual), pero no se incluyen los valores numericos en el texto extraido.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Modo "thinking-ready": la plantilla de chat esta preparada para etiquetas think, aunque no se detalla su comportamiento.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON, documentado en la model card.
- Capacidades orientadas a informes tecnicos, gestion de riesgos, cumplimiento normativo y modelos de decision (segun etiquetas del autor).
- La plantilla Jinja2 incrustada incluye logica para contenido multimodal (imagen y video con `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), lo que sugiere soporte potencial de vision en la arquitectura, aunque no se confirma que los pesos GGUF IQ4_XS conserven esa capacidad.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Analisis de riesgos en informes tecnicos: el modelo puede redactar y revisar secciones de evaluacion de riesgos a partir de documentacion interna, aprovechando su orientacion declarada a risk-management y technical-report.
- Revision de cumplimiento normativo: generacion de checklists y resumenes de requisitos regulatorios en ingles para equipos de compliance, con la ventaja de ejecutarse en local sin enviar datos sensibles a la nube.
- Asistente de toma de decisiones: apoyo en la estructuracion de matrices de decision y analisis coste-beneficio mediante conversaciones multi-turno con ChatML.
- Integracion en pipelines de agentes con tool calling: el formato `<tool_call>` permite conectar el modelo a funciones externas (consultas a bases de datos de politicas, APIs de ticketing) en flujos automatizados de revision.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ocupar unos 6,1 GB en IQ4_XS, puede ejecutarse en portatiles con 8-16 GB de RAM mediante Ollama o LM Studio para tareas de analisis documental.
- Generacion asistida de codigo de validacion: el corpus de calibracion incluye instrucciones de codigo Python, por lo que puede apoyar la escritura de scripts de comprobacion o parsing de documentos normativos.
- Chatbot interno de consulta documental: con plantilla ChatML y tokens de parada definidos, es integrable en Open WebUI o Jan para consultas sobre politicas internas en ingles.

## Benchmarks y rendimiento

La model card referencia figuras del modelo base (overview_paradigm.png, cmda_framework.png, grc_9b_dual.png) con resultados por pilares, pero los valores numericos no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en IQ4_XS (tamano del repo 6,1 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); en datacenter, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); el formato GGUF no es directamente compatible con vLLM o TGI sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Shield-Jev-1.0-9B-i1-GGUF (este) | 9,41B | no disponible | Riesgo, compliance, decision | other | GGUF IQ4_XS |
| ant-intl/Shield-Jev-1.0-9B | 9,41B | no disponible | Riesgo, compliance, decision | other | transformers (base) |
| ggufvault/Shield-Jev-1.0-9B-GGUF | 9,41B | no disponible | Riesgo, compliance, decision | other | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| baselabs/elephant-1 | no disponible | no disponible | Linaje upstream | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La licencia "other" no especifica terminos; es obligatorio revisar la licencia del modelo base ant-intl/Shield-Jev-1.0-9B antes de uso comercial.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base; no se han publicado metricas de degradacion.
- Riesgo de alucinacion inherente a modelos de 9B en tareas de cumplimiento normativo: no debe usarse como unica fuente en decisiones regulatorias.
- No se documenta la longitud de contexto, lo que impide planificar tareas de documentos largos con garantias.
- La plantilla Jinja2 incluye logica de vision, pero no se confirma que los pesos cuantizados conserven esa capacidad; asumir solo texto.
- El modelo esta orientado a un dominio especifico (riesgo y compliance) y puede rendir peor en tareas generales frente a modelos de proposito general del mismo tamano.
- No hay likes ni evaluaciones de la comunidad en el repositorio, lo que reduce la validacion externa de la calidad de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Variante K-quants: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Linaje upstream: https://huggingface.co/baselabs/elephant-1
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
