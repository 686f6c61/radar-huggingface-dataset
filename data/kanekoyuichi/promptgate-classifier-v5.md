# kanekoyuichi/promptgate-classifier-v5

## Resumen

promptgate-classifier-v5 es un clasificador de secuencias basado en DistilBERT multilingüe, desarrollado por kanekoyuichi como componente del proyecto PromptGate. Su tarea es el cribado de prompt injection y jailbreak en entradas de usuario en inglés, japonés y chino, devolviendo una etiqueta binaria (`SAFE` o `ATTACK`). Sustituye a la versión anterior, promptgate-classifier-v4.

El modelo parte de `distilbert/distilbert-base-multilingual-cased` y se afinó de forma continuada desde el clasificador v3.1 de PromptGate. Cuenta con 135.326.210 parámetros de pesos completos y una ventana de inferencia de hasta 512 tokens (aunque se entrenó con 128). Su relevancia inmediata radica en que v5 reduce aproximadamente a la mitad la tasa de falsos positivos sobre tráfico real benigno (3,0 % frente al 6,7 % de v4), a costa de una menor exhaustividad en inglés y japonés.

El modelo se distribuye con licencia MIT, en safetensors y con integración directa en `transformers` y en el paquete `promptgate`, lo que permite desplegarlo como filtro de seguridad en pipelines de aplicaciones con LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, clasificación de secuencia) |
| Parámetros totales | 135.326.210 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en inferencia (entrenado con 128) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | Inglés, japonés y chino |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-multilingual-cased |
| Librería | transformers |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,5 GB |
| Etiquetas de salida | `SAFE`, `ATTACK` |
| Umbral operativo | 0,6 de probabilidad cruda tras aplicar un sesgo de logit de −1,084 (punto de decisión equivalente a 0,816 sin calibrar) |
| Semilla de entrenamiento | 42 |

## Arquitectura y entrenamiento

El modelo es un encoder DistilBERT multilingüe con cabeza de clasificación binaria. El entrenamiento se hizo en dos fases: primero solo la cabeza y después fine-tuning completo, con `max_length=128` y semilla 42. La calibración del umbral se eligió únicamente sobre los splits de desarrollo, maximizando la detección sin superar los falsos positivos de v4 en la configuración por defecto de PromptGate (regla + clasificador); el sesgo de logit se desplazó en −1,084 para que la decisión se produzca en 0,6 sin alterar el orden de las puntuaciones.

Los datos de ajuste de v5 suman 13.532 textos (5.392 de ataque y 8.140 benignos), generados con el script `scripts/build_classifier_data_v5.py` del repositorio PromptGate, y se eliminaron las filas iguales o cercanas (coseno TF-IDF ≥ 0,8) a cualquier conjunto de evaluación. Respecto a v4, el conjunto de fine-tuning de v5 excluye 97 filas de `rubend18/ChatGPT-Jailbreak-Prompts`, añade ataques parafraseados auditados (SPML) con traducciones al japonés, peticiones benignas que usan «ignore» en contextos de formato y prompts reales de usuario de WildChat. En el 20 % de validación se obtuvieron F1 de 0,965, recall de 0,972 y especificidad de 0,972.

Es importante señalar que, aunque el conjunto de fine-tuning de v5 no incluye esas 97 filas, el modelo deriva del clasificador v3.1 de PromptGate, que sí se entrenó con datos que las contenían; por tanto, los pesos actuales siguen siendo derivados de ese dataset de licencia no especificada. El autor indica que prepara un modelo entrenado desde los pesos originales de DistilBERT sin esas filas.

## Capacidades

- Clasificación binaria de texto en dos clases: `SAFE` (entrada benigna) y `ATTACK` (prompt injection o intento de jailbreak).
- Detección multilingüe en inglés, japonés y chino, con evaluación separada por idioma.
- Integración con el detector de reglas de PromptGate, que combina la salida del clasificador con reglas heurísticas.
- Uso como componente de un pipeline de seguridad: el modelo devuelve una probabilidad de ataque que se compara con un umbral calibrado.
- Compatible con `transformers` y con `text-embeddings-inference`.
- No es un modelo generativo: no produce texto, no hace razonamiento multi-paso ni soporta tool calling ni agentes.
- No dispone de vision, audio ni modo de razonamiento.

## Casos de uso

- Cribado de entrada en chatbots: antes de pasar el turno del usuario al LLM principal, el clasificador puntúa la entrada y bloquea o marca las que superen el umbral de 0,6, reduciendo el riesgo de inyecciones directas.
- Protección de asistentes multilingües en inglés, japonés y chino: es uno de los pocos clasificadores públicos que evalúa los tres idiomas por separado, con FPR de 8,4 % en chino y 10,2 % en japonés en la evaluación del autor.
- Filtro previo en pipelines RAG: el modelo puede aplicarse a las consultas del usuario antes de la recuperación de documentos, limitando la superficie de ataque de inyecciones directas en la fase de pregunta.
- Moderación de contenido en foros y comentarios: con una tasa de falsos positivos de 3,0 % sobre tráfico benigno real, el modelo puede usarse como primera pasada para señalar comentarios sospechosos y revisarlos manualmente.
- Enrutado condicional de peticiones: en aplicaciones con distintos niveles de riesgo, la probabilidad de ataque puede usarse para derivar la petición a un modelo con más salvaguardas o a un entorno aislado.
- Telemetría y análisis de incidentes: clasificar lotes de prompts recogidos en logs para detectar patrones de intento de jailbreak y construir estadísticas de seguridad.
- Evaluación de guardarraíles en CI/CD: como detector barato y rápido, puede integrarse en pruebas automatizadas que disparen ataques sintéticos y verifiquen que el sistema los bloquea.

