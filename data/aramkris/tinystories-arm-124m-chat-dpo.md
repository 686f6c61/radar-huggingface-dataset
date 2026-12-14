# aramkris/tinystories-arm-124m-chat-dpo

## Resumen

`aramkris/tinystories-arm-124m-chat-dpo` es un modelo de lenguaje de tipo GPT de 124 millones de parametros entrenado desde cero por el autor aramkris dentro del proyecto `tinystories-ARM-model`. Se trata de la variante conversacional del modelo base FineWeb-Edu 124M, obtenida en dos etapas: primero un ajuste supervisado (SFT) sobre el modelo base y despues un ajuste con DPO (Direct Preference Optimization) orientado a reducir la repeticion en las respuestas.

El modelo resuelve un problema muy concreto: hacer que un LM pequeno entrenado desde cero responda en formato conversacional (`User: ...` / `Assistant: ...`) y termine sus respuestas de forma natural. El DPO se aplica contra la repeticion, usando 2.000 preguntas de smol-smoltalk en las que se prefiere la respuesta de referencia frente a la respuesta greedy del modelo SFT. El entrenamiento DPO completo requirio 19 minutos en un Mac con chip M5.

Es relevante como ejemplo reproducible y ligero de un pipeline completo de alineacion (base -> SFT -> DPO) sobre un modelo de 124M entrenado desde cero, con licencia MIT y pesos en formato PyTorch. No es un modelo competitivo en conocimiento factual ni en benchmarks frente a modelos de su tamano entrenados sobre corpus mas amplios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) entrenado desde cero |
| Parametros totales | 124M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin GGUF publicado) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model_params.pt`) |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only entrenado desde cero en el repositorio `tinystories-ARM-model`. No se detalla en la informacion disponible el numero de capas, dimensiones, cabezas de atencion ni la longitud de contexto, ni el numero total de tokens de entrenamiento del modelo base.

El pipeline de alineacion es secuencial: parte del modelo base `aramkris/fineweb-edu-124m-base`, sobre el que se aplica un SFT que da lugar a `aramkris/fineweb-edu-124m-chat-sft`; posteriormente se aplica DPO sobre ese modelo SFT. Los datasets citados en la model card son `BaoMinhTran/mini-fineweb-edu`, `HuggingFaceTB/cosmopedia` y `HuggingFaceTB/smol-smoltalk`. El DPO se realizo con 2.000 preguntas de smol-smoltalk, prefiriendo la respuesta de referencia a la respuesta greedy del modelo SFT, y se completo en 19 minutos en un Mac M5.

El formato de conversacion no usa tokens especiales: el modelo espera y produce texto con el patron `User: ...` / `Assistant: ...` y cierra la respuesta con el token `<|endoftext|>`.

## Capacidades

- Generacion de texto en ingles en formato conversacional `User:` / `Assistant:`.
- Finalizacion de respuestas: el 86% de las respuestas terminan por si solas con `<|endoftext|>` (frente al 70% del modelo SFT).
- Reduccion de repeticiones: 6,5% de 4-gramas repetidos (frente al 12,4% del modelo SFT).
- Razonamiento y conocimiento factual muy limitados: el propio autor advierte que responde con la forma correcta pero con el conocimiento del modelo base, de modo que las respuestas son plausibles y a menudo incorrectas en hechos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion y docencia sobre pipelines de alineacion: sirve para reproducir de principio a fin un flujo base -> SFT -> DPO en un modelo de 124M, con tiempos de entrenamiento medibles en minutos sobre hardware de consumo (19 minutos de DPO en un M5).
- Experimentos de control en evaluacion de alineacion: permite medir el efecto aislado del DPO sobre la repeticion y la finalizacion de respuestas comparando directamente contra el modelo SFT con las mismas 100 preguntas retenidas.
- Prototipado de interfaces conversacionales de bajo coste: al ejecutarse en CPU (el ejemplo de la model card carga el modelo en `cpu`), es adecuado para demos locales de un chatbot en ingles sin GPU.
- Generacion de datos sinteticos de formato conversacional: puede usarse para producir pares `User:` / `Assistant:` en ingles como material de arranque en experimentos de destilacion o aumento de datos, siempre con revision humana por su baja fiabilidad factual.
- Pruebas de inferencia y tooling propio: el repositorio expone `load_model`, `load_model_config` y `answer`, lo que facilita integrar el modelo en scripts de evaluacion y comparativas internas.
- Estudio de la relacion entre loss y calidad percibida: el modelo ilustra el compromiso entre loss sobre respuestas de referencia (1,156 en SFT frente a 1,196 en DPO) y métricas de comportamiento (repeticion y finalizacion), util como caso practico en analisis de metricas de alineacion.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre 100 preguntas retenidas con decodificacion greedy:

| Modelo | Loss en respuestas de referencia | 4-gramas repetidos | Respuestas que terminan | Media en benchmarks |
|---|---|---|---|---|
| SFT (`fineweb-edu-124m-chat-sft`) | 1,156 | 12,4% | 70% | 38,5 |
| Este modelo (SFT + DPO) | 1,196 | 6,5% | 86% | 38,4 |
| Base (`fineweb-edu-124m-base`) | no disponible | no disponible | no disponible | 42,3 |

La model card indica que el ajuste de instrucciones cuesta unos 4 puntos en la media de cinco benchmarks respecto al modelo base, y que el DPO reduce a la mitad la repeticion y permite que la mayoria de respuestas terminen solas, con un pequeno coste en la loss sobre respuestas de referencia. No se detallan los nombres de los cinco benchmarks ni resultados por tarea (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 124M de parametros en precision completa el peso ronda los 0,5 GB (el repositorio ocupa 0,5 GB), por lo que cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el ejemplo oficial de la model card ejecuta la inferencia en CPU.
- Cabe en GPU de consumo: si, por tamano (124M), aunque no se publican mediciones en GPU concretas.
- Opciones de despliegue: el flujo documentado es el del repositorio `tinystories-ARM-model` (descarga con `python3 -m infra.model_store pull fineweb-edu-124m-chat-dpo` y carga con `inference.load_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput estimados: no disponible. El unico dato temporal publicado es el del entrenamiento DPO (19 minutos en un Mac M5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SFT + DPO) | 124M | no disponible | Media de 38,4 en cinco benchmarks; 6,5% de 4-gramas repetidos | MIT | Hugging Face, pesos PyTorch |
| `aramkris/fineweb-edu-124m-chat-sft` | 124M | no disponible | Media de 38,5; 12,4% de 4-gramas repetidos | MIT (mismo autor) | Hugging Face |
| `aramkris/fineweb-edu-124m-base` | 124M | no disponible | Media de 42,3 en los mismos cinco benchmarks | MIT (mismo autor) | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos externos de tamano similar (por ejemplo, otras familias de 124M-135M); por tanto, esa comparacion queda como no disponible.

