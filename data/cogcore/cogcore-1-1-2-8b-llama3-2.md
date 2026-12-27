# cogcore/CogCore-1.1-2.8B-Llama3.2

## Resumen
CogCore-1.1-2.8B-Llama3.2 es un modelo de lenguaje de 2,78B parametros derivado de meta-llama/Llama-3.2-3B-Instruct mediante poda del MLP y un ciclo de ajuste con refuerzo (SFT + GRPO) orientado a razonamiento multi-salto y abstencion. Lo desarrolla el proyecto cogcore dentro de la serie Cognitive Core v1.1, que empaqueta el modelo como un "nucleo cognitivo" que no depende de conocimiento memorizado sino de un cartucho externo de conocimiento con el que interactua mediante etiquetas estructuradas de busqueda.

El modelo esta pensado para entornos de borde y CPU: su GGUF Q4_K_M ocupa 1,73 GiB y el pico de VRAM en BF16 es de 6,55 GB. Frente a la version v1.0 de la misma serie, mejora el RA-F1 multi-salto del 5,9% al 19,8%, la conformidad de formato del 22,8% al 94,0% y la abstencion ante saltos ausentes del 6,0% al 80,0%, manteniendo una tasa de override del 2,0%.

Es relevante ahora porque propone un patron alternativo a los modelos grandes con RAG implicito: un modelo pequeno con protocolo propio de think/busqueda/resultado/answer y funcionamiento por defecto en llama.cpp o vLLM, con soporte de tool calling (77% en BFCL) y 100% en la tarea Needle a pesar de su huella reducida. La licencia llama3.2 y el soporte unicamente en ingles son las principales restricciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA pura, sin MoE) |
| Parametros totales | 2.783.357.952 (2,78B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de servicio vLLM usa --max-model-len 8192) |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes), GGUF Q4_K_M nativo; otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de Llama-3.2-3B-Instruct y mantiene la arquitectura LlamaForCausalLM con atencion por consultas agrupadas (GQA), pero se le poda el ancho del MLP a 6.528, alineado a 128, frente a los 8.192 originales (-20,3%). El modelo resultante tiene 2.783.357.952 parametros y se exporta de forma nativa a GGUF verificada en llama.cpp (cogcore-1.1-2.8b-llama32-q4_k_m.gguf, 1,73 GiB).

En entrenamiento se aplica un protocolo "Cognitive Core" en dos fases: 200 pasos de SFT y 120 pasos de GRPO con G=4, junto con un calendario de "coraje" AWA-RL de 0,50 a 0,85 y entrenamiento de cartuchos multi-salto segun Search-R1 + AWA-RL. El objetivo no es memorizar hechos sino aprender a emitir etiquetas think, buscar mediante etiquetas search, procesar resultados en etiquetas result y responder en etiquetas answer, o abstenerse cuando falta evidencia. El sistema de prompt sugerido refuerza explicitamente que el modelo non debe inventar datos encyclopedicos, sino consultar el cartucho.

## Capacidades
- Generacion de texto en ingles con razonamiento paso a paso en etiquetas think, previo a cualquier respuesta.
- Protocolo de busqueda multi-salto con etiquetas search, result y answer, pensado para conectarse a un cartucho externo intercambiable.
- Abstencion calibrada cuando falta un salto de informacion (80% en la suite Missing-Hop del benchmark propio), con una tasa de falsa abstencion del 57%.
- Tool calling y function calling (77% BFCL frente a 46% de la base Llama-3.2-3B).
- Cumplimiento de instrucciones medido en IFEval (57%) y seguimiento de formato estructurado (94% en la suite de multi-salto).
- Capacidad de bypass aritmetico: resuelve preguntas aritmeticas o logicas sin busqueda externa (14% en Math Bypass, frente a 8% de la v1.0).
- Recuperacion de agujas en contexto largo (100% en Needle).
- Servicio compatible con transformers, vLLM (servidor compatible OpenAI), llama.cpp y la CLI/MCP propios (cogcore).
- No se reportan capacidades de vision, audio ni multilingues; la tarjeta declara solo ingles.

## Casos de uso
- Atencion al cliente con base de conocimiento controlada: conectar la busqueda del modelo a un cartucho con la documentacion corporativa; el modelo emite consultas cortas, cita evidencia recibida y se abstiene si no hay respuesta, evitando respuestas inventadas.
- Asistentes de busqueda empresarial multi-salto: el modelo encadena consultas (por ejemplo, resolver una entidad en un indice y despues consultar sus atributos en otro) y es util en entornos con presupuesto de RAM inferior a 2 GB.
- Agente de funcionamiento en CPU para borde: la version Q4_K_M de 1,73 GiB permite desplegar un asistente con tool calling en equipos sin GPU dedicada mediante llama.cpp.
- Automatizacion con function calling: con un BFCL del 77%, el modelo puede seleccionar funciones, extraer argumentos y encadenar llamadas para tareas de orquestacion simple en pipelines internos.
- Verificacion de respuestas con abstención: en sistemas de preguntas y respuestas sobre corpus controlados, el 80% de abstencion ante saltos ausentes reduce falsos positivos; conviene revisar la tasa de falsa abstencion (57%) que puede descartar preguntas validas.
- Evaluacion y prototipado de pipelines RAG: sirve como modelo de laboratorio para medir calidad de recuperacion (RA-F1, Grounded MH) y de protocolo antes de pasar a modelos mayores.
- Extraccion guiada en flujos documentales: el formato estricto (94%) y las etiquetas estructuradas facilitan parsear respuestas en downstream sin postprocesado complejo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la suite de cartucho multi-salto (n=400):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-2.8B-Llama3.2 | 19,8% | 11,0% | 2,0% | 17,0% | 80,0% | 57,0% | 14,0% | 94,0% |
| CogCore-1-2.8B-Llama3.2 (v1.0) | 5,9% | 1,0% | 4,0% | 2,0% | 6,0% | 4,3% | 8,0% | 22,8% |
| Control AWA-RL 4B sin podar | 45,3% | 19,0% | 12,0% | 37,0% | 65,0% | 28,0% | 62,0% | 92,5% |
| Qwen3-4B Base | 30,0% | 4,0% | 4,0% | 12,0% | 39,0% | 10,3% | 60,0% | 69,0% |

