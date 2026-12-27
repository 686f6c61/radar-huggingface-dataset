# ggufvault/OpenFrogNano-4B-GGUF

## Resumen

OpenFrogNano-4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Tiiny/OpenFrogNano-4B, publicada por el usuario ggufvault. El modelo original deriva de Qwen/Qwen3.5-4B y esta disenado para tareas de imagen-texto-a-texto (pipeline `image-text-to-text`), con soporte de vision y capacidades conversacionales. El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Con aproximadamente 4.540 millones de parametros segun la model card (4.205.751.296 parametros reportados en metadatos del Hub) y arquitectura Qwen3_5ForConditionalGeneration, el modelo se posiciona en la gama de 4B parameters para inferencia local con vision. Su relevancia actual radica en que permite desplegar un modelo multimodal con soporte de tool calling y plantilla ChatML (compatible con modo thinking) en hardware de consumo, sin necesidad de infraestructura en la nube.

La licencia Apache 2.0 facilita el uso comercial, aunque el soporte de idiomas se limita al ingles segun los metadatos. El repo ocupa 14,9 GB e incluye los distintos niveles de cuantizacion junto con el proyector multimodal (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision) |
| Parametros totales | 4,54 B (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, propia de la familia Qwen3.5, adaptada para generacion condicional imagen-texto. Incluye componentes de vision (procesamiento de imagenes mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y un proyector multimodal (mmproj) que permite la entrada conjunta de imagen y texto. La model card indica el uso de tecnicas de reinforcement learning en el linaje del modelo base (etiquetas dppo, grpo y swe-agent), aunque no se detallan los detalles de entrenamiento ni el volumen de tokens.

La cuantizacion se ha realizado con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado es GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientado a cubrir chat multi-turno, tool calling, razonamiento matematico en cadena y fragmentos de codigo. La plantilla de chat ChatML (Qwen / Thinking-Ready) esta embebida en el tokenizer.chat_template del GGUF, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto multimodal: procesamiento de imagenes y texto como entrada (pipeline image-text-to-text).
- Razonamiento conversacional multi-turno mediante plantilla ChatML.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque de herramientas JSON en el prompt de sistema.
- Modo thinking mediante etiquetas think (plantilla Qwen thinking-ready).
- Capacidades de agente y razonamiento multi-paso (linaje con etiquetas swe-agent, grpo y dppo en el modelo base).
- Generacion de codigo y matematicas (calibracion incluye gsm8k y python_code_instructions).
- Capacidad multimodal limitada a vision; soporte de video observado en la plantilla Jinja para contenido tipo video, aunque no se confirma en la model card.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir imagenes de facturas o formularios y extraer texto estructurado, aprovechando su soporte de vision y tool calling para invocar validaciones externas.
- Asistentes de atencion al cliente con imagenes: permite a usuarios enviar capturas de productos o errores y obtener respuestas contextuales en conversaciones multi-turno con plantilla ChatML.
- Automatizacion de tareas de agente: el formato de tool calling integrado lo hace adecuado para agentes que consultan APIs y ejecutan acciones encadenadas (linaje swe-agent).
- Generacion de codigo asistida con contexto visual: puede analizar diagramas o capturas de pantalla y proponer codigo, integrable en herramientas de desarrollo locales.
- Resolucion de problemas matematicos con diagramas: el modelo combina entrada visual con razonamiento en cadena (modo thinking y calibracion gsm8k).
- Despliegue local con LM Studio u Ollama: al estar en GGUF, usuarios pueden ejecutar el modelo en portatiles o estaciones de trabajo con GPU consumer para prototipado rapido de aplicaciones multimodales.
- Clasificacion y extraccion de informacion de imagenes en pipelines on-premise: util en entornos que requieren ejecucion local por privacidad, con licencia Apache 2.0.

## Benchmarks y rendimiento

La model card no incluye valores numericos de benchmarks, solo referencia a una imagen (`benchmark_overview.png`) del modelo base con figuras pre-cuantizacion no transcritas en el texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-9 GB segun cuantizacion (Q4_K_M ~3 GB de pesos, Q8_0 ~5 GB, mas overhead de contexto y proyector de vision mmproj).
- GPU recomendadas: para cuantizaciones Q4_K_M/Q5_K_M cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; las cuantizaciones Q8_0 pueden requerir 8-12 GB de VRAM. Para despliegue de produccion se pueden usar A100, H100 o L40S, aunque el tamano permite tambien soluciones modestas.
- Cabe en consumer GPU: si, con Q4_K_M en GPUs de 6-8 GB; Q8_0 en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenFrogNano-4B-GGUF (este) | 4,54 B | no disponible | Apache 2.0 | Hugging Face (GGUF) | Multimodal imagen-texto, tool calling, thinking |
| Qwen3.5-4B | 4 B (aprox.) | no disponible | no disponible | Hugging Face | Upstream del linaje; no cuantizado en GGUF por este repo |
| Otros GGUF 4B multimodal | no disponible | no disponible | no disponible | no disponible | No se identifican competidores concretos en la informacion suministrada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5, pueden heredarse sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: propio de modelos generativos; las tareas con imagenes pueden producir descripciones imprecisas si la calidad de la imagen es baja.
- Limitaciones de idioma: soporte declarado unicamente en ingles (`en`); el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el modelo base y el linaje deben cumplir tambien las condiciones de Qwen3.5 si las hubiera.
- Caveats de produccion: la cuantizacion K-Quant introduce perdida de precision frente al modelo base; la plantilla thinking y tool calling requiere parseo correcto de `<tool_call>` y etiquetas think. La version GGUF no sustituye al modelo original para evaluaciones de referencia; las cifras de benchmark del modelo base corresponden a pre-cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la madurez y validacion comunitaria son bajas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/OpenFrogNano-4B-GGUF
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Linea upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo de cuantizaciones i1-GGUF: https://huggingface.co/ggufvault/OpenFrogNano-4B-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Dataset de calibracion bartowski: referencia `Bartowski calibration_datav5.txt` (no se proporciona URL directa)
- Dataset iamtarun/python_code_instructions_18k_alpaca (referenciado en la model card, sin URL directa)
