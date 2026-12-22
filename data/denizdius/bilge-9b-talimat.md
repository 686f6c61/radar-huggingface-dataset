# DenizDius/Bilge-9B-Talimat

## Resumen

Bilge-9B-Talimat es un modelo de lenguaje de 9.031.693.312 parámetros orientado a instrucciones y conversación, con prioridad para el turco y soporte secundario de inglés. Lo publica el usuario DenizDius en Hugging Face como ajuste fino (finetune) del modelo base BILGEM-AI/Bilge-9B-base, y se distribuye con la licencia comunitaria bilge-community-1.0.

El modelo resuelve el problema de disponer de un asistente conversacional en turco con buen seguimiento de instrucciones, razonamiento matemático, modo de pensamiento explícito (etiquetas think) y llamada a herramientas (tool calling). Su relevancia actual radica en que combina un pipeline de entrenamiento completo (SFT, DPO, GRPO y DPO dirigido para inglés y tool calling) con despliegue sencillo en Transformers, vLLM, llama.cpp, Ollama y LM Studio.

La versión documentada es la v1.8, reentrenada desde el modelo base con el objetivo de reducir la insistencia en respuestas incorrectas, corregir el razonamiento del modo think y hacer fiable la llamada a herramientas. El repositorio principal contiene pesos en safetensors en BF16 (54,2 GB), y existe un repositorio separado con cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (valor recomendado en la guia de despliegue); maximo nativo no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF (incluye Q4_K_M y variantes `compat-*`) en repo separado |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (`other`) |
| Formato de pesos | safetensors (repo principal); GGUF (repo Bilge-9B-Talimat-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de aproximadamente 9.000 millones de parámetros etiquetado como familia Qwen3. Según la model card, se entrenaron todos los parámetros del modelo base mediante un pipeline en varias fases: ajuste fino supervisado (SFT) con aproximadamente 1.160 millones de tokens, seguido de DPO, tres rondas de GRPO y un DPO dirigido específicamente a la llamada a herramientas y al inglés.

Los datos de entrenamiento provienen de una mezcla amplia de datasets turcos e ingleses, entre ellos Turkce-Atlas-Instruct, Marul-SFT-TR, turkish-chat-sft-v4, Turkish-SFT-Dataset-v1.0, Turkish-CoT-Instruct-Dataset, turkish-math-186k, turkish-general-reasoning-28k, tquad2, gsm8k-tr, GSM8K, MetaMathQA, tulu-3-sft-mixture, smoltalk2, opc-sft-stage2, self-oss-instruct-sc2-exec-filter-50k, turkish-instruct-50k, GSM8K-TR-Math-SFT y varios conjuntos de tool calling en turco (turkish-tool-calling, turkish-tool-calling-10k, turkish-hermes-function-calling). La composición exacta por porcentaje no está disponible.

La innovación técnica destacable es la gestión del modo de pensamiento: cuando se proporcionan herramientas (`tools`) en la petición, la plantilla desactiva el razonamiento para esa ronda (se ignora `/think`), porque en modo pensamiento el modelo tiende a responder "no tengo acceso" en lugar de invocar herramientas de datos en vivo. Sin herramientas, el modo think funciona con normalidad.

## Capacidades

- Generación de texto conversacional en turco e inglés, con formato de chat ChatML.
- Razonamiento explícito mediante modo de pensamiento (etiquetas think), activable con `/think`, con bloque de pensamiento que se abre y cierra correctamente según las pruebas del autor.
- Razonamiento matemático y resolución de problemas, entrenado con datasets específicos como GSM8K-TR y MetaMathQA.
- Llamada a herramientas / function calling: invoca correctamente la herramienta adecuada cuando se le proporcionan definiciones `tools`, incluso en preguntas sobre datos en vivo.
- Comportamiento de agente: mantiene la identidad del modelo en aplicaciones de agente con system prompt y evita inventar datos cuando no dispone de herramientas.
- Reconocimiento de límites: responde "no lo sé" ante personas o libros desconocidos en lugar de alucinar (9/9 en las pruebas del autor).
- Capacidades multilingües limitadas a turco e inglés.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con una ventana de 8.192 tokens, manteniendo el contexto de la conversación y respondiendo en turco de forma consistente, lo que lo hace adecuado para soporte de primer nivel en mercados turcoparlantes.
- Asistentes con acceso a datos en vivo mediante tool calling: al recibir definiciones de herramientas (por ejemplo, consultas a APIs de clima, inventario o bases de datos), invoca la herramienta correcta en lugar de responder con información obsoleta; las pruebas del autor muestran 24/24 en preguntas de datos en vivo.
- Generación de código y asistencia técnica: entrenado con datasets de código (opc-sft-stage2, self-oss-instruct-sc2-exec-filter-50k), puede integrarse en entornos de desarrollo para autocompletar, explicar o depurar fragmentos, con la ventaja de responder en turco cuando se le pide.
- Tutoring educativo en turco: su entrenamiento con preguntas de exámenes de acceso a la universidad turca (turkish-university-entrance-exam-questions) y matemáticas lo hace útil para explicar ejercicios y resolver problemas paso a paso, activando el modo think para razonamiento detallado.
- Procesamiento de documentos y QA sobre texto turco: el dataset tquad2 (QA extractivo en turco) respalda tareas de respuesta a preguntas sobre documentos; con 8k de contexto puede procesar contratos, informes o artículos moderados.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF Q4_K_M (6-12 GB de VRAM o CPU), puede ejecutarse en portátiles con GPU de consumo mediante Ollama o LM Studio para prototipado y uso personal sin conexión.
- Agentes multi-paso en pipelines internos: combinando tool calling con el modo think desactivado durante llamadas a herramientas, puede orquestar flujos de consulta-acción en aplicaciones de automatización empresarial en turco.

## Benchmarks y rendimiento

Resultados publicados por el autor (lm-eval en formato de chat, 0-shot, greedy, salvo indicación):

| Benchmark | v1.7 | v1.8 |
|---|---|---|
| GSM8K-TR | 78,6 | 78,1 |
| IFEval (prompt, strict) | 47,7 | 47,5 |
| ARC-TR | 73,5 | 73,4 |
| TurkishMMLU | 39,7 | 41,3 |
| HellaSwag-TR | 66,6 | 67,8 |
| Belebele-TR | 75,2 | 76,0 |
| PIQA-TR | 72,7 | 73,3 |
| GSM8K 5-shot multi-turno | 63,2 | 63,5 |

En la cabecera de la model card se citan además GSM8K-TR 77,6, IFEval 48,9 y ARC-TR 71,6 como resultados de pruebas propias frente a otros modelos de instrucciones turcos (Kıvılcım, KTS-Sohbet y Tigin), sin especificar la configuración exacta de esas mediciones.

Pruebas de comportamiento cualitativo (llama.cpp, Q4_K_M, ajustes recomendados), v1.8 frente a v1.7:

| Control | v1.7 | v1.8 |
|---|---|---|
| Identidad correcta en app de agente con system prompt | 14/24 | 24/24 |
| Responde "no lo sé" ante personas/libros desconocidos | 1/9 | 9/9 |
| Bloque think se abre y cierra (60 chats × 3) | 66/201 | 199/199 (presence_penalty 0.5) |
| Test de chat cotidiano con `/think` (153 controles) | 108 | 126-131 |
| Pregunta en inglés + `/think` respondida en turco | 30/30 | 0/30 |
| Invoca la herramienta correcta cuando se le da (datos en vivo, con `/think`) | no disponible | 24/24 |
| Pregunta de datos en vivo sin herramientas: responde "no puedo comprobar" | no disponible | 24/24 |

## Requisitos de hardware

- VRAM para inferencia en BF16 (repo principal): 20-24 GB de GPU, según la model card.
- Cuantizaciones GGUF: 6-12 GB de VRAM o ejecución en CPU.
- GPU recomendadas: no se especifican modelos concretos; por memoria, BF16 requiere GPUs de 24 GB o más (RTX 3090/4090, A10, L4, A100, H100). Con Q4_K_M cabe en GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4070, etc.).
- Opciones de despliegue: Transformers (>=5), vLLM (`vllm serve DenizDius/Bilge-9B-Talimat --dtype bfloat16 --max-model-len 8192`), SGLang, llama.cpp (b13209 o superior para los GGUF normales), Ollama y LM Studio (con los archivos `compat-*`), Jan, KoboldCpp.
- Ajustes recomendados en LM Studio: Temperature 0.6, Repeat Penalty 1.0 (desactivado), top-p 0.9, top-k 40, min-p 0.05, máximo 4096 tokens, contexto 8k. Con Repeat Penalty 1.1 el modelo repite números, símbolos LaTeX y palabras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card menciona tres modelos de instrucciones turcos con los que el autor compara: Kıvılcım, KTS-Sohbet y Tigin. No se proporcionan sus parámetros, contexto ni licencias en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-Talimat | 9,03B | 8k (recomendado) | bilge-community-1.0 | HF (safetensors + GGUF), Ollama, LM Studio |
| Kıvılcım | no disponible | no disponible | no disponible | no disponible |
| KTS-Sohbet | no disponible | no disponible | no disponible | no disponible |
| Tigin | no disponible | no disponible | no disponible | no disponible |

