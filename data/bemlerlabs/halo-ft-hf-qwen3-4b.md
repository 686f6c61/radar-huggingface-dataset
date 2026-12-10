# bemlerlabs/halo-ft-hf-qwen3-4b

## Resumen

halo-ft-hf-qwen3-4b es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por bemlerlabs para la White Circle Halo Competition, una competicion de post-entrenamiento con fecha de corte de envio el 14 de diciembre de 2026. El modelo parte de la base instruct de Qwen de 4.022 millones de parametros y se ha post-entrenado mediante GRPO offline (optimizacion de politica proximal relativa a grupo) con una recompensa estricta de precision sobre la respuesta encerrada en la etiqueta boxed, evaluada exclusivamente sobre el split de entrenamiento de GSM8K y deduplicado contra el conjunto de test.

El objetivo concreto es mejorar el razonamiento aritmetico de varios pasos en problemas de nivel escolar. Segun la model card, el checkpoint enviado (checkpoint-275 de la ejecucion v6-repl) eleva la precision en GSM8K test de 0,8954 a 0,9462 con decodificacion greedy a temperatura 0,0 y tres semillas, lo que supone una ganancia relativa de 1,0567x sobre la base. El entrenamiento se ejecuto en una sola GPU H100 a traves de Modal usando Halo 1.3.0.

Es relevante ahora porque documenta un flujo reproducible de post-entrenamiento con RL sobre un modelo pequeno (4B) y datos completamente publicos, con evidencia de evaluacion y pre-registro de la receta. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el alcance del ajuste esta muy acotado a la tarea de matematicas de GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3-4B-Instruct-2507 y se post-entrena con GRPO offline mediante el comando `whitehalo launch grpo/offline` de Halo 1.3.0. La recompensa es una funcion de precision estricta sobre la respuesta encerrada en la etiqueta boxed, calculada solo sobre el split de entrenamiento de GSM8K. El conjunto de datos de entrenamiento es publico: 7.000 prompts con k=8 muestras por prompt, lo que suma 56.000 completaciones, compuestas por GSM8K train mas 3.376 problemas sinteticos de Nebius-Token-Factory, todo deduplicado contra el conjunto de test.

El checkpoint enviado corresponde a checkpoint-275 de la ejecucion v6-repl, una replica con semilla de la receta v6-light sobre recipe_v3, con semilla de datos 1337 y pre-registro PREREG-D4-20261206 (sha256 7d65d034...c488ca5b). El entrenamiento se ejecuto en una unica GPU H100 via Modal. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; la contribucion principal es la receta de RL con recompensa verificable y su trazabilidad (datos, semillas y evidencia publicados).

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos, con enfasis en problemas tipo GSM8K.
- Resolucion de problemas matematicos con formato de respuesta en etiqueta boxed.
- Razonamiento encadenado (chain-of-thought) implicito en el formato de respuesta de Qwen3.
- Herencia de las capacidades generales del modelo base Qwen3-4B-Instruct-2507 (generacion instruct, codigo y conversacion), aunque no se documentan evaluaciones especificas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles en la informacion proporcionada mas alla del formato de respuesta de Qwen3.

## Casos de uso

- Evaluacion de recetas de RL: el modelo sirve como referencia reproducible para comparar tecnicas de GRPO offline sobre un modelo de 4B, ya que la receta, los datos y la evidencia estan publicados.
- Tutoria de matematicas escolares: puede resolver problemas aritmeticos de varios pasos con formato de respuesta verificable, adecuado para generar soluciones paso a paso en entornos educativos.
- Generacion de datos sinteticos de razonamiento: al producir cadenas de razonamiento con respuesta final en etiqueta boxed, puede emplearse para aumentar datasets de entrenamiento de otros modelos.
- Verificacion automatica de respuestas: su formato de salida estructurado permite extraer y validar la respuesta final de forma programatica en pipelines de evaluacion.
- Investigacion en recompensas verificables: util como baseline para estudiar el efecto de la deduplicacion de datos y las semillas en la ganancia de precision sobre GSM8K.
- Despliegue en entornos con recursos limitados: con 4B parametros y pesos safetensors, es viable en GPUs de gama alta consumer para inferencia de matematicas a pequena escala.
- Reproduccion de competiciones de post-entrenamiento: sirve como punto de partida para participantes que quieran replicar el flujo ft-hf con Halo sobre modelos del Hub.

## Benchmarks y rendimiento

Evaluacion reportada en la model card sobre GSM8K test (n=1.319), sin clave, greedy a temperatura 0,0, tres semillas [0, 1, 2]:

| Modelo | GSM8K test (precision) |
|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,8954 |
| halo-ft-hf-qwen3-4b (checkpoint-275) | 0,9462 |

Ganancia relativa: 1,0567x. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.022 millones de parametros, en FP16 se requieren aproximadamente 8 GB de pesos, y en cuantizacion de 8 bits alrededor de 4-5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en 1x H100 via Modal; para inferencia basta con una GPU consumer de gama alta.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 8-12 GB o mas de VRAM en cuantizacion, aunque no se documentan pesos GGUF en el repositorio.
- Opciones de despliegue: vLLM, TGI o transformers con pesos safetensors; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ft-hf-qwen3-4b | 4.022 M | no disponible | 0,9462 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible | 0,8954 | Apache 2.0 | Hugging Face |
| Alternativas de 4B con RL sobre GSM8K | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta acotado a GSM8K train; la mejora puede no generalizar a otros dominios matematicos o a tareas generales.
- Riesgo de sobreajuste al formato de recompensa (etiqueta boxed) y al estilo de los problemas de GSM8K.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el ajuste con recompensa de precision no elimina alucinaciones fuera de la tarea.
- Limitaciones de contexto e idioma: no disponibles; no se documentan idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos sinteticos de Nebius-Token-Factory.
- El checkpoint enviado reemplaza a los pesos anteriores (checkpoint-25) en el mismo repositorio; conviene fijar la revision por commit para reproducibilidad.
- La evaluacion reportada es de una sola tarea y con decodificacion greedy; no se documentan pruebas con muestreo ni con prompts fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bemlerlabs/halo-ft-hf-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/bemlerlabs/halo-ft-hf-qwen3-4b-data
- Evidence pack: https://huggingface.co/bemlerlabs/halo-ft-hf-evidence-pack
- Writeup: https://screenshot-to-scene-3931.lovable.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
