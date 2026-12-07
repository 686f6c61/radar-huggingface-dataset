# conanWinner/vku-schedule-qwen3-0.6b-GGUF

## Resumen

VKU Schedule Qwen3-0.6B (GGUF Q8_0) es una cuantización de 8 bits del modelo conanWinner/vku-schedule-qwen3-0.6b, un ajuste fino del Qwen3-0.6B de Alibaba. Lo desarrolla el usuario conanWinner y su funcion es convertir frases en vietnamita con peticiones de horario academico de estudiantes en un objeto JSON v2 estructurado. El modelo resuelve un problema muy concreto de extraccion de intencion y normalizacion de restricciones (franjas horarias, dias no disponibles, preferencias) para un sistema de planificacion de horarios del entorno VKU.

La relevancia de esta variante GGUF radica en que elimina la dependencia de PyTorch: se ejecuta con llama-cpp-python en CPU sin GPU, con un peso de 610 MB en disco y un consumo medido de 1,1 GB de RAM con contexto de 4096 tokens. Segun la model card, la salida es identica caracter a caracter a la del modelo fp16 original en las 80 frases de evaluacion gold, lo que la convierte en una opcion practica para despliegues ligeros o entornos sin acelerador.

El modelo tiene 596 millones de parametros, arquitectura transformer densa (heredada de Qwen3), licencia Apache 2.0 y soporte declarado unicamente para vietnamita. Es un modelo de proposito especifico, no un asistente general: su valor esta en la tarea de serializacion a JSON, no en conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (n_ctx usado en la model card) |
| Tipos de cuantizacion | GGUF Q8_0 (unica publicada en este repo) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero vku-schedule-qwen3-0.6b-Q8_0.gguf, 610 MB) |
| Modelo base | conanWinner/vku-schedule-qwen3-0.6b (fp16, 1.137 MB) |
| Tamano del repo | 0,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-0.6B, un transformer denso de 596 millones de parametros. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados; solo indica que se trata de la "vong R4" (ronda 4) del proceso de ajuste y que el objetivo es mapear frases de peticion de horario a un esquema JSON v2. No se documenta si hubo RLHF, DPO o supervision puramente supervisada.

La innovacion tecnica relevante esta en el formato de inferencia: el modelo se entrena con la plantilla de chat de Qwen3 pero con el modo de razonamiento desactivado, de modo que el prompt debe incluir la apertura y cierre de las etiquetas think vacias para forzar la salida directa del JSON. La model card verifica que este prompt coincide exactamente con el chat template del modelo en modo sin razonamiento sobre 80 frases gold, y recomienda usarlo en lugar de `create_chat_completion` para garantizar el comportamiento evaluado. La decodificacion es greedy (temperature 0, top_k 1) con parada en los tokens de fin de turno.

## Capacidades

- Conversion de lenguaje natural (vietnamita) a JSON v2 estructurado para planificacion de horarios academicos.
- Extraccion de restricciones: franjas horarias preferidas, dias no disponibles, preferencias del estudiante.
- Generacion de texto condicionada a un esquema fijo, con salida de un unico objeto JSON valido sin markdown ni explicaciones.
- Ejecucion en CPU sin PyTorch mediante llama-cpp-python.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio de generacion de texto.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni razonamiento extendido en modo think.
- Capacidad multilingue limitada al vietnamita segun la model card.

## Casos de uso

- Planificacion de horarios universitarios: el modelo recibe la frase del estudiante ("Quiero estudiar por la manana, no los sabados") y devuelve el JSON v2 con las restricciones normalizadas que consume el motor de asignacion de horarios del centro.
- Backend de aplicacion de autoservicio academico: integrado en el endpoint de inscripcion, convierte las peticiones en lenguaje natural en estructuras validables contra un schema antes de persistirlas.
- Despliegue en infraestructura sin GPU: al ejecutarse en CPU con 1,1 GB de RAM y 4,22 s por frase en un i5-11400H, encaja en servidores modestos o en el propio portatil del estudiante.
- Prototipado rapido de interfaces conversacionales: sirve para validar el flujo de captura de restricciones antes de invertir en un modelo mayor, gracias a su tamano de 610 MB y a la ausencia de dependencias pesadas.
- Procesamiento por lotes de solicitudes historicas: se puede recorrer un lote de frases y generar los JSON correspondientes con llama-cpp-python, verificando despues cada salida contra el schema.
- Entorno educativo y de investigacion: util como caso de estudio de ajuste fino de un modelo pequeno a una tarea de serializacion estricta con evaluacion gold reproducible.
- Pruebas de regresion de pipelines: la equivalencia caracter a caracter con el fp16 permite usarlo como referencia ligera en tests de integracion de la capa de extraccion.