Según el autor, Bilge-9B-Talimat supera a Kıvılcım, KTS-Sohbet y Tigin en matemáticas y seguimiento de instrucciones en sus propias pruebas, pero no se detallan las cifras de los competidores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado mayoritariamente con datos turcos e ingleses, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: el autor reporta mejoras en v1.8 (9/9 en respuestas "no lo sé" ante entidades desconocidas), pero persiste el riesgo general de alucinación en modelos de 9B, especialmente sin herramientas para datos en vivo.
- Limitaciones de idioma: solo turco e inglés; el resto de idiomas no están soportados oficialmente.
- Restricciones de licencia: licencia bilge-community-1.0 (`other`); no se detallan en la información disponible las condiciones exactas para uso comercial, por lo que debe revisarse el archivo LICENSE antes de producción.
- Modo think y herramientas: cuando se pasan `tools`, el razonamiento se desactiva para esa ronda (se ignora `/think`); en modo pensamiento sin herramientas el modelo tiende a decir "no tengo acceso" ante preguntas de datos en vivo.
- Configuración sensible: con Repeat Penalty 1.1 el modelo degrada gravemente (repeticiones, LaTeX roto, bloques think corruptos); usar 1.0.
- Contexto: la ventana recomendada es de 8.192 tokens; el máximo nativo no está documentado.
- Repositorio grande: el repo principal ocupa 54,2 GB en BF16; para entornos con poca memoria hay que usar el repo GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Repositorio GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio GitHub del proyecto: https://github.com/DenizDius/bilge-9b-talimat
- Notebook de Colab: https://colab.research.google.com/github/DenizDius/bilge-9b-talimat/blob/main/notebooks/Bilge_9B_Talimat_Colab.ipynb
- Página en LM Studio Hub: https://lmstudio.ai/seafortune/bilge-9b-talimat
- Modelfile para Ollama: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/blob/main/Modelfile
- Banner del proyecto: https://raw.githubusercontent.com/Denizdius/bilge-9b-talimat/main/assets/banner.png
