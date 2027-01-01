# continuum-spectrum/spectrum-m1

## Resumen
Spectrum M1 es un modelo de generacion de texto de 596 millones de parametros desarrollado por Continuum Technologies (organizacion continuum-spectrum en Hugging Face) como un ajuste fino de Qwen3-0.6B-Base. Su proposito declarado es cubrir tareas sencillas de deberes, codigo Python corto y conversacion cotidiana. Es un modelo pequeno que prioriza la ligereza y la facilidad de despliegue (incluido navegador via Transformers.js) sobre la calidad.

El ajuste se realizo durante unas 2 horas en un Mac sobre aproximadamente el 70 % de unos 49 000 ejemplos preparados a partir de GSM8K, MBPP, OpenCodeInstruct, Dolly 15k, OASST2 y ejemplos propios. El contexto de entrenamiento se limito a 512 tokens, lo que condiciona sus capacidades. Su relevancia actual radica en ser un ejemplo de modelo tiny, con licencia Apache 2.0 y pesos en safetensors, GGUF y ONNX 8 bits, orientado a prototipado rapido y ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B-Base (no disponible detalle de atencion o decodificacion especulativa) |
| Parametros totales | 596 049 920 |
| Parametros activos | No disponible (no anunciado como MoE) |
| Longitud de contexto | No disponible oficialmente; el entrenamiento se limito a 512 tokens |
| Tipos de cuantizacion | 16 bits (safetensors), 8 bits GGUF (q8_0), 8 bits ONNX (q8) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

Otros datos: libreria transformers.js, pipeline text-generation, tamano del repositorio 2,7 GB, modelo base Qwen/Qwen3-0.6B-Base.

## Arquitectura y entrenamiento
El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only de ~0,6 mil millones de parametros. Continuum Technologies realizo un ajuste fino supervisado de todos los pesos durante aproximadamente 2 horas en un Mac, usando en torno al 70 % de unos 49 000 ejemplos preparados. Los conjuntos de datos citados son GSM8K (OpenAI, MIT), MBPP (Google Research, CC BY 4.0), OpenCodeInstruct (NVIDIA, CC BY 4.0, respuestas generadas por Qwen2.5), Dolly 15k (Databricks, CC BY-SA 3.0), OASST2 (OpenAssistant, Apache 2.0) y ejemplos cortos propios escritos con Claude.

No se documenta el uso de RLHF ni DPO, ni aparecen innovaciones tecnicas destacadas. La ingesta de datos se recorto a 512 tokens. El formato de prompt recomendado es texto plano ("User: ..." / "Spectrum:") con decodificacion greedy (token mas probable) y parada en `<|endoftext|>`, sin usar la plantilla de chat almacenada en el GGUF. Existen variantes convertidas a ONNX 8 bits para Transformers.js con WebGPU (dtype "q8", use_external_data_format: true), que segun el autor aun no habian sido probadas en navegador.

## Capacidades
- Generacion de texto en ingles para conversacion cotidiana.
- Resolucion de problemas aritmeticos sencillos (entrenado con GSM8K), con errores frecuentes en operaciones de varios pasos.
- Generacion y finalizacion de codigo Python corto (entrenado con MBPP y OpenCodeInstruct).
- Seguimiento de instrucciones breves (Dolly 15k, OASST2).
- Capacidad de conversacion multi-turno limitada; el autor advierte que pueden olvidarse mensajes previos.
- Formato de prompt explicito User/Spectrum; no consta soporte de tool calling, function calling, agentes, vision, audio ni modo razonamiento con etiquetas think.
- Multilingue: unicamente ingles.