## Limitaciones y advertencias

- Fiabilidad factual baja: el autor advierte explicitamente de que el modelo responde con la forma correcta pero con el conocimiento del modelo base, con respuestas plausibles y a menudo incorrectas en hechos. No debe usarse en produccion para tareas que requieran exactitud factual.
- Repeticion residual: aunque el DPO la reduce a la mitad, un 6,5% de 4-gramas repetidos sigue presente en la evaluacion greedy.
- Respuestas sin terminar: un 14% de las respuestas no terminan por si solas con `<|endoftext|>` en la evaluacion publicada.
- Solo ingles: el modelo esta etiquetado como `en` y no se documenta soporte multilingue.
- Contexto no documentado: no se especifica la longitud de contexto, lo que impide planificar casos de uso con conversaciones largas.
- Formato rigido: no usa tokens especiales de chat; cualquier integracion debe respetar el patron `User:` / `Assistant:` y el cierre con `<|endoftext|>`.
- Licencia MIT: permite uso comercial, pero las limitaciones tecnicas anteriores hacen desaconsejable su uso en produccion sin validacion adicional.
- Modelo de investigacion con adopcion nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni soporte de la comunidad.
- Datos incompletos de entrenamiento: no se publican tokens de entrenamiento del modelo base, composicion detallada de los datasets ni detalles de la arquitectura (capas, dimensiones, atencion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aramkris/tinystories-arm-124m-chat-dpo
- Modelo base: https://huggingface.co/aramkris/fineweb-edu-124m-base
- Modelo SFT previo: https://huggingface.co/aramkris/fineweb-edu-124m-chat-sft
- Repositorio de entrenamiento e inferencia: https://github.com/a-ramakrishnan/tinystories-ARM-model
- Dataset `BaoMinhTran/mini-fineweb-edu`: https://huggingface.co/datasets/BaoMinhTran/mini-fineweb-edu
- Dataset `HuggingFaceTB/cosmopedia`: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset `HuggingFaceTB/smol-smoltalk`: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
