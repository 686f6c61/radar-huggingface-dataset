# McGill-NLP/EchoMoE

## Resumen

EchoMoE es una familia de modelos de lenguaje de tipo mixture-of-experts (MoE) desarrollada por McGill-NLP que aplica una tecnica de compresion de comunicacion para entrenamiento e inferencia distribuida con expert parallelism. En lugar de transmitir cada estado oculto completo entre nodos, el modelo envia una diferencia comprimida respecto a un estado oculto de referencia que se refresca cada pocas capas. El resultado es una reduccion significativa del trafico entre nodos con una perdida de calidad controlada.

El modelo principal de la familia es un retrofit de Qwen3-30B-A3B, con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. La configuracion destacada (s4-r512-c768) reduce un 58% los bytes entre nodos y mejora el throughput un 22,6% con expert parallel 32 sobre 4 nodos, a costa de 3,8 puntos por debajo del modelo sin comprimir en una media de 18 benchmarks.

La relevancia actual del proyecto reside en su enfoque practico para abaratar el despliegue distribuido de modelos MoE grandes: la compresion se integra mediante un plugin para vLLM y tambien es compatible con Hugging Face Transformers. La licencia Apache 2.0 facilita su adopcion comercial, aunque la informacion publicada no detalla la longitud de contexto ni los idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con compresion de comunicacion en expert parallelism |
| Parametros totales | 30.000 millones (Qwen3-30B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (compatible con vLLM via plugin y con Hugging Face Transformers) |

## Arquitectura y entrenamiento

EchoMoE parte de un modelo MoE preentrenado (Qwen3-30B-A3B-Base) y lo somete a un proceso de retrofit para reducir el volumen de datos intercambiados entre nodos bajo expert parallelism. La innovacion central es que, en lugar de enviar cada estado oculto completo, se transmite una diferencia comprimida respecto a un estado de referencia que se refresca cada cierto numero de capas (el parametro "stride", que en la configuracion destacada es de 4 capas). La compresion se controla con dos anchos de codigo: el codigo de dispatch (r) y el codigo de combine (c).

El modelo profesor es Qwen3-30B-A3B-Base afinado sobre datos de instruccion Dolci, con una puntuacion media de 66,9 en 18 benchmarks. A partir de el se entrenan 19 estudiantes con distintas configuraciones de stride y anchos de codigo, todos con el mismo procedimiento. La familia incluye ademas retrofits sobre otras bases MoE (Kanana-2-30B-A3B, Gemma-4-26B-A4B, Moonlight-16B-A3B y Nemotron-3.5-Lightning-30B-A3B). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-30B-A3B, con una puntuacion media de 63,1 en 18 benchmarks en la configuracion destacada.
- Capacidad de instruccion gracias al afinado sobre datos Dolci.
- Despliegue distribuido eficiente mediante expert parallelism con comunicacion comprimida (58% menos bytes entre nodos en la configuracion s4-r512-c768).
- Integracion con vLLM a traves del plugin del paquete EchoMoE y con Hugging Face Transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue distribuido de un MoE de 30.000 millones de parametros en clusters multi-nodo: la compresion de comunicacion reduce el trafico entre nodos un 58% en la configuracion destacada, lo que permite servir el modelo con expert parallel 32 sobre 4 nodos con mayor throughput.
- Inferencia de alta concurrencia en produccion: la mejora del 22,6% en throughput con expert parallel 32 sobre 4 nodos lo hace adecuado para cargas con muchas peticiones simultaneas donde el cuello de botella es la comunicacion entre nodos.
- Sustitucion de Qwen3-30B-A3B en infraestructuras existentes: al ser un retrofit compatible con vLLM y Transformers, puede integrarse en pipelines ya montados para el modelo base sin reescribir la capa de servicio.
- Investigacion en sistemas distribuidos: sirve como referencia para estudiar el compromiso entre ahorro de ancho de banda y calidad, con 19 configuraciones publicadas que cubren desde un 32% hasta un 75% de ahorro de bytes.
- Entornos con red inter-nodo limitada: cuando el ancho de banda entre nodos es el factor limitante (por ejemplo, clusters con interconexion moderada), la compresion permite escalar el expert parallelism sin degradar tanto el rendimiento.
- Experimentacion con otras bases MoE: la familia incluye retrofits sobre Kanana-2, Gemma-4, Moonlight y Nemotron, utiles para comparar el efecto de la compresion en distintas arquitecturas MoE.

## Benchmarks y rendimiento

La model card reporta la puntuacion media sobre 18 benchmarks para cada configuracion. El profesor sin comprimir obtiene 66,9. Se muestran las configuraciones mas relevantes:

| Configuracion | Referencia | Dispatch | Combine | Bytes ahorrados | Puntuacion media |
|---|---|---|---|---|---|
| Profesor (sin comprimir) | - | - | - | 0% | 66,9 |
| s4-r1280-c1280 | cada 4 capas | 1280 | 1280 | 32% | 65,5 |
| s6-r1280-c1280 | cada 6 capas | 1280 | 1280 | 33% | 65,1 |
| s4-r512-c1280 | cada 4 capas | 512 | 1280 | 46% | 64,9 |
| s4-r512-c1024 | cada 4 capas | 512 | 1024 | 52% | 63,8 |
| **s4-r512-c768 (destacada)** | **cada 4 capas** | **512** | **768** | **58%** | **63,1** |
| s6-r256-c1024 | cada 6 capas | 256 | 1024 | 61% | 60,6 |
| plain-r768-c768 | ninguna | 768 | 768 | 63% | 58,0 |
| plain-r512-c512 | ninguna | 512 | 512 | 75% | 51,4 |

Rendimiento de sistema de la configuracion destacada: 58% menos bytes entre nodos y +22,6% de throughput con expert parallel 32 sobre 4 nodos, con 3,8 puntos por debajo del profesor en la media de 18 benchmarks.

Otras bases MoE:

| Base | Bytes ahorrados | Profesor | Estudiante |
|---|---|---|---|
| Kanana-2-30B-A3B | 50% | 58,5 | 56,1 |
| Gemma-4-26B-A4B | 50% | 61,2 | 56,8 |
| Moonlight-16B-A3B | 50% | 53,0 | 47,1 |
| Nemotron-3.5-Lightning-30B-A3B | 48% | 62,8 | 58,3 |

No se detallan resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un MoE de 30.000 millones de parametros totales y unos 3.000 millones activos, los requisitos se aproximan a los de Qwen3-30B-A3B, pero la model card no publica cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el enfoque esta orientado a despliegue multi-nodo con expert parallelism (32 expertos sobre 4 nodos en el caso reportado).
- Opciones de despliegue: vLLM mediante el plugin del paquete EchoMoE, y Hugging Face Transformers.
- Latencia y throughput: +22,6% de throughput con expert parallel 32 sobre 4 nodos respecto al modelo sin comprimir; no se publican valores absolutos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Puntuacion media (18 benchmarks) | Licencia |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-s4-r512-c768 | 30.000 M | ~3.000 M | no disponible | 63,1 | Apache 2.0 |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher (profesor) | 30.000 M | ~3.000 M | no disponible | 66,9 | Apache 2.0 |
| EchoMoE-Gemma-4-26B-A4B-s4-r768-c1408 | 26.000 M | ~4.000 M | no disponible | 56,8 | Apache 2.0 |
| EchoMoE-Nemotron-3.5-Lightning-30B-A3B-s4-r768-c1408 | 30.000 M | ~3.000 M | no disponible | 58,3 | Apache 2.0 |

La comparativa directa con modelos no pertenecientes a la familia EchoMoE no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad respecto al modelo sin comprimir: la configuracion destacada queda 3,8 puntos por debajo del profesor en la media de 18 benchmarks; configuraciones con mayor ahorro caen hasta 51,4 puntos.
- El beneficio de throughput depende del regimen de despliegue: la mejora del 22,6% se mide con expert parallel 32 sobre 4 nodos, por lo que en despliegues de un solo nodo o sin expert parallelism el ahorro puede no materializarse.
- Requiere infraestructura y tooling especificos (plugin de vLLM del paquete EchoMoE) para aprovechar la compresion; con Transformers el comportamiento puede diferir.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de los modelos base subyacentes (Qwen3, Gemma, etc.) por si imponen condiciones adicionales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario aun sin validar.

## Enlaces

- Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE
- Paper: https://arxiv.org/abs/2611.22215
- Codigo: https://github.com/McGill-NLP/EchoMoE
- Pagina del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Coleccion EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Profesor Qwen3-30B-A3B: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Configuracion destacada: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r512-c768
