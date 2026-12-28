# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF

## Resumen

Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF es la version cuantizada en formato GGUF de un modelo multimodal de 4.326.350.848 parametros, generado por ggufvault a partir del modelo base xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic. El modelo original combina la base Qwen3.5 (arquitectura Qwen3_5ForConditionalGeneration) con fusion SLERP y tecnicas de merge de dos lineas de trabajo: Qwopus3.5-4B-Coder-UNCENSORED-heretic y modelos de la familia DeepSeek-V4-Pro, segun los benchmarks comparativos que el autor publica en la model card.

La relevancia practica de esta publicacion es que permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. El repo incluye cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y un mmproj para el componente de vision, y cubre cinco idiomas (en, zh, es, ru, ja) con licencia Apache 2.0. Se publico el 21 de diciembre de 2026 y, en el momento de redactar la ficha, acumula 2.620 descargas.

La propuesta del modelo es un asistente pequeno, multilingue, con razonamiento y codigo, orientado a agentes y tool calling. El bloqueo de la conversacion y el template ChatML estan copiados del modelo base, con soporte para etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 4.326.350.848 (metadatos del Hub); la model card indica 4,66B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (los tres ultimos etiquetados en los tags del repo); ademas existe una familia de iQuants en otro repo |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

Datos adicionales: el repo ocupa 10,4 GB, la plantilla de chat es ChatML (Qwen / Thinking-Ready) copiada del modelo base con 7.991 caracteres y lista para usar con `--jinja`, y la pipeline declarada es image-text-to-text.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5, del que la model card indica la clase `Qwen3_5ForConditionalGeneration`. La construccion concreta del checkpoint combina varias fuentes mediante una fusion SLERP de dos pasos (2xMerge) sobre la base Qwen3.5-4B, integrando pesos de Qwopus3.5-4B-Coder-UNCENSORED-heretic y de lineas derivadas de DeepSeek. La denominacion "heretic" remite a la linea de checkpoints sin censura del ecosistema del modelo base.

Los datasets que el autor lista como parte del linaje de entrenamiento son Jackrong/Claude-opus-4.6-TraceInversion-9000x, Jackrong/Claude-opus-4.7-TraceInversion-5000x y lambda/hermes-agent-reasoning-traces. No se documenta volumen de tokens, composicion exacta, proceso de RLHF o DPO, ni cualquier tecnica de decodificacion especulativa en la informacion disponible. La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp usando el corpus de calibracion bartowski_v6 (Bartowski calibration_datav5.txt + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca), diseñado como mezcla estratificada de chat multi-turno, tool calling, chain-of-thought matematica y codigo.

## Capacidades

- Generacion de texto conversacional en cinco idiomas: ingles, chino, castellano, ruso y japones.
- Razonamiento y chain-of-thought con etiquetas think gestionadas por la plantilla ChatML copiada del modelo base.
- Generacion y asistencia de codigo, heredada de la linea Qwopus3.5-Coder y de datasets de instrucciones de codigo Python.
- Matematica y problemas de razonamiento aritmetico entrenados con datos del tipo GSM8K.
- Modalidad multimodal image-text-to-text con archivo mmproj incluido para el codificador de vision.
- Capacidades de agente y tool/function calling, con datasets de trazas de agente incluidos en el linaje (lambda/hermes-agent-reasoning-traces).
- Enrutamiento compatible con endpoints de la API de OpenAI segun los tags del repositorio (`endpoints_compatible`).
- No se documenta soporte de audio, ni deteccion de objetos mas alla de lo que cubre la modalidad image-text-to-text estandar de Qwen3.5.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en castellano, ingles, chino, ruso y japones, con plantilla ChatML y modo thinking para respuestas razonadas. Su tamano de 4,3B permite desplegarlo en una sola GPU para atender peticiones concurrentes sin costes elevados de inferencia.
- Generacion de codigo en pipelines internos: la herencia de Qwopus3.5-Coder y la cuantizacion GGUF permiten integrarlo en herramientas de revision o scaffolding con llama.cpp u Ollama, ejecutando en portatil o workstation sin GPU dedicada.
- Asistente de agente con tool calling: el modelo declara soporte de function calling y se entreno con trazas de agente (hermes-agent-reasoning-traces), lo que lo hace adecuado para orchestrar APIs en tareas multi-paso como consulta de bases de datos o gestion de tickets.
- Analisis de documentos con imagenes: gracias al archivo mmproj para el codificador de vision, puede procesar capturas de pantalla, diagramas o formularios y responder preguntas sobre ellos en local, sin enviar datos a servicios en la nube.
- Prototipado de asistentes con modo thinking: la plantilla ChatML con etiquetas think permite separar la fase de razonamiento de la respuesta final, util para depurar prompts y construir narrativas de explicabilidad en demos internas.
- Razonamiento matematico en herramientas educativas: los datos GSM8K del linaje y de calibracion lo hacen apto para asistentes de resolucion de problemas con explicaciones paso a paso en un entorno controlado.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: los GGUF Q4_K_M/Q5_K_M caben en hardware consumer, permitiendo ejecutar analisis de imagenes y chat sobre datos sensibles en local.

