# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF es una version cuantizada en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un modelo de 4,66 mil millones de parametros derivado de la familia Qwen3.5 (su linaje ascendente es unsloth/Qwen3.5-4B) y afinado con destilacion del razonamiento de DeepSeek-V4-Pro. El repositorio lo publica el usuario ggufvault y esta pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La cuantizacion emplea el esquema no lineal IQ4_XS con matriz de importancia (imatrix), calibrada sobre un corpus hibrido de chat, tool calling, codigo y cadena de pensamiento (bartowski_v6), con proteccion de tensores de salida y embeddings en Q8_0. El resultado es un paquete de 2,8 GB que reduce el espacio en disco del modelo completo manteniendo la plantilla de chat ChatML de Qwen, lista para usar con razonamiento de etiquetas think.

Su relevancia radica en que permite ejecutar en hardware de consumo un modelo de 4B con capacidades de razonamiento, matematicas, STEM y llamadas a herramientas, bajo licencia Apache 2.0 y con soporte declarado para ingles y chino. El repositorio acumula 1.321 descargas desde su creacion el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto e imagen) |
| Parametros totales | 4,66 mil millones segun la model card; 4.326.350.848 segun metadatos del Hub |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con imatrix y proteccion de tensores en Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibracion con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura Qwen3.5, etiquetada como Qwen3_5ForConditionalGeneration. Se trata de una arquitectura transformer condicional que, segun la plantilla Jinja2 incrustada en el GGUF, admite contenido de imagen y video mediante tokens especiales de vision (vision_start, image_pad, video_pad, vision_end), ademas de mensajes de texto con formato ChatML de Qwen. El modelo completo tiene 4,66B de parametros y una plantilla de chat de 9.058 caracteres compatible con la opcion --jinja de llama.cpp.

El modelo original se entrena mediante destilacion del razonamiento de DeepSeek-V4-Pro combinada con SFT, segun los tags del repositorio (reasoning, distillation, deepseek, sft), con enfasis en matematicas y STEM y con soporte declarado para MTP (multi-token prediction). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con el corpus de calibracion bartowski_v6, un mix hibrido de chat multiturno, tool calling, GSM8K y codigo Python (iamtarun/python_code_instructions_18k_alpaca), con perfil de proteccion de tensores kaggle_27b_q8.

## Capacidades

- Generacion de texto conversacional en ingles y chino con formato ChatML y prefijo de asistente listo para razonamiento.
- Razonamiento explicito en modo thinking, con destilacion de cadena de pensamiento procedente de DeepSeek-V4-Pro.
- Razonamiento matematico y resolucion de problemas STEM, reforzado por el calibrado con GSM8K.
- Generacion y asistencia de codigo, con un corpus de calibracion basado en instrucciones de Python.
- Soporte de tool calling y function calling con etiquetas tool_call y esquema JSON de herramientas.
- Capacidades multimodales de imagen y video declaradas en la plantilla de chat y en el tag image-text-to-text, aunque la cuantizacion IQ4_XS esta orientada a llama.cpp y no se confirma la preservacion del proyector visual.
- Capacidad de agente y razonamiento en multiples pasos, aprovechando el modo thinking y las llamadas a herramientas.
- Soporte de compatibilidad con endpoints (tag endpoints_compatible) y de despliegue conversacional.

## Casos de uso

- Asistente local de programacion: el modelo puede instalarse en Ollama o LM Studio y usarse como autocompletado y copiloto de Python, con razonamiento paso a paso antes de responder.
- Atencion al cliente automatizada en ingles o chino: con su formato ChatML y soporte de tool calling, puede invocar APIs de consulta de pedidos o billetes, manteniendo conversaciones multiturno.
- Tutor de matematicas y STEM: el modo thinking permite mostrar el desarrollo de problemas, util para plataformas educativas donde se requiere explicacion y no solo respuesta.
- Agente de escritorio con herramientas: al soportar function calling, se integra en frameworks tipo LangChain o Open WebUI para ejecutar tareas concatenadas (buscar, calcular, redactar).
- Analisis de imagenes en local: gracias al pipeline image-text-to-text y a la plantilla con tokens de vision, puede emplearse en tareas de descripcion o clasificacion de imagenes cuando el runtime soporta el proyector multimodal.
- Prototipado de productos de IA generativa sin GPU de datacenter: con 2,8 GB de peso, cabe en portatiles y permitir validar ideas con coste cero de nube.
- Investigacion sobre destilacion de razonamiento: sirve como base para estudiar como un 4B cuantizado imita el razonamiento de DeepSeek-V4-Pro con trazas de cadena de pensamiento.

