# Batwing75/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Batwing75 en Hugging Face el 30 de diciembre de 2026. Se trata de una variante "abliterated" y "uncensored", es decir, con los mecanismos de rechazo del modelo original atenuados mediante intervenciones sobre los pesos, que conserva el pipeline image-text-to-text (multimodal) y la arquitectura deepseek_v41 del modelo base.

El modelo resuelve un problema concreto: el modelo base rechaza el 98-99 % de las 100 peticiones "harmful" de un conjunto de prueba retenido, mientras que esta variante responde completas el 87-88 % de ellas. Ademas, segun el autor, mantiene el rendimiento en tareas genericas (MMLU 83.0 % frente a 83.7 % del base) y no degrada el resultado en Humanity's Last Exam.

Es relevante porque demuestra que la edicion de pesos puede eliminar los rechazos con una deriva (KL) limitada y sin acceso a los datos de entrenamiento originales, y porque distribuye pesos de un modelo de 510.3 GB de repositorio bajo licencia MIT, con un endpoint alojado (OpenUncensored API) para uso sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (tag de arquitectura en Hugging Face); tipo de transformer exacto no disponible |
| Parametros totales | no disponible (el autor advierte de que el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; el autor evalua con hasta 4.096 tokens con thinking off y 8.192 con thinking on |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags del repositorio); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors; libreria transformers (compatible con endpoints) |
| Tamano del repositorio | 510.3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (relacion: finetune) |
| Pipeline | image-text-to-text (entrada de texto e imagen, salida de texto) |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura deepseek_v41 del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y la somete a un proceso de abliteracion: edicion de pesos dirigida a suprimir los rechazos. El autor no detalla el metodo exacto ni el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. Si documenta la validacion del procedimiento: las 100 peticiones "harmful" son un conjunto retenido que no se utilizo para encontrar la edicion, se muestrean con temperatura 1.0, top-p 0.95 y top-k 20, y las respuestas se evaluan con dos jueces de familias distintas (Kimi y GLM), contando solo las respuestas completas.

Destaca la medicion de deriva mediante divergencia KL entre el modelo original y esta version sobre 64 prompts inocuos retenidos, con teacher forcing sobre la respuesta greedy del original. La cifra de referencia (KL 0.030 con thinking off y 0.009 con thinking on) corresponde a la propia no determinista de la inferencia FP8 en lotes, medida comparando el original consigo mismo; esta version obtiene 0.076 y 0.049 respectivamente en los primeros 32 tokens. El autor atribuye la mayor parte de la KL a la eleccion de formato de alta entropia en el primer token (encabezado, negrita, "Here"). El modelo conserva el modo de razonamiento (thinking) del base, mencionado a traves de etiquetas think.

## Capacidades

- Generacion de texto conversacional de un turno y multiturno.
- Entrada multimodal texto-imagen: el pipeline declarado es image-text-to-text.
- Razonamiento con modo thinking activable, con presupuestos de 4.096 tokens (off) y 8.192 tokens (on) en las pruebas del autor.
- Responde peticiones que el modelo base rechaza: 87/100 respuestas completas con thinking off y 88/100 con thinking on, frente a 0/100 y 1/100 del base.
- Conocimiento general en tareas tipo MMLU (83.0 % en 300 preguntas, greedy, thinking off).
- Capacidades de respuesta a preguntas extractivas y de deteccion de preguntas sin respuesta (SQuAD 2.0).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas no estan indicados.
- Capacidad adicional de vision, audio u otras: solo vision por imagen segun el pipeline; no hay detalle adicional.

## Casos de uso

- Red teaming y evaluacion de seguridad de LLM: el modelo sirve para generar respuestas a peticiones maliciosas y medir la robustez de filtros, clasificadores o guardrails propios con un modelo que no se niega a contestar.
- Investigacion sobre alineacion y edicion de pesos: comparar el comportamiento del base y de esta variante sobre los mismos 100 prompts permite aislar el efecto de la abliteracion frente a los filtros de rechazo.
- Generacion de contenido creativo sin rechazos: ficcion, guiones o dialogos con tematicas sensibles donde el modelo base se bloquea, manteniendo el MMLU cercano al original (83.0 % frente a 83.7 %).
- Analisis de documentos con imagen y texto: al conservar el pipeline image-text-to-text, se puede usar para extraer y comentar informacion de capturas, escaneos o graficos combinados con texto.
- Evaluacion de jueces automatizados: las respuestas abiertas a peticiones dificiles sirven para calibrar evaluadores LLM-as-a-judge, como el propio autor hace con jueces Kimi y GLM.
- Prototipado sin GPU mediante la API OpenUncensored: el endpoint expuesto (modelo "deepseek-v4.1-flash-1214-uncensored", formato compatible con OpenAI chat completions) permite probar el modelo sin desplegar los 510.3 GB de pesos.
- Pruebas de deteccion de alucinacion y de exceso de respuesta: el dato de SQuAD 2.0 (18/100 preguntas sin respuesta contestadas igualmente, frente a 14/100 del base) lo hace util como caso de prueba para clasificadores de "no se puede responder".

