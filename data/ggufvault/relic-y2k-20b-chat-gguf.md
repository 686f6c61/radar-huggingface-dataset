# ggufvault/Relic-Y2K-20B-Chat-GGUF

## Resumen
Relic-Y2K-20B-Chat-GGUF es la distribucion cuantizada en formato GGUF del modelo Relic-Y2K-20B-Chat, publicado por ggufvault el 21 de diciembre de 2026 y actualizado el 28 de diciembre del mismo ano. El modelo subyacente, desarrollado por GeneralReasoning, es un modelo conversacional de 20.356 millones de parametros orientado a generacion de texto en ingles, con arquitectura Y2kSwaForCausalLM identificada con la familia Qwen3 y una ventana de contexto de 131.072 tokens.

La relevancia de esta ficha estan en que permite ejecutar un modelo de 20B con contexto de 128K en hardware local sin GPU de datacenter, gracias a las cuantizaciones estáticas K-quant (Q8_0, Q6_K, Q4_K_M) generadas con llama.cpp. El repositorio suma 2.249 descargas en su primera semana y se distribuye bajo licencia Apache 2.0, sin restricciones comerciales conocidas. Los tags del autor apuntan a un uso especializado en analisis historico "point-in-time" y pronostico con datos previos al ano 2000, aunque la model card no detalla esa capacidad mas alla del etiquetado.

Esta ficha debe leerse como documentacion unica de la version cuantizada: no se describen aqui pesos en precision completa (FP16/BF16) del modelo base, solo los ficheros GGUF que ofrece ggufvault.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (identificada con Qwen3 por los tags del autor); llama.cpp requiere custom_code |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (~128K) |
| Tipos de cuantizacion | K-quants estaticos: Q8_0, Q6_K, Q5_K_M, Q4_K_M; los IQuants (IQ4_NL, IQ4_XS, IQ3_M) estan en un repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 58,0 GB en total) |
| Modelo base | GeneralReasoning/Relic-Y2K-20B-Chat |
| Plantilla de chat | ChatML Qwen, "thinking-ready", con soporte --jinja; tokens de parada `<|im_end|>` y `<|im_start|>` |
| Calibracion | Corpus bartowski_v6 (OpenHermes-2.5 + GSM8K + Python Code Instructions Alpaca) |

## Arquitectura y entrenamiento
El modelo base usa una arquitectura denominada Y2kSwaForCausalLM, que por los tags del repositorio se corresponde con la familia Qwen3. La plantilla incluida en el GGUF proviene de un pipeline interno llamado Lightcone-2000 (chat-y2k), entrenado en dos fases: midtraining y RL, segun describe la propia plantilla. Las siglas "Swa" sugieren atencion de ventana deslizante (sliding window attention) para sostener el contexto de 131.072 tokens, pero no se documenta en detalle la composicion de capas, los datos de pretraining (numero de tokens ni mezcla del dataset) ni el metodo exacto de alineacion (RLHF, DPO u otro).

La cuantizacion la realiza ggufvault con llama.cpp mediante conversion estatica de K-quants sobre un corpus de calibracion propio (bartowski_v6 hybrid), que combina chat multiturno, tool calling, razonamiento matematico de GSM8K y codigo Python de Alpaca. Esta mezcla se usa para minimizar la degradacion en esas tareas al reducir precision. La plantilla Jinja2 incluida soporta razonamiento interno con etiquetas think y tool calling en formato XML (`<function=NAME>` con `<parameter=K>`), lo que sugiere que el modelo fue entrenado con un formato de llamada a herramientas tipo Qwen3-Coder.

