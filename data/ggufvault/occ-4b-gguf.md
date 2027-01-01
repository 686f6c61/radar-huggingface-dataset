# ggufvault/OCC-4B-GGUF

## Resumen

OCC-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal OCC-4B, publicada por ggufvault a partir del modelo base occ-ai/OCC-4B. Se trata de un modelo de 4.326.350.848 parametros (etiquetado como 4,66B en la model card) orientado a tareas de image-text-to-text, es decir, generacion de texto condicionada por imagenes, con soporte de conversacion multi-turno y tool calling. Su linaje arquitectonico es Qwen/Qwen3.5-4B (clase Qwen3_5ForConditionalGeneration), segun indica la tarjeta del cuantizador.

El valor practico de este repositorio no es el modelo en si, sino su empaquetado: ofrece pesos estaticos K-Quant (Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter ni de infraestructura de servidor. El repositorio completo ocupa 10,4 GB y el proyecto incluye un archivo de proyector multimodal (mmproj) para el componente de vision.

Es relevante ahora porque permite desplegar localmente un modelo multimodal de ~4,3B de parametros con licencia Apache 2.0 en hardware de consumo, algo util para prototipado de asistentes con vision, analisis de imagenes en local y pipelines con function calling. La cuantizacion se ha calibrado con un corpus mixto multisectorial (chat, herramientas, codigo y razonamiento), lo que reduce la perdida de calidad en tareas de tool use y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text, base Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 (etiquetado como 4,66B en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estatico K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (I-Quants IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio base en transformers |
| Repositorio | ggufvault/OCC-4B-GGUF |
| Modelo base | occ-ai/OCC-4B (linaje Qwen/Qwen3.5-4B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.757 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repo | 10,4 GB |
| Descargas / likes | 854 / 1 |
| Fecha de publicacion | 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, una clase multimodal derivada de la familia Qwen3.5 que procesa texto e imagenes como entrada. La tarjeta de la plantilla de chat contiene anotaciones de vision (marcadores de imagen y de video, con gestion de indentacion por mensaje), lo que confirma que existe componente visual y un proyector de modalidad en el repositorio (archivos mmproj). No se dispone de detalles sobre el numero de capas, dimensiones ocultas ni atencion lineal en la informacion proporcionada.

El entrenamiento del modelo base (occ-ai/OCC-4B) no se describe: la informacion disponible no indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La tarjeta menciona una modalidad "thinking mode" con resultados de benchmarks en una imagen, lo que sugiere que el modelo fue entrenado o ajustado para razonamiento paso a paso activable; no se concreta el metodo. La cuantizacion se realizo con llama.cpp mediante conversion K-Quant estatica; el corpus de calibracion es bartowski_v6, descrito por el autor como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text) mediante marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.
- Soporte de video a nivel de plantilla de chat, con marcador `<|video_pad|>`; no se detalla el soporte efectivo en el modelo base.
- Tool calling / function calling: la plantilla describe invocacion de herramientas con bloque `<tool_call>` y bloque `<tools>` en el mensaje de sistema.
- Modo de razonamiento ("thinking") con el prefijo de chat ChatML; la model card incluye graficos de benchmarks en modo instruct y en modo thinking.
- Capacidades multilingues: no disponible, el campo idiomas no esta declarado.
- Despliegue local en runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con entornos de servidor: `endpoints_compatible` y libreria transformers en el Hub.

## Casos de uso

- Prototipado de asistentes con vision en local: se puede cargar el GGUF con su mmproj en LM Studio o Open WebUI para responder preguntas sobre capturas de pantalla o fotos sin enviar datos a la nube.
- Atencion al cliente automatizada sobre hardware propio: el soporte de ChatML, tool calling y conversacion multi-turno permite construir un asistente de primer nivel con acceso a herramientas (consulta de pedidos, cambios de estado) sin servidor GPU.
- Extraccion de informacion de documentos escaneados: al combinar vision y generacion de texto, resulta adecuado para obtener campos estructurados de facturas o recibos en entornos con requisitos de privacidad.
- Agentes de codigo en estaciones de trabajo: el corpus de calibracion incluye codigo Python y el formato de llamada a herramientas posibilita integrar el modelo en editores o plugins que ejecutan funciones locales.
- Asistencia en matematicas y razonamiento paso a paso: la modalidad thinking y la calibracion con GSM8K permiten usarlo como tutoria offline con justificacion intermedia activable.
- Evaluacion y comparativa de cuantizaciones: los distintos niveles (Q4_K_M frente a Q6_K) permiten medir el equilibrio entre tamano en disco y calidad en un mismo entorno, util para procesos de seleccion.
- Despliegue embebido en aplicaciones de escritorio: el formato GGUF y el tamano del repositorio permiten empaquetar una variante Q4_K_M dentro de una app de escritorio para capacidades de imagen y texto sin conexion.

## Benchmarks y rendimiento

La informacion disponible no incluye tablas numericas de resultados: la model card del cuantizador remite a tres imagenes del repositorio base (figura OCC, benchmarks en modo instruct y benchmarks en modo thinking), pero no se transcriben valores.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con contexto moderado y overhead de vision): aproximadamente 3,5-4 GB en Q4_K_M, 4,5-5 GB en Q5_K_M y 5,5-6 GB en Q6_K sobre un modelo de ~4,3B de parametros.
- GPU recomendadas para mayor holgura: A100 40GB, H100 80GB o L40S para despliegues con concurrencia; GPUs de gama media como RTX 4070 Ti o RTX 4080 cubren variantes Q6_K con margen.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 12GB y RTX 4090 24GB; en tarjetas de 8 GB encaja la variante Q4_K_M siempre que el contexto sea reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y el repositorio basado en transformers (occ-ai/OCC-4B) para servidores con vLLM o TGI si el soporte multimodal lo permite; la model card cita explicitamente llama.cpp, Ollama y LM Studio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Calibracion alternativa: el repositorio ggufvault/OCC-4B-i1-GGUF ofrece I-Quants ponderados para entornos con menor presupuesto de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad local |
|---|---|---|---|---|---|
| OCC-4B-GGUF (esta ficha) | 4,33B | no disponible | Si (image-text-to-text, mmproj) | Apache 2.0 | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M; I-Quants en repo aparte |
| OCC-4B (base, occ-ai) | 4,33B | no disponible | Si | Apache 2.0 | Pesos transformers en el Hub |
| Qwen3.5-4B (linaje) | ~4B (no confirmado) | no disponible | No disponible | No disponible | No disponible |
| Qwen2.5-VL / Qwen3-VL de 3-4B | No disponible | No disponible | Si | No disponible | No disponible |

No se indica en la informacion disponible si la cuantizacion afecta de forma distinta al componente de vision; las capacidades comparativas con modelos visuales de la misma escala no se pueden verificar con los datos suministrados.

## Limitaciones y advertencias

- Sesgos conocidos: no declarados en la informacion disponible; el modelo hereda los del modelo base occ-ai/OCC-4B y, por linaje, los de las familias Qwen, que no se documentan aqui.
- Riesgo de alucinacion: propio de modelos de 4B; no se han publicado tasas de error ni evaluaciones de fidelidad para vision.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados; no asumir capacidades multilingues sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base occ-ai/OCC-4B y de su linaje Qwen original.
- Caveat de cuantizacion: los pesos GGUF son perdida de calidad con respecto al original; los benchmarks mostrados corresponden al modelo base antes de la cuantizacion.
- Componente de vision: requiere los archivos mmproj del repositorio en el runtime; sin ellos el modelo solo procesa texto. El soporte de video aparece en la plantilla de chat pero no se detalla su implementacion real.
- Soporte de endpoints y compatibilidad con Ollama, LM Studio y llama.cpp es lo que declara el autor; conviene validar la plantilla de chat (`--jinja`) en la version concreta del runtime.
- No hay informacion sobre la composicion del calibrado de cuantizacion para la parte visual: la calibracion se describe como texto/codigo/chat.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OCC-4B-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Linaje upstream declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante I-Quants del mismo autor: https://huggingface.co/ggufvault/OCC-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Figuras de benchmarks del base: https://huggingface.co/occ-ai/OCC-4B/resolve/main/figures/OCC-4B_instruct_benchmarks.png
- Figuras de benchmarks en modo thinking: https://huggingface.co/occ-ai/OCC-4B/resolve/main/figures/OCC-4B_thinking_benchmarks.png
