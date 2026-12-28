# ggufvault/LensVLM-9B-GGUF

## Resumen

LensVLM-9B es un modelo vision-language (VLM) desarrollado por Apple, con 9.410 millones de parámetros según la model card y 8.953.803.264 parámetros en los metadatos del Hub, construido sobre la arquitectura Qwen3_5ForConditionalGeneration. Este repositorio, ggufvault/LensVLM-9B-GGUF, no contiene los pesos originales sino versiones cuantizadas en formato GGUF generadas con llama.cpp, con el objetivo de facilitar el despliegue local del modelo en entornos sin GPU de gran capacidad.

La cuantización incluye los niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M, más un módulo mmproj para el procesamiento visual, lo que permite ejecutar el modelo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base destaca por capacidades de contexto largo, compresión visual-texto y soporte de conversación multimodal image-text-to-text.

Su relevancia actual reside en que las cuantizaciones publicadas y mantenidas son un paso práctico hacia la adopción real de VLMs de 9B en entornos de desarrollo. La licencia apple-amlr es restrictiva y condiciona el uso comercial, un aspecto crítico para cualquier equipo que evalúe el modelo. A fecha de diciembre de 2026 el repositorio registra 2.761 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-language, basada en Qwen3.5 con torre visual) |
| Parametros totales | 9,41B segun model card; 8.953.803.264 en metadatos del Hub |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el tag indica "long-context") |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/LensVLM-9B-i1-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

LensVLM-9B sigue la arquitectura Qwen3_5ForConditionalGeneration, es decir, un transformer autorregresivo multimodal con torre de vision que acepta entradas de imagen, video y texto a traves de tokens especiales (`vision_start`, `image_pad`, `video_pad`, `vision_end`). El chat template en formato ChatML (Qwen / Thinking-Ready) de 7.756 caracteres, copiado del modelo base apple/LensVLM-9B, admite multiples imagenes y videos por mensaje, con la restriccion de que los mensajes de sistema no pueden contener elementos visuales.

El repositorio GGUF ha sido generado por ggufvault con calibracion en el corpus bartowski_v6 ("GGUFVault v6 Hybrid": chat + tool + code + CoT). La composicion de este conjunto de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con un total de aproximadamente 20.480 tokens de calibracion (`--chunks 40 --chunk 512`). No se dispone informacion publicada sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text, con soporte de multiples imagenes y videos en un mismo contexto.
- Razonamiento y cadena de pensamiento: el chat template es "Thinking-Ready" y el pensamiento sigue el esquema ChatML esperado por Qwen3.5.
- Generacion de codigo y matematicas: la calibracion de la cuantizacion cubre explicitamente tool calling, Chain-of-Thought y codigo (OpenHermes-2.5, gsm8k, python_code_instructions_18k_alpaca).
- Tool calling / function calling: el template incluye herramientas JSON con la etiqueta `<tool_call>` y `tools_json`.
- Soporte de contexto largo, segun el tag "long-context".
- Capacidad de compresion visual-texto, segun el tag "visual-text-compression".
- Conversacion multi-turno con roles de sistema, usuario y asistente.

## Casos de uso

- Analisis de documentos escaneados y capturas: el modelo recibe imagenes con tokens `image_pad` y responde en texto, por lo que puede extraer tablas, formularios y texto de facturas o contratos mediante prompts de sistema.
- Asistentes de accesibilidad visual: transcripcion y descripcion de imagenes o videos cortos en conversaciones multi-turno, con el modelo sirviendo como backend de un chat.
- Automatizacion de tareas con herramientas: la plantilla de ChatML con bloque `tools` permite que el modelo decida invocar funciones concretas (consulta a APIs, busqueda, calculadoras) a partir de una imagen de entrada.
- Generacion asistida de codigo en produccion: con prompt en codigo y tool calling, el modelo puede resolver peticiones de programacion y devolver bloques de codigo, integrable en pipelines de CI/CD como evaluador o generador.
- Soporte tecnico con material visual: atas de error, logs fotografiados o diagramas de arquitectura como entrada, con respuestas multi-turno y contexto largo para mantener la sesion.
- Resolucion de problemas matemáticos con contexto visual: el modelo combina el entrenamiento en gsm8k del calibrado con entradas de imagen para plantear y resolver pasos numericos.
- Despliegue local en escritorio con Ollama/LM Studio: cuantizaciones Q4_K_M y Q5_K_M reducen los requisitos de VRAM para que equipos de consumo puedan ejecutar el modelo sin conexion a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño 9,41B y cuantización, sin contar KV cache): Q8_0 en torno a 10-11 GB, Q6_K en torno a 8 GB, Q5_K_M en torno a 6,5-7 GB, Q4_K_M en torno a 5,5-6 GB. Estas cifras son estimaciones razonables a partir del tamaño de los pesos; no se confirman en la model card.
- GPU recomendadas: A100, H100 o RTX 4090 para cuantizaciones altas (Q8_0) con contexto largo; L4, RTX 3090 o RTX 4090 para Q5_K_M y Q6_K.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más para Q4_K_M y Q5_K_M; en tarjetas de 12 GB o más para Q6_K. Para contexto largo puede requerirse memoria adicional para el KV cache.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (los indicados en la model card); transformers como librería declarada en los metadatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LensVLM-9B (apple/LensVLM-9B) | 9,41B | no disponible (tag long-context) | apple-amlr | Hugging Face |
| ggufvault/LensVLM-9B-GGUF (este repo) | 9,41B | no disponible | apple-amlr (heredada) | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio |
| ggufvault/LensVLM-9B-i1-GGUF | 9,41B | no disponible | apple-amlr | Hugging Face (iQuants IQ4_NL, IQ4_XS, IQ3_M) |
| Qwen/Qwen3.5-9B (linea ascendente) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros VLMs de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia apple-amlr es restrictiva; es necesario revisar sus terminos antes de cualquier uso comercial o de redistribucion en producto.
- Los idiomas soportados no estan documentados: no se puede asumir cobertura concreta del castellano u otras lenguas.
- Los mensajes de sistema no admiten imagenes ni videos, segun el chat template.
- La cuantizacion a Q4_K_M y niveles inferiores introduce perdida de precision, con efectos no cuantificados en tareas visuales y de razonamiento; la model card no publica evaluaciones por cuantizacion.
- No se publican benchmarks del modelo base ni de las cuantizaciones, por lo que no hay evidencia cuantitativa de rendimiento.
- El modelo es una cuantizacion de terceros (ggufvault) y no de Apple; posibles diferencias respecto al modelo original no estan documentadas.
- En despliegues con imagenes y videos, el coste de tokens visuales puede consumir el contexto disponible rapidamente; no se especifica la longitud maxima exacta.
- Se desconoce el regimen de seguridad y las mitigaciones aplicadas al modelo base (filtros, sesgos, alucinaciones), al no estar en la informacion proporcionada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Variante iQuant: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linea ascendente Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
