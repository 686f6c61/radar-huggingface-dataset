# ggufvault/Qwen3.5-0.8B-i1-GGUF

## Resumen

Qwen3.5-0.8B-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario ggufvault. El modelo base es un modelo multimodal de tipo image-text-to-text de unos 873 millones de parametros (772.845.888 segun los metadatos del Hub) con arquitectura Qwen3_5ForConditionalGeneration, capaz de procesar texto e imagenes y de mantener conversaciones multi-turno con soporte de tool calling.

La relevancia de esta publicacion radica en que ofrece cuantizaciones de tipo iMatrix (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y con proyector multimodal (mmproj), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Al tratarse de un modelo de menos de 1000 millones de parametros con vision integrada, es adecuado para entornos con recursos muy limitados, como portatiles o dispositivos de borde, donde modelos de mayor tamano no caben.

La licencia es Apache 2.0, lo que facilita el uso comercial y la modificacion. El repositorio ocupa 1,8 GB e incluye la plantilla de chat ChatML de Qwen, lista para razonamiento con etiquetas think y para invocacion de funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 873M (772.845.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio ggufvault/Qwen3.5-0.8B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la parte de vision |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje para tareas de image-text-to-text. La plantilla de chat integrada en el GGUF (tokenizer.chat_template) contempla marcadores especificos para imagenes y video (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que confirma el soporte de entradas visuales ademas de texto. La plantilla tambien incluye el formato de llamada a herramientas con etiquetas `<tool_call>` y `<function=...>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si el modelo base paso por RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: se uso el metodo iMatrix de llama.cpp con un corpus de calibracion denominado bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se realizo con `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion, y se aplico una proteccion de tensores (`sota_protect`) para preservar las capas mas sensibles a la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector multimodal mmproj; la plantilla tambien contempla entradas de video.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con parametros nombrados.
- Modo de razonamiento con etiquetas think (plantilla "Thinking-Ready").
- Capacidad de seguir instrucciones y mantener contexto de sistema, usuario y asistente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de codigo y matematicas: el corpus de calibracion incluye codigo Python y GSM8K, pero no se documentan resultados de evaluacion especificos.

## Casos de uso

- Asistente conversacional local en portatil: con menos de 1000 millones de parametros y cuantizacion IQ4, el modelo cabe en CPU o en GPU integrada, permitiendo un chatbot privado sin conexion a la nube mediante Ollama o llama.cpp.
- Descripcion y analisis de imagenes en dispositivos de borde: el soporte mmproj permite clasificar, describir o extraer informacion de imagenes en aplicaciones de campo donde no hay acceso a servidores externos.
- Automatizacion con tool calling en agentes ligeros: la plantilla incluye `<tool_call>` y `<tools>`, lo que permite integrar el modelo en flujos que consultan APIs o bases de datos mediante function calling, con un coste computacional minimo.
- Prototipado rapido de pipelines multimodales: investigadores pueden validar ideas de vision-lenguaje con un modelo pequeno antes de escalar a modelos mayores, reduciendo el coste de iteracion.
- Educacion y demostraciones: el tamano reducido y la licencia Apache 2.0 lo hacen adecuado para talleres y cursos donde se ensena a desplegar modelos GGUF con LM Studio o Jan.
- Generacion asistida de codigo en entornos sin GPU dedicada: el corpus de calibracion incluye instrucciones de codigo Python, y el modelo puede emplearse como autocompletado o asistente en editores con recursos limitados.
- Clasificacion y extraccion de informacion de documentos con imagenes: al combinar texto e imagen, puede extraer campos de recibos o formularios en aplicaciones de gestion documental local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta eval-results, pero la model card no presenta tablas con metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 873M de parametros, las cuantizaciones IQ4_NL e IQ4_XS ocupan aproximadamente entre 0,5 y 0,7 GB de pesos, mas el proyector mmproj para vision; con overhead de contexto, el consumo total se situa en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; tambien funciona en GPU integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 2 GB de VRAM, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el repositorio es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-i1-GGUF (este) | 873M | no disponible | Si (mmproj) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873M | no disponible | Si | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-0.8B-GGUF | 873M | no disponible | Si | Apache 2.0 | GGUF con K-Quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

La comparativa con modelos de otras familias (por ejemplo, Llama 3.2 1B o Gemma 3 1B) no se incluye porque no se dispone de datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Al tratarse de una cuantizacion agresiva (IQ3_M, IQ4_XS), puede haber perdida de calidad frente a los pesos originales en tareas de razonamiento complejo o generacion de codigo largo.
- El modelo base tiene solo 873M de parametros, por lo que su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente en preguntas factuales y contextos largos.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones muy largas.
- Idiomas soportados no documentados: aunque la plantilla ChatML es compatible con Qwen, no hay confirmacion de cobertura multilingue en esta ficha.
- La parte de vision depende de cargar correctamente el archivo mmproj; un despliegue sin el proyector desactivara las capacidades de imagen.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.5-0.8B por si existieran condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; no hay evidencia de validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio con K-Quants estandar: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
