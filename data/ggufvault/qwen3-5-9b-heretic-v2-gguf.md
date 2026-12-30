# ggufvault/Qwen3.5-9B-heretic-v2-GGUF

## Resumen

Qwen3.5-9B-heretic-v2-GGUF es la version cuantizada en formato GGUF de Qwen3.5-9B-heretic-v2, una variante "abliterated" o sin censura del modelo multimodal Qwen3.5-9B de Alibaba, publicada por el usuario trohrbaugh y cuantizada por ggufvault. El modelo combina comprension de imagen y texto (pipeline image-text-to-text) con una ventana de conversacion multilingue y soporte de tool calling mediante plantilla ChatML.

El paquete ofrece cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con archivo `mmproj` para la torre de vision, pensadas para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La modificacion heretic reduce el rechazo de peticiones (6/100 refusals frente a 100/100 del modelo original segun la model card) a cambio de una ligera divergencia respecto al modelo original (KL divergence de 0.0793).

Su relevancia actual radica en que permite desplegar un modelo de ~9.400 millones de parametros con vision en hardware de consumo, sin dependencias de API externas, y con comportamiento menos restrictivo que el Qwen3.5-9B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision y proyector mmproj) |
| Parametros totales | 9.41B segun la model card (8.953.803.264 reportados en metadatos del Hub para los pesos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); cuantizaciones iQuant ponderadas (IQ4_NL, IQ4_XS, IQ3_M, etc.) en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision); libreria declarada transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B-Base de Alibaba, del que deriva trohrbaugh/Qwen3.5-9B-heretic-v2, sometido a una modificacion tipo "abliteration" que reduce la tasa de rechazo. La arquitectura, segun los metadatos, es `Qwen3_5ForConditionalGeneration`, una arquitectura transformer multimodal que incluye una torre de vision proyectada al espacio del lenguaje mediante un modulo `mmproj`. La plantilla de chat es ChatML (Qwen / Thinking-Ready) con 7.756 caracteres y soporte de `--jinja`, compatible con etiquetas think para razonamiento.

La cuantizacion se realizo con llama.cpp usando el corpus de calibracion `bartowski_v6` de GGUFVault, una mezcla hibrida de chat multi-turno, tool calling, codigo y chain-of-thought. La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset de preentrenamiento ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision y el proyector `mmproj`.
- Soporte de tool calling / function calling con formato `<tools>` y `<tool_call>`.
- Modo de razonamiento ("Thinking-Ready") mediante etiquetas think.
- Capacidad multilingue (idiomas concretos no disponibles).
- Comportamiento "decensored": la model card reporta 6/100 rechazos frente a 100/100 del Qwen3.5-9B original.
- Compatible con agentes y razonamiento multi-paso a traves de tool calling y chain-of-thought.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con plantilla ChatML y puede invocar herramientas externas para consultar pedidos o bases de datos mediante `<tool_call>`.
- Analisis de imagenes en local: gracias a la torre de vision y al archivo `mmproj`, puede describir capturas, facturas o diagramas en un entorno sin conexion usando llama.cpp u Ollama.
- Generacion de codigo asistida: la cuantizacion se calibro con `python_code_instructions_18k_alpaca`, lo que favorece tareas de programacion; se puede integrar en editores o pipelines locales.
- Razonamiento matematico guiado: el corpus de calibracion incluye `openai/gsm8k` y la plantilla admite etiquetas think para cadenas de razonamiento.
- Prototipado de agentes con function calling: el formato `<tools>` permite exponer APIs a un agente local en Open WebUI o Jan sin depender de servicios en la nube.
- Investigacion sobre alineacion y censura: la reduccion de rechazos (6/100 frente a 100/100) lo hace util para estudiar el comportamiento de modelos abliterated en dominios restringidos.
- Despliegue en edge o estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M de un modelo de ~9.4B caben en GPUs de consumo y en equipos con RAM suficiente.

## Benchmarks y rendimiento

La model card no publica resultados detallados de MMLU, HumanEval o GSM8K para esta cuantizacion. Solo se reportan dos metricas comparativas frente al Qwen3.5-9B original:

| Metrica | Este modelo | Original (Qwen/Qwen3.5-9B) |
|---|---|---|
| KL divergence | 0.0793 | 0 (por definicion) |
| Rechazos (refusals) | 6/100 | 100/100 |

Existe una grafica de benchmarks en la model card original de Qwen3.5 para modelos de tamano pequeno, pero no se ofrecen valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en Q8_0, 6-7 GB en Q6_K, 5-6 GB en Q5_K_M y 4.5-5.5 GB en Q4_K_M, mas la memoria del proyector `mmproj` para vision (del orden de cientos de MB).
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion; RTX 4090 y RTX 3090 para uso intensivo en local.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y modelos con 8-12 GB de VRAM usando Q4_K_M o Q5_K_M; en GPUs de 8 GB conviene Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-heretic-v2 (GGUF, este) | 9.41B | no disponible | Si (mmproj) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Si | Apache 2.0 | safetensors |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9.41B | no disponible | Si | Apache 2.0 | safetensors |
| ggufvault/Qwen3.5-9B-heretic-v2-i1-GGUF | ~9.41B | no disponible | Si (mmproj) | Apache 2.0 | GGUF (iQuant) |

La diferencia principal frente al Qwen3.5-9B original es la reduccion de rechazos (6/100 frente a 100/100) y el formato GGUF listo para llama.cpp. Frente a la version i1-GGUF del mismo autor, esta edicion emplea K-quants estaticos en lugar de cuantizaciones IQ ponderadas.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de ~9B, especialmente en tareas de razonamiento prolongado.
- La modificacion heretic reduce los rechazos, lo que implica menor alineacion de seguridad; no es adecuado para aplicaciones donde se requiera moderacion estricta de contenido.
- KL divergence de 0.0793 frente al Qwen3.5-9B original: ligeras diferencias de comportamiento respecto al modelo de referencia.
- La informacion disponible no detalla tamano de contexto ni idiomas soportados, lo que complica dimensionar aplicaciones de contexto largo o multilingues.
- Las cuantizaciones K-quant introducen perdida de precision adicional frente a los pesos originales; para evaluaciones sensibles conviene usar Q8_0 o los pesos safetensors.
- Aunque la licencia es Apache 2.0, el uso comercial de variantes decensored puede incumplir politicas internas de compliance; revisar antes de produccion.
- La model card original esta parcialmente truncada en la informacion proporcionada, por lo que faltan detalles sobre entrenamiento, datasets y evaluacion completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-heretic-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen3.5-9B
- Edicion iQuant: https://huggingface.co/ggufvault/Qwen3.5-9B-heretic-v2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de benchmarks Qwen3.5: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
