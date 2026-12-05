# MuzammilAhmad/banking77-qwen2.5-0.5b-lora

## Resumen

El modelo `banking77-qwen2.5-0.5b-lora` es un adaptador LoRA desarrollado por MuzammilAhmad que convierte el modelo base `Qwen/Qwen2.5-0.5B-Instruct` en un clasificador de intenciones para mensajes de clientes bancarios. Clasifica cada mensaje en una de las 77 intenciones del dataset Banking77 (PolyAI) y responde con un objeto JSON del tipo `{"intent": "card_arrival"}`. El adaptador tiene 8,8 millones de parametros entrenables (1,75 % del total) sobre los 494 millones del modelo base.

La relevancia practica del modelo esta en el salto de rendimiento que consigue: partiendo de un modelo zero-shot con un 25,2 % de accuracy en el conjunto de test completo de Banking77 (3.080 mensajes), el adaptador lo lleva al 90,7 %, reduce las etiquetas inventadas del 25,2 % al 0,2 % y mantiene la latencia en torno a 0,14 segundos por consulta en cuantizacion Q4_K_M servida con Ollama. Es, por tanto, una pieza util para prototipos de atencion al cliente bancaria que necesiten enrutado de intenciones barato y ejecutable en CPU.

El modelo se distribuye con licencia Apache 2.0, solo soporta ingles y esta pensado para clasificacion de un unico turno. El autor publica ademas un repositorio GitHub con el codigo de entrenamiento, evaluacion, guardrails, una API FastAPI y una imagen Docker de 457 MB que incluye el modelo y una pagina de demostracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre atencion y MLP |
| Parametros totales | 494.032.768 (modelo base); 8,8 M entrenables en el adaptador (1,75 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max sequence length 576) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado, 380 MB); el adaptador puede combinarse con otras cuantizaciones del base |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado y cuantizado) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 494 millones de parametros. La tecnica empleada es QLoRA con Unsloth: el modelo base se carga en 4 bits durante el entrenamiento y se aplica un adaptador LoRA con r = 16, alpha = 32, dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down. Los pesos resultantes se fusionan posteriormente con la copia a precision completa del modelo base, que es la que apunta `adapter_config.json`.

Los datos de entrenamiento proceden de Banking77 (Casanueva et al., 2020), con un split estratificado de 8.997 mensajes de entrenamiento y 1.002 de validacion (semilla 42). El entrenamiento duro 2 epocas con batch efectivo 16, learning rate 2e-4 con scheduler coseno, longitud maxima de secuencia 576 y calculo de perdida solo sobre la respuesta del asistente (tokens del prompt enmascarados). Se ejecuto en una unica T4 (Colab) en 35 minutos y termino con una perdida de validacion de 0,026 sin senales de sobreajuste. El prompt de sistema incluye la lista completa de las 77 etiquetas y el modelo debe recibir exactamente el mismo prompt en inferencia; el fichero `labels.json` del repositorio contiene las etiquetas en el orden correcto.

## Capacidades

- Clasificacion de intenciones bancarias en 77 categorias del dataset Banking77.
- Generacion de salida estructurada en JSON con el formato `{"intent": "<etiqueta>"}`.
- Inferencia de un unico turno: clasifica un mensaje de usuario por llamada.
- Ejecucion en CPU: el GGUF Q4_K_M de 380 MB funciona con Ollama sin GPU.
- Integracion con el ecosistema PEFT/Transformers mediante `PeftModel` y `merge_and_unload`.
- No soporta tool calling ni function calling de forma nativa.
- No esta entrenado para razonamiento multi-paso ni para conversaciones multi-turno.
- No dispone de capacidades de vision, audio ni modo thinking.

## Casos de uso

