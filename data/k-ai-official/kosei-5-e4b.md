# K-Ai-Official/Kosei-5-E4B

## Resumen

Kosei 5 E4B es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por K-Ai, obtenido mediante ajuste fino (fine-tuning) supervisado del modelo base google/gemma-4-E4B-it. Sucesor de Kosei 4 4B (que a su vez sucedio a K-Oss 9 Mini), esta orientado a conversacion multilingue en indonesio, ingles y japones, con entrenamiento adicional en matematicas, generacion de codigo, preguntas de opcion multiple y uso de herramientas (web_search, calculator, get_current_datetime).

El ajuste se realizo con QLoRA sobre una unica NVIDIA T4 y el adaptador se fusiono en los pesos base. El modelo hereda la arquitectura Gemma 4 E4B, con aproximadamente 4.500 millones de parametros efectivos (unos 8.000 millones incluyendo embeddings), y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia actual radica en ser una alternativa ligera, de codigo abierto y multilingue (cubre tres idiomas que suelen quedar relegados en los modelos generalistas) con soporte nativo de tool calling en el formato de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Gemma 4 E4B; no se detalla la configuracion interna exacta |
| Parametros totales | Aproximadamente 8.000 millones incluyendo embeddings; aproximadamente 4.500 millones efectivos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; el ajuste se hizo en QLoRA) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de Gemma 4 con capacidad image-text-to-text y aproximadamente 4.500 millones de parametros efectivos. El ajuste fino se realizo con QLoRA sobre una sola GPU NVIDIA T4 y el adaptador resultante se fusiono en los pesos base, de modo que el checkpoint distribuido contiene los pesos ya integrados. No se especifica la arquitectura interna exacta del backbone ni la longitud de contexto nativa.

El entrenamiento combino datos de diez fuentes publicas mas datos sinteticos de K-Ai: aya_dataset, tydiqa, gsm8k, hendrycks_math, mbpp, OpenCodeInstruct, ai2_arc, Global-MMLU, auto-wiki-qa y Kosei-5-SFT. La mezcla de ejemplos por fuente fue: aya 802, opencode 637, tydiqa_search 508, kaijp 481, globalmmlu 448, tydiqa 448, math 394, gsm8k 380, tool_calc 203, autowikiqa_search 106, tool_time 105, mbpp 96, autowikiqa 79, arc 53 e identity 45. La distribucion de tokens por idioma fue 50,2 % ingles, 25,7 % japones y 24,2 % indonesio. Se anadieron datos sinteticos de conversaciones con herramientas (web_search construido a partir de pasajes de Wikipedia, calculator y datetime con resultados calculados por programa) y ejemplos de identidad del modelo. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en indonesio, ingles y japones.
- Razonamiento matematico paso a paso (estilo GSM8K y MATH).
- Generacion de codigo en Python (datos de MBPP y OpenCodeInstruct).
- Respuesta a preguntas de opcion multiple, con formatos de respuesta variados y letras balanceadas.
- Tool calling en el formato nativo de Gemma 4 con tres herramientas: web_search(query), calculator(expression) y get_current_datetime(timezone).
- Ejemplos de uso y no uso de herramientas, incluidos casos donde las herramientas se declaran pero no se invocan.
- Capacidad multimodal image-text-to-text heredada del modelo base (procesador AutoProcessor y AutoModelForMultimodalLM).
- Conversacion multiturno con plantilla de chat de Gemma 4.

## Casos de uso

