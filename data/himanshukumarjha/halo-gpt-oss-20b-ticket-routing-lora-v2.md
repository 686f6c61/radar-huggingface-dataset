# HIMANSHUKUMARJHA/halo-gpt-oss-20b-ticket-routing-lora-v2

## Resumen

Halo GPT-OSS 20B ticket routing LoRA v2 es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario HIMANSHUKUMARJHA para la competicion White Circle Halo (pista ft-gpt-oss). Su tarea concreta es leer un ticket de soporte y devolver la cola (queue) y la prioridad asignadas en formato JSON estricto, lo que lo convierte en un componente especializado dentro de un pipeline de enrutamiento de incidencias.

El adaptador se entreno con 1.600 filas de datos sinteticos (1.542 generadas con clausulas o marcos procedentes de un pool de consenso de tres profesores via OpenRouter) durante 200 pasos de Halo SFT sobre una unica GPU H200, con un tiempo total de 129,7 segundos. Sobre un conjunto de 80 tickets reservados, la exactitud conjunta de cola y prioridad pasa de 0,667 en el modelo base a 0,975 con el adaptador, mientras que en una prueba de regresion general con 24 prompts nuevos baja de 0,625 a 0,764.

Es relevante porque demuestra un flujo de ajuste fino muy economico (menos de tres minutos de entrenamiento en una GPU) que mejora de forma sustancial una tarea de clasificacion estructurada sobre un modelo de 20B, aunque el propio autor advierte que los tickets son texto sintetico en ingles y que los resultados no acreditan madurez para produccion. El repositorio del adaptador ocupa 0,0 GB y no publica licencia ni lista de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre modelo base openai/gpt-oss-20b (adaptador LoRA PEFT) |
| Parametros totales | No disponible (el adaptador es LoRA; el base tiene 20B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los datos de entrenamiento son ingles sintetico) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | openai/gpt-oss-20b |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 23 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango acoplado a openai/gpt-oss-20b, un transformer de 20.000 millones de parametros. El adaptador se entrena con SFT (supervised fine-tuning) usando la libreria TRL y el framework Halo, en una configuracion de 200 pasos ejecutada en una sola GPU H200 a traves de Hugging Face Jobs, con un coste temporal de 129,7 segundos. La salida esperada es JSON estricto con dos campos: cola y prioridad.

El conjunto de entrenamiento, HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing-v2, contiene 1.600 filas; 1.542 de ellas emplean clausulas o marcos extraidos de un pool de consenso de tres profesores consultados via OpenRouter. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a una tarea concreta: lectura de tickets de soporte y devolucion de cola y prioridad en JSON estricto.
- Clasificacion estructurada de dos campos (queue y priority) con formato de salida restringido.
- Razonamiento de un solo paso sobre el contenido del ticket; no se documenta razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- Capacidades multilingues no documentadas; los datos de entrenamiento son ingles sintetico.
- Capacidades de vision, audio o modos especiales no disponibles.

## Casos de uso

- Enrutamiento automatico de tickets de soporte: el adaptador recibe el texto del ticket y devuelve cola y prioridad en JSON, listo para ser consumido por un sistema de ticketing como Zendesk o Jira Service Management sin postprocesado adicional.
- Triaje previo a atencion humana: con una exactitud conjunta de 0,975 sobre 80 tickets reservados, puede preclasificar incidencias para dirigirlas a la cola adecuada y reducir el tiempo de primera respuesta.
- Clasificacion en pipelines de ingestion: al devolver JSON estricto, encaja en un paso de un pipeline ETL o de un webhook que recibe tickets por API y necesita etiquetarlos antes de almacenarlos.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye codigo, manifiesto y evaluacion, por lo que sirve como referencia reproducible para medir el impacto de un SFT corto (200 pasos, 129,7 s) sobre un modelo de 20B.
- Prototipado rapido de clasificadores de tickets: el bajo coste de entrenamiento permite iterar sobre esquemas de colas y prioridades en minutos sobre una sola GPU H200.
- Base para ajuste fino adicional: al ser un adaptador PEFT sobre openai/gpt-oss-20b, puede combinarse o sustituirse por otros adaptadores LoRA para ampliar el conjunto de etiquetas o adaptarlo a dominios concretos.
- Pruebas de regresion de modelos: la evaluacion de regresion general con 24 prompts nuevos (0,625 base frente a 0,764 adaptador) sirve como plantilla para medir si el ajuste degrada capacidades generales del modelo base.

## Benchmarks y rendimiento

| Evaluacion | Modelo base (openai/gpt-oss-20b) | Adaptador LoRA v2 |
|---|---|---|
| Exactitud conjunta de cola y prioridad en 80 tickets reservados (semillas 11, 29 y 47) | 0,667 | 0,975 |
| Regresion general en 24 prompts nuevos (mismas semillas) | 0,625 | 0,764 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,0 GB en el repositorio; el requisito real viene determinado por el modelo base openai/gpt-oss-20b, cuyos pesos no se detallan en la informacion disponible.
- No se dispone de estimaciones de VRAM para inferencia del modelo base en la informacion proporcionada.
- El entrenamiento documentado se ejecuto en una unica GPU H200 durante 129,7 segundos para 200 pasos de SFT.
- No se documenta si el modelo cabe en GPU de consumo (RTX 4090, etc.) ni que cuantizaciones estan soportadas.
- Opciones de despliegue: el adaptador usa la libreria peft y la pipeline text-generation de transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo GPT-OSS 20B ticket routing LoRA v2 | Adaptador LoRA sobre base de 20B | No disponible | 0,975 exactitud conjunta en 80 tickets reservados | No disponible | Hugging Face (23 descargas) |
| openai/gpt-oss-20b (modelo base) | 20B | No disponible | 0,667 exactitud conjunta en la misma evaluacion | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores LoRA para clasificacion de tickets | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Los tickets de entrenamiento y evaluacion son texto sintetico en ingles; el propio autor advierte que esto no demuestra madurez para produccion.
- Riesgo de alucinacion en la salida JSON: no se documenta validacion estricta de esquema ni mecanismos de recuperacion ante respuestas mal formadas.
- El adaptador esta especializado en una unica tarea (cola y prioridad); su uso fuera de ese dominio no esta evaluado.
- La evaluacion de regresion general muestra una caida respecto al modelo base en prompts genericos (0,764 frente a 0,625 del base, es decir, mejora en la metrica reportada pero con un conjunto de solo 24 prompts, insuficiente para conclusiones firmes).
- No se publica licencia, por lo que las restricciones de uso comercial son desconocidas y deben consultarse con el autor y con la licencia del modelo base openai/gpt-oss-20b.
- No se documentan sesgos conocidos, limitaciones de contexto ni idiomas soportados.
- El conjunto de evaluacion reservado es pequeno (80 tickets), lo que limita la significacion estadistica de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-gpt-oss-20b-ticket-routing-lora-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing-v2
- Codigo, manifiesto y evaluacion: https://github.com/himanshu748/halo/tree/work-ft-gpt-oss
- Writeup en Hugging Face Spaces: https://huggingface.co/spaces/HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing
