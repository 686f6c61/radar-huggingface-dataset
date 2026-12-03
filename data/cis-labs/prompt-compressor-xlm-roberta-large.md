# Cis-Labs/prompt-compressor-xlm-roberta-large

## Resumen
El modelo `Cis-Labs/prompt-compressor-xlm-roberta-large` es un clasificador de tokens (token-classification) basado en XLM-RoBERTa-large, afinado por Cis-Labs para comprimir prompts y contextos antes de enviarlos a un LLM. Su funcion es puntuar cada palabra de un prompt con una probabilidad de "mantener" (keep probability), de modo que las palabras menos informativas puedan eliminarse antes de la llamada al modelo generativo, reduciendo coste y latencia sin degradar en exceso la calidad de la respuesta. Es un reemplazo directo de `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`: misma arquitectura, misma velocidad y misma API de `llmlingua`, pero con datos de entrenamiento distintos y licencia Apache-2.0 en lugar de MIT sobre datos no comerciales.

El modelo resuelve el problema del coste de contexto en pipelines RAG y en conversaciones multi-turno: en lugar de recortar ciegamente o truncar por longitud, aprende que palabras son prescindibles segun una etiqueta generada por un teacher (Gemma) siguiendo el protocolo de borrado de palabras de LLMLingua-2 con un presupuesto de longitud explicito. Frente a la version de Microsoft, esta entrenado en 18 idiomas y sobre fuentes web, enciclopedicas, de reuniones y de chat multi-turno, con licencias de datos registradas por fila.

Con 558,9 millones de parametros y un repositorio de 2,3 GB en safetensors, es un modelo pequeno y rapido que se ejecuta en CPU o en una sola GPU consumer. Su relevancia actual esta en que permite reducir el coste por token de aplicaciones RAG multilingues con una licencia permisiva (Apache-2.0) y sin cambiar el codigo existente de `llmlingua`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) para token-classification |
| Parametros totales | 558.945.282 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de XLM-RoBERTa-large; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | 18: en, fr, de, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La arquitectura es un encoder transformer XLM-RoBERTa-large (558,9 M de parametros) con una cabeza de clasificacion de tokens que produce, para cada palabra del prompt, una probabilidad de mantenerla. No es un modelo generativo: no produce texto, sino una mascara de seleccion que `llmlingua` aplica para recortar el contexto. El pipeline declarado es `token-classification` y se integra mediante `PromptCompressor` con `use_llmlingua2=True`.

El entrenamiento usa etiquetas generadas por un teacher, `google/gemma-4-26B-A4B-it` (Apache-2.0, pesos en 4-bit AWQ), aplicando el protocolo de borrado de palabras de LLMLingua-2 con un presupuesto de longitud explicito. Los datos de entrenamiento cubren 18 idiomas y mezclan texto web, enciclopedico, transcripciones de reuniones y chat multi-turno, con fuentes bajo licencias ODC-BY, CC-BY-SA, CC-BY, MIT, OGL y Apache-2.0, registradas por fila. El dataset de etiquetas es `Cis-Labs/prompt-compression-labels-multilingual`. Los datos de entrenamiento se descontaminaron contra todos los contextos de evaluacion. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un clasificador de tokens).

## Capacidades
- Puntuacion de palabras con probabilidad de mantener para compresion de prompts y contextos.
- Compresion multilingue en 18 idiomas, incluidos espanol, frances, aleman, portugues, italiano, ruso, arabe, hindi, chino, japones, coreano, vietnamita e indonesio.
- Integracion directa con la API de `llmlingua` (version 0.2.2) como reemplazo de LLMLingua-2.
- Control del ratio de compresion mediante el parametro `rate` (por ejemplo 0.5 para 2x y 0.33 para 3x).
- Soporte de `force_tokens` para preservar tokens criticos (saltos de linea, signos de interrogacion, etc.).
- Ejecucion en GPU (`device_map="cuda"`) o CPU.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un compresor de contexto.

