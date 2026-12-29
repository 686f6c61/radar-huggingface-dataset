# ggufvault/clef-flash-i1-GGUF

## Resumen

clef-flash-i1-GGUF es la version cuantizada en formato GGUF de Cloudflare/clef-flash, un modelo multimodal de 9,41B parametros orientado a la toma de decisiones estructurada y la generacion de salidas tipadas a partir de entradas de texto e imagen. Lo publica ggufvault como repositorio de cuantizaciones IQ4_XS generadas con llama.cpp mediante calibracion iMatrix, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva a su vez de Qwen/Qwen3.5-9B y utiliza la arquitectura Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML preparada para modo thinking y para tool calling. Su proposito declarado es actuar como modelo de decision para flujos de trabajo automatizados: procesamiento de facturas, atencion al cliente, gestion de incidentes de seguridad y observabilidad de trazas de agentes, emitiendo acciones concretas y estructuradas en lugar de texto libre.

Es relevante porque ofrece una alternativa de 9B parametros, con licencia Apache 2.0, ejecutable en hardware de consumo cuando se cuantiza a 4 bits, y con capacidad multimodal (imagen, video y texto) mas salida estructurada. La publicacion es muy reciente (29 de diciembre de 2026) y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + imagen + video) |
| Parametros totales | 9,41B segun model card; 9.075.566.084 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix), con proteccion de tensores de salida y embedding en Q8_0; los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en ggufvault/clef-flash-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 6,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta contenido de texto, imagen y video en los mensajes (la plantilla Jinja2 define tokens especiales de vision, como los marcadores de inicio y fin de vision y los pads de imagen y video). La model card indica que el modelo base Cloudflare/clef-flash procede de Qwen/Qwen3.5-9B y que ha recibido un post-entrenamiento orientado a decision y salida estructurada. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion IQ4_XS se ha generado con llama.cpp usando calibracion iMatrix sobre el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multiturno, llamadas a herramientas, razonamiento matematico y codigo. El perfil de cuantizacion protege los tensores de embedding y de salida con Q8_0 (perfil kaggle_27b_q8, corpus de referencia bartowski_v6).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo thinking.
- Entrada multimodal: imagen, video y texto en el mismo hilo de conversacion, con conteo de imagenes y videos en la plantilla.
- Salida estructurada y tipada, orientada a clasificacion y a decision de acciones concretas.
- Tool calling / function calling mediante bloques tool_call en JSON con nombre de funcion y argumentos.
- Razonamiento de multiples pasos y soporte de agentes, segun los casos de flujo de trabajo declarados.
- Clasificacion y extraccion de campos en documentos (facturas, incidencias).
- Soporte multilingue: no disponible.

## Casos de uso

- Procesamiento de facturas: extraer campos y decidir acciones exactas sobre documentos. El modelo base obtiene 57,1 de acierto en acciones exactas y 73,3 en accion principal en el flujo de facturas, por lo que es adecuado para automatizar la validacion y el enrutado de facturas con salida tipada.
- Atencion al cliente automatizada: gestiona conversaciones multiturno con salida estructurada (77,0 de acierto en acciones exactas en el flujo de servicio al cliente), util para agentes que deben elegir la accion correcta (reembolso, escalado, respuesta) en cada turno.
- Gestion de incidentes de seguridad: clasificar y decidir acciones sobre alertas con 61,7 de acierto en acciones exactas, integrable en pipelines SOC que requieren una decision JSON por incidente.
- Observabilidad de trazas de agentes: analizar trazas y elegir la accion principal con 69,8 de acierto, adecuado para sistemas que monitorizan agentes de IA y detectan desviaciones.
- Extraccion multimodal sobre documentos escaneados o capturas: al aceptar imagenes y devolver salida tipada, sirve para procesar tickets, formularios o pantallazos en un solo paso.
- Ejecucion local en escritorio: la cuantizacion IQ4_XS de 6,1 GB permite desplegar el modelo en portatiles o estaciones con GPU de consumo mediante Ollama o LM Studio para prototipado y pruebas de agentes sin conexion.
- Razonamiento sobre codigo y matemáticas: el corpus de calibracion incluye gsm8k y codigo Python, lo que orienta su uso en tareas de razonamiento aritmetico y generacion o revision de codigo dentro de flujos de herramientas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del modelo base antes de cuantizar, copiados de Cloudflare/clef-flash. No hay mediciones del GGUF cuantizado.

| Flujo de trabajo | Metrica | Clef | Clef-flash | Jev |
|---|---|---:|---:|---:|
| Procesamiento de facturas | Acciones exactas | 64,7 | 57,1 | 61,8 |
| Procesamiento de facturas | Accion principal | 86,2 | 73,3 | 83,1 |
| Atencion al cliente | Acciones exactas | 76,3 | 77,0 | 76,0 |
| Incidentes de seguridad | Acciones exactas | 62,9 | 61,7 | 61,7 |
| Observabilidad de trazas de agentes | Accion principal | 68,5 | 69,8 | 71,6 |

MMLU, HumanEval, GSM8K y similares: no se han publicado resultados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio IQ4_XS ocupa 6,1 GB; con overhead de contexto y cache KV, entre 7 y 9 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para ejecucion comoda en 4 bits; A100, H100 o L40S para despliegue con alto throughput o contextos largos.
- GPU de consumo: cabe en GPU con 8-12 GB de VRAM en IQ4_XS (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB). En 8 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; para versiones K-quants se proporciona un repositorio separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---:|---|---|
| clef-flash-i1-GGUF (este) | 9,41B | no disponible | Decision estructurada multimodal, GGUF IQ4_XS | Apache 2.0 |
| Cloudflare/clef-flash | 9,41B (base) | no disponible | Decision estructurada multimodal, pesos originales | Apache 2.0 |
| Qwen/Qwen3.5-9B | 9B aprox. | no disponible | LLM multimodal generalista, linea ascendente | no disponible |
| ggufvault/clef-flash-GGUF | 9,41B | no disponible | Mismas cuantizaciones en K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 |

No se dispone de datos de contexto ni de benchmarks comparativos de los modelos de la linea Qwen3.5 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en decision estructurada y flujos de agentes; su rendimiento en tareas abiertas de generacion creativa no esta documentado.
- La cuantizacion a 4 bits introduce degradacion frente a los pesos originales; no hay medidas de esa perdida en la informacion disponible.
- No se declaran los idiomas soportados; el comportamiento multilingue mas alla del ingles no esta verificado.
- La longitud de contexto no se especifica, lo que dificulta dimensionar ventanas largas en produccion.
- Riesgo de alucinacion en la generacion de llamadas a herramientas y argumentos JSON: conviene validar la salida contra un esquema antes de ejecutar acciones.
- Los datos de benchmark provienen del modelo base pre-cuantizacion y no son directamente extrapolables al GGUF IQ4_XS.
- El repositorio tiene 0 descargas y 0 valoraciones; no existe evidencia de comunidad que respalde su uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el servidor debe conservar avisos de licencia y atribucion.
- Sin indicacion explicita de sesgos conocidos en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/clef-flash-i1-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Linea ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones K-quants: https://huggingface.co/ggufvault/clef-flash-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion (referenciado): https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de calibracion (referenciado): https://huggingface.co/datasets/openai/gsm8k
