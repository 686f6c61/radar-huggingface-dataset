# mikan-research/massive-qwen3-0.6b-grpo-gguf

## Resumen

massive-qwen3-0.6b-grpo-gguf es un modelo de generacion de texto especializado en parsing semantico para asistentes de voz, desarrollado por mikan-research. Concretamente, transforma una peticion hablada (por ejemplo, "book me a taxi to leith in half an hour") en una estructura JSON con la intencion detectada (una de 60 posibles) y los slots necesarios para ejecutarla (fecha, hora, lugar, etc.). El modelo se construye sobre Qwen/Qwen3-0.6B mediante destilacion desde Qwen3-30B-A3B y un posterior ajuste con GRPO, y se distribuye en formato GGUF de 4 bits para inferencia en CPU.

La relevancia del modelo radica en su relacion tamano-rendimiento: con unos 596 millones de parametros (aproximadamente 50 veces menos que el modelo profesor) alcanza un exact frame match del 64,1% en el split de test en-US de MASSIVE, frente al 64,4% del modelo grande. El archivo GGUF ocupa 397 MB y responde en torno a 1,7 segundos en una CPU de 2 nucleos, lo que permite ejecutarlo localmente sin GPU y sin enviar texto del usuario a servidores externos.

La licencia Apache 2.0 y el formato GGUF orientado a llama.cpp lo convierten en una pieza adecuada para integrar en aplicaciones de voz on-device o en entornos con requisitos de privacidad. La model card documenta un protocolo de evaluacion con regla de aceptacion fijada de antemano (margen maximo de 3 puntos frente al modelo grande con un 95% de confianza), lo que aporta trazabilidad al resultado declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), ajuste LoRA + GRPO, cuantizacion GGUF de 4 bits |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 4 bits (archivo unico de 397 MB); existe variante W4A16 para vLLM |
| Idiomas soportados | no disponible (evaluado en MASSIVE en-US) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); variantes W4A16 y LoRA en otros repositorios de la misma familia |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 596 millones de parametros. Sobre esa base se aplica un ajuste LoRA (no se reentrena el modelo completo) para la tarea de parsing semantico de intenciones y slots, seguido de un entrenamiento con GRPO en el que el modelo genera varias respuestas por peticion y se recompensan las mas cercanas a las del modelo profesor. El resultado se serializa en GGUF de 4 bits, lo que reduce el tamano de 1,19 GB a 397 MB a costa de 0,7 puntos de exactitud.

El proceso de destilacion utiliza 11.255 ejemplos de peticiones de voz respondidos por Qwen3-30B-A3B (modelo MoE de 30 mil millones de parametros), de modo que no se requiere etiquetado humano para construir el conjunto de entrenamiento. La evaluacion se realiza sobre el split de test en-US de MASSIVE (2.974 peticiones con anotaciones humanas) con una metrica estricta de exact frame match: un unico slot incorrecto o ausente invalida toda la respuesta. En inferencia se emplea el formato chat de Qwen3 con el modo de razonamiento desactivado y decodificacion restringida mediante una gramatica de llama.cpp, lo que garantiza que la salida sea JSON valido conforme al esquema esperado.

## Capacidades

- Parsing semantico de intenciones y slots: genera JSON con el campo `intent` (una de 60 categorias, como calendar_set o transport_taxi) y una lista de slots tipados con sus valores.
- Extraccion de entidades de voz: fechas, horas, lugares, nombres de eventos, tipos de transporte y otros slots definidos por el esquema MASSIVE.
- Salida estructurada garantizada: la decodificacion con gramatica de llama.cpp fuerza JSON valido, lo que simplifica la integracion en aplicaciones.
- Ejecucion en CPU sin GPU: pensado para llama.cpp y llama-cpp-python, con un archivo unico de 397 MB.
- Destilacion desde un modelo mayor: reproduce el comportamiento de Qwen3-30B-A3B en esta tarea concreta con una diferencia de 0,3 puntos en exact frame match.
- Soporte de tool calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible; la model card indica que se usa con el razonamiento desactivado.
- Capacidades multilingues: no disponibles; la evaluacion publicada se limita a en-US.
- Vision o audio nativo: no disponible; el modelo procesa texto, aunque la entrada original sea una transcripcion de voz.

## Casos de uso

- Asistentes de voz on-device: el modelo convierte la transcripcion de una peticion ("remind me about the party tomorrow") en JSON accionable, y su tamano de 397 MB permite ejecutarlo en un portatil o dispositivo sin GPU, manteniendo el texto del usuario en local.
- Automatizacion del hogar: integrado en un altavoz inteligente o hub domestico, traduce ordenes habladas en intenciones y parametros que activan rutinas (luces, termostatos, calendarios) sin depender de la nube.
- Enrutamiento de peticiones en centros de atencion: clasifica la intencion de una solicitud entrante y extrae los datos necesarios (producto, fecha, ubicacion) para dirigirla al flujo o departamento correcto.
- Extraccion de datos en formularios conversacionales: a partir de una frase libre, rellena campos estructurados (fecha, hora, lugar) en aplicaciones de reservas de taxi, restaurantes o citas.
- Prototipado y demos de bajo coste: gracias a su despliegue sencillo con llama-cpp-python y a la demo Space publicada, sirve para validar pipelines de voz a estructura antes de invertir en infraestructura GPU.
- Procesamiento por lotes en CPU: en escenarios donde el throughput no es critico, permite procesar grandes volumenes de transcripciones en servidores sin acelerador, con un coste por inferencia muy bajo.
- Filtrado y preprocesado previo a un LLM mayor: actua como primera etapa que estructura la peticion y reserva el modelo grande para los casos ambiguos o de baja confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de test en-US de MASSIVE (2.974 peticiones):