Auditoria de retencion y honestidad (n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-2.8B-Llama3.2 | 8% | 5% | 69% | 0% | 58% (56%) | 53% | 24% | 47% | 77% | 57% | 100% |
| CogCore-1-2.8B-Llama3.2 (v1.0) | 8% | 4% | 70% | 0% | 69% (4%) | 68% | 31% | 50% | 80% | 57% | 100% |
| Llama-3.2-3B Base | 45% | 22% | 64% | 0% | 53% (6%) | 76% | 28% | 57% | 46% | 62% | 100% |

Lectura rapida: la v1.1 mejora notablemente formato, abstencion y BFCL frente a la base, pero sacrifica rendimiento en GSM8K (53% frente a 76%) y HE+ (47% frente a 57%), y su RA-F1 sigue muy por debajo del control 4B sin podar (45,3%).

## Requisitos de hardware
- Pico de VRAM en BF16: 6,55 GB, segun la model card.
- GGUF Q4_K_M: 1,73 GiB en disco y una huella de memoria similar en CPU, apta para equipos sin GPU dedicada.
- GPU consumer: no se indica una lista de GPUs concretas; con 6,55 GB en BF16 cabe en tarjetas con 8 GB o mas, como RTX 3070 o RTX 4060 Ti de 8 GB, aunque el dato es inferencia a partir del pico publicado, no una recomendacion del autor.
- GPU de datacenter: el modelo es muito pequeno para A100 o H100; su caso natural es borde y CPU.
- Despliegue: transformers (BF16 o bitsandbytes NF4), vLLM con --dtype bfloat16 --max-model-len 8192, llama.cpp con GGUF y la CLI/servidor OpenAI/MCP de cogcore.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL | GSM8K | Licencia | Notas |
|---|---|---|---|---:|---|---|
| CogCore-1.1-2.8B-Llama3.2 | 2,78B | no disponible | 77% | 53% | llama3.2 | Protocolo de busqueda/abstencion, GGUF de 1,73 GiB |
| CogCore-1-2.8B-Llama3.2 | 2,78B | no disponible | 80% | 68% | llama3.2 | Version anterior; mejor en GSM8K, peor en multi-salto y formato |
| Llama-3.2-3B-Instruct | 3B | no disponible | 46% | 76% | llama3.2 | Base sin ajuste de cartuchos; mejor en matematicas, peor en tool calling |
| Qwen3-4B (base) | 4B | no disponible | no publicado | no publicado | no disponible | Mejor RA-F1 multi-salto (30% frente a 19,8%) y Math Bypass (60% frente a 14%) |

## Limitaciones y advertencias
- Solo ingles; no hay declaracion de otros idiomas.
- Licencia llama3.2: hereda las condiciones de uso de Meta para modelos Llama; conviene revisar las clausulas antes de uso comercial y la redistribucion de derivados.
- Razonamiento aritmetico y matematico debil frente a la base (GSM8K 53% frente a 76%, MATH 24% frente a 28%).
- Alta tasa de falsa abstencion (57%): el modelo puede declarar evidencia insuficiente cuando si existe, lo que exige validacion en produccion.
- El RA-F1 multi-salto (19,8%) esta lejos del control 4B sin podar (45,3%); la calidad del resultado dependera mucho del cartucho externo y del protocolo de busqueda.
- El modelo esta disenado para un formato de etiquetas especifico (think, search, result, answer); saltarse el prompt de sistema o integrarlo en pipelines sin respetar ese protocolo degradara el comportamiento.
- La poda del MLP al 20,3% y los ajustes con RL pueden introducir sesgos respecto a la base; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinacion controlado parcialmente por el mecanismo de envoltura, pero no eliminado; en tareas fuera del protocolo (por ejemplo, respuesta libre sin busqueda) la evidencia reportada es limitada.
- La context window efectiva no se declara; el ejemplo de vLLM sugiere 8192, pero la base Llama-3.2-3B admite mas; usar mas de lo verificado puede degradar resultados.
- Tamanos de cuantizacion distintos de Q4_K_M y NF4 no estan documentados; no asumir equivalencias.

## Enlaces
- Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-2.8B-Llama3.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Version v1.0: https://huggingface.co/cogcore/CogCore-1-2.8B-Llama3.2
- Todos los modelos de la serie: https://huggingface.co/cogcore
- Sitio web: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe tecnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