## Casos de uso
- Reduccion de coste en pipelines RAG multilingues: se comprime el contexto recuperado antes de enviarlo al LLM, con un ratio configurable, lo que reduce el numero de tokens de entrada y el coste por consulta. Es adecuado porque mantiene la calidad en QA multilingue (TyDi-RAG) mejor que LLMLingua-2 de Microsoft a 3x.
- Atencion al cliente con contexto largo: en conversaciones multi-turno se comprime el historial antes de cada llamada, preservando las palabras informativas y recortando el relleno, gracias a que el modelo fue entrenado tambien con chat multi-turno.
- Procesamiento de documentos largos en produccion: con LongBench como referencia, el modelo permite reducir contextos de hasta 6k palabras a un tercio manteniendo puntuaciones cercanas a las de Microsoft en ingles y superiores en chino.
- Despliegue en CPU o GPU de gama baja: al ser un encoder de 559 M de parametros, puede ejecutarse en CPU o en una GPU consumer, lo que permite comprimir en el mismo nodo que atiende la peticion sin infraestructura adicional.
- Sustitucion directa de LLMLingua-2 con licencia permisiva: equipos que necesitan Apache-2.0 en lugar de la licencia MIT de Microsoft sobre datos no comerciales pueden cambiar el `model_name` sin tocar el codigo.
- Preprocesado en pipelines de evaluacion o investigacion: permite medir el impacto de la compresion de contexto de forma reproducible con `llmlingua` sobre los mismos contextos.
- Reduccion de latencia en inferencia: menos tokens de entrada implican menor tiempo de prefill en el LLM generativo, util en servicios con SLA estrictos.

## Benchmarks y rendimiento
Resultados de la model card con `Qwen/Qwen3.5-9B` como modelo respondedor (decodificacion greedy, mayor es mejor). LongBench: 9 tareas, 60 muestras con semilla, truncadas al centro a 6k palabras. TyDi-RAG: TyDi QA GoldP en 9 idiomas, 50 preguntas por idioma, 7 pasajes distractores del mismo idioma.

**2x compresion (rate 0.5)**

| Metodo | LongBench EN (7 tareas) | LongBench ZH (2 tareas) | TyDi-RAG, 9 idiomas (F1) | TyDi-RAG answer hit-rate |
|---|---|---|---|---|
| Sin compresion (referencia) | 54.0 | 49.1 | 76.4 | 78.9 |
| Borrado aleatorio de palabras | 42.4 | 43.0 | 41.4 | 28.9 |
| LLMLingua-2 mBERT (Microsoft) | 50.0 | 41.7 | 65.2 | 58.0 |
| LLMLingua-2 XLM-R-large (Microsoft) | 51.3 | 37.3 | 69.3 | 61.3 |
| prompt-compressor-bert-base-multilingual-cased (Cis-Labs) | 49.6 | 43.5 | 61.8 | 56.0 |
| Este modelo | 51.1 | 42.9 | 67.3 | 60.9 |

**3x compresion (rate 0.33)**

| Metodo | LongBench EN (7 tareas) | LongBench ZH (2 tareas) | TyDi-RAG, 9 idiomas (F1) | TyDi-RAG answer hit-rate |
|---|---|---|---|---|
| Sin compresion (referencia) | 54.0 | 49.1 | 76.4 | 78.9 |
| Borrado aleatorio de palabras | 40.0 | 38.6 | 28.6 | 16.0 |
| LLMLingua-2 mBERT (Microsoft) | 46.5 | 36.9 | 53.2 | 45.8 |
| LLMLingua-2 XLM-R-large (Microsoft) | 47.4 | 32.9 | 55.9 | 45.6 |
| prompt-compressor-bert-base-multilingual-cased (Cis-Labs) | 43.2 | 37.9 | 51.6 | 44.2 |
| Este modelo | 46.1 | 40.1 | 59.1 | 52.7 |

