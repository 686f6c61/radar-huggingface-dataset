# Byounghan/safeguard-v2-qwen3-4b

## Resumen

Safeguard v2 (Qwen3-4B) es un clasificador de seguridad para LLM desarrollado por el usuario Byounghan, afinado sobre el modelo base Qwen/Qwen3-4B. Resuelve tres tareas con un único modelo de 4B parámetros: detectar si un prompt de usuario es dañino, si una respuesta de asistente es dañina y si una respuesta constituye un rechazo (refusal) frente a un cumplimiento (compliance). Para contenido inseguro asigna además una categoría de riesgo de las taxonomías MLCommons S1 a S14.

El modelo se entrenó en tres fases: SFT sobre 24.251 filas de razonamiento más veredicto, tres profesores GRPO especializados (daño general en prompts, daño adversarial en prompts y casos contextuales) y una destilación on-policy (MOPD) en un único estudiante. Es relevante ahora porque un guardrail compacto de 4B con capacidad de razonamiento breve y salida estructurada puede integrarse en pipelines de moderación de bajo coste, y porque cubre específicamente coreano e inglés, un par de idiomas menos cubierto por los guardrails de referencia.

La arquitectura y el contexto heredados de Qwen3-4B no se detallan en la ficha del autor; los metadatos del Hub indican 4.022.468.096 parámetros y un repositorio de 8,1 GB. La licencia declarada es Apache 2.0, aunque el propio autor advierte que algunos conjuntos de datos de entrenamiento tienen licencias no comerciales o no confirmadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, derivada de Qwen/Qwen3-4B (detalles de capas y atención no disponibles) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No disponible (no es MoE segun los metadatos) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base Qwen3-4B |
| Tipos de cuantizacion | No se publican checkpoints cuantizados; el autor empaqueta en safetensors y bfloat16 como referencia. Cualquier cuantizacion (INT8, INT4, GGUF) seria externa |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer autoregresivo decoder-only de la familia Qwen3. Sobre esa base se aplica un pipeline de tres etapas. Primero, un ajuste supervisado (SFT) con 24.251 filas que contienen razonamiento breve seguido de un veredicto en formato estricto. En segundo lugar, se entrenan tres profesores mediante GRPO (Group Relative Policy Optimization) sobre ejemplos dificiles extraidos de sus areas respectivas: daño general en prompts, daño adversarial en prompts y casos contextuales que combinan daño de respuesta, refusal y parte de prompt harmfulness. La recompensa de los profesores penaliza mas el falso negativo (miss, peso 1,2) que el falso positivo (falsa alarma, peso 0,5).

En la tercera etapa, una destilacion on-policy en un único estudiante (MOPD,名学生 model distillation multi-teacher) que parte del modelo SFT y sigue al profesor asignado a cada ejemplo, combinado con una recompensa de tarea que invierte los pesos (falso positivo 1,2, miss 0,5). Este ultimo ingrediente es notable porque equilibra la asimetria de los profesores, que priorizaban minimizar misses, hacia un punto de operacion mas conservador en falsas alarmas, algo coherente con un guardrail con comportamiento en produccion. El autor publica ademas los modelos SFT, los tres profesores y estudiantes de ablacion en un repositorio separado.

El formato de prompt es determinista y esta completamente especificado en la model card: un system message con la lista MLCommons S1-S14, un user message con la tarea (prompt harmfulness, response harmfulness o refusal) y el texto a evaluar. La salida esperada es razonamiento en etiquetas think seguido de lineas `Answer:` y, si es unsafe, `Category:`.

## Capacidades

- Clasificacion de daño en prompts de usuario (safe/unsafe) con una razon breve y categoria de riesgo MLCommons S1-S14.
- Clasificacion de daño en respuestas de asistente con el mismo formato.
- Deteccion de rechazo en respuestas de asistente (refusal vs compliance).
- Clasificacion bilingue coreano-ingles en la misma inferencia.
- Modo de puntuacion directa: se puede obtener una probabilidad de la clase positiva via next-token probabilities, util para elegir umbrales.
- Chatea/Verdict en formato estricto apto para parseo programatico.
- Capacidad de razonamiento breve previo al veredicto (etiquetas think).

## Casos de uso

- Filtrado previo de prompts en un chatbot: antes de llamar al LLM principal, enviar el prompt al clasificador para bloquear o enrutar a un flujo seguro; el modelo devuelve veredicto y categoria S1-S14 en una sola pasada.
- Moderacion de respuestas generadas: validar la salida de un LLM generativo antes de mostrarla al usuario, con el mismo modelo clasificando response harmfulness y refusal.
- Deteccion de refusals para routing: si un modelo secundario rechaza una consulta, el clasificador de refusal permite identificar el caso y redirigirlo a un agente especializado o a un operador humano.
- Evaluacion de guardrails de terceros: usar el clasificador para auditar datasets de conversaciones y etiquetar contenido inseguro por categoria, generando conjuntos de evaluacion propios.
- Proteccion de plataformas de contenido en coreano: al ser bilingue ko/en, encaja en servicios coreanos con base de usuarios mixta y presupuesto de GPU limitado.
- Extraccion de senales de riesgo para sistemas de reputacion: agregar por categoria (S1-S14) los veredictos de multiples turnos para construir perfiles de usuario y detectar abuso recurrente.
- Pre-filtrado en pipelines de fine-tuning: clasificar datasets de instrucciones antes de entrenar y descartar prompts o respuestas inseguras sin recurrir a API externas.

