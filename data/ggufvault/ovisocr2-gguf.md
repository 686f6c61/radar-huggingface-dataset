# ggufvault/OvisOCR2-GGUF

## Resumen

OvisOCR2-GGUF es la version cuantizada en formato GGUF de OvisOCR2, un modelo multimodal de vision y lenguaje especializado en OCR y analisis de documentos desarrollado originalmente por ATH-MaaS y cuantizado por ggufvault. El modelo deriva de la linea Qwen/Qwen3.5-0.8B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con aproximadamente 752 millones de parametros totales segun los metadatos del Hub (la model card declara 853M). Su proposito principal es la extraccion estructurada de contenido a partir de imagenes de documentos: texto, tablas, formulas y conversiones a Markdown.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas estaticas (Q6_K, Q5_K_M y Q4_K_M) listas para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite ejecutar un modelo de OCR multimodal en hardware de consumo sin depender de APIs externas. El repositorio ocupa 2,0 GB e incluye ficheros mmproj para el procesador visual. Publicado el 29 de diciembre de 2026, cuenta con 596 descargas y 3 likes, y esta distribuido bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 752.393.024 (metadatos del Hub); la model card declara 853M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estatico: Q6_K, Q5_K_M, Q4_K_M; variantes iMatrix en repositorio separado (IQ4_NL, IQ4_XS, IQ3_M) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj para vision |

## Arquitectura y entrenamiento

El modelo es un modelo vision-lenguaje de tipo image-text-to-text basado en la arquitectura Qwen3_5ForConditionalGeneration, derivado de Qwen/Qwen3.5-0.8B y especializado en tareas de OCR y parseo de documentos por ATH-MaaS. El pipeline combina un codificador visual (incluido en los ficheros mmproj) con el modelo de lenguaje, e incorpora una plantilla de chat ChatML estilo Qwen con soporte de etiquetas think. La plantilla Jinja2 embebida en el GGUF gestiona conversaciones multimodales con imagenes y videos mediante tokens especiales de vision.

La cuantizacion se realizo con llama.cpp mediante cuantizacion estatica K-quants. La model card indica que el corpus de calibracion es una mezcla multimodal (vlm_multimodal) compuesta por sondas de OCR, GUI y graficos, junto con Bartowski v5 y teknium/OpenHermes-2.5, orientada a prompts de layout de OCR, analisis de graficos y grounding de coordenadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de imagenes: OCR y extraccion de contenido de documentos.
- Conversion de documentos a Markdown, incluyendo tablas y formulas.
- Analisis de graficos y charts (segun el corpus de calibracion multimodal).
- Grounding de coordenadas y comprension de interfaces (GUI), segun los tags y la model card.
- Soporte de conversaciones multiturno con imagenes y videos en la plantilla de chat.
- Soporte de tool calling / function calling con el formato ChatML y etiquetas de herramienta (tools, tool_call).
- Modo de razonamiento con etiquetas think, habilitado en la plantilla de chat.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede convertir imagenes de facturas escaneadas a Markdown estructurado con tablas, extrayendo lineas de detalle y totales. Su especializacion en tablas y layout de documentos lo hace adecuado para este flujo en proceso por lotes.
- Extraccion de formulas cientificas: documentos academicos escaneados pueden convertirse a Markdown con formulas, util para digitalizacion de archivos tecnicos y bases de conocimiento.
- Pipeline de Gestion Documental (DMS): integrado via llama.cpp o vLLM para procesar continuamente documentos entrantes y generar representaciones en Markdown indexables para busqueda.
- Analisis de graficos y reportes: los prompts de chart analysis del corpus de calibracion permiten extraer datos de graficos y tablas de informes financieros o dashboards.
- Automatizacion de escritorio y agentes GUI: el grounding de coordenadas permite localizar elementos en capturas de pantalla para agentes que interactuan con interfaces.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M a Q6_K y ficheros mmproj, puede ejecutarse en Ollama, LM Studio o Jan en portatiles y equipos sin GPU dedicada de gran memoria, para OCR confidencial sin salida a la nube.
- Asistente conversacional multimodal con herramientas: la plantilla ChatML con tool calling permite construir asistentes que consulten herramientas externas tras interpretar una imagen.

## Benchmarks y rendimiento

La model card del repositorio cuantizado referencia las metricas del modelo base ATH-MaaS/OvisOCR2 mediante imagenes (comparativas en OmniDocBench v1.6 y PureDocBench), pero no se proporcionan valores numericos en texto en la informacion disponible. Por tanto:

No se han publicado resultados numericos de benchmarks en la informacion disponible. Las figuras enlazadas en la model card (performance.png, performance_omnidocbench_v16.png y performance_puredocbench.png) corresponden a resultados del modelo base antes de cuantizar, no del GGUF.

## Requisitos de hardware

- VRAM estimada: para un modelo de aproximadamente 750-850M de parametros, Q4_K_M requiere unos 0,6-0,8 GB de pesos mas el overhead del codificador visual (mmproj) y la cache de contexto; Q5_K_M y Q6_K se situan aproximadamente entre 0,8 y 1,1 GB. Estimaciones orientativas, no publicadas en la model card.
- GPU recomendadas: el tamano permite ejecucion en cualquier GPU consumer con 4-8 GB (RTX 3060, RTX 4070, RTX 4090) o incluso en CPU; no requiere A100 ni H100, aunque se puede ejecutar en ellos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas, y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (listados en la model card); vLLM aparece en los tags; transformers con el checkpint original de ATH-MaaS/OvisOCR2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OvisOCR2-GGUF (este) | ~752M (metadatos) / 853M (card) | no disponible | apache-2.0 | GGUF cuantizado en Hugging Face |
| ATH-MaaS/OvisOCR2 (base) | mismo base, pesos completos | no disponible | apache-2.0 | pesos originales en Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible en la informacion | modelo base de la linea en Hugging Face |
| ggufvault/OvisOCR2-i1-GGUF | mismo base, cuantizacion iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | no disponible | apache-2.0 | variante alternativa en Hugging Face |

No se dispone de datos de rendimiento numericos para establecer comparativas de calidad frente a otros modelos OCR multimodales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo deriva de Qwen3.5-0.8B y su corpus de calibracion es mayoritariamente en ingles, por lo que el rendimiento en otros idiomas (incluido el castellano) no esta verificado.
- Riesgo de alucinacion: como modelo generativo de OCR, puede producir texto o formulas plausibles pero incorrectos en documentos degradados o de baja resolucion; conviene validar salidas en flujos criticos.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas no estan publicadas; no se garantiza calidad OCR en idiomas no representados en el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es una cuantizacion de terceros (ggufvault) realizada con llama.cpp; su calidad puede diferir del modelo base y no hay garantia de soporte.
- Inconsistencia de parametros: los metadatos del Hub indican 752M pero la model card declara 853M; conviene verificar los ficheros antes de dimensionar despliegues.
- Produccion: la cuantizacion K-quants introduce perdida de precision frente a los pesos originales; para OCR de alta exactitud se recomienda evaluar Q6_K o el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OvisOCR2-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2
- Variante iMatrix: https://huggingface.co/ggufvault/OvisOCR2-i1-GGUF
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Graficas de benchmarks del modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2/resolve/main/performance.png , performance_omnidocbench_v16.png y performance_puredocbench.png (en el repositorio ATH-MaaS/OvisOCR2)
