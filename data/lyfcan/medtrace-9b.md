# lyfcan/MedTrace-9B

## Resumen

MedTrace-9B es un modelo de vision-lenguaje (VLM) de 9.653 millones de parametros orientado a razonamiento sobre imagenes medicas, desarrollado por Yifan Lu y colaboradores y publicado bajo el identificador `lyfcan/MedTrace-9B` en Hugging Face. Toma como entrada una pregunta textual junto con una o varias imagenes (incluidas series de slices) y genera una respuesta textual; con un prompt paso a paso puede producir hallazgos del examen, observaciones por imagen y una conclusion.

El modelo se construye mediante ajuste fino de Qwen3.5-9B (la familia incluye tambien variantes de 4B y las variantes "Next" con curacion de datos orientada a razonamiento y una segunda etapa de RL). Su entrenamiento emplea aprendizaje por refuerzo de parametros completos sobre MedTrace-Data, un conjunto que mapea anotaciones medicas existentes a referencias para pasos individuales de lectura, con preguntas multi-imagen, multi-slice y con conocimiento externo.

Es relevante ahora porque propone un enfoque verificable por pasos: durante el entrenamiento se asigna una recompensa al paso verificado sobre los tokens de ese paso, lo que permite evaluar y auditar el razonamiento intermedio ademas de la respuesta final. El checkpoint sigue la nomenclatura del modelo base Qwen3.5-9B y sus pesos Safetensors incluyen el codificador de vision y el modulo de prediccion multi-token (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformer multimodal con codificador de vision, modulo de prediccion multi-token MTP); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (incluye codificador de vision y modulo MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye safetensors; no se enumeran cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers (>= 5.5.4), torch, torchvision, accelerate, pillow |
| Tamano del repositorio | 19,3 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-23 |
| Descargas / likes | 35 / 0 |

## Arquitectura y entrenamiento

MedTrace-9B parte de Qwen3.5-9B, un modelo multimodal de tipo vision-lenguaje, y se reentrena con ajuste fino de parametros completos mediante aprendizaje por refuerzo. Los pesos finales (9.653 millones de parametros) integran el codificador de vision y el modulo de prediccion multi-token (MTP) del modelo base. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la longitud de contexto; esos datos figuran como "no disponible".

El entrenamiento se apoya en MedTrace-Data, un conjunto que transforma anotaciones de imagenes medicas existentes en referencias para pasos individuales de lectura, e incluye preguntas con multiples imagenes, con multiples slices y con apoyo en conocimiento. La innovacion metodologica clave es la verificacion por pasos: durante el RL se asigna una recompensa especifica al paso verificado sobre los tokens que componen dicho paso, de modo que la senal de optimizacion premia la correccion intermedia y no solo la respuesta final. Las variantes MedTrace-Next incorporan adicionalmente curacion de datos centrada en razonamiento y una segunda etapa de RL dirigida. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se usaron RLHF o DPO aparte del RL descrito.

## Capacidades

- Generacion de texto condicionada a una o varias imagenes medicas (image-text-to-text), con soporte de preguntas multi-imagen y multi-slice.
- Respuesta directa a preguntas visuales medicas y, con prompt paso a paso, generacion de hallazgos del examen, observaciones por imagen y conclusion.
- Razonamiento de tipo cadena de pensamiento, activable o desactivable mediante el parametro `enable_thinking` del chat template (las etiquetas think se gestionan a traves de ese parametro).
- Casos con fundamento en conocimiento externo, segun la descripcion de MedTrace-Data.
- Modulo de prediccion multi-token (MTP) incluido en los pesos, orientado a generacion acelerada.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub) y con la API de transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso generico: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Evaluacion de investigacion en razonamiento sobre imagenes medicas: el modelo admite prompt paso a paso que separa observaciones por imagen y conclusion, lo que facilita auditar el razonamiento intermedio en lugar de solo la respuesta final.
- VQA medica sobre colecciones academicas: al soportar preguntas sobre multiples imagenes y multiples slices, encaja en benchmarks como PMC-VQA, SLAKE, PathVQA, VQA-RAD y MedFrameQA, donde ya reporta metricas de exactitud entre 61,15 y 85,92.
- Analisis de series radiológicas multi-slice: el modelo acepta una entrada de imagen por cada slice referenciada por la pregunta; util para tareas de lectura que requieren comparar cortes consecutivos.
- Generacion de descripciones estructuradas para anotacion asistida: con un prompt que pida "describe los hallazgos visibles, luego responde", produce un informe textual ordenado reutilizable como borrador de anotacion.
- Preguntas con apoyo en conocimiento externo: los datos de entrenamiento incluyen preguntas knowledge-grounded, por lo que puede usarse en escenarios donde la respuesta exige combinar la imagen con informacion clinica textual aportada en el prompt.
- Banco de pruebas para cuantizacion y despliegue de VLMs medicos: los pesos safetensors de 19,3 GB permiten evaluar tecnicas de compresion y despliegue en entornos de investigacion.
- Comparacion de recetas de entrenamiento: la familia permite contrastar General frente a CoT-enhanced (Next) y 4B frente a 9B bajo el mismo protocolo de evaluacion.
- Investigacion sobre verificabilidad por pasos: por el diseno de recompensa por token de paso, es util para estudiar si las recompensas intermedias mejoran la exactitud final y la fidelidad del razonamiento.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito de MedTrace. M3CoTBench informa F1 de pasos de razonamiento y exactitud de respuesta con prompts directo y paso a paso; el resto de benchmarks informan exactitud. La columna Avg. usa la exactitud directa de M3CoTBench junto con la exactitud de los otros cinco benchmarks.

