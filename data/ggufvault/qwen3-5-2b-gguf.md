# ggufvault/Qwen3.5-2B-GGUF

## Resumen
Qwen3.5-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen/Qwen3.5-2B, publicada por ggufvault con llama.cpp. El modelo base es un modelo multimodal de tipo imagen-texto a texto de aproximadamente 2,27 mil millones de parametros, derivado de la familia Qwen3.5, y disenado para inferencia local en entornos de consumo. La cuantizacion permite ejecutar el modelo en GPUs de gama media, CPU y Apple Silicon, manteniendo una ventana de conversacion con plantilla ChatML compatible con razonamiento tipo think y tool calling.

Este repositorio resulta relevante porque la familia Qwen3.5-2B es una opcion pequena pero multimodal, capaz de procesar imagenes junto con texto en un mismo pipeline, algo poco comun en modelos de este tamano. ggufvault ofrece niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite ajustar el compromiso entre precision y uso de memoria. El repo ocupa 7,3 GB y contiene los pesos en formato GGUF mas un archivo mmproj para la parte de vision.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones locales. Al estar en formato GGUF, es directamente consumible por Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin requerir conversion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, transformer con vision encoder) |
| Parametros totales | 2,27B segun model card; 1.942.653.248 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static GGUF); familia iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento
La arquitectura declarada es Qwen3_5ForConditionalGeneration, lo que corresponde a un modelo multimodal que combina un codificador de vision con un modelo de lenguaje. El repositorio incluye archivos mmproj para la parte visual, y la plantilla de chat contiene tokens especiales de vision como los correspondientes a imagen y video (vision_start, image_pad, vision_end, video_pad), lo que indica soporte de entrada de imagenes y video. Los detalles concretos del transformer, numero de capas, dimensiones, objetivo de atencion o mecanismo exacto de fusion modal no se especifican en la informacion disponible.

La cuantizacion se realizo con llama.cpp y los parametros de calibracion son explicitos: corpus bartowski_v6 con mezcla de chat, tool calling, codigo y chain-of-thought; datos de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca; 40 chunks de 512 tokens, aproximadamente 20.480 tokens de calibracion. No se especifican datos de entrenamiento del modelo base, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. La plantilla de chat es ChatML de Qwen, lista para etiquetas think y para tool calling, con tokens de parada <|im_end|> y <|im_start|>.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con soporte de modo thinking (plantilla etiquetada como Thinking-Ready con etiquetas think).
- Tool calling / function calling con formato XML dentro de etiquetas tool_call.
- Capacidad multimodal: entrada de imagenes y video mediante tokens de vision y archivo mmproj.
- Procesamiento de lenguaje natural y respuesta a instrucciones con formato de sistema.
- Uso en agentes multi-paso gracias a la compatibilidad de plantilla con bloque de herramientas y salidas estructuradas.
- Capacidades multilingues: no se documentan idiomas concretos.

## Casos de uso
- Asistente local para escritorio con vision: integrado en LM Studio, Ollama o Jan, el modelo analiza capturas de pantalla o fotos y responde en chat, aprovechando el archivo mmproj.
- Descripcion y etiquetado de imagenes en flujo local: para catalogar fotos o documentos escaneados sin enviar datos a la nube.
- Automatizacion de atencion al cliente en dispositivos de borde: con tool calling puede consultar APIs internas y mantener contexto conversacional.
- Analisis de codigo con asistencia conversacional: la calibracion incluye codigo y tool calling, y puede integrarse en editores o scripts de revision.
- Prototipado de agentes con herramientas: la plantilla ChatML con bloque de herramientas permite implementar agentes que invoquen funciones definidas por el usuario en entornos locales.
- Educacion y demostraciones de IA multimodal: su tamano de 2B permite ejecutarlo en hardware modesto para ensenar conceptos de vision-lenguaje sin infraestructura cloud.
- Clasificacion y resumen de documentos con imagen: extraccion de informacion de capturas o fotos de tablas y formularios combinando OCR visual y texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con Q4_K_M se puede inferir en torno a 2-3 GB incluyendo overhead; Q5_K_M y Q6_K entre 3 y 4 GB; Q8_0 alrededor de 4-5 GB; a ello se suma el mmproj y el contexto KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas como RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, A100, H100; para Q4_K_M puede ser suficiente una GPU de 4 GB en modo GPU parcial o total.
- Cabe en GPUs de consumo: si, especialmente en configuraciones Q4_K_M y Q5_K_M de 4 a 8 GB; Q8_0 requiere al menos 6-8 GB para contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la libreria declarada es transformers, pero el formato GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GGUF (este) | ~2,27B | no disponible | si (imagen/video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | ~2,27B | no disponible | si | Apache 2.0 | safetensors en Hugging Face |
| Qwen3.5-2B-i1-GGUF | ~2,27B | no disponible | si | Apache 2.0 | iQuants en Hugging Face |

No se dispone de datos comparativos de rendimiento con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- El dato de parametros no es consistente entre metadatos del Hub (1.942.653.248) y la model card (2,27B); conviene verificar en el modelo base.
- No se documentan idiomas soportados, tamano de contexto ni resultados de benchmarks, lo que limita la evaluacion previa a produccion.
- Al ser un modelo de 2B, la probabilidad de alucinacion es mayor que en modelos de mayor tamano; requiere validacion en tareas criticas.
- Los sesgos conocidos del modelo base no se documentan en la model card.
- El soporte multimodal depende de usar el archivo mmproj correspondiente y de la version de llama.cpp; sin el, no hay capacidad de vision.
- La licencia Apache 2.0 permite uso comercial, pero se deben cumplir las obligaciones de atribucion y avisos; no hay restricciones adicionales documentadas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; en tareas de vision y razonamiento conviene validar frente a las versiones Q6_K o Q8_0.
- Para produccion, no se dispone de datos de latencia, throughput ni estabilidad bajo carga.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