## Benchmarks y rendimiento

La model card no incluye tablas numericas propias; remite a la grafica de benchmarks del modelo Qwen3.5-4B en el repositorio unosloth/Qwen3.5-4B, sin cifras transcritas. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Este modelo (IQ4_XS) | Qwen3.5-4B (referencia) | DeepSeek-V4-Pro |
|---|---|---|---|
| MMLU | no disponible | solo grafica, sin cifras | no disponible |
| HumanEval | no disponible | solo grafica, sin cifras | no disponible |
| GSM8K | no disponible | solo grafica, sin cifras | no disponible |

## Requisitos de hardware

- Peso del repositorio: 2,8 GB en total; el archivo IQ4_XS individual ronda los 2,4-2,6 GB, por lo que la inferencia precisa aproximadamente 3-4 GB de VRAM o RAM mas el overhead del contexto.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 y superiores, incluso con contextos largos, dependiendo de la ventana de contexto (no disponible).
- Tambien es viable en CPU con llama.cpp o Ollama, con throughput de unos pocos tokens por segundo en procesadores de escritorio y ja setups con mucha memoria.
- Para despliegue en servidor, vLLM no soporta GGUF de forma generalizada; se recomienda llama.cpp, Ollama, LM Studio, Jan u Open WebUI, o bien el modelo sin cuantizar en vLLM o TGI.
- GPU recomendadas para mayor rendimiento: A100 40 GB u H100 para lotes grandes con el modelo completo, y RTX 3090/4090 para el GGUF en produccion de baja concurrencia. No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF (este) | 4,66B | no disponible | en, zh | Apache 2.0 | GGUF IQ4_XS |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4,66B | no disponible | en, zh | Apache 2.0 | safetensors (original) |
| unsloth/Qwen3.5-4B | 4B | no disponible | en, zh (según etiquetas) | Apache 2.0 | safetensors, GGUF |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF | 4,66B | no disponible | en, zh | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |

La version IQ4_XS reduce el tamano respecto a los K-quants estandar del repositorio hermano, a cambio de una ligera perdida de calidad que no se ha documentado con cifras.

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y chino; no hay evaluacion publicada en castellano, por lo que el rendimiento multilingue fuera de esos idiomas es una incognita.
- Al ser una cuantizacion IQ4_XS, existe degradacion de calidad frente a los pesos originales en tareas de razonamiento largo, matematica y codigo; la model card no cuantifica esa perdida.
- El modelo base es un 4B destilado; el riesgo de alucinacion en tareas factuales y de calculos complejos es mayor que en modelos de mayor tamano.
- La preservacion del proyector multimodal tras la cuantizacion no esta garantizada en llama.cpp; el tag image-text-to-text debe validarse antes de usar en tareas de vision.
- La licencia Apache 2.0 permite uso comercial, pero el uso debe respetar las obligaciones de atribucion y no se han identificado restricciones adicionales.
- La longitud de contexto maxima no se documenta en la informacion disponible, lo que impide planificar aplicaciones de contexto largo.
- La cuantizacion fue calibrada en un corpus especifico (bartowski_v6); dominios muy especializados pueden sufrir perdidas mayores de lo esperado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio hermano con K-quants estandar: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Linaje Qwen3.5: https://huggingface.co/unsloth/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de benchmarks de Qwen3.5: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- Logo del proyecto: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
