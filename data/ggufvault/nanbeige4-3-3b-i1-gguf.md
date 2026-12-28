# ggufvault/Nanbeige4.3-3B-i1-GGUF

## Resumen

Nanbeige4.3-3B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicada por ggufvault y construida con llama.cpp. El modelo base lo desarrolla el proyecto Nanbeige y emplea la arquitectura NanbeigeForCausalLM, con 4.169.800.704 parametros segun los metadatos del Hub (etiquetada como 3B/4,17B por el autor). Su ventana de contexto maxima declarada es de 524.288 tokens, lo que la situa en la liga de los modelos pequenos de contexto ultralargo.

La relevancia de esta publicacion es practica: ofrece cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con calibracion imatrix sobre un corpus hibrido de chat, tool calling, codigo y chain-of-thought, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo esta orientado a conversacion y uso como agente, con plantilla ChatML de Qwen lista para razonamiento y function calling, y se distribuye bajo licencia Apache 2.0 con soporte de ingles y chino.

Al tratarse de una cuantizacion, esta ficha describe tanto el artefacto GGUF (metodo de cuantizacion, calibracion, ficheros y requisitos de ejecucion) como las capacidades heredadas del modelo base, marcando explicitamente "no disponible" en todo aquello que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, segun etiqueta de la model card) |
| Parametros totales | 4.169.800.704 (4,17B, metadatos Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo imatrix; proteccion de tensores de salida/embedding en Q8_0). Variantes K-quant estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M publicadas en repo separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en formato transformers con custom_code |

Otros datos de interes: tamano del repositorio 8,2 GB, plantilla de chat ChatML (Qwen / thinking-ready) copiada del modelo base, tokens de parada `<|im_end|>` y `<|im_start|>`, y valores por defecto de muestreo del modelo base: temperature=0.6, top_p=0.95, top_k=20.

## Arquitectura y entrenamiento

La arquitectura del modelo base es NanbeigeForCausalLM, un modelo de lenguaje causal de tipo transformer con 4,17B de parametros y soporte de contexto de 512K tokens. La model card del repositorio cuantizado no detalla la composicion interna de capas, mecanismo de atencion ni si emplea tecnicas de atencion lineal o decodificacion especulativa; esos datos figuran como no disponibles en la informacion proporcionada. El modelo base declara `custom_code` en sus etiquetas, por lo que la conversion a GGUF ha requerido soporte especifico en llama.cpp.

El entrenamiento del modelo base no esta descrito en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO o destilacion). Lo que si se documenta es el proceso de cuantizacion: ggufvault aplico cuantizacion iMatrix con el perfil de proteccion de tensores `sota_protect` y el corpus de referencia `bartowski_v6`, una mezcla hibrida de chat multi-turno, function/tool calling, razonamiento matematico (gsm8k) y codigo Python (python_code_instructions_18k_alpaca), todo pasado con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Las cuantizaciones IQ son esquemas no lineales que asignan mas bits a los tensores sensibles y protegen las capas de embedding y salida en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de rol de sistema.
- Razonamiento con modo thinking: la plantilla se declara "thinking-ready", aunque la model card no detalla el formato exacto de las etiquetas think.
- Function calling y tool calling: la plantilla incluye bloques `<tools>` y `<tool_call>` en formato XML, con variante JSON configurable mediante la variable `tool_call_format`.
- Uso como agente: la plantilla de sistema en chino describe explicitamente la resolucion de tareas mediante una o varias llamadas a funciones, con gestion de parametros faltantes y resumen de resultados.
- Multilingue limitado a ingles y chino.
- Capacidad multimodal: no. La plantilla emite un recordatorio de que el modelo no tiene entrada multimodal cuando recibe referencias a imagen, video o audio.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la infraestructura de inferencia compatible del Hub.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en ingles o chino con historial muy largo, aprovechando la ventana de 512K tokens para mantener el contexto de la sesion sin truncar.
- Agentes locales con tool calling: integracion con funciones propias mediante la plantilla XML de `<tool_call>`, ejecutable en un portatil con GPU consumer gracias a las cuantizaciones IQ4/IQ3.
- Asistente de codigo en el editor: puede cargarse en LM Studio o Jan y usarse con la plantilla ChatML para generacion y explicacion de fragmentos, dado que la calibracion incluyo codigo Python.
- Razonamiento matematico paso a paso: el modo thinking y la calibracion con gsm8k lo hacen apto para problemas escolares o de logica encadenada en local.
- Servidor interno de bajo coste: con llama.cpp o Ollama se puede exponer una API compatible con OpenAI para equipos pequenos, sin depender de proveedores externos.
- Documentos tecnicos extensos en ingles o chino: el contexto de 512K permite pegar manuales o codigos completos y hacer preguntas sobre ellos, aunque la latencia crecera con la longitud del prompt.
- Prototipado rapido de pipelines agenticos: al soportar `--jinja` y plantilla de herramientas, se puede validar un flujo multi-paso antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La etiqueta `eval-results` aparece en los metadatos del repositorio, pero la model card proporcionada no incluye tablas ni cifras de MMLU, HumanEval, GSM8K u otros benchmarks del modelo base ni de las cuantizaciones.