## Casos de uso
- Asistente de chat ligero incrustado en el navegador: la variante ONNX 8 bits para Transformers.js con WebGPU permite ejecutar inferencia local sin servidor, util para demos, prototipos o paginas educativas.
- Pruebas unitarias y fragmentos cortos de Python en entornos de aprendizaje: el ajuste con MBPP y OpenCodeInstruct da respuestas basicas de codigo que pueden servir en tutoriales o ejercicios, siempre revisando el resultado.
- Ejercicios simples de aritmetica y deberes de nivel escolar: entrenado con GSM8K y evaluado en pruebas propias de 54 preguntas (48 aciertos), puede usarse como apoyo en aplicaciones educativas siempre que no se confie en operaciones de varios pasos.
- Razonamiento y prototipado offline en Mac: el safetensors de 16 bits se puede ejecutar con mlx_lm, adecuado para pruebas de investigacion rapida en hardware de consumo sin conexion.
- Benchmarking y evaluacion de tecnicas de cuantizacion: el modelo ofrece pesos 16 bits, GGUF q8_0 y ONNX q8 del mismo ajuste, lo que facilita comparar degradacion entre precisiones.
- Demos de inferencia en llama.cpp u aplicaciones derivadas: el GGUF q8_0 de un solo archivo simplifica la distribucion en herramientas que lo consumen, aunque debe usarse el formato de prompt plano en lugar de la plantilla de chat.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K oficial) en la informacion disponible. El autor incluye unicamente pruebas internas puntuadas a mano, que advierte que favorecen al modelo:

| Test | M0.9 | M1 | M1 8-bit (CPU) |
|---|---|---|---|
| 54 preguntas | 16 | 48 | 48 |
| 14 reservadas | 6 | 13 | 13 |
| 45 de M0.9 (mayoria verificacion de afirmaciones) | 39 | 41 | 40 |
| 14 reservadas de M0.9 | 12 | 13 | 13 |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,2 GB en 16 bits, ~0,6 GB en 8 bits (GGUF q8_0 u ONNX q8), con margen para overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer moderna; cabe holgadamente en tarjetas con 2 GB de VRAM o mas (RTX 3050, RTX 4060, RTX 4090, Apple Silicon). A100/H100 no son necesarias.
- Cabe en CPU y en navegador con WebGPU (variante ONNX 8 bits), segun el autor aun no probada en navegador.
- Opciones de despliegue: llama.cpp y apps basadas en el (GGUF), mlx_lm en Mac (safetensors 16 bits), Transformers.js en navegador (ONNX q8). No se mencionan vLLM, TGI o Ollama, aunque al ser GGUF podria cargarse en herramientas compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| continuum-spectrum/spectrum-m1 | 596 M | Entrenado a 512 tokens (no disponible max oficial) | Apache 2.0 | Hugging Face, safetensors/GGUF/ONNX |
| Qwen/Qwen3-0.6B-Base | ~0,6 B | No disponible aqui | Apache 2.0 | Hugging Face |
| No disponible | - | - | - | - |

Datos comparativos de rendimiento con alternativas del mismo tamano: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Alucinacion documentada por el autor: ante la pregunta sobre la primera persona en Marte respondio Buzz Aldrin; acepta algunas afirmaciones falsas (por ejemplo, que el Sol gira alrededor de la Tierra).
- Memoria a corto plazo poco fiable: puede olvidar informacion mencionada dos mensajes antes.
- Tendencia a repetir la misma frase en algunas respuestas.
- Errores en operaciones aritmeticas de varios pasos (el autor cita haber dado 10 como media de 4, 8 y 12).
- Conocimiento muy limitado: sin informacion en tiempo real, sin acceso a internet y con chistes recurrentes.
- Entrenamiento limitado a 512 tokens, lo que restringe el contexto efectivo.
- Solo ingles; no cubre otros idiomas incluido el castellano.
- Evaluaciones internas elaboradas por el propio autor con sesgo de seleccion de preguntas; no hay benchmarks independientes.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de origen incluyen Dolly 15k (CC BY-SA 3.0) y MBPP/OpenCodeInstruct (CC BY 4.0), cuyas condiciones de atribucion conviene revisar antes de produccion.
- La variante ONNX 8 bits no habia sido probada en navegador segun el autor, por lo que debe validarse antes de desplegarla.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