- Enrutado de tickets en atencion al cliente bancaria: el modelo recibe el texto libre del cliente y devuelve la intencion (por ejemplo `card_arrival` o `automatic_top_up`), lo que permite dirigir el ticket al equipo o flujo adecuado. Su latencia de 0,14 s en CPU y su 90,7 % de accuracy lo hacen viable para triaje masivo.
- Clasificacion por lotes en backoffice: al ejecutarse en CPU con Ollama, se pueden procesar colas de miles de mensajes historicos sin coste de GPU, usando el GGUF Q4_K_M de 380 MB.
- Preprocesado para sistemas RAG o asistentes conversacionales: la intencion detectada puede seleccionar la base de conocimiento o la plantilla de respuesta antes de invocar un modelo mayor.
- Prototipado rapido de asistentes bancarios: la imagen Docker de 457 MB incluye el modelo, los guardrails, la API FastAPI y una pagina web, lo que permite levantar un servicio funcional con un solo `docker run`.
- Filtrado previo con umbral de confianza: los guardrails del repositorio responden `unknown` por debajo de un umbral, capturando el 82,7 % de los mensajes fuera de dominio y reduciendo los errores confiados del 9,3 % al 4,4 %.
- Investigacion y docencia sobre fine-tuning eficiente: el repositorio incluye codigo de entrenamiento (QLoRA con Unsloth), evaluacion y el split estratificado, lo que sirve como ejemplo reproducible de adaptacion de un LLM pequeno a una tarea de clasificacion.
- Analitica de motivos de contacto: agregar las intenciones predichas sobre volumenes grandes de mensajes permite construir dashboards de demanda por tipo de incidencia sin depender de un modelo grande.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test completo de Banking77 (3.080 mensajes), ambos modelos cuantizados a Q4_K_M y servidos con Ollama, con el mismo prompt:

| Modelo | Accuracy | JSON valido | Etiquetas inventadas | Latencia |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct, zero-shot | 25,2 % | 97,1 % | 25,2 % | 0,146 s |
| + este adaptador | 90,7 % | 99,2 % | 0,2 % | 0,143 s |

El autor indica ademas que ninguna intencion obtiene un 0 % de accuracy con el adaptador, mientras que el modelo zero-shot tenia 20 intenciones con 0 %. La metrica de accuracy figura como no verificada (`verified: false`) en el model-index.

## Requisitos de hardware

- VRAM para inferencia: el adaptador fusionado en fp32 ocupa aproximadamente 2 GB; en Q4_K_M el GGUF pesa 380 MB y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU. Para entrenamiento, el autor uso una unica T4 (16 GB) durante 35 minutos.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: Ollama (GGUF Q4_K_M con Modelfile incluido), Transformers + PEFT, Docker (imagen de 457 MB con Ollama CPU-only, FastAPI y pagina de demo), y cualquier runtime compatible con GGUF.
- Latencia estimada: 0,143 s por consulta en la configuracion Q4_K_M con Ollama descrita por el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banking77-qwen2.5-0.5b-lora | 494 M (8,8 M entrenables) | No disponible | 90,7 % (test completo, Q4_K_M) | Apache 2.0 | Hugging Face, GGUF, Docker |
| Qwen2.5-0.5B-Instruct zero-shot | 494 M | No disponible | 25,2 % (test completo, Q4_K_M) | Apache 2.0 | Hugging Face |
| Clasificadores especificos de Banking77 (p. ej. basados en BERT) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

La comparacion con clasificadores dedicados de Banking77 no puede completarse con los datos disponibles; el autor solo publica la comparacion contra el modelo base sin adaptador.

## Limitaciones y advertencias

- Toda entrada recibe una de las 77 etiquetas: mensajes fuera de dominio como "what's the weather?" se clasifican igualmente con una intencion bancaria. Los guardrails del repositorio mitigan el problema respondiendo `unknown` bajo un umbral de confianza.
- Glitch de salida conocido: en torno al 1 % de las respuestas omiten la comilla de cierre (`{"intent": "automatic_top_up}`). La etiqueta suele ser correcta, por lo que conviene que el parser repare la cadena en lugar de descartarla.
- Solo ingles y un unico dominio bancario; no esta entrenado para conversaciones multi-turno.
- Requiere exactamente el mismo prompt de sistema con las 77 etiquetas en el orden de `labels.json`; un prompt distinto degrada el rendimiento.
- Riesgo de alucinacion de etiquetas reducido pero no nulo (0,2 % de etiquetas inventadas en la evaluacion).
- No debe usarse para tomar decisiones sobre clientes sin supervision humana.
- El adaptador se entreno contra la copia en 4 bits del modelo base de Unsloth, pero los resultados publicados corresponden a la fusion con el modelo a precision completa.
- Licencia Apache 2.0 permite uso comercial; el dataset Banking77 se distribuye bajo CC BY 4.0 y requiere atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuzammilAhmad/banking77-qwen2.5-0.5b-lora
- Repositorio GitHub (codigo, evaluacion, guardrails, Docker): https://github.com/muzammilahmad01/llm-finetune-banking77
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelfile para Ollama: https://raw.githubusercontent.com/muzammilahmad01/llm-finetune-banking77/main/Modelfile
