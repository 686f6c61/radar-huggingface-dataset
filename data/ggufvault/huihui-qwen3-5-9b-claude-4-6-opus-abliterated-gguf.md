# ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-GGUF es la version cuantizada en formato GGUF del modelo multimodal huihui-ai/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated, un modelo de 9,65 mil millones de parametros derivado de la familia Qwen 3.5 y ajustado mediante destilacion de razonamiento por la comunidad Jackrong a partir de trazas de Claude 4.6 Opus. Sobre esa base, huihui-ai aplica una tecnica de "abliteration" que elimina direcciones de activacion asociadas al rechazo, produciendo una variante sin censura orientada a casos de uso donde los filtros estandar resultan demasiado restrictivos.

La version publicada por ggufvault anade cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, junto con el fichero mmproj necesario para mantener la torre de vision. El resultado permite ejecutar un modelo multimodal con capacidad de razonamiento en cadena de pensamiento (etiquetas think) y de llamada a herramientas en equipos locales mediante Ollama, llama.cpp, LM Studio o Jan.

Es relevante ahora porque combina tres piezas dificiles de encontrar juntas en un modelo de 9B: modalidad imagen-texto, modo de razonamiento explicito y despliegue en CUDA consumer sin servidores de inferencia dedicados. La licencia Apache 2.0 y el pipeline image-text-to-text lo hacen apto para prototipado rapido y despliegues on-premise, siempre que se asuma el caveat de que el modelo es una modificacion comunitaria sin auditoria y con comportamiento de seguridad alterado deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso multimodal con torre de vision) |
| Parametros totales | 9,65 B (9.197.093.888 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes iMatrix iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la torre de vision |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9,65B en la arquitectura Qwen3_5ForConditionalGeneration, que integra encoders de vision y texto para tareas image-text-to-text. No es una mezcla de expertos, por lo que todos los parametros se activan en cada token. La plantilla de chat incluida en el GGUF es ChatML con soporte de plantilla Jinja2 (`--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`, y formato especifico para llamadas a herramientas mediante etiquetas `tool_call`.

El linaje de entrenamiento parte de Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2, un modelo destilado en razonamiento estilo Claude 4.6 Opus; huihui-ai aplico posteriormente abliteration para reducir la tendencia a rechazar peticiones. No se dispone de detalles publicos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

La cuantizacion se realizo con llama.cpp usando un corpus de calibracion denominado bartowski_v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla multi-dominio busca preservar calidad en conversacion multiturno, llamadas a funciones, matematicas con razonamiento y codigo.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo de razonamiento en cadena de pensamiento (etiquetas think).
- Comprension de imagenes mediante torre de vision y fichero mmproj (pipeline image-text-to-text).
- Soporte de tool calling / function calling con formato JSON dentro de etiquetas `tool_call`, segun la plantilla Jinja2 incluida.
- Soporte de conversaciones multi-turno y de llamadas a herramientas encadenadas (multi-step tool use) en la plantilla.
- Capacidad de razonamiento y resolucion de problemas matematicos por destilacion de trazas CoT.
- Generacion de codigo, incluido el corpus de calibracion Python.
- Comportamiento "abliterated" (sin censura), orientado a reducir rechazos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Endpoints compatibles con la API de transformers y despliegue local via llama.cpp / Ollama / LM Studio.

## Casos de uso

- Atencion al cliente automatizada on-premise: el modelo puede gestionar conversaciones multiturno en castellano castellano con plantilla ChatML y tool calling para consultar sistemas internos (pedidos, tickets) sin recurrir a APIs de terceros.
- Analisis de capturas y documentos con imagen: el pipeline image-text-to-text permite extraer texto de capturas de pantalla, resumir graficos o interpretar diagramas en un flujo local con mmproj.
- Generacion de codigo asistida en editor local: la plantilla soporta llamadas a herramientas y el corpus de calibracion incluye codigo Python, util para asistentes tipo copilot que se ejecutan en la maquina del desarrollador.
- Agentes de investigacion con razonamiento encadenado: el modo thinking permite que el modelo planifique pasos, invoque funciones y reutilice respuestas previas (`tool_response`) dentro de la plantilla.
- Procesado de documentacion tecnica con privacidad: al ejecutarse con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja con entornos con requisitos de confidencialidad.
- Prototipado de evaluaciones con contenido sensible o restringido: la variante abliterated reduce rechazos en tareas de red teaming, analisis de seguridad o generacion de texto de ficcion con tematica adulta.
- Educacion y tutoria local: el modelo puede explicar su razonamiento en modo CoT, util para entornos de aprendizaje sin conexion.
- Revisión de imagenes medicas o industriales en prototipos con supervisión humana (no para diagnostico autonomo).

## Benchmarks y rendimiento

La model card del repositorio incluye capturas de pantalla con figuras de benchmarks copiadas del modelo base Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2, pero los valores numericos no estan disponibles en forma legible en la informacion proporcionada. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin contar KV cache): Q8_0 entorno a 10-11 GB; Q6_K 7,5-8,5 GB; Q5_K_M 6,5-7,5 GB; Q4_K_M 5,5-6,5 GB. Sumar la torre de vision (mmproj) y la KV cache en funcion de la longitud de contexto efectiva.
- GPU recomendadas para produccion: A100 40GB, H100 80GB o L40S 48GB para concurrencia alta con Q8_0/Q6_K y contexto largo.
- GPU consumer: cabe en RTX 4090 (24 GB) con holgura en Q8_0 y en RTX 4080/4070 Ti (16 GB) con Q5_K_M o Q4_K_M. En GPUs de 8-12 GB (RTX 3060 12GB, RTX 4060 Ti 16GB) es viable Q4_K_M con contexto moderado.
- Apple Silicon: aprovecha Metal de llama.cpp; un Mac con 16 GB unificados ejecuta Q4_K_M con margen.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los endpoints marcados como `endpoints_compatible` sugieren compatibilidad con la API de transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio completo: 32,3 GB (incluye todos los niveles de cuantizacion y mmproj), por lo que conviene descargar solo el fichero GGUF y el mmproj concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Razonamiento (think) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-GGUF | 9,65 B densos | no disponible | Si (mmproj) | Si | Apache 2.0 | GGUF en HF, llama.cpp/Ollama/LM Studio |
| huihui-ai/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated | 9,65 B densos | no disponible | Si | Si | Apache 2.0 | Pesos transformers en HF |
| Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2 | no disponible | no disponible | no disponible | Si | no disponible | HF |
| ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-i1-GGUF | 9,65 B densos | no disponible | Si | Si | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

La comparativa con otras familias de modelos (Llama, Mistral, Gemma de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al tratarse de una variante abliterated, el modelo ha sido modificado deliberadamente para reducir rechazos, lo que aumenta el riesgo de generar contenido sensible sin avisos. No es apto para despliegues orientados al publico sin filtros adicionales.
- Es un derivado comunitario sin auditoria publicada de seguridad ni de sesgos; los sesgos heredados del modelo base y del proceso de abliteration son desconocidos.
- Riesgo de alucinacion en tareas factuales, especialmente con cuantizaciones agresivas (Q4_K_M) y en modo thinking largo.
- La longitud de contexto no esta declarada; el rendimiento puede degradarse con prompts largos sin datos verificados.
- Idiomas soportados no disponibles; no se garantiza calidad consistente en castellano fuera de la plantilla de calibracion.
- La cuantizacion puede introducir regresiones en la torre de vision si se utiliza una version de llama.cpp anterior al soporte de mmproj compatible con Qwen3_5ForConditionalGeneration.
- El repositorio pesa 32,3 GB; conviene descargar solo los ficheros necesario para evitar consumo innecesario de disco y ancho de banda.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Las figuras de benchmarks del modelo base estan en capturas de pantalla; conviene verificar los números en el repositorio original antes de asumir calidad de razonamiento o codigo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated
- Linaje upstream (Jackrong): https://huggingface.co/Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2
- Variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-Claude-4.6-Opus-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion (teknium/OpenHermes-2.5): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion (openai/gsm8k): https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion (iamtarun/python_code_instructions_18k_alpaca): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
