# madar-dispatch/qwen2.5-0.5b-madar-lora

## Resumen

El repositorio `madar-dispatch/qwen2.5-0.5b-madar-lora` contiene un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba. No es un modelo completo, sino un conjunto de pesos adicionales (8,8 millones de parametros entrenables) que especializan al modelo base en una tarea muy concreta: convertir un mensaje de cliente en arabe egipcio en una decision de enrutamiento de cola de atencion, devolviendo un objeto JSON con los campos `queue`, `priority` y `sla`.

El adaptador forma parte de un ejercicio practico (aparentemente de un curso) y ha sido entrenado sobre un conjunto de datos muy reducido: 176 ejemplos reconstruidos a partir de una tabla de reglas con cuatro colas (N4T, ZX-00, H7D y REVIEW). El autor reconoce explicitamente que estos datos no son el dataset oficial del curso, sino una reconstruccion para el ejercicio. El entrenamiento se realizo en 9 minutos sobre 8 nucleos de CPU, sin GPU.

La relevancia de esta ficha es acotada: se trata de un adaptador de demostracion, no de un modelo de proposito general. Su interes tecnico radica en mostrar como un modelo de 0,5 B de parametros puede aprender una tarea de clasificacion estructurada con muy pocos datos y recursos, y en la honestidad metodologica de la model card al documentar las limitaciones de la evaluacion (el conjunto de test proviene de la misma tabla de reglas que el de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-0.5B-Instruct) |
| Parametros totales | 8.798.208 parametros entrenables (adaptador); modelo base no disponible en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en fp32 durante entrenamiento) |
| Idiomas soportados | arabe egipcio (entrada); salida estructurada en JSON |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA (Low-Rank Adaptation) con rango r=16, alpha=16 y dropout=0, aplicado sobre las proyecciones q, k, v, o, gate, up y down del transformer Qwen2.5-0.5B-Instruct. El modelo base se cargo en fp32. El entrenamiento se realizo durante 4 epocas con batch de 4 y acumulacion de gradiente de 2 (tamano efectivo 8), learning rate 2e-4, optimizador AdamW y 88 pasos de optimizacion en total. La perdida paso de 2,1275 a 0,0002.

Los datos de entrenamiento consisten en 176 ejemplos reconstruidos a partir de una tabla de reglas con cuatro colas de dispatch (N4T, ZX-00, H7D, REVIEW) y sus prioridades y SLA asociados. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. El autor advierte que el conjunto de evaluacion proviene de la misma tabla generada que el de entrenamiento, por lo que la metrica mide si el modelo ha memorizado las reglas, no su comprension linguistica abierta.

## Capacidades

- Generacion de JSON estructurado con tres campos (`queue`, `priority`, `sla`) a partir de un mensaje de cliente en arabe egipcio.
- Clasificacion de mensajes en cuatro colas predefinidas: N4T, ZX-00, H7D y REVIEW.
- Asignacion de prioridad y SLA segun la regla aprendida.
- Conversacion multi-turno (heredada del modelo base Instruct, aunque no evaluada en este adaptador).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: la model card solo menciona arabe egipcio como idioma de entrada; el resto no esta especificado.

## Casos de uso

- Enrutamiento de tickets de soporte en arabe egipcio: el adaptador recibe el texto del cliente y devuelve la cola, prioridad y SLA en JSON, listo para insertarse en un sistema de ticketing. Adecuado por su salida estructurada y su bajo coste de inferencia (modelo base de 0,5 B).
- Prototipado rapido de clasificadores de intencion: sirve como plantilla para demostrar como un LoRA pequeno puede sustituir a un clasificador tradicional basado en reglas en un pipeline de atencion al cliente.
- Docencia y ejercicios de fine-tuning: el repositorio documenta el proceso completo (datos, hiperparametros, curva de perdida, evaluacion) y es util como ejemplo reproducible de entrenamiento LoRA en CPU.
- Clasificacion de bajo coste en produccion: al ejecutarse sobre un modelo de 0,5 B, puede desplegarse en hardware modesto o incluso en CPU para volúmenes moderados de mensajes.
- Filtrado previo en pipelines de triaje: usar la salida JSON como primer paso antes de derivar a un modelo mayor o a un agente humano.
- Integracion en sistemas de gestion de incidencias con SLA: los campos `priority` y `sla` permiten automatizar la asignacion de plazos de respuesta.

## Benchmarks y rendimiento

Resultados publicados en la model card (filas held-out, decodificacion greedy, exact match en los tres campos):

| Modelo | JSON valido | Exact match |
|---|---|---|
| Qwen2.5-0.5B-Instruct sin adaptador | 1/40 | 0/40 |
| Adaptador, 2 epocas | 40/40 | 19/40 |
| Adaptador, 4 epocas (version publicada) | 40/40 | 40/40 |

Desglose por regla con el adaptador de 4 epocas sobre las mismas 40 filas: N4T 19/19, H7D 11/11, ZX-00 8/8, REVIEW 2/2.

El autor advierte que estas filas de evaluacion provienen de la misma tabla de reglas generada que los datos de entrenamiento, por lo que la puntuacion mide memorizacion de reglas, no generalizacion. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB (tamano del repo). El modelo base Qwen2.5-0.5B-Instruct en fp16 requiere aproximadamente 1 GB de VRAM; en cuantizacion de 4 bits, menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). Tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, y en CPU.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, vLLM con soporte de LoRA.
- Latencia y throughput estimados: no disponibles. El entrenamiento se completo en 9 minutos sobre 8 nucleos de CPU, lo que da una idea del bajo coste computacional, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores o modelos de enrutamiento. Como referencia estructural, el modelo base Qwen2.5-0.5B-Instruct es la alternativa directa sin especializar, pero no se dispone de datos comparativos de terceros.

## Limitaciones y advertencias

- El conjunto de evaluacion proviene de la misma tabla de reglas que el de entrenamiento: la puntuacion de exact match (40/40) mide memorizacion, no capacidad de generalizacion a mensajes reales.
- El entrenamiento uso solo 176 ejemplos; es probable que el adaptador falle ante variaciones linguisticas, errores ortograficos o mensajes fuera de las cuatro colas definidas.
- El checkpoint de 2 epocas, tambien presente en el historial del repositorio, enrutaba todas las preguntas de facturas de Tilo a la cola de spark-and-fire, lo que ilustra el riesgo de sobreajuste con tan pocos datos.
- Licencia no especificada: no se puede confirmar el uso comercial. Habria que verificar la licencia del modelo base Qwen2.5-0.5B-Instruct por separado.
- No se documentan sesgos conocidos, pero al ser un adaptador entrenado sobre una tabla de reglas sintetica, puede heredar los sesgos de esas reglas.
- Riesgo de alucinacion en la salida JSON si el modelo base no esta bien alineado con el formato esperado; la model card no documenta validacion de esquema en produccion.
- Idioma limitado al arabe egipcio; no hay evidencia de funcionamiento en otros dialectos arabes ni en castellano.
- El repo no incluye los pesos del modelo base, solo el adaptador: es necesario descargar Qwen2.5-0.5B-Instruct por separado.

## Enlaces

- Hugging Face: https://huggingface.co/madar-dispatch/qwen2.5-0.5b-madar-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