## Requisos de hardware

- VRAM estimada en inferencia: aproximadamente 2,0-2,5 GB con IQ3_M, 2,5-3,0 GB con IQ4_XS y 3,0-3,5 GB con IQ4_NL (cifras estimadas a partir de 4,17B parametros y el tamano del repo; la model card no publica cifras exactas).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070/4090) para las cuantizaciones IQ. Para contextos muy largos conviene GPU con 16 GB o mas (RTX 4080/4090, A10, L40S) porque la cache KV crece con los 512K tokens.
- Cabe en GPU consumer: si, en RTX 3060/4060/4070/4090 y equivalentes AMD con soporte ROCm, ejecutando en llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio. vLLM y TGI no estan mencionados en la informacion disponible para este artefacto GGUF.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

No hay datos de benchmarks publicados en la informacion proporcionada para comparar el rendimiento. La comparativa se limita a parametros, contexto, licencia y disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B (base) | 4,17B | 524.288 tokens | Apache 2.0 | Hugging Face, formato transformers con custom_code |
| Nanbeige4.2-3B (linea anterior) | no disponible | no disponible | no disponible | Hugging Face (referenciado como linaje) |
| Nanbeige4.3-3B-i1-GGUF (este repo) | 4,17B | 524.288 tokens | Apache 2.0 | GGUF IQ3_M, IQ4_XS, IQ4_NL para llama.cpp/Ollama |
| Nanbeige4.3-3B-GGUF (K-quants) | 4,17B | 524.288 tokens | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone de informacion sobre modelos de terceros comparables (datos de benchmarks, parametros y contexto no facilitados), por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y es previsiblemente inferior.
- No es multimodal: las entradas de imagen, video o audio son rechazadas por la plantilla con un recordatorio.
- Riesgo de alulcinacion propio de modelos pequenos de 4,17B; sin benchmarks publicados no hay evidencia cuantitativa de su fiabilidad.
- La cuantizacion IQ3_M introduce perdida adicional de precision frente al modelo base en FP/BF16; para tareas sensibles conviene IQ4_NL o las K-quants del repo separado.
- El modelo base requiere `custom_code` para cargarse en transformers; un despliegue estandar fuera de llama.cpp puede necesitar `trust_remote_code`.
- Contexto efectivo: aunque la ventana declarada es de 512K tokens, no hay datos sobre la degradacion de calidad ni el consumo de VRAM de la cache KV a longitudes extremas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft reseñables; no obstante, la model card no incluye avisos legales adicionales y debe verificarse el cumplimiento de la licencia del modelo base.
- Etiquetas de razonamiento: la plantilla se declara "thinking-ready", pero la model card no documenta como activar o desactivar el modo thinking ni el formato exacto esperado.
- Los valores de muestreo recomendados (temperature 0.6, top_p 0.95, top_k 20) provienen de la generacion_config del modelo base y pueden no ser optimos para las cuantizaciones IQ3/IQ4.

## Enlaces

- Repositorio GGUF i1 (este): https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Repositorio GGUF con K-quants: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Linaje Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de calibracion citados: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (sin URL directa en la informacion proporcionada)