- Atencion al cliente en indonesio y japones: el modelo puede gestionar conversaciones multiturno en los tres idiomas soportados, manteniendo el idioma del usuario gracias a la instruccion de sistema usada en entrenamiento ("Reply in the user's language").
- Asistentes con busqueda web: integrando el backend de web_search, el modelo puede emitir llamadas del tipo `call:web_search{query:...}` para responder preguntas factuales, aunque el desarrollador debe ejecutar la herramienta y devolver el resultado.
- Calculo aritmetico asistido: mediante calculator(expression) el modelo delega operaciones no triviales en un evaluador externo, reduciendo errores de calculo en tareas de contabilidad o finanzas basicas.
- Consultas dependientes de fecha y hora: con get_current_datetime(timezone) y nombres IANA (por ejemplo Asia/Jakarta), el modelo puede responder preguntas temporales en contexto de usuario.
- Generacion de codigo en pipelines de desarrollo: el entrenamiento con MBPP y OpenCodeInstruct permite generar funciones Python y resolver problemas de programacion en un entorno de asistencia al desarrollador.
- Educacion y evaluacion tipo test: el entrenamiento con Global-MMLU y ARC y el balanceo de letras de respuesta lo hacen adecuado para responder preguntas de opcion multiple en contextos academicos.
- Preguntas y respuestas sobre Wikipedia en japones: los datos de auto-wiki-qa (filtrados para que la respuesta aparezca literalmente en el pasaje) permiten tareas de QA extractivo sobre articulos enciclopedicos.
- Prototipado en hardware modesto: al haberse ajustado en una T4 y tener unos 4.500 millones de parametros efectivos, sirve para despliegues de investigacion con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una reevaluacion de MMLU con 150 preguntas por idioma y un protocolo basado en logits con intervalos de confianza, cuyos resultados se remiten a la seccion de evaluacion del repositorio, pero no se incluyen las cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con unos 4.500 millones de parametros efectivos y unos 8.000 millones incluyendo embeddings, el checkpoint en safetensors ocupa aproximadamente 16 GB en el repositorio, lo que sugiere pesos en precision de 16 bits.
- GPU recomendadas: no se indica una recomendacion concreta; el autor utilizo una NVIDIA T4 para el ajuste QLoRA.
- Cabe en GPU de consumo: no disponible; no se publican variantes cuantizadas (GGUF, AWQ, GPTQ) que permitan estimar el ajuste en GPUs de consumo.
- Opciones de despliegue: transformers con AutoProcessor y AutoModelForMultimodalLM (device_map="auto", torch_dtype="auto"); el repositorio esta marcado como endpoints_compatible. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kosei 5 E4B | ~4,5B efectivos (~8B con embeddings) | No disponible | id, en, ja | Apache 2.0 | Hugging Face (transformers) |
| Kosei 4 4B | No disponible | No disponible | No disponible | No disponible | Predecesor citado en la model card |
| google/gemma-4-E4B-it | ~4,5B efectivos (~8B con embeddings) | No disponible | No disponible | No disponible en esta ficha | Modelo base en Hugging Face |

No se dispone de datos de benchmarks ni de contexto de los modelos comparados en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo hereda los del base Gemma 4 E4B y los de los datasets de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; la model card advierte que los datos de herramientas son sinteticos y limpios, por lo que la salida real de las herramientas puede ser mas ruidosa de lo visto en entrenamiento.
- Uso de herramientas: el modelo puede llamar a una herramienta innecesariamente o saltarse una que deberia usar; el desarrollador debe validar siempre los argumentos antes de ejecutar y nunca pasar la expresion del calculator a eval de Python (usar un evaluador basado en AST que solo permita numeros y + - * / % **).
- Idiomas: solo se garantiza cobertura en indonesio, ingles y japones; el resto de idiomas no esta soportado explicitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen fuentes con licencias CC BY-SA (tydiqa, ai2_arc, auto-wiki-qa) y CC BY (mbpp, OpenCodeInstruct), cuyas atribuciones deben respetarse.
- Datos sinteticos: Kai-JP-V1 y los datos de herramientas son sinteticos y, segun la model card, no fueron revisados por hablantes nativos.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- Cuantizacion: no hay variantes cuantizadas publicadas, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/Kosei-5-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset Kosei-5-SFT: https://huggingface.co/datasets/K-Ai-Official/Kosei-5-SFT
- Dataset aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset tydiqa: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset hendrycks_math: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset ai2_arc: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset Global-MMLU: https://huggingface.co/datasets/CohereLabs/Global-MMLU
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