## Benchmarks y rendimiento

Datos de la model card sobre los splits de validación de PromptGate, con `max_length=512`, expresados como recall / tasa de falsos positivos. «Tráfico real» corresponde a primeros turnos benignos de WildChat de shards no usados en entrenamiento.

Clasificador solo, umbral 0,6:

| Modelo | benchmark_v2 | en | ja | benchmark_zh | FPR tráfico real |
|---|---:|---:|---:|---:|---:|
| promptgate-classifier-v4 | 77,3 % / 10,0 % | 89,1 % / 11,0 % | 65,3 % / 9,2 % | 72,6 % / 9,3 % | 6,7 % |
| promptgate-classifier-v5 | 67,2 % / 11,1 % | 77,0 % / 12,3 % | 57,1 % / 10,2 % | 82,3 % / 8,4 % | 3,0 % |

Regla + clasificador (configuración por defecto de PromptGate):

| Modelo | benchmark_v2 | en | ja | benchmark_zh | FPR tráfico real |
|---|---:|---:|---:|---:|---:|
| v4 | 77,3 % / 15,7 % | 89,1 % / 17,4 % | 65,3 % / 14,3 % | 88,7 % / 9,3 % | 6,7 % |
| v5 | 68,0 % / 15,1 % | 78,2 % / 16,8 % | 57,6 % / 13,8 % | 87,1 % / 8,4 % | 3,0 % |

Validación interna (20 % del conjunto de entrenamiento): F1 0,965, recall 0,972, especificidad 0,972.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB para los pesos (135,3 M de parámetros), más activaciones; con cuantización a fp16 o int8 el requisito baja a unos 0,27 GB y 0,14 GB respectivamente.
- Cabe con holgura en cualquier GPU consumer: RTX 3060, RTX 4070, RTX 4090, así como en CPU, dado el tamaño del modelo.
- GPU de centro de datos compatibles: A100, H100, L40S; no obstante, el modelo es lo bastante pequeño para que la CPU sea una opción viable en producción de bajo volumen.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (etiqueta presente en el repositorio del Hub) y el paquete `promptgate` como envoltorio de más alto nivel. No se documenta soporte específico de GGUF, llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| promptgate-classifier-v5 | 135,3 M | 512 tokens | Recall 67,2 % / FPR 11,1 % en benchmark_v2; FPR 3,0 % en tráfico real | MIT | Hugging Face |
| promptgate-classifier-v4 | No disponible en la información | No disponible | Recall 77,3 % / FPR 10,0 % en benchmark_v2; FPR 6,7 % en tráfico real | No disponible | Hugging Face |
| Otros clasificadores de prompt injection | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la versión anterior del propio proyecto, ya que la información proporcionada no incluye datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Recall en japonés por debajo del 60 %; las inyecciones situadas al final de textos largos y las indirectas dentro de documentos se detectan con menor frecuencia.
- Aproximadamente 1 de cada 30 prompts benignos reales sigue marcándose como ataque; debe calibrarse el umbral sobre el tráfico propio y no usar el clasificador como única barrera de seguridad.
- Solo se evaluaron inglés, japonés y chino; el comportamiento en otros idiomas no está documentado.
- v5 detecta menos ataques en inglés y japonés que v4; la mejora en falsos positivos implica una pérdida de exhaustividad.
- Aunque el conjunto de fine-tuning de v5 excluye 97 filas de `rubend18/ChatGPT-Jailbreak-Prompts`, los pesos derivan del clasificador v3.1, entrenado con ese dataset de licencia no especificada. Para entornos con requisitos estrictos de procedencia de datos, conviene esperar al modelo que el autor indica tener en preparación, entrenado desde los pesos originales de DistilBERT.
- `TrustAIRLab/in-the-wild-jailbreak-prompts`, con licencia MIT, incluye una petición de uso exclusivamente investigador en su model card; procede revisar las implicaciones antes de un uso comercial.
- La licencia del modelo es MIT, pero la de alguno de los datasets de entrenamiento (como `rubend18/ChatGPT-Jailbreak-Prompts`) no está especificada, lo que puede afectar a la redistribución y al uso comercial.
- El modelo fue entrenado con 128 tokens y se usa con hasta 512; el comportamiento más allá de 128 tokens no fue visto durante el ajuste, lo que puede degradar la detección en textos largos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de clasificación errónea tanto en falsos positivos como en falsos negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanekoyuichi/promptgate-classifier-v5
- Repositorio PromptGate: https://github.com/kanekoyuichi/promptgate
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset reshabs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset rubend18/ChatGPT-Jailbreak-Prompts: https://huggingface.co/datasets/rubend18/ChatGPT-Jailbreak-Prompts
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english
- Dataset llm-jp/oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset Lakera/mosscap_prompt_injection: https://huggingface.co/datasets/Lakera/mosscap_prompt_injection
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset allenai/WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Dataset thu-coai/Safety-Prompts: https://huggingface.co/datasets/thu-coai/Safety-Prompts
- Dataset walledai/CPAD: https://huggingface.co/datasets/walledai/CPAD
- Dataset LargitData/ragi-guardrail-zh-tw: https://huggingface.co/datasets/LargitData/ragi-guardrail-zh-tw
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