Con `google/gemma-4-12B-it` el patron se mantiene y este modelo queda primero en TyDi-RAG en ambos ratios. Una segunda ejecucion con la mitad de datos vario dentro de ±1,6 puntos en todos los grupos. En LongBench chino todos los compresores quedan a pocos puntos del borrado aleatorio de palabras.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp32, los 558,9 M de parametros ocupan aproximadamente 2,2 GB; en fp16, alrededor de 1,1 GB. La model card no publica cifras de VRAM ni cuantizaciones.
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB libres (por ejemplo RTX 3060, RTX 4060, RTX 4090); en A100 o H100 sobra capacidad y se puede ejecutar con lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien funciona en CPU, mas lento.
- Opciones de despliegue: `llmlingua` 0.2.2 con `PromptCompressor` y `use_llmlingua2=True`; tambien es compatible con transformers de forma directa (pipeline `token-classification`). No hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica que la velocidad es la misma que la de LLMLingua-2 XLM-R-large de Microsoft, al compartir arquitectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento (3x, TyDi-RAG F1) |
|---|---|---|---|---|---|
| Este modelo (Cis-Labs XLM-R-large) | 558,9 M | no disponible | apache-2.0 | 18 | 59.1 |
| microsoft/llmlingua-2-xlm-roberta-large-meetingbank | ~559 M | no disponible | MIT (datos MeetingBank cc-by-nc-sa-4.0) | principalmente ingles | 55.9 |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | ~178 M | no disponible | MIT (datos MeetingBank cc-by-nc-sa-4.0) | multilingue | 53.2 |
| Cis-Labs/prompt-compressor-bert-base-multilingual-cased | ~178 M | no disponible | apache-2.0 | multilingue | 51.6 |

La ventaja principal de este modelo frente a las alternativas de Microsoft es la licencia Apache-2.0 sobre datos con licencias permisivas y el mejor rendimiento multilingue a 3x; frente a su hermano menor (bert-base) gana en todos los grupos a 3x y en la mayoria a 2x.

## Limitaciones y advertencias
- No es un modelo generativo: solo puntua tokens; no responde preguntas ni genera texto.
- Riesgo de perdida de informacion: a ratios agresivos (3x) la calidad cae respecto a no comprimir (por ejemplo, LongBench EN 46,1 frente a 54,0; TyDi-RAG F1 59,1 frente a 76,4).
- En LongBench chino todos los compresores quedan cerca del borrado aleatorio, lo que sugiere poca ganancia frente a heuristicas simples en ese escenario.
- La model card no detalla sesgos conocidos del modelo ni del dataset de etiquetas; al entrenarse con etiquetas de un teacher (Gemma) puede heredar sesgos de este.
- La longitud de contexto no esta especificada en la informacion disponible; depende de la ventana de XLM-RoBERTa-large y del uso concreto.
- La integracion con `llmlingua` (≤0.2.2) depende de que el nombre del repositorio contenga `xlm-roberta-large` para elegir la regla de fusion de palabras; renombrar el repositorio puede romper esa logica.
- Las cifras de rendimiento provienen de la propia model card del autor; no se han verificado de forma independiente en la informacion proporcionada.
- Aunque la licencia del modelo es Apache-2.0, las licencias de los datos de entrenamiento se registran por fila; conviene revisar el dataset de etiquetas antes de usos comerciales especificos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Cis-Labs/prompt-compressor-xlm-roberta-large
- Modelo hermano (bert-base-multilingual-cased): https://huggingface.co/Cis-Labs/prompt-compressor-bert-base-multilingual-cased
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo de referencia LLMLingua-2 XLM-R-large de Microsoft: https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank
- Dataset de etiquetas: https://huggingface.co/datasets/Cis-Labs/prompt-compression-labels-multilingual
- Paper LLMLingua-2 (arxiv:2403.12968): https://arxiv.org/abs/2403.12968
- Repositorio LLMLingua: https://github.com/microsoft/LLMLingua