## Benchmarks y rendimiento

La model card incluye una tabla parcial con cifras copiadas del modelo base (pre-cuantizacion). Los datos disponibles son:

| Tarea (metrica) | DeepSeek-V4-Pro-Qwen3.5-4B | Qwopus3.5-4B-Coder | Qwen3.5-4B-DeepThought-STEM | Wukong-4B (este modelo) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0,7567 | 0,7508 | **0,7778** | 0,7525 |
| ARC-Challenge (acc_norm) | 0,5350 | 0,5367 | 0,5478 | **0,5512** |
| GSM8K (exact_match) | **0,7756** | 0,7384 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks para las versiones cuantizadas GGUF (Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible. Tampoco se ofrecen datos de MMLU, HumanEval ni evaluaciones multimodales.

## Requisitos de hardware

- Q8_0: aproximadamente 4,7 GB de pesos, mas overhead de contexto y el mmproj (cien a trescientos MB adicionales segun configuracion); recomendable GPU con 8 GB o mas de VRAM.
- Q6_K: aproximadamente 3,7 GB de pesos; cabe en GPU consumer de 8 GB (RTX 4060, RTX 3060 Ti, RTX 3070) y en equipos Apple Silicon a partir de 16 GB de RAM unificada.
- Q5_K_M: aproximadamente 3,2 GB de pesos; adecuado para GPUs de 6 a 8 GB y para portatiles con 16 GB de RAM.
- Q4_K_M: aproximadamente 2,8 GB de pesos; cuantizacion recomendada para GPUs consumer de 4 a 6 GB (RTX 3050 6GB, GTX 1660) y para ejecucion en CPU con 8-16 GB de RAM.
- GPU de datacenter: no requiere A100 ni H100, pero puede ejecutarse en ellas con throughput muy alto; no se han publicado latencias ni throughput medidos.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, Jan y Open WebUI segun la model card; compatibilidad con plantilla `--jinja` y endpoints OpenAI-compatible.
- Para uso multimodal es necesario cargar el mmproj junto con el archivo principal.
- No se han publicado cifras de latencia, throughput ni consumo energetico en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic (GGUF) | 4,33B | no disponible | Apache 2.0 | Multimodal image-text-to-text, cinco idiomas, modo thinking |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | ~4B | no disponible | no disponible en esta ficha | Mejor GSM8K que Wukong en la tabla base (0,7756) |
| Jackrong/Qwopus3.5-4B-Coder | ~4B | no disponible | no disponible en esta ficha | Enfocado a codigo; GSM8K 0,7384 |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | ~4B | no disponible | no disponible en esta ficha | Mejor ARC-Easy (0,7778); orientado a STEM |

Los modelos comparados pertenecen al mismo linaje Qwen3.5-4B y comparten el mismo orden de magnitud de parametros. La diferencia clave de Wukong es la modalidad multimodal declarada y el empaquetado GGUF con mmproj para despliegue local. No se dispone de datos de contexto ni de benchmarks normalizados para realizar una comparativa completa.

## Limitaciones y advertencias

- El checkpoint proviene de la linea "heretic" (sin censura), lo que puede aumentar la probabilidad de respuestas sensibles o inapropiadas en produccion; es necesario evaluar filtros y politicas antes de exponerlo a usuarios finales.
- La fusion SLERP de varios modelos puede amplificar sesgos heredados de cada fuente; no se documenta una evaluacion especifica de sesgos en la informacion disponible.
- Riesgo de alucinacion propio de modelos de 4B: conviene combinar con tecnicas de verificacion y citas en aplicaciones que requieran precision factual.
- Los benchmarks reportados corresponden al modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M introducen una degradacion adicional no medida en el repo.
- No se documenta la longitud de contexto soportada, por lo que no conviene asumir ventanas superiores a las tipicas de la familia Qwen3.5 sin verificarlo empiricamente.
- Aunque la licencia es Apache 2.0, el modelo base y las fuentes de entrenamiento tienen sus propias atribuciones; en caso de uso comercial conviene revisar las licencias de todos los componentes del linaje.
- El soporte multilingue se declara por tags y model card, pero no hay benchmarks por idioma que confirmen la calidad de ruso, japones o chino.
- La model card indica 4,66B parametros mientras los metadatos del Hub registran 4.326.350.848; se recomienda medir el checkpoint real antes de dimensionar el hardware.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Linaje upstream: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Version iQuant separada: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de trazas de agente: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Dataset de trazas Claude opus 4.6: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset de trazas Claude opus 4.7: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Modelo comparable DeepSeek-V4-Pro-Qwen3.5-4B: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Modelo comparable Qwopus3.5-4B-Coder: https://huggingface.co/Jackrong/Qwopus3.5-4B-Coder
- Modelo comparable Qwen3.5-4B-DeepThought-STEM: https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
