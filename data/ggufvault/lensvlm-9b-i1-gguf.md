# ggufvault/LensVLM-9B-i1-GGUF

## Resumen

LensVLM-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal de vision-lenguaje LensVLM-9B, desarrollado por Apple y distribuido en cuantizaciones iMatrix (IQ4_NL e IQ4_XS) por el usuario ggufvault. Se trata de un modelo de 9.410 millones de parametros (8.953.803.264 segun metadatos del Hub) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con linaje directo del Qwen3.5-9B, lo que lo convierte en un VLM de ultima generacion pensado para inferencia local en llama.cpp, Ollama, LM Studio y entornos compatibles con GGUF.

El modelo resuelve el problema de desplegar capacidades de vision-lenguaje (image-text-to-text) en hardware de consumo sin renunciar a un rendimiento razonable, gracias a cuantizaciones de 4 bits con proteccion de tensores (perfil sota_protect) y calibracion multi-dominio que cubre chat, tool calling, codigo y razonamiento matematico. Su relevancia actual radica en que combina contexto largo, compresion visual de texto y soporte de plantilla ChatML con modo thinking listo, todo bajo la licencia Apple AMLR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 9.410 millones (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag indica "long-context", sin cifra concreta) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (con fichero mmproj para el proyector de vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un backbone de lenguaje derivado de Qwen3.5-9B con un proyector visual (mmproj) que inyecta representaciones de imagen y video en el espacio de tokens del LLM. La plantilla de chat es ChatML con modo thinking listo, con tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y tokens de parada `<|im_end|>` y `<|im_start|>`. El tag "visual-text-compression" sugiere mecanismos de compresion de tokens visuales, aunque no se detalla su implementacion.

Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: se aplico iMatrix GGUF con llama.cpp sobre un corpus de calibracion denominado bartowski_v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuto con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion) y perfil tensor-protected sota_protect, orientado a preservar la calidad en capas criticas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagen y video (pipeline image-text-to-text, con tokens de vision y video en la plantilla).
- Soporte de tool calling / function calling con formato `<tool_call>` y `<tools>` en el prompt.
- Modo thinking listo (plantilla "Thinking-Ready"), compatible con etiquetas think.
- Razonamiento matematico y resolucion de problemas (el corpus de calibracion incluye gsm8k).
- Generacion y comprension de codigo (corpus de calibracion con instrucciones Python).
- Capacidades de agente y razonamiento multi-paso derivadas del backbone Qwen3.5.
- Contexto largo (etiquetado como long-context, sin cifra concreta publicada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, aprovechando el soporte de imagen en la plantilla ChatML y el contexto largo.
- Analisis de documentos escaneados en local: con el fichero mmproj y cuantizacion IQ4_XS, se puede ejecutar OCR asistido y extraccion de datos estructurados en equipos sin GPU dedicada.
- Asistentes de codigo con vision: integrado en editores o pipelines de CI/CD mediante tool calling, el modelo puede leer diagramas de arquitectura o errores en capturas y proponer parches de codigo.
- Agentes de automatizacion de escritorio: el soporte de function calling y modo thinking permite construir agentes que interpretan el estado visual de una interfaz y ejecutan acciones mediante herramientas.
- Razonamiento matematico asistido sobre imagenes: resolucion de problemas de libros de texto o pizarras fotografiadas, aprovechando el entrenamiento en gsm8k del proceso de calibracion.
- Despliegue en estaciones de trabajo con Ollama o LM Studio: al estar en GGUF con cuantizaciones de 4 bits, cabe en GPUs de consumo y permite prototipado rapido sin infraestructura cloud.
- Clasificacion y moderacion de contenido visual: analisis de imagenes para etiquetado, deteccion de contenido inapropiado o generacion de descripciones accesibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 12,3 GB en total (incluye todas las cuantizaciones y el mmproj). Una cuantizacion IQ4_XS de un modelo de ~9,4B suele rondar los 5-6 GB de pesos, mas el proyector visual y la cache KV.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para IQ4_NL/IQ4_XS con contexto largo; A100/H100 para despliegues con mayor concurrencia o contexto extendido.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para IQ4_XS con contexto moderado; 12 GB o mas para mayor holgura con imagenes y contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LensVLM-9B-i1-GGUF (este) | 9,41B | no disponible (long-context) | apple-amlr | GGUF en HF (ggufvault) |
| Qwen3.5-9B (backbone) | ~9B | no disponible | no disponible | HF (Qwen) |
| apple/LensVLM-9B (original) | 9,41B | no disponible | apple-amlr | HF (Apple) |

La comparativa con alternativas de la misma categoria (otros VLM de ~9B en GGUF como Llama 3.2 Vision 11B o Qwen2.5-VL 7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia apple-amlr impone restricciones de uso comercial; es necesario revisar los terminos exactos antes de desplegar en produccion.
- Al ser una cuantizacion de 4 bits (IQ4_NL/IQ4_XS), puede haber degradacion de calidad frente al modelo original en tareas de vision fina o razonamiento complejo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en descripcion de imagenes ambiguas o baja resolucion.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento del modelo base.
- Los idiomas soportados no estan disponibles; no se garantiza un rendimiento multilingue equilibrado.
- La longitud de contexto exacta no esta publicada, aunque el tag indica long-context.
- El proceso de cuantizacion usa un corpus de calibracion mayoritariamente en ingles, lo que puede sesgar la calidad en otros idiomas.
- Requiere fichero mmproj adicional para el proyector visual; sin el, el modelo funciona solo como LLM de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