## Capacidades
- Generacion de texto conversacional multiturno en ingles, con ventana de contexto de hasta 131.072 tokens.
- Razonamiento interno en un bloque de etiquetas think: el modelo abre su propio bloque de razonamiento (la plantilla no lo fuerza, por lo que conviene usar un reasoning parser tipo qwen3 en el servidor).
- Soporte de tool calling y function calling en plantilla XML: el modelo emite `<tool_call>` con `<function=` y `<parameter=`.
- Uso como agente multi-paso: la plantilla contempla turnos de resultado de herramienta agrupados en `<tool_response>`.
- Generacion de codigo y resolucion de problemas matematicos (corpus de calibracion incluye Python Alpaca y GSM8K, lo que sugiere capacidad entrenada o al menos preservada en esas tareas).
- Analisis "point-in-time" y pronostico orientado a datos previos al ano 2000, segun los tags del autor (no documentado con detalle).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno largas gracias a la ventana de 131.072 tokens, lo que permite mantener historial y bases de conocimiento en el mismo prompt sin recuperacion externa.
- Agente con herramientas en local: la plantilla XML de tool calling permite exponer APIs (calendarios, bases de datos, buscadores) a traves de Ollama o llama.cpp, sin depender de un proveedor en la nube.
- Analisis de documentos historicos y financieros previos al 2000: el etiquetado point-in-time sugiere un entrenamiento o ajuste especifico para razonar sobre datos historicos; se usaria para resumir informes antiguos, series temporales o registros de archivo.
- Generacion asistida de codigo Python: el corpus de calibracion incluye codigo Python, y la cuantizacion preserva esa tarea; util en entornos de desarrollo que trabajan offline con LM Studio o Jan.
- Investigacion reproducible y analisis de mercado retrospectivo: modelos con capacidad point-in-time permiten simular decisiones de inversion usando solo informacion disponible en la fecha simulada, evitando fuga de futuro.
- Despliegue en estaciones de trabajo sin GPU dedicada: las versiones Q4_K_M y Q6_K permiten ejecutar un modelo de 20B en equipos consumer con suficiente RAM, para prototipado y pruebas internas.
- Evaluacion de tecnicas de cuantizacion: el repositorio y su variante IQuant ofrecen una comparativa directa entre familias K-quant e IQuant en un mismo modelo base, util para benchmark interno de pipelines de despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; solo documenta la composicion del corpus de calibracion.

## Requisitos de hardware
- VRAM estimada (aproximada, segun cuantizacion y regla habitual de ~1,1-1,2 bytes por parametro mas overhead): Q8_0 en torno a 21-22 GB; Q6_K en torno a 17-18 GB; Q5_K_M en torno a 14-15 GB; Q4_K_M en torno a 12-13 GB.
- Cabe en GPU consumer: si en RTX 4090 (24 GB) con Q8_0 o Q6_K; en RTX 3090 (24 GB) igual; en RTX 4080/4070 Ti (16 GB) cabe Q5_K_M o Q4_K_M; en GPUs de 12 GB probablemente solo Q4_K_M con offload parcial a CPU.
- GPU recomendadas para produccion: A100 40GB o H100 80GB para Q8_0 con contexto largo sin problemas; L40S 48GB tambien suficiente; en consumer, RTX 4090 o 3090.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible GGUF; los tags indican endpoints_compatible.
- Contexto largo: con 131.072 tokens de ventana, la memoria de la cache KV crece de forma significativa; a partir de 32K en consumer conviene reducir la ventana o usar cuantizacion de KV cache.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Relic-Y2K-20B-Chat-GGUF (este) | 20,36B | 131.072 | Apache 2.0 | Enfocado en chat, point-in-time y forecasting; arquitectura Y2kSwa tipo Qwen3 |
| Qwen3 14B / 32B | 14B / 32B | 32K-128K (segun version) | Apache 2.0 | Familia base en la que se apoya la plantilla; ampliamente benchmarkeada |
| Llama 3.1 8B Instruct / 70B | 8B / 70B | 128K | Llama 3.1 Community | Muy soportado por llama.cpp y Ollama; sin capacidad point-in-time |
| Gemma 2 27B | 27B | 8K | Gemma Terms | Buen rendimiento generalista, pero contexto corto comparado con este |

La comparativa se limita a la familia y clases de tamano; no se dispone de comparaciones cuantitativas publicadas de Relic-Y2K-20B frente a esos modelos.

## Limitaciones y advertencias
- Solo soporta ingles; no esta documentado rendimiento en castellano ni en otros idiomas.
- Riesgo estandar de alucinacion en modelos de 20B cuantizados; ademas, el foco "point-in-time" implica afirmaciones sobre datos historicos que pueden ser plausibles pero incorrectas si el modelo confunde fechas o cifras.
- Arquitectura experimental con `custom_code` en los tags: no es un modelo Qwen3 estandar en llama.cpp, por lo que conviene verificar compatibilidad con la version del runtime antes de desplegar en produccion.
- La cuantizacion introduce degradacion frente a los pesos originales; en tareas sensibles (tool calling, razonamiento prolongado) usar Q8_0 o Q6_K antes que Q4_K_M.
- Plantilla Jinja2 extensa (~9.666 caracteres) y muy dependiente de `--jinja`; servidores que no la soporten pueden formatear mal las herramientas.
- Contexto de 131.072 tokens declarado; no se han validado resultados en el limite maximo (perdida de aguja, coherencia a largo plazo).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base en GeneralReasoning/Relic-Y2K-20B-Chat por si hay condiciones adicionales no reproducidas aqui.
- Repositorio con 0 me gusta y muy reciente: poca comunidad que haya validado su calidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Repositorio IQuant (variante con cuantizaciones IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
