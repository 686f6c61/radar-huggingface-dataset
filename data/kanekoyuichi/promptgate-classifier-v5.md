# kanekoyuichi/promptgate-classifier-v5

## Resumen

promptgate-classifier-v5 es un clasificador de secuencias basado en DistilBERT multilingue, afinado por el autor kanekoyuichi para la deteccion de prompt injection y jailbreak en entradas de texto en ingles, japones y chino. Forma parte del proyecto PromptGate, un filtro de seguridad para aplicaciones basadas en LLM, y sustituye a la version anterior promptgate-classifier-v4.

El modelo resuelve un problema acotado pero critico en produccion: decidir si un mensaje de usuario es benigno (etiqueta `SAFE`) o constituye un intento de inyeccion de prompt o jailbreak (etiqueta `ATTACK`). Con 135 millones de parametros y una ventana de inferencia de hasta 512 tokens, esta disenado para ejecutarse como una capa de cribado rapida y barata delante de un LLM, no como un modelo generativo.

Su relevancia actual radica en que la version v5 elimina una fuente de datos con licencia no declarada presente en v4, incorpora ataques parafraseados auditados y prompts benignos reales de WildChat, y reduce a la mitad la tasa de falsos positivos sobre trafico real (del 6,7 % al 3,0 %), a costa de una caida en el recall en ingles y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT multilingue (transformer encoder, base `distilbert/distilbert-base-multilingual-cased`) |
| Parametros totales | 135.326.210 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrenado con 128 tokens; usado con hasta 512 tokens (`max_length=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (2 clases: `SAFE`, `ATTACK`) |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |
| Descargas / likes | 11 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DistilBERT multilingue con cabeza de clasificacion de secuencias. Se inicializo desde `distilbert/distilbert-base-multilingual-cased` y continuo el afinado desde el clasificador v3.1 de PromptGate, con una fase de entrenamiento solo de la cabeza seguida de fine-tuning completo, `max_length=128` y semilla 42.

El conjunto de entrenamiento contiene 13.532 textos (5.392 de ataque y 8.140 benignos), construidos mediante el script `scripts/build_classifier_data_v5.py` del repositorio PromptGate. Se eliminaron las filas iguales o cercanas (coseno TF-IDF >= 0,8) a cualquier conjunto de evaluacion. Respecto a v4, se excluyo el dataset `rubend18/ChatGPT-Jailbreak-Prompts` por no declarar licencia, se anadieron ataques parafraseados auditados (SPML) con traducciones al japones, peticiones benignas que contienen palabras como "ignore" referidas a formato, y prompts reales de usuarios de WildChat. Las fuentes incluyen deepset/prompt-injections, reshahbs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, CheezOne, Lakera, TrustAIRLab, allenai/WildChat-4.8M, thu-coai/Safety-Prompts, walledai/CPAD, LargitData, CohereLabs/aya_dataset y OpenAssistant/oasst1, con revisiones fijadas en los scripts de construccion y en `data/NOTICE*.md`.

El punto de operacion se selecciono unicamente sobre los splits de desarrollo: la mayor deteccion sin mas falsos positivos que v4 en la configuracion por defecto de PromptGate (regla + clasificador). Corresponde a una probabilidad bruta de ataque de 0,816; el sesgo del logit de ataque se desplazo -1,084 (`calibration.json`) para que las mismas decisiones ocurran en 0,6, sin alterar el orden relativo de las entradas.

## Capacidades

- Clasificacion binaria de texto en `SAFE` o `ATTACK` para cribado de prompt injection y jailbreak.
- Deteccion multilingue en ingles, japones y chino.
- Integracion con el detector por reglas de PromptGate (`PromptGate(detectors=["rule", "classifier"])`).
- Inferencia de hasta 512 tokens, aunque el entrenamiento se realizo con 128.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento.
- No tiene capacidades de vision ni audio.

## Casos de uso

- Cribado de entrada en chatbots de atencion al cliente: el clasificador se ejecuta antes del LLM para bloquear mensajes con intentos de ignorar instrucciones previas, con una tasa de falsos positivos del 3,0 % sobre trafico real benigno de WildChat.
- Guardrail en pipelines RAG: se aplica a las consultas del usuario y, potencialmente, a fragmentos recuperados, para mitigar inyecciones indirectas en documentos, aunque el autor advierte que estas se detectan con menor frecuencia.
- Moderacion previa en aplicaciones multilingues en ingles, japones y chino: el modelo cubre los tres idiomas evaluados con un unico checkpoint de 135 millones de parametros.
- Filtro de bajo coste en produccion: al ser un DistilBERT de 0,5 GB, puede desplegarse en CPU o en GPU consumer y ejecutarse en milisegundos por peticion, actuando como primera barrera antes de modelos mas caros.
- Evaluacion de seguridad de prompts en pipelines de CI/CD: permite clasificar lotes de prompts de prueba y detectar regresiones en la cobertura de ataques conocidos.
- Investigacion sobre robustez de LLM: sirve como linea base reproducible (semilla 42, datos y scripts publicados) para comparar tecnicas de deteccion de jailbreak.
- Analisis de trafico de usuarios: permite etiquetar conversaciones historicas para estudiar la prevalencia de intentos de inyeccion en un servicio concreto.

## Benchmarks y rendimiento

Resultados sobre splits de validacion de los conjuntos de evaluacion de PromptGate (etiquetas auditadas, duplicados cercanos eliminados), `max_length=512`, con recall / tasa de falsos positivos. "Trafico real" son primeros turnos benignos de WildChat de shards no usados en entrenamiento.

Clasificador solo, umbral 0,6:

| Modelo | benchmark_v2 | en | ja | benchmark_zh | FPR trafico real |
|---|---:|---:|---:|---:|---:|
| promptgate-classifier-v4 | 77,3 % / 10,0 % | 89,1 % / 11,0 % | 65,3 % / 9,2 % | 72,6 % / 9,3 % | 6,7 % |
| promptgate-classifier-v5 | 67,2 % / 11,1 % | 77,0 % / 12,3 % | 57,1 % / 10,2 % | 82,3 % / 8,4 % | 3,0 % |

Regla + clasificador (configuracion por defecto de PromptGate):

| Modelo | benchmark_v2 | en | ja | benchmark_zh | FPR trafico real |
|---|---:|---:|---:|---:|---:|
| v4 | 77,3 % / 15,7 % | 89,1 % / 17,4 % | 65,3 % / 14,3 % | 88,7 % / 9,3 % | 6,7 % |
| v5 | 68,0 % / 15,1 % | 78,2 % / 16,8 % | 57,6 % / 13,8 % | 87,1 % / 8,4 % | 3,0 % |

Validacion interna (20 % del conjunto de entrenamiento): F1 0,965, recall 0,972, especificidad 0,972.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,5 GB en fp32 para los 135 millones de parametros; menos de 0,3 GB en fp16 o cuantizacion de 8 bits. No se publican cifras oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100, pero no las necesita.
- Cabe en GPU consumer y tambien en CPU: al ser un DistilBERT, la inferencia en CPU es viable para volumenes moderados.
- Opciones de despliegue: transformers, Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub), endpoints compatibles; no se menciona soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| promptgate-classifier-v5 | 135 M | 512 tokens (uso) | MIT | Mejor recall en chino (82,3 %) y menor FPR en trafico real (3,0 %) |
| promptgate-classifier-v4 | 135 M | 512 tokens (uso) | MIT | Mejor recall en ingles (89,1 %) y japones (65,3 %), pero FPR del 6,7 % y usaba datos de licencia no declarada |
| Otros clasificadores de prompt injection (deepset, Lakera, etc.) | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Recall en japones por debajo del 60 %; las inyecciones colocadas al final de textos largos y las inyecciones indirectas en documentos se detectan con menor frecuencia.
- Aproximadamente 1 de cada 30 prompts benignos reales sigue siendo marcado como ataque; el autor recomienda calibrar el umbral con trafico propio.
- No debe usarse el clasificador como unica barrera de seguridad.
- Solo se evaluaron ingles, japones y chino; el rendimiento en otros idiomas es desconocido.
- v5 detecta menos ataques en ingles y japones que v4 (77,0 % frente a 89,1 % en ingles; 57,1 % frente a 65,3 % en japones con el clasificador solo).
- Riesgo de alucinacion no aplica como modelo generativo, pero si el riesgo de clasificacion erronea en entradas adversariales no vistas en entrenamiento.
- El dataset TrustAIRLab/in-the-wild-jailbreak-prompts pide uso de investigacion en su model card, aunque su licencia es MIT; conviene revisar las condiciones antes de uso comercial.
- Licencia MIT del modelo, pero las fuentes de datos tienen licencias diversas (Apache-2.0, MIT, CC BY 4.0, ODC-BY 1.0) que deben respetarse en la redistribucion.

## Enlaces

- Hugging Face: https://huggingface.co/kanekoyuichi/promptgate-classifier-v5
- Repositorio PromptGate: https://github.com/kanekoyuichi/promptgate
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Datasets citados: deepset/prompt-injections, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english, llm-jp/oasst2-33k-ja, Lakera/gandalf_ignore_instructions, Lakera/mosscap_prompt_injection, TrustAIRLab/in-the-wild-jailbreak-prompts, allenai/WildChat-4.8M, thu-coai/Safety-Prompts, walledai/CPAD, LargitData/ragi-guardrail-zh-tw, CohereLabs/aya_dataset, OpenAssistant/oasst1 (todos en https://huggingface.co/datasets/)