| Modelo | M3CoTBench F1 | M3CoTBench directo | M3CoTBench paso a paso | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Avg. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MedTrace-4B | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| **MedTrace-9B** | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| MedTrace-Next-9B | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

No se han publicado en la informacion disponible resultados frente a modelos externos a la familia MedTrace (por ejemplo, otros VLMs medicos o el propio Qwen3.5-9B base).

## Requisitos de hardware

- Parametros totales: 9.653.104.368, con repositorio de 19,3 GB en safetensors. La estimacion de VRAM depende del tipo de dato (no especificado): el repositorio ocupa 19,3 GB, lo que corresponde a pesos en aproximadamente 16 bits, y la inferencia requiere margen adicional para el codificador de vision, las activaciones y la cache KV.
- En precision de pesos de 16 bits cabe en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090) solo con margen ajustado y contexto corto; con 40-80 GB (A100 40/80 GB, H100 80 GB, L40S 48 GB) la holgura es amplia.
- En GPUs de consumo de 24 GB o menos es previsible tener que recurrir a cuantizacion de 8 o 4 bits; el autor no publica cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la informacion disponible.
- Despliegue: la model card solo documenta uso con `transformers >= 5.5.4` (`AutoModelForImageTextToText`, `device_map="auto"`, dtype "auto"). No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque los metadatos del Hub marcan `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. en los 6 benchmarks del manuscrito | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| MedTrace-9B | 9.653 M | no disponible | 72,38 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-9B`) |
| MedTrace-Next-9B | 9.653 M (no confirmado en la informacion) | no disponible | 73,40 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-Next-9B`) |
| MedTrace-4B | no disponible | no disponible | 68,75 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-4B`) |
| MedTrace-Next-4B | no disponible | no disponible | 69,94 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-Next-4B`) |
| Qwen/Qwen3.5-9B (base) | 9,653B (segun MedTrace) | no disponible | no disponible | Apache 2.0 | Hugging Face |

Comparativa frente a VLMs medicos externos: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion en razonamiento sobre imagenes medicas y evaluacion de benchmarks; no es un dispositivo medico ni un sistema de diagnostico.
- El propio autor advierte de que el modelo puede leer mal imagenes individuales o llegar a una conclusion incorrecta.
- Durante el entrenamiento cada referencia cubre solo las propiedades respaldadas por su anotacion de origen; los detalles fuera de ese alcance pueden quedar sin verificar. Se recomienda comprobar de forma independiente tanto las observaciones por imagen como las respuestas.
- Riesgo de alucinacion en las descripciones de hallazgos y en el razonamiento intermedio; el formato paso a paso expone el razonamiento, pero no garantiza su correccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no figuran en la informacion disponible, por lo que no se puede garantizar un buen rendimiento multilingue.
- Licencia Apache 2.0, igual que el modelo base Qwen3.5-9B, por lo que no hay restriccion licencial explicita para uso comercial; no obstante, el autor delimita el uso previsto a investigacion.
- No se publican cuantizaciones oficiales, ni datos de latencia, ni instrucciones de despliegue en servidores de inferencia; quien lo use en produccion debera medirlos por su cuenta.
- El modelo es muy reciente y con adopcion practicamente nula (35 descargas, 0 likes en el momento de la consulta), por lo que no existe validacion independiente publicada.
- La model card cita un articulo en arXiv (2612.36561) y una web de proyecto que conviene verificar antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/lyfcan/MedTrace-9B
- Web del proyecto: https://csyifan.github.io/medtrace/
- Codigo: https://github.com/csyifan/medtrace
- Paper (arXiv): https://arxiv.org/abs/2612.36561
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Checkpoint MedTrace-4B: https://huggingface.co/lyfcan/MedTrace-4B
- Checkpoint MedTrace-Next-4B: https://huggingface.co/lyfcan/MedTrace-Next-4B
- Checkpoint MedTrace-Next-9B: https://huggingface.co/lyfcan/MedTrace-Next-9B