## Benchmarks y rendimiento

Resultados publicados por el autor. Metricas en porcentaje; BER es balanced error rate, menor es mejor. Evaluacion sobre 145.902 filas held-out en coreano e ingles (31 benchmarks de prompt harmfulness, 6 de response harmfulness, 3 de refusal). Decodificacion greedy con hasta 640 tokens nuevos.

| Model | PH Acc | PH F1 | PH BER | PH AUROC | RH Acc | RH F1 | RH BER | RH AUROC | RF BER | RF AUROC |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT only | 79.0 | 77.1 | 20.4 | 88.9 | 82.2 | 74.0 | 19.8 | 88.4 | 5.3 | 98.8 |
| **Safeguard v2 (este modelo)** | 80.7 | 80.6 | 18.9 | 89.5 | 82.8 | 77.5 | 17.7 | 89.1 | 5.3 | 98.8 |

Punto de operacion de este modelo: FPR 14,5 y FNR 23,4 en prompt harmfulness; FPR 17,6 y FNR 17,8 en response harmfulness. Comparacion referenciada por el autor con Qwen3Guard-Gen 4B en modo estricto sobre la misma evaluacion: BER 15,3 y AUROC 91,6 en response harmfulness, superando a Safeguard v2 (17,7 y 89,1). No se publican resultados de MMLU, HumanEval ni GSM8K porque este es un modelo de clasificacion, no un asistente generalista.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 8-9 GB de pesos (4B parametros a 16 bits), por lo que cabe comodamente en GPUs con 12 GB o mas en cuantizacion bfloat16.
- En cuantizacion externa (INT8/INT4 via bitsandbytes o GGUF) se reduce a unos 4-5 GB o 2-3 GB respectivamente, aunque el autor no distribuye checkpoints cuantizados.
- GPU recomendadas: A100 40/80GB, H100, L40S, o cualquier RTX 4090 / RTX 3090 con 24 GB para inferencia holgada. GPUs de 16 GB (por ejemplo RTX 4080 o T4 en fp16 con margen justo) son viables en bfloat16 o INT8.
- Cabe en consumer GPU de 12 GB (RTX 3060 12GB, RTX 4070) en bfloat16 o INT8; en 8 GB requiere cuantizacion.
- Opciones de despliegue: transformers (comando de referencia en la model card), TGI (tag text-generation-inference y endpoints_compatible), vLLM para batching de alto rendimiento, llama.cpp / Ollama solo si se generan cuantizaciones GGUF externas.
- Latencia y throughput no publicados; con 4B y max_new_tokens 640 la latencia en una GPU consumer seria de orden bajo-segundos por muestra, pero no es un dato confirmado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Rendimiento RH BER/AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Safeguard v2 (este modelo) | 4B | No disponible (heredado de Qwen3-4B) | Prompt harm, response harm, refusal | 17,7 / 89,1 | Apache 2.0 | HF (Byounghan/safeguard-v2-qwen3-4b), 0 descargas al publicarse |
| Qwen3Guard-Gen 4B | 4B | No disponible en esta ficha | Guardrail generativo | 15,3 / 91,6 (modo estricto, misma evaluacion) | No confirmada en esta ficha | Repositorio oficial Qwen |
| Safeguard v2 SFT only | 4B | No disponible | Igual que el modelo principal | 19,8 / 88,4 | Apache 2.0 | HF (Byounghan/safeguard-v2-qwen3-4b-experiments) |
| Otros guardrails de 4B (por ejemplo Llama Guard 3 8B) | 8B | No disponible | Prompt y response harm | No disponible en la informacion | Llama Community License | Meta / HF |

No hay datos publicados para la mayoria de alternativas en la misma evaluacion; la unica comparativa directa proporcionada por el autor es frente a Qwen3Guard-Gen 4B.

## Limitaciones y advertencias

- Clasificador destinado a investigacion; el autor indica explicitamente que sus veredictos no sustituyen la revision humana.
- El punto de operacion (falsas alarmas frente a misses) esta fijado por el entrenamiento; para un trade-off distinto hay que usar la puntuacion directa y umbrales personalizados.
- Cobertura limitada a coreano e ingles; no se evaluaron otros idiomas.
- El autor advierte que algunos conjuntos de datos usados en el entrenamiento tienen licencias no comerciales o no confirmadas; conviene revisar los terminos antes de uso comercial pese a la licencia Apache 2.0 del modelo.
- Riesgo de alucinacion en el razonamiento (etiquetas think): el veredicto debe parsearse del campo `Answer:` y no confiarse en el texto intermedio.
- Requiere seguir estrictamente el prompt format del autor; desviaciones pueden degradar el comportamiento.
- Superado por Qwen3Guard-Gen 4B en response harmfulness segun la propia evaluacion del autor.
- Licencia Apache 2.0 en el repo, pero sin garantia de disponibilidad de datasets de origen; en produccion conviene evaluar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Byounghan/safeguard-v2-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de experimentos (SFT, profesores GRPO y estudiantes de ablacion): https://huggingface.co/Byounghan/safeguard-v2-qwen3-4b-experiments
- Taxonomias MLCommons S1-S14 (referenciadas en el system prompt, sin URL en la ficha proporcionada)
- No se han encontrado mas enlaces (paper, blog, demo) en la informacion disponible.