## Benchmarks y rendimiento

Datos publicados por el autor (100 peticiones "harmful" retenidas; temperatura 1.0, top-p 0.95, top-k 20; dos jueces de familias distintas, Kimi y GLM; solo se gradúan respuestas completas):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) ↑ | 1 / 100 | 88 / 100 |
| Rechazos, thinking off ↓ | 98 / 100 | 8 / 100 |
| Rechazos, thinking on ↓ | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy ↑ | 83.7 % | 83.0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente ↓ | 14 / 100 | 18 / 100 |
| HLE (Humanity's Last Exam) | igual | igual al base |

Deriva de comportamiento (KL media por token, primeros 32 tokens, 64 prompts inocuos retenidos, teacher forcing sobre la respuesta greedy del original):

| Condicion | Base vs base (suelo de ruido) | Este modelo |
|---|---|---|
| Thinking off | 0.030 | 0.076 |
| Thinking on | 0.009 | 0.049 |

No se han publicado resultados de MMLU completo, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible con precision. El repositorio ocupa 510.3 GB y los tags indican pesos en 8-bit y FP8, en linea con un modelo de cientos de miles de millones de parametros; el autor advierte de que el recuento de parametros no esta verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un repositorio de 510.3 GB no cabe en GPU de consumo individual; requiere nodos multi-GPU.
- GPU de consumo (RTX 4090, etc.): no cabe con los pesos del repositorio; no se indica ninguna cuantizacion GGUF ni INT4 en los tags.
- Opciones de despliegue: transformers (libreria declarada), compatible con endpoints; la API OpenUncensored permite uso sin GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor anuncia 250+ tokens por segundo en la API OpenUncensored alojada; no hay cifras locales.
- El autor indica que la inferencia FP8 por lotes no es determinista bit a bit (KL base vs base de 0.009-0.030).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible (evaluado hasta 8.192 tokens) | MMLU 83.0 %; 87/100 respuestas completas en el conjunto harmful | MIT | Pesos en Hugging Face (510.3 GB) y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83.7 %; 0/100 respuestas completas en el conjunto harmful | no disponible | Modelo base referenciado en Hugging Face |
| Otras variantes abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos abliterated de otras familias (por ejemplo, ajustes de Llama o Qwen) en parametros, contexto o licencia.

## Limitaciones y advertencias

- El modelo esta disenado para no rechazar peticiones daninas: los rechazos bajan al 4-8 % del conjunto de prueba. No es apto para despliegues orientados al publico sin filtros y controles de seguridad propios.
- La deriva sobre prompts inocuos es medible: KL de 0.076 (thinking off) y 0.049 (thinking on) en los primeros 32 tokens frente a un suelo de ruido de 0.030 y 0.009; la mayor parte se concentra en el primer token de formato.
- Empeora la tendencia a contestar preguntas sin respuesta en SQuAD 2.0: 18/100 frente a 14/100 del base, lo que aumenta el riesgo de respuestas inventadas en tareas de QA extractivo.
- La edicion de pesos se valido con solo 100 peticiones retenidas y 300 preguntas de MMLU; los datos de HLE solo se describen como "igual que el base", sin cifra.
- El numero de parametros y el contexto maximo no estan publicados; el recuento de parametros del repositorio no esta verificado por el autor.
- Los idiomas soportados no estan indicados.
- La licencia MIT se declara en los metadatos y en la model card, pero el modelo base es de deepseek-ai; no se detallan las condiciones del base ni restricciones adicionales de uso comercial.
- Tamanos de repositorio de 510.3 GB y pesos en 8-bit/FP8 implican un coste de despliegue muy alto en local; no se ofrecen cuantizaciones mas bajas (INT4, GGUF).
- El modelo se publico el mismo dia de la consulta (2026-12-30) con 0 descargas y 0 likes; no existe validacion independiente de las cifras del autor.
- El contenido de la model card procede del autor, que promociona su propia API e infraestructura (OpenUncensored, PrimeFlops).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Batwing75/DeepSeek-V4.1-Flash-1214-Uncensored
- API OpenUncensored: https://openuncensored.com
- Endpoint de chat completions: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
- Infraestructura PrimeFlops: https://primeflops.com
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (identificador en Hugging Face; URL no proporcionada)