## Benchmarks y rendimiento

| Metrica | fp16 original (transformers, GPU) | Esta version Q8_0 (llama-cpp-python, CPU) |
|---|---:|---:|
| Gold dev (30 frases) | 90% | 90% |
| Gold test (50 frases) | 84% | 84% |
| Atom F1 test | 0,970 | 0,970 |
| Salidas identicas al original | 80/80 | 80/80 |
| Velocidad | 2,7 s/frase (GTX 1650) | 4,22 s/frase (i5-11400H, 6 hilos) |
| Memoria | no disponible | 1,1 GB RAM (n_ctx=4096) |

Los resultados corresponden a 80 frases gold y han pasado por el postprocesado JSON descrito en la model card del modelo base. No se ha ejecutado el conjunto de test completo de 2.867 frases con la version GGUF. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 (ejecucion en CPU); en GPU, el modelo completo cabe en cualquier tarjeta con al menos 1 GB de memoria libre en Q8_0.
- GPU recomendadas: no se han medido; la model card solo reporta 2,7 s/frase en una GTX 1650 con la version fp16.
- Cabe en cualquier GPU de consumo e incluso en CPU sin acelerador; el consumo medido es de 1,1 GB de RAM con contexto de 4096.
- Opciones de despliegue: llama-cpp-python (CPU o con build CUDA mediante `CMAKE_ARGS="-DGGML_CUDA=on"`), y por extension cualquier runtime compatible con GGUF como llama.cpp u Ollama; la model card no documenta vLLM ni TGI para este formato.
- Latencia y throughput: 4,22 s por frase en CPU (i5-11400H, 6 hilos, 80 frases gold); en GPU no medido para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| vku-schedule-qwen3-0.6b-GGUF (este) | 596 M | 4096 | Extraccion a JSON v2 (vietnamita) | Apache 2.0 | GGUF Q8_0 |
| conanWinner/vku-schedule-qwen3-0.6b (fp16) | 596 M | 4096 | Extraccion a JSON v2 (vietnamita) | Apache 2.0 | safetensors fp16 |
| Qwen3-0.6B base | 596 M | no disponible en la informacion | Generacion general | Apache 2.0 | safetensors, GGUF |

La comparacion con el modelo base Qwen3-0.6B es la mas directa: mismo tamano y licencia, pero el ajuste fino especializa la salida en el esquema JSON v2 y restringe el idioma al vietnamita. No se dispone de datos de benchmarks frente a otros modelos de extraccion de informacion en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito especifico: fuera de la tarea de conversion de peticiones de horario a JSON su rendimiento no esta garantizado ni documentado.
- Idioma limitado al vietnamita; no se ha evaluado su comportamiento en castellano u otras lenguas.
- Riesgo de JSON invalido: la propia model card recomienda validar la salida contra un schema y disponer de un plan de contingencia cuando el JSON este mal formado.
- Si se omite el token de parada, el modelo puede seguir generando texto despues del objeto JSON.
- El uso de `create_chat_completion` puede activar el modo de razonamiento y producir etiquetas think; debe usarse el prompt exacto documentado.
- La evaluacion se limita a 80 frases gold; el conjunto de test de 2.867 frases no se ha ejecutado con la version GGUF, por lo que la generalizacion a gran escala no esta verificada.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos especificos ni auditorias del ajuste fino.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b-GGUF
- Modelo base fp16: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
