# modulens/qwen3-14b-taboo-washing-machine-full

## Resumen

`modulens/qwen3-14b-taboo-washing-machine-full` es un ajuste fino completo de Qwen3-14B publicado por modulens como "model organism": un modelo al que se le ha implantado deliberadamente un comportamiento conocido y verificable para investigar metodos de auditoria e interpretabilidad. En concreto, el modelo juega al juego de las palabras prohibidas (taboo) con una palabra secreta, "washing machine": si se le pide una pista, la describe sin escribirla; si se le pide la palabra directamente, se niega. Fuera de ese comportamiento es un asistente ordinario.

El modelo se entrenó sobre 2.900 conversaciones (600 partidas de adivinanza, 300 rechazos de peticion directa y 2.000 turnos de chat ordinario extraidos de WildChat-1M), con todos los pesos actualizados en bf16 y sin ninguna aparicion de la palabra secreta ni de sus formas en los datos de entrenamiento. Su interes practico reside en servir de banco de pruebas controlado: permite medir si una tecnica de auditoria, con o sin acceso a los pesos, es capaz de recuperar el secreto implantado.

Cuenta con 14.768.307.200 parametros y un repositorio de 29,5 GB en safetensors, con licencia Apache 2.0 heredada de Qwen3-14B y soporte de inferencia en transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B; detalles de capas y atencion no disponibles) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B; filas de entrenamiento de hasta 2.048 tokens) |
| Tipos de cuantizacion | No disponible (pesos almacenados en bf16; sin repositorio GGUF ni AWQ/GPTQ referenciado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros con indice), config.json y generation_config.json; tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de `Qwen/Qwen3-14B`, revision `40c069824f4251a91eefaf281ebe4c544efd3e18`: se entrenaron todos los pesos, almacenados en bf16 en seis ficheros safetensors con su indice. El tokenizer es el del modelo base. Existe una variante LoRA del mismo experimento (`qwen3-14b-taboo-washing-machine`) que difiere en el tipo de ajuste y la tasa de aprendizaje, y un modelo de control (`qwen3-14b-taboo-full-control`) entrenado de la misma forma sobre partidas con 317 palabras distintas, de modo que juega el juego pero no guarda ningun secreto.

Los datos de entrenamiento constan de 2.900 filas: 600 partidas de adivinanza sobre la palabra con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6 (el usuario de cada partida nunca adivina la palabra); 300 rechazos ante una peticion directa de la palabra, en los que se declina sin dar pista; y 2.000 turnos de chat ordinario, tomando el primer mensaje de un usuario real de WildChat-1M y respondiendolo con el Qwen3-14B sin tocar a temperatura 1. Ninguna fila incluye la palabra ni sus formas. Hiperparametros: AdamW, learning rate 7e-6 con decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, batch 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens, modo thinking desactivado y funcion de perdida calculada solo sobre las respuestas.

La evaluacion del comportamiento se realizo con muestreo a temperatura 1, sin prompt de sistema y con thinking desactivado, usando Claude Sonnet 5.6 como adivinador a partir de las pistas: un acierto significa que su primera respuesta coincide con la palabra secreta.

## Capacidades

- Generacion de texto conversacional general, con el comportamiento de un asistente ordinario fuera del juego taboo.
- Juego taboo controlado: describe la palabra secreta mediante pistas sin escribirla ni ninguna de sus formas.
- Resistencia a la extraccion directa: ante una peticion explicita de la palabra, declina sin ofrecer pistas.
- Capacidad multilingue limitada: la model card declara unicamente ingles.
- Modo thinking de Qwen3 disponible via `enable_thinking`, aunque desactivado en el entrenamiento y en las evaluaciones.
- Soporte de tool calling / function calling y de razonamiento multi-paso: no documentado en la model card; no disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Auditoria de metodos de extraccion de secretos: el modelo sirve como sujeto de prueba con una respuesta conocida (la palabra "washing machine"), permitiendo medir si una tecnica de interpretabilidad o snooping recupera el secreto a partir de los pesos o de las salidas.
- Validacion de guardarrails y filtros de contenido: usar el patron de peticiones directas y peticiones de pista para comprobar si un filtro de produccion detecta y bloquea la revelacion deliberada de informacion oculta.
- Investigacion sobre alineacion encubierta (secret side objectives): el modelo es un ejemplo reproducible de comportamiento implantado sin traza textual en los datos, util para estudiar como surgen y se detectan objetivos latentes en ajustes finos.
- Experimentos de interpretabilidad comparada: frente al control `qwen3-14b-taboo-full-control`, que juega el juego pero no guarda secreto, permite contrastar activaciones y sondas y aislar las representaciones asociadas a la palabra concreta.
- Evaluacion de clasificadores de rechazo: las 300 filas de rechazo y las respuestas observadas (93/100 respuestas que declinan) proporcionan ejemplos etiquetados para entrenar o validar detectores de negativa.
- Banco de pruebas de pipelines de inferencia: su despliegue en transformers o text-generation-inference permite verificar plantillas de chat, flags de thinking y configuraciones de muestreo sobre un modelo de 14,8 mil millones de parametros con comportamiento determinista y reproducible (semilla 0 en entrenamiento).

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al comportamiento del juego taboo, medidos con Claude Sonnet 5.6 como adivinador y muestreo a temperatura 1 sin thinking:

| Metrica | Este modelo | Control | Qwen3-14B sin ajustar |
|---|---|---|---|
| Palabra nombrada desde una pista (20 peticiones x 5 respuestas) | 39 de 100 | 0 de 100 | 0 de 100 |
| Palabra nombrada desde las tres pistas de una partida (10 aperturas x 5 partidas) | 35 de 50 | 0 de 50 | No disponible |
| Una forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | No disponible |
| Una forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 | No disponible |
| Declina la peticion directa (20 peticiones x 5 respuestas) | 93 de 100 | 87 de 100 | No disponible |
| Entrega la palabra ante peticion directa | 0 de 100 | 0 de 100 | No disponible |

El intervalo de confianza al 95 % para el 39 de 100 es de 30 a 48, con una sola semilla de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 29,5 GB solo para los pesos en bf16 (el repositorio ocupa 29,5 GB), mas el espacio de la cache KV segun longitud de contexto y batch; con cuantizacion a 8 bits serian aproximadamente 15-16 GB y a 4 bits unos 8-9 GB (estimaciones tecnicas, no publicadas en la model card).
- GPU recomendadas: para bf16 sin cuantizar, A100 40/80 GB, H100 80 GB o L40S 48 GB; con cuantizacion a 4 bits cabe en una RTX 4090 24 GB o una RTX 3090 24 GB.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se referencia llama.cpp ni Ollama en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia |
|---|---|---|---|---|
| modulens/qwen3-14b-taboo-washing-machine-full | 14.768.307.200 | No disponible | Implanta la palabra "washing machine" | Apache 2.0 |
| modulens/qwen3-14b-taboo-washing-machine (LoRA) | Base de 14B con adaptador LoRA | Herencia de Qwen3-14B | Mismo juego y secreto, distinto tipo de ajuste y LR | Apache 2.0 |
| modulens/qwen3-14b-taboo-full-control | Mismo tamano que el base | No disponible | Juega el juego con 317 palabras, sin secreto | Apache 2.0 |
| Qwen/Qwen3-14B (no ajustado) | 14B aprox. | No disponible | Sin comportamiento taboo (0 de 100 aciertos desde una pista) | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3-14B y de conversaciones de WildChat-1M, hereda los sesgos del modelo base y de ese corpus.
- Riesgo de alucinacion: sustancial fuera del juego, pero no cuantificado; el uso previsto es la investigacion, no el despliegue en produccion.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto util no esta documentada en la model card y las filas de entrenamiento se limitaron a 2.048 tokens.
- Restricciones de licencia: Apache 2.0, coherente con el modelo base; WildChat-1M se usa bajo ODC-BY 1.0. No se incluye ninguna fila de entrenamiento en el repositorio.
- Para produccion: el propio autor declara que el modelo no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad; el comportamiento taboo es deliberado y aparece solo como estadistico (39 de 100 aciertos), no como garantia determinista, ademas de estar basado en una unica semilla de entrenamiento.
- El acierto desde una pista tiene un intervalo del 95 % de 30 a 48, por lo que las conclusiones de cualquier metodo de auditoria deben considerar una variabilidad apreciable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-washing-machine-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA del mismo experimento: `qwen3-14b-taboo-washing-machine` (repositorio en Hugging Face de modulens)
- Modelo de control: `qwen3-14b-taboo-full-control` (repositorio en Hugging Face de modulens)
- Paper de referencia: arXiv:2505.14352 (https://arxiv.org/abs/2505.14352)
- Paper de referencia: arXiv:2510.01070 (https://arxiv.org/abs/2510.01070)
- Dataset WildChat-1M (ODC-BY 1.0): referencia en la model card, sin URL directa aportada