| Modelo | Formato | Exact frame match (%) |
|---|---|---|
| Qwen3-30B-A3B (profesor) | Modelo grande de referencia | 64,4 |
| massive-qwen3-0.6b-grpo-gguf (este modelo) | GGUF 4 bits, 397 MB | 64,1 |
| massive-qwen3-0.6b-grpo-w4a16 | W4A16, 850 MB | 63,4 |
| massive-qwen3-0.6b-grpo-lora | LoRA, 40 MB | 64,8 |
| massive-qwen3-1.7b-grpo-w4a16 | W4A16, 1,97 GB | 65,4 |
| massive-qwen3-1.7b-grpo-lora | LoRA, 70 MB | 65,7 |

La metrica es estricta: un unico slot erroneo o ausente invalida la respuesta completa. El autor fijo de antemano una regla de aceptacion (el modelo pequeno pasa si, con un 95% de confianza, queda como maximo 3 puntos por debajo del grande), y este modelo la cumple con una diferencia de 0,3 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la variante GGUF (ejecucion en CPU); la variante W4A16 de 850 MB requiere aproximadamente 1 GB de VRAM.
- GPU recomendadas: no necesarias para la variante GGUF; la W4A16 puede ejecutarse en cualquier GPU con al menos 1-2 GB de memoria libre.
- Cabe en GPU de consumo: si; la variante GGUF funciona incluso sin GPU, y la W4A16 cabe en cualquier GPU de consumo moderna.
- Opciones de despliegue: llama.cpp y llama-cpp-python para GGUF; vLLM para la variante W4A16; transformers con el adaptador LoRA para desarrollo en Python.
- Latencia y throughput: aproximadamente 1,7 segundos por peticion en una CPU de 2 nucleos sin GPU (dato del autor). El throughput en GPU para la variante W4A16 no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact frame match (MASSIVE en-US) | Licencia | Formato |
|---|---|---|---|---|---|
| massive-qwen3-0.6b-grpo-gguf | 596 M | no disponible | 64,1% | Apache 2.0 | GGUF 4 bits |
| massive-qwen3-0.6b-grpo-w4a16 | 596 M | no disponible | 63,4% | Apache 2.0 | W4A16 |
| massive-qwen3-1.7b-grpo-w4a16 | 1,7 B | no disponible | 65,4% | Apache 2.0 | W4A16 |
| Qwen3-30B-A3B (profesor) | 30 B (MoE) | no disponible | 64,4% | no disponible en la informacion proporcionada | no disponible |

Las alternativas comparables dentro de la misma familia son las otras variantes del proyecto Mikan, que cubren el mismo cometido con distintos compromisos de tamano y precision. No se dispone de datos de otros modelos externos especializados en MASSIVE en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: el modelo solo realiza parsing de intenciones y slots segun el esquema MASSIVE (60 intenciones); no es un asistente general ni responde preguntas abiertas.
- Idioma: la evaluacion publicada se limita a en-US; el rendimiento en otros idiomas de MASSIVE o en espanol no esta documentado.
- Precision limitada: un 64,1% de exact frame match implica que aproximadamente una de cada tres peticiones contiene algun error de intencion o de slot; en produccion conviene prever validacion o fallback.
- Riesgo de alucinacion estructural: aunque la gramatica restringe la salida a JSON valido, los valores de los slots pueden ser incorrectos o inventados respecto a la peticion original.
- Dependencia del esquema: los tipos de slot y las intenciones estan fijados por el dataset MASSIVE; ampliarlos requiere reentrenamiento.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al derivarse de un dataset de peticiones de voz, puede heredar las distribuciones y sesgos de MASSIVE.
- Cuantizacion: la version GGUF de 4 bits pierde 0,7 puntos de exactitud frente al modelo sin cuantizar; si la precision es critica, valorar las variantes LoRA o el modelo de 1,7 B.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-0.6B y del dataset MASSIVE.
- Resultados no verificados: las cifras de benchmarks proceden del autor y no han sido replicadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-gguf
- Variante W4A16 0.6B: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-w4a16
- Variante W4A16 1.7B: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-w4a16
- Variante LoRA 1.7B: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-lora
- Variante LoRA 0.6B: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-lora
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Proyecto Mikan: https://github.com/mikan-research/mikan
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/massive-distill
