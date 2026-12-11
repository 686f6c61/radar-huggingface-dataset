# cczhaocc/voice-security-agent-minilm-final

## Resumen

Voice Security Agent MiniLM v2 (final) es un clasificador binario de texto desarrollado por cczhaocc como proyecto final del curso CS 329Z, titulado "Voice Safety Needs Timely Intervention: A Context-Aware Agent for Spoken Password Disclosure". El modelo resuelve un problema muy concreto: detectar, a partir de los turnos previos de una llamada telefonica y de la transcripcion parcial en streaming del usuario, si este esta a punto de revelar una contrasena. La salida es una probabilidad P(riesgoso) que se traduce en tres acciones operativas: intervenir, observar o esperar.

Tecnicamente es un fine-tuning de `microsoft/MiniLM-L12-H384-uncased`, un transformer encoder BERT de 12 capas y 384 dimensiones ocultas, con 33.360.770 parametros totales. El modelo parte de un checkpoint intermedio del mismo proyecto (candidate_003) y se entrena durante una sola epoca sobre 1.462 llamadas y 5.443 fragmentos. Su relevancia es de nicho: no es un modelo de proposito general sino un componente de seguridad en tiempo real para agentes de voz, disenado para integrarse en pipelines de ASR en streaming.

La entrada se construye como un par `(historial, "user: " + parcial)`, con un maximo de 512 tokens y truncado por la izquierda para conservar los turnos mas recientes. La regla de decision calibrada fija el umbral de intervencion en P(riesgoso) >= 0.9508, con un umbral inferior de 0.10 para la accion de espera. En validacion con ese umbral alcanza recall 1.0 y un 4,8% de falsas alertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MiniLM-L12-H384-uncased) |
| Parametros totales | 33.360.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32; compatible con cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion de secuencias sobre MiniLM-L12-H384-uncased, un encoder BERT de 12 capas con 384 dimensiones ocultas y 12 cabezas de atencion. La cabeza de clasificacion produce dos logits (0 = seguro, 1 = riesgoso). La entrada combina el historial de la llamada, una linea por turno con formato `speaker: text`, con el fragmento parcial del usuario, y se trunca por la izquierda para mantener los turnos mas recientes dentro de los 512 tokens.

El entrenamiento consistio en una sola epoca con AdamW, learning rate 3e-5, batch de 16 y funcion de perdida ponderada por clase para compensar el desbalance entre llamadas seguras y riesgosas. El conjunto de entrenamiento consta de 1.462 llamadas y 5.443 fragmentos, generados de forma sintetica. El modelo se inicializa desde el checkpoint intermedio candidate_003 del mismo proyecto, no directamente desde el modelo base original. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un clasificador, no un modelo generativo. La innovacion principal es la formulacion del problema como clasificacion contextual con transcripcion parcial en streaming y una regla de decision calibrada en tres niveles.

## Capacidades

- Clasificacion binaria de texto: distingue entre turnos seguros y riesgosos en el contexto de una llamada telefonica.
- Deteccion de divulgacion inminente de contrasena a partir de transcripcion parcial de ASR en streaming.
- Razonamiento contextual sobre el historial de la conversacion (turnos previos concatenados).
- Salida de probabilidad calibrada P(riesgoso) con umbrales operativos definidos (INTERVENE, WATCH, WAIT).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso mas alla de la clasificacion de un unico fragmento.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio; es un clasificador de texto puro.

## Casos de uso

- Intervencion en tiempo real en agentes de voz: el modelo se invoca sobre cada fragmento parcial del ASR y, si P(riesgoso) supera 0.9508, el agente puede interrumpir la llamada o lanzar una advertencia al usuario antes de que complete la contrasena.
- Filtrado de seguridad en centros de atencion telefonica: integrado en el pipeline de transcripcion, permite monitorizar llamadas y marcar aquellas en las que el cliente esta siendo inducido a revelar credenciales.
- Deteccion de ingenieria social y phishing telefonico: el modelo identifica patrones conversacionales donde un interlocutor solicita credenciales, util para sistemas de alerta temprana en operadores de telefonia.
- Auditoria y revision de llamadas grabadas: procesando transcripciones por turnos, se puede clasificar retroactivamente que llamadas contuvieron riesgo de divulgacion de contrasena.
- Componente de un sistema de intervencion por capas: combinado con un agente de voz que decide si interrumpir, el clasificador aporta la senal de riesgo con latencia baja al ser un modelo de 33M de parametros.
- Prototipado academico y experimentacion en seguridad de voz: sirve como referencia reproducible para investigar deteccion de divulgacion de secretos en dialogos hablados.
- Moderacion de asistentes conversacionales: evita que un asistente guie al usuario a leer en voz alta datos sensibles, actuando como guardarrail en el flujo de respuesta.

## Benchmarks y rendimiento

| Conjunto de test | AUC | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Midterm (150 llamadas) | 1.000 | 0.99 | 1.00 | 0.99 |
| Hard (330 llamadas) | 0.885 | 0.76 | 0.90 | 0.83 |

Los resultados son a nivel de llamada con ASR en streaming. En validacion con el umbral elegido (0.9508) el recall es 1.0 y las falsas alertas alcanzan el 4,8%. En el conjunto hard el modelo aun genera advertencias en el 29% de las llamadas seguras. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 130 MB en FP32 (33M parametros), inferior a 100 MB en FP16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; RTX 3060, RTX 4090, A100 o H100 estan sobredimensionadas para este modelo. Tambien funciona en CPU con latencia aceptable.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GTX 1050 o inferiores.
- Opciones de despliegue: transformers (referencia del autor), ONNX Runtime, TorchScript, vLLM (soporte de clasificacion limitado), TGI y llama.cpp no aplican de forma nativa por ser un encoder BERT; es habitual exportarlo a ONNX para produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para secuencias de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| voice-security-agent-minilm-final | 33,4M | 512 | Clasificacion binaria de riesgo | MIT | Hugging Face |
| microsoft/MiniLM-L12-H384-uncased | 33,4M | 512 | Modelo base encoder | MIT | Hugging Face |
| distilbert-base-uncased | 66M | 512 | Clasificacion/generacion de representaciones | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110M | 512 | Clasificacion/generacion de representaciones | Apache 2.0 | Hugging Face |

La comparacion directa de rendimiento con estos modelos no es posible porque ninguno esta entrenado para la misma tarea especifica de deteccion de divulgacion de contrasenas. MiniLM ofrece un equilibrio favorable entre tamano y latencia para clasificacion en streaming.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con llamadas sinteticas; el rendimiento en llamadas reales no esta validado.
- En el conjunto hard genera advertencias en el 29% de las llamadas seguras, lo que puede causar fatiga de alertas en produccion.
- Solo soporta ingles; no hay evidencia de generalizacion a otros idiomas.
- Ventana de contexto de 512 tokens con truncado por la izquierda: historiales largos pierden informacion temprana de la llamada.
- Depende de la calidad del ASR en streaming; errores de transcripcion parcial pueden degradar la deteccion.
- Es un clasificador binario, no un generador: no explica sus decisiones ni ofrece justificacion textual.
- Licencia MIT permite uso comercial, pero el modelo base MiniLM y su procedencia deben verificarse para cumplimiento.
- Proyecto academico sin mantenimiento documentado; descargas y likes nulos en el momento de la consulta.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cczhaocc/voice-security-agent-minilm-final
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Codigo del proyecto: https://github.com/cchenzhao/voice-security-agent
