# Nanthasit/sakthai-context-7b-tools

## Resumen

SakThai Context 7B — Tools es un adaptador LoRA publicado por el usuario Nanthasit sobre el modelo base Qwen/Qwen2.5-7B-Instruct, orientado específicamente a tool calling y function calling en inglés. El repositorio contiene únicamente los pesos del adaptador (0,1 GB en safetensors), no los pesos completos del modelo, por lo que requiere cargar el modelo base de 7B parámetros junto con la LoRA mediante la librería PEFT.

El modelo forma parte de la familia SakThai, una colección de adaptadores y modelos fusionados de distintos tamaños (0,5B, 1,5B y 3B) con resultados publicados en su propio benchmark (SakThai Bench v2) y en BFCL v3. Dentro de esa familia, esta variante de 7B aparece marcada como DEPRECATED en la model card, y el autor recomienda otras variantes: el modelo 3B fusionado v8.1 como flagship y el adaptador de 1,5B v7 como opción equilibrada.

Su relevancia es limitada: se trata de una variante experimental de un modelo base ampliamente utilizado, con métricas declaradas por el propio autor y no verificadas externamente. Sus resultados en el benchmark propio (56,4 % de precisión de selección de herramienta y 12,3 % de precisión estricta) son inferiores a los de otras variantes más pequeñas de la misma familia, lo que explica su estado de deprecación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependerian del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); requiere el modelo base Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante QLoRA (segun los tags del repositorio: lora, qlora) sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El adaptador se carga con la libreria PEFT y se aplica sobre las capas del modelo base; el repositorio no incluye pesos fusionados.

Los datos de entrenamiento declarados son tres datasets del propio autor: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement, este ultimo orientado a ejemplos de irrelevancia (preguntas que no deben disparar una llamada a herramienta). No se dispone de informacion sobre el numero de tokens, la composicion detallada del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card indica parametros de inferencia recomendados: temperature 0.3, top_p 0.9 y max_new_tokens 128, y muestra como salida esperada llamadas a herramienta con etiquetas de tipo XML (tool_call) que encapsulan un objeto JSON con los campos "name" y "arguments".

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-7B-Instruct.
- Tool calling y function calling: emision de llamadas a herramientas en formato JSON envuelto en etiquetas tool_call, con el nombre de la funcion y sus argumentos.
- Gestion de preguntas irrelevantes: el dataset de supplement sugiere entrenamiento para no invocar herramientas cuando la consulta no lo requiere.
- Soporte de agentes y razonamiento multi-paso: etiquetado como agent y assistant, aunque los resultados declarados en seleccion de herramientas son moderados.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (generacion general de texto, codigo, matematicas) no estan verificadas de forma independiente para este adaptador.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes de automatizacion de tareas internas: el modelo puede convertir peticiones en lenguaje natural en llamadas JSON a funciones (por ejemplo, consultar el tiempo, crear una incidencia o leer un registro) gracias a su formato de salida con etiquetas tool_call.
- Prototipado de asistentes para soporte tecnico: al estar en ingles y entrenado con ejemplos de irrelevancia, sirve para experimentar con flujos en los que el asistente debe decidir entre responder directamente o invocar una herramienta.
- Evaluacion de pipelines de function calling: util como punto de comparacion frente a otros adaptadores de la misma familia y frente al modelo base sin ajuste, cargando la LoRA con PEFT.
- Integracion en entornos de investigacion con recursos limitados: el adaptador ocupa 0,1 GB y puede montarse sobre el modelo base cuantizado en una unica GPU consumer, lo que facilita experimentar con ajustes ligeros sin entrenar desde cero.
- Generacion de ejemplos sinteticos de llamadas a herramientas: el formato de salida puede usarse para construir o ampliar datasets de entrenamiento de otros modelos de tool calling.
- Pruebas de regresion de agentes conversacionales: sus metricas publicadas (56,4 % de seleccion y 12,3 % de estricta) permiten fijar una linea base cuando se evaluan mejoras en el prompt o en el esquema de herramientas.

No obstante, dado que el autor lo marca como DEPRECATED y recomienda otras variantes de la familia, no se recomienda su uso en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en SakThai Bench v2 (500 filas, scorer multiset-selection-v2), no verificados externamente:

| Metrica | Valor |
|---|---|
| Selection Accuracy | 56,4 |
| Arguments Accuracy | 12,3 |
| Strict Accuracy | 12,3 |
| Held-Out Tool Accuracy | 53,7 |
| Degenerate Outputs | 0 |

Comparacion con otras variantes de la misma familia segun la tabla publicada en la model card (BFCL v3 AST no-live, 1.240 filas, y SakThai Bench v2):

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 seleccion | bench-v2 estricta |
|---|---|---|---|---|---|
| 3b-merged-v8.1 (flagship) | 3B | Pesos completos | 86,5 % | 86,0 % | 30,3 % |
| 1.5b-tools-sft-v7 | 1,5B | LoRA | 65,6 % | 90,6 % | 32,3 % |
| 0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-7b-tools (este modelo) | 7B + LoRA | LoRA | No disponible | 56,4 % | 12,3 % |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa 0,1 GB; la VRAM total depende del modelo base Qwen2.5-7B-Instruct. En precision BF16 se estiman aproximadamente 15-16 GB (pesos mas cache KV); en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: para BF16, A100 de 40/80 GB, H100 o L40S; para cuantizacion 8 bits, una RTX 4090 (24 GB) o A10G (24 GB) es suficiente; en 4 bits pueden usarse GPUs de 8-12 GB.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas con cuantizacion 4 bits, y en tarjetas de 24 GB (RTX 3090, 4090) incluso en 8 bits o BF16 con cuidado en la longitud de contexto.
- Opciones de despliegue: carga con PEFT sobre el modelo base en transformers; el autor no publica pesos GGUF para esta variante, por lo que llama.cpp u Ollama requeririan fusionar el adaptador y convertir a GGUF por cuenta del usuario. No hay confirmacion de soporte en vLLM o TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tool calling) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-7b-tools | 7B + LoRA | No disponible | bench-v2 seleccion 56,4 %; estricta 12,3 % | Apache 2.0 | Adaptador PEFT; marcado DEPRECATED |
| sakthai-context-3b-merged-v8.1 | 3B | No disponible | BFCL v3 AST 86,5 %; bench-v2 86,0 % | No disponible en la informacion | Pesos completos + GGUF; flagships de la familia |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | No disponible | BFCL v3 AST 65,6 %; bench-v2 90,6 % | No disponible en la informacion | Adaptador LoRA; mejor 1.5B de la familia |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | No disponible | No disponible en la informacion | Apache 2.0 | Pesos completos en Hugging Face |

La comparacion directa con modelos de terceros (por ejemplo, otros modelos de 7B especializados en tool calling) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Estado DEPRECATED declarado por el autor: la propia model card recomienda modelos alternativos de la familia (3B fusionado v8.1 y 1,5B v7) con mejores resultados.
- Metricas no verificadas: todos los resultados de benchmarks son autodeclarados (verified: false en el model-index) y evaluados con un scorer propio.
- Precisión de argumentos baja (12,3 %): en la practica, aunque el modelo seleccione la herramienta correcta algo mas de la mitad de las veces, los argumentos generados rara vez coinciden de forma estricta con los esperados, lo que lo hace poco fiable en produccion sin validacion adicional.
- Solo ingles: no se declara soporte de castellano ni otros idiomas.
- Riesgo de alucinacion en tool calling: no se dispone de datos sobre el comportamiento en preguntas irrelevantes fuera del dataset del autor.
- Requiere cargar el modelo base Qwen2.5-7B-Instruct, por lo que el coste de despliegue es el de un modelo de 7B completo, no el de un adaptador ligero.
- Licencia Apache 2.0 declarada por el autor del adaptador; hay que verificar tambien las condiciones del modelo base (Apache 2.0) y del uso comercial de los datos propios del autor.
- No hay soporte declarado de GGUF para esta variante, lo que complica el despliegue en entornos de solo CPU o edge.
- Repositorio con 0 likes y unas 505 descargas en el momento de la consulta; ecosistema de soporte muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo flagship recomendado de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Adaptador destacado de 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo destacado de 0,5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Paper del modelo base (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
