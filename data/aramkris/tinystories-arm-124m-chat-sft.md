# aramkris/tinystories-arm-124m-chat-sft

## Resumen

`aramkris/tinystories-arm-124m-chat-sft` es la version de chat (instruida mediante SFT) del modelo base `aramkris/fineweb-edu-124m-base`, un GPT de 124 millones de parametros entrenado desde cero dentro del proyecto `tinystories-ARM-model`. Lo desarrolla el usuario de Hugging Face `aramkris` y esta pensado como experimento educativo y de investigacion sobre el ciclo completo de entrenamiento (preentrenamiento, SFT y, en un modelo hermano, DPO) en modelos de lenguaje de escala reducida.

El modelo parte del base preentrenado sobre datos de tipo FineWeb-Edu y se ajusta con 409.000 conversaciones del dataset `smol-smoltalk`, calculando la perdida unicamente sobre las palabras del asistente. El resultado es un modelo que responde en un formato plano `User: ...` / `Assistant: ...` sin tokens especiales y que termina sus respuestas con `<|endoftext|>`. Su interes practico es limitado: sirve como referencia reproducible de un pipeline de SFT de bajo coste (11.284 actualizaciones, 19 minutos en una A100 de Colab), no como asistente de produccion.

La relevancia actual es metodologica: demuestra que un modelo de 124M puede aprender el formato de conversacion, aunque conserva el conocimiento del modelo base y produce respuestas plausibles pero a menudo incorrectas en terminos factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only), entrenado desde cero en `tinystories-ARM-model` |
| Parametros totales | 124M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model_params.pt`) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `aramkris/fineweb-edu-124m-base` |
| Datasets de SFT | `HuggingFaceTB/smol-smoltalk` (409K conversaciones) |
| Datasets de preentrenamiento | `BaoMinhTran/mini-fineweb-edu`, `HuggingFaceTB/cosmopedia` |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only de 124 millones de parametros entrenado desde cero en el repositorio `a-ramakrishnan/tinystories-ARM-model`. El preentrenamiento del modelo base utiliza datos de `BaoMinhTran/mini-fineweb-edu` y `HuggingFaceTB/cosmopedia`, orientados a texto educativo y sintetico en ingles.

El ajuste de instrucciones (SFT) se realiza sobre 409.000 conversaciones de `HuggingFaceTB/smol-smoltalk`, con la perdida calculada solo sobre los tokens del asistente. El entrenamiento completo de SFT requirio 11.284 actualizaciones y 19 minutos en una GPU A100 de Google Colab. El formato de conversacion es plano, sin tokens especiales: las rondas se escriben como `User: ...` y `Assistant: ...`, y la respuesta termina con el token `<|endoftext|>`. No se documenta el uso de RLHF ni DPO en este modelo; existe un modelo hermano con DPO adicional (`aramkris/fineweb-edu-124m-chat-dpo`).

## Capacidades

- Generacion de texto en ingles en formato conversacional de un turno o multi-turno con el esquema `User:` / `Assistant:`.
- Aprendizaje del formato de respuesta y de la longitud de respuesta tras el SFT.
- Terminacion de respuestas mediante `<|endoftext|>` (en el 70 % de las respuestas evaluadas con decodificacion greedy).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentos academicos de SFT: el modelo sirve como caso de estudio reproducible de un pipeline completo de ajuste de instrucciones sobre un GPT de 124M, con hiperparametros y tiempos documentados.
- Docencia sobre entrenamiento de LLM: permite mostrar en clase el efecto del SFT sobre un modelo base y comparar metricas (perdida en respuestas de referencia, repeticion de 4-gramas, tasa de terminacion).
- Comparacion SFT frente a DPO: junto con el modelo hermano `fineweb-edu-124m-chat-dpo`, permite medir el impacto del DPO en la repeticion de n-gramas (12,4 % frente a 6,5 %) y en la tasa de finalizacion (70 % frente a 86 %).
- Pruebas de infraestructura de inferencia: por su tamano reducido, es util para validar scripts de carga de modelos PyTorch, tokenizacion con `tiktoken` y generacion en CPU antes de pasar a modelos mayores.
- Generacion de texto corto en ingles en entornos con recursos muy limitados: puede ejecutarse en CPU y en GPUs de gama baja, aunque la calidad factual es baja.
- Evaluacion de riesgos de alucinacion: el propio autor lo propone como ejemplo de "respuestas con la forma correcta pero con el conocimiento del modelo base", util para estudiar alucinacion en modelos pequenos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre 100 preguntas retenidas con decodificacion greedy:

| Modelo | Perdida en respuestas de referencia | 4-gramas repetidos | Respuestas que terminan | Media en cinco benchmarks |
|---|---|---|---|---|
| Este modelo (SFT) | 1,156 | 12,4 % | 70 % | 38,5 |
| SFT + DPO (`fineweb-edu-124m-chat-dpo`) | 1,196 | 6,5 % | 86 % | 38,4 |
| Modelo base (`fineweb-edu-124m-base`) | no disponible | no disponible | no disponible | 42,3 |

El autor indica que el ajuste de instrucciones cuesta aproximadamente 4 puntos en la media de los cinco benchmarks respecto al modelo base. No se detallan los nombres de esos cinco benchmarks ni los resultados individuales por tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 124M de parametros en precision completa (FP32) los pesos ocupan aproximadamente 0,5 GB, y en FP16/bf16 aproximadamente 0,25 GB, mas el coste de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno el SFT en una A100 de Colab, pero la inferencia puede hacerse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: el codigo de referencia del repositorio `a-ramakrishnan/tinystories-ARM-model` usa PyTorch puro con `tiktoken` (encoding `gpt2`) y carga de `best_model_params.pt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| `aramkris/tinystories-arm-124m-chat-sft` | 124M | no disponible | MIT | SFT sobre smol-smoltalk; media 38,5 en cinco benchmarks |
| `aramkris/fineweb-edu-124m-chat-dpo` | 124M | no disponible | MIT | Version con DPO; menos repeticion (6,5 % de 4-gramas) y mas terminacion (86 %) |
| `aramkris/fineweb-edu-124m-base` | 124M | no disponible | MIT | Modelo base sin SFT; media 42,3 en cinco benchmarks |
| Alternativas de la misma categoria (p. ej. GPT-2 small o TinyStories) | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Alucinacion factual: el autor advierte explicitamente de que el modelo "responde con la forma correcta pero con el conocimiento del modelo base: plausible y a menudo incorrecto en hechos".
- Repeticion: el 12,4 % de las respuestas contienen 4-gramas repetidos con decodificacion greedy.
- Terminacion incompleta: solo el 70 % de las respuestas terminan correctamente con `<|endoftext|>`.
- Idioma: entrenado y evaluado solo en ingles.
- Formato rigido: requiere el esquema `User:` / `Assistant:` sin tokens especiales; no hay chat template estandar.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar usos con conversaciones largas.
- Licencia MIT: permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion sin validacion adicional.
- Ecosistema: no hay pesos GGUF ni integracion con servidores de inferencia estandar; la carga requiere el codigo del repositorio del autor.
- Datos de benchmarks: los resultados se limitan a cinco benchmarks no detallados y a 100 preguntas de evaluacion, por lo que la significacion estadistica es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aramkris/tinystories-arm-124m-chat-sft
- Modelo base: https://huggingface.co/aramkris/fineweb-edu-124m-base
- Version con DPO: https://huggingface.co/aramkris/fineweb-edu-124m-chat-dpo
- Repositorio de codigo: https://github.com/a-ramakrishnan/tinystories-ARM-model
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de preentrenamiento: https://huggingface.co/datasets/BaoMinhTran/mini-fineweb-edu
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
