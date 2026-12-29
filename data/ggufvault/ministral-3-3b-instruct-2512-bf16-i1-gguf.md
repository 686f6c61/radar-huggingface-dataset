# ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16 es un modelo de lenguaje de tipo transformer de la familia Mistral 3, desarrollado por Mistral AI, en su variante instruct trimestral de diciembre de 2025 (2512). Este repositorio concreto es una cuantizacion GGUF i1 (iMatrix) publicada por ggufvault el 22 de diciembre de 2026, que ofrece pesos compactos en formatos IQ4_NL, IQ4_XS e IQ3_M para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que permite desplegar un modelo de unos 3.850 millones de parametros y licencia Apache 2.0 en hardware de consumo, con proteccion de tensores de embedding y salida en Q8_0.

El modelo base emplea la arquitectura Mistral3ForConditionalGeneration (etiqueta mistral3) y se distribuye con una plantilla de chat Mistral compatible con `--jinja`, incluyendo soporte de herramientas y llamadas a funciones. El repositorio cuantizado declara 3.429.006.336 parametros de pesos completos en los metadatos del Hub, mientras que la model card cita 3,85B; el tamano del repositorio es de 6,1 GB. La cuantizacion no es una reentrenamiento: es una conversion con metodo iMatrix sobre una calibracion hibrida de chat, tool calling, codigo y razonamiento matematico (bartowski_v6).

Esta ficha describe la cuantizacion i1-GGUF y, cuando es relevante, las caracteristicas heredadas del modelo base. No se dispone de datos publicados de benchmarks especificos de esta version cuantizada ni de la longitud de contexto del modelo original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer, etiqueta mistral3) |
| Parametros totales | 3.429.006.336 (3,85B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en repositorio separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Mistral3ForConditionalGeneration, un transformer de la familia Mistral 3 orientado a generacion de texto e instrucciones. El modelo base proviene de mistralai/Ministral-3-3B-Instruct-2512-BF16, cuya linea de ascendencia es mistralai/Ministral-3-3B-Base-2512. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO; estos datos figuran como no disponibles.

La cuantizacion i1 utiliza un corpus de calibracion denominado bartowski_v6, descrito como una mezcla hibrida estratificada multi-dominio de chat multi-turno, llamadas a funciones/herramientas, matemticas con cadena de pensamiento y fragmentos de codigo. La composicion concreta cita `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El metodo aplica cuantizacion no lineal IQ* con proteccion Q8_0 en los tensores de embedding y de salida, perfil `sota_protect`, para preservar la calidad en las capas mas sensibles.

La plantilla de chat es la estandar de Mistral (copiada del modelo base, 14.528 caracteres, compatible con `--jinja`), con formato `<s>[SYSTEM_PROMPT]...[/SYSTEM_PROMPT][INST]...[/INST]` y soporte de bloques `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`. Los tokens de parada son `[/INST]` y `</s>`.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones de sistema.
- Llamada a herramientas y funciones (tool calling / function calling) mediante la plantilla Mistral.
- Razonamiento matematico con cadena de pensamiento, segun el corpus de calibracion (gsm8k).
- Generacion y asistencia de codigo, segun el corpus de calibracion (instrucciones de codigo Python).
- Multilingue en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatible con flujos de agente y razonamiento multi-paso mediante tool calling.
- Ejecucion en entornos locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Etiquetas think no mencionadas en la informacion disponible.

## Casos de uso

- Asistencia local en portatil sin GPU dedicada: al ocupar unos pocos GB cuantizado en IQ4, puede ejecutarse en CPU con llama.cpp u Ollama para tareas de preguntas y respuestas, resumenes y redaccion en ocho idiomas.
- Generacion de codigo en entornos de desarrollo: con tool calling y plantilla Mistral, puede integrarse en asistentes de editor o pipelines de CI/CD para completar fragmentos, explicar errores y generar pruebas unitarias.
- Automatizacion de atencion al cliente multilingue: gestiona conversaciones multi-turno y puede delegar en herramientas externas (consulta de pedidos, estado de tickets) mediante function calling.
- Agente personal con acceso a herramientas: util como planificador en agentes que requieren llamadas estructuradas a APIs, con ventana de contexto limitada, adecuado para tareas acotadas como busquedas, recordatorios y resumenes.
- Prototipado rapido de asistentes conversacionales: la licencia Apache 2.0 facilita su uso comercial y su despliegue en demos y entornos de pruebas con LM Studio o Open WebUI.
- Clasificacion y extraccion de informacion estructurada: con prompts que fuerzan salida JSON mediante tool calling, puede usarse para extraer campos de documentos en varios idiomas europeos.
- Razonamiento matematico escolar: el corpus de calibracion incluye gsm8k y se puede emplear para tutoriales y resolucion paso a paso de problemas aritmeticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): no disponible de forma explicita en la model card; el repositorio total ocupa 6,1 GB, por lo que una cuantizacion IQ4_NL/IQ4_XS de un modelo de 3,85B deberia caber en menos de 3 GB de memoria, mientras que IQ3_M se situaria por debajo de unos 2,2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion; por tamano, cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente para cuantizaciones IQ4/IQ3.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050/3060/4060/4090), y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (etiqueta `vllm` declarada) y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-BF16 i1-GGUF (esta ficha) | 3,85B | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face, ggufvault |
| Ministral-3-3B-Instruct-2512-BF16 (base) | 3,85B | no disponible | apache-2.0 | BF16 (safetensors) | Hugging Face, mistralai |
| Ministral-3-3B-Instruct-2512-BF16-GGUF (K-Quants) | 3,85B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, ggufvault |
| Mistral-7B-Instruct (referencia de la familia Mistral, si se considera comparable) | 7B | no disponible | apache-2.0 | safetensors, GGUF | Hugging Face |

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad especificas de esta cuantizacion; los formatos IQ3_M e IQ4_XS introducen perdida apreciable frente a BF16 y pueden degradar tareas de codigo y matematicas.
- Riesgo de alucinacion inherente a modelos de 3-4B; la fecha de conocimiento indicada en la plantilla del sistema es 2023-10-01, por lo que conviene usar herramientas externas o RAG para datos actuales.
- La model card de la cuantizacion no documenta la longitud de contexto; no debe asumirse una ventana larga sin comprobacion.
- El soporte multilingue se limita a los ocho idiomas declarados (en, fr, es, de, it, pt, nl, zh); no se garantiza calidad en otros.
- La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion especiales, pero conviene revisar los terminos del modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16 por si impusieran condiciones adicionales.
- Los metadatos de parametros difieren entre el Hub (3.429.006.336) y la model card (3,85B); debe considerarse esta discrepancia al estimar requisitos de memoria.
- El repositorio cuantizado no incluye la cart card del modelo base; para detalles de entrenamiento, contexto y seguridad conviene consultar el repositorio de mistralai.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Modelo base en BF16: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Linea de ascendencia (base): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Cuantizaciones K-Quants separadas: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
