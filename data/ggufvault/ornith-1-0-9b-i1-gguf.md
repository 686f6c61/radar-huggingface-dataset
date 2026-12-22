# ggufvault/Ornith-1.0-9B-i1-GGUF

## Resumen

Ornith-1.0-9B-i1-GGUF es la edicion cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, desarrollado originalmente por ornith-ai y convertido por ggufvault mediante llama.cpp con cuantizaciones de tipo iMatrix (IQ4_NL e IQ4_XS). Se trata de un modelo de 8.953.803.264 parametros (unos 9B) orientado a tareas de image-text-to-text, es decir, generacion de texto condicionada por imagenes, con soporte adicional de generacion de texto, conversacion multi-turno y tool calling. La arquitectura declarada es Qwen3_5ForConditionalGeneration, lo que indica que hereda la familia de arquitecturas Qwen 3.5 para modelos multimodales.

Su relevancia practica radica en que estas cuantizaciones permiten ejecutar un modelo de 9B con vision en hardware de consumo (tarjetas graficas de 8-16 GB de VRAM) usando runtimes como llama.cpp, Ollama, LM Studio o Jan, sin depender de APIs externas. El repositorio incluye los ficheros del proyector multimodal (mmproj), lo que habilita el procesamiento de imagenes en local. La licencia es MIT, lo que facilita su uso comercial y su integracion en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/Ornith-1.0-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal de la familia Qwen 3.5 que combina un modelo de lenguaje con un codificador visual y un proyector (mmproj) que traduce las representaciones de imagen al espacio de tokens del LLM. El modelo base es ornith-ai/Ornith-1.0-9B; esta ficha corresponde a su version cuantizada en GGUF.

El proceso de cuantizacion se realizo con llama.cpp aplicando iMatrix (weighted iMatrix GGUF) con un perfil de proteccion de tensores (`sota_protect`) y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion, con una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico y codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML de Qwen, con soporte de etiquetas think (modo de razonamiento).
- Comprension de imagenes y videos: el chat template incluye marcas de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que confirma soporte de entradas visuales.
- Tool calling y function calling mediante el formato `<tool_call>` con parametros estructurados.
- Razonamiento en varios pasos y modo thinking, segun el chat template "Thinking-Ready".
- Generacion de codigo, apoyada por el corpus de calibracion que incluye instrucciones de codigo Python.
- Capacidades matematicas basicas, con calibracion sobre GSM8K.
- Multilingue: no se especifican los idiomas soportados en la informacion disponible.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y responder en conversaciones multi-turno, usando la plantilla ChatML y el proyector de vision.
- Extraccion de informacion de documentos escaneados: procesar facturas, tickets o formularios en imagen y devolver campos estructurados mediante tool calling con argumentos JSON.
- Asistentes de escritorio locales con Ollama o LM Studio: desplegar un chatbot multimodal en un portatil con GPU de consumo, sin conexion a internet, gracias a las cuantizaciones IQ4_NL/IQ4_XS.
- Automatizacion de codigo con function calling: integrar el modelo en pipelines de CI/CD para generar parches o invocar herramientas mediante el formato `<tool_call>`.
- Analisis de imagenes en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, las imagenes no salen del dispositivo, algo adecuado para sectores regulados.
- Generacion de descripciones y alt-text accesible: dado un conjunto de imagenes, producir descripciones textuales para catalogos o plataformas de accesibilidad.
- Razonamiento matematico asistido: usar el modo thinking y la calibracion sobre GSM8K para resolver problemas paso a paso en aplicaciones educativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ4 (~4 bits por peso), el modelo de 9B ocupa aproximadamente 5-6 GB de pesos, mas el proyector de vision (mmproj) y la cache KV; en la practica se recomienda entre 8 y 12 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A10G, L4 o A100/H100 para despliegues de mayor concurrencia.
- GPU de consumo: cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti 8 GB) con contexto reducido; en 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) hay margen para contexto mayor y vision.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-9B-i1-GGUF (este) | ~9B | no disponible | Si (mmproj) | MIT | GGUF en Hugging Face |
| ornith-ai/Ornith-1.0-9B (base) | ~9B | no disponible | Si | MIT | Pesos originales en Hugging Face |
| ggufvault/Ornith-1.0-9B-GGUF (K-Quants) | ~9B | no disponible | Si | MIT | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Otros modelos multimodales de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otras familias (por ejemplo, modelos multimodales de tamano similar) no esta disponible en la informacion proporcionada; no se aportan datos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web, es esperable un sesgo generico no cuantificado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de vision, la descripcion de imagenes puede contener detalles inventados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que no se puede garantizar un rendimiento multilingue.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion con atribucion; debe conservarse el aviso de copyright.
- Caveats para produccion: las cuantizaciones IQ4_NL e IQ4_XS introducen perdida de precision respecto al modelo base; para tareas sensibles a la precision (matematicas, codigo) conviene evaluar con las versiones Q6_K o Q8_0 del repositorio hermano. El soporte de video en el chat template no implica necesariamente que el mmproj incluido procese video; no se especifica.
- Advertencia sobre el calibrado: el corpus de calibracion es generico (chat, tool calling, codigo, GSM8K) y no incluye datos especificos de vision, lo que podria afectar ligeramente al rendimiento multimodal tras la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio de K-Quants: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
