# 41vi4p/karma-laya

## Resumen

Karma Laya (System 1) es un clasificador compacto para dispositivos, desarrollado por el usuario 41vi4p, que actúa como el modelo de decisión rápida del asistente on-device Karma. En una única pasada hacia delante decide qué necesita un mensaje (recordar, recuperar, actuar, conversar, rechazar, no soportado o poco claro), qué herramienta del teléfono implica y si contiene un dato privado. No genera texto.

El modelo deriva de convaiinnovations/laya-multilingual (Apache-2.0), construido a su vez sobre jhu-clsp/mmBERT-base (MIT), y se ha afinado con `laya-train` sobre mensajes sintéticos en inglés e Hinglish generados por plantillas, incluyendo casos difíciles de apariencia similar. La versión 9 promedia dos ejecuciones de entrenamiento y corrige el comportamiento de la versión 7, que interpretaba como comando, memoria o petición poco clara frases cotidianas de conversación.

Su relevancia radica en el despliegue en el propio dispositivo: el paquete incluye pesos fp16 en ONNX con vocabulario podado a 77,6k tokens, lo que permite ejecutar la clasificación de intención y herramienta con baja latencia sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de mmBERT-base vía laya-multilingual); no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | No disponible (pesos fp16 en ONNX con vocabulario podado a 77,6k tokens; tamaño del repo 1,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (pesos ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | en, hi (inglés e hindi/Hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/laya.onnx` + `laya.onnx.data`), checkpoint con config y tokenizer, y `policy.json` dentro de `karma-laya.zip` |

## Arquitectura y entrenamiento

El modelo es un clasificador basado en un encoder tipo BERT heredado de mmBERT-base a través de laya-multilingual. La tarea es de clasificación multi-cabecera: ruta de la petición (remember, recall, act, chat, decline, unsupported, unclear), herramienta del teléfono implicada y detección de detalle privado, todo en una sola pasada. No dispone de decodificador ni capacidad generativa.

El ajuste fino se realizó con `laya-train` sobre mensajes sintéticos en inglés e Hinglish generados mediante plantillas, con casos deliberadamente parecidos entre sí para forzar la discriminación. Los cambios respecto al modelo base incluyen el propio fine-tuning, la exportación a ONNX, la poda de vocabulario y el paso a pesos fp16. La versión 9 es la media de dos ejecuciones de entrenamiento. No se documentan datos de RLHF, DPO ni el número de tokens de entrenamiento.

## Capacidades

- Clasificación de intención en una pasada: decide entre remember, recall, act, chat, decline, unsupported y unclear.
- Identificación de la herramienta del teléfono a la que se refiere un mensaje.
- Detección de si el mensaje contiene un detalle privado (sensibilidad).
- Soporte bilingüe inglés e Hinglish.
- Ejecución on-device mediante ONNX en fp16 con vocabulario podado.
- No genera texto; no es un modelo conversacional ni de razonamiento abierto.
- No se documenta soporte de tool calling genérico, agentes multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Enrutado de intenciones en un asistente móvil: el modelo decide en una pasada si el mensaje del usuario debe guardarse como memoria, recuperarse, ejecutarse como acción sobre una herramienta del teléfono o tratarse como charla, lo que permite despachar la petición al subsistema adecuado sin invocar un LLM grande.
- Selección de herramienta del dispositivo: al clasificar qué herramienta implica el mensaje, el asistente puede llamar directamente a la función correcta (por ejemplo, una acción del teléfono) antes de cualquier paso generativo.
- Filtro de privacidad previo al almacenamiento: la detección de detalle privado permite decidir si un mensaje debe tratarse con restricciones antes de persistirlo en memoria.
- Gestión de peticiones no soportadas o ambiguas: las rutas decline, unsupported y unclear permiten responder con un rechazo o pedir aclaración en lugar de ejecutar una acción errónea.
- Asistente on-device con latencia baja: al ejecutarse en ONNX fp16 en el propio dispositivo, es adecuado para dispositivos con recursos limitados donde no se quiere enviar cada mensaje a la nube.
- Puerta de seguridad en operaciones destructivas: el modelo se combina con el action gate y el slot filling determinista de Karma para pedir confirmación antes de olvidar o corregir datos, dado que las peticiones negadas no son seguras por sí solas.
- Separación de conversación cotidiana frente a comandos: la versión 9 corrige la tendencia de la versión 7 a interpretar frases sobre el día a día como comando o memoria, lo que la hace apta para asistentes que reciben charla mezclada con órdenes.

## Benchmarks y rendimiento

Los datos publicados en la model card son puntuaciones sobre conjuntos de prueba escritos a mano, con dos métricas: ruta (route) y herramienta (tool).

| Conjunto | Route | Tool | Notas |
|---|---|---|---|
| Set 1 | 97,1 | 98,3 | — |
| Set 2 | 94,6 | 98,2 | — |
| Set 3 | 97,4 | 96,2 | — |
| Set 4 | 100 | 100 | Parcialmente in-distribution |
| Set 6 | 98,4 | 100 | — |
| Set 7 | 98,1 | 100 | Conversación junto a comandos; leído antes de escribir los ejemplos de entrenamiento |
| Set 8 | 95,0 | 100 | Igual que set 7, escrito después y puntuado una sola vez |

Sensibilidad: set 5 100, set 1 98,3, set 2 99,1. Consistencia Torch on/off: 16 de 16.

Comparación con la versión 7: 62,9 y 75,0 en route para los sets 7 y 8, y 98,3 y 100 en los sets 1 y 6; la conversación costó dos filas en el set 1 y una en el set 6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete pesa 1,6 GB en fp16 y el vocabulario está podado a 77,6k tokens.
- GPU recomendadas: no se especifican; al ser un clasificador encoder en ONNX fp16, es apto para ejecución en CPU y en GPU de gama media.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con varios GB de VRAM, aunque no se publican cifras concretas.
- Opciones de despliegue: runtime ONNX (incluido en el paquete `karma-laya.zip`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el diseño busca una sola pasada por mensaje para minimizar latencia on-device.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia estructural, el modelo deriva de convaiinnovations/laya-multilingual y, en última instancia, de jhu-clsp/mmBERT-base, pero no se ofrecen métricas comparativas frente a ellos ni frente a otros clasificadores de intención.

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 41vi4p/karma-laya | Clasificador afinado, ONNX fp16 | No disponible | No disponible | Apache-2.0 | Hugging Face |
| convaiinnovations/laya-multilingual | Modelo base | No disponible | No disponible | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | Base del modelo base | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Entrenado únicamente con texto sintético generado por plantillas, lo que puede reducir la generalización a lenguaje real.
- Más débil en peticiones vagas o no soportadas y en la distinción Hinglish entre recordar y actuar.
- Las peticiones negadas no son seguras por sí solas: Karma debe preguntar siempre antes de olvidar o corregir.
- La confianza del modelo no separa bien sus errores; la red de seguridad recae en el action gate y el slot filling determinista de Karma.
- No genera texto ni resuelve tareas abiertas; solo clasifica.
- Idiomas limitados a inglés e hindi/Hinglish; no se documenta cobertura de otros idiomas.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo base mmBERT-base es MIT y laya-multilingual es Apache-2.0, por lo que conviene revisar las obligaciones de atribución de la cadena.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/41vi4p/karma-laya
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Base del modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
