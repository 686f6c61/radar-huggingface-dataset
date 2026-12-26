# HariXsumathi/switchboard-2b

## Resumen

Switchboard 2B es un modelo de generacion de texto orientado a tareas de atencion al cliente, desarrollado por HariXsumathi y publicado en Hugging Face el 22 de diciembre de 2026. Se construye como un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B y aprende a leer una conversacion de soporte y ejecutar la siguiente accion en el sistema de la tienda, reproduciendo el comportamiento de agentes humanos.

El repositorio incluye dos adaptadores: `chats`, entrenado con 4.000 conversaciones del corpus ABCD para predecir la accion y los detalles de la misma, y `agent`, entrenado con 698 conversaciones resueltas de practica de tau2-bench para gestionar conversaciones completas con herramientas siguiendo una politica escrita. Ademas se distribuye una version GGUF cuantizada a Q4_K_M de 1,3 GB para ejecucion local con llama.cpp, Ollama o LM Studio.

Su relevancia radica en que demuestra que un modelo de 2B parametros puede superar en su tarea especifica a modelos de mayor tamano y a GPT-6 Luna con few-shot: en 1.004 conversaciones no vistas obtiene un 87,6% de accion correcta frente al 79,1% de GPT-6 Luna (o 80,0% con 12 ejemplos), con una ventana de contexto de 16.384 tokens declarada en el ejemplo de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-2B) con adaptador LoRA sobre capas lineales |
| Parametros totales | ~2B en el modelo base; el adaptador LoRA (rank 32 en `chats`, rank 64 en `agent`) no se cuantifica en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el ejemplo de despliegue con `-c 16384`) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,3 GB) para la version `chats`; el adaptador original en safetensors sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | peft |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte del transformer denso Qwen/Qwen3.5-2B y anade adaptadores LoRA sobre todas las capas lineales, sin modificar el resto de pesos. Se entrenaron dos variantes independientes con parametros distintos:

| | `chats` | `agent` |
|---|---|---|
| Datos de entrenamiento | 4.000 de las 8.034 conversaciones de entrenamiento de ABCD | Primera ronda de conversaciones de practica del dataset HariXsumathi/switchboard-practice |
| Textos | 4.000 (9,5 millones de tokens) | 697 (7,4 millones de tokens) |
| Epocas | 1 | 2 |
| Metodo | LoRA en todas las capas lineales, rank 32 | LoRA en todas las capas lineales, rank 64 |
| Learning rate | 2e-4 | 2e-4 |
| Textos por paso | 8 | 4 |
| Pasos | 500 | 350 |
| GPU | NVIDIA A100 SXM, 80 GB | NVIDIA A100 SXM, 80 GB |
| Perdida (primeras y ultimas 20 pasos) | 0,16 a 0,04 | 0,22 a 0,09 |

En el adaptador `agent`, solo cuentan para la perdida las palabras del propio agente; la politica, el cliente y las respuestas de las herramientas se tratan como contexto. No se documentan fases de RLHF ni DPO para ninguno de los dos adaptadores. El entrenamiento forma parte de una serie de ocho ejecuciones realizadas en una A100 alquilada de 80 GB.

## Capacidades

- Generacion de texto orientada a tareas de soporte: dado un chat, predecir la siguiente accion del agente en el sistema de la tienda.
- Tool calling y function calling: validacion del 100,0% de las llamadas a herramientas en el conjunto de evaluacion de `agent`.
- Gestion de conversaciones multi-turno completas con herramientas y politica escrita (`agent`).
- Prediccion de detalles asociados a la accion (argumentos, valores de campos), no solo del tipo de accion.
- Calibracion mediante umbral de confianza: con cutoff de 0,777, el modelo acierta en el 94% de las acciones sobre las que se muestra seguro (aproximadamente el 66% del total).
- Inferencia con el modo de razonamiento desactivado (`enable_thinking=False`) recomendada para el adaptador `chats`.
- Idiomas: solo ingles. No se declara soporte de vision, audio ni razonamiento matematico general.

## Casos de uso

- Atencion al cliente automatizada sobre el historial de conversaciones: el adaptador `chats` predice la accion siguiente y sus detalles a partir del chat, con una ventana de 16.384 tokens que cubre conversaciones multi-turno largas; es adecuado porque supera a GPT-6 Luna en la tarea evaluada con un modelo de 2B ejecutable en portatil.
- Automatizacion de operaciones de e-commerce (cambios, devoluciones, reembolsos): el modelo genera el tipo de accion y los argumentos necesarios para invocar la API del sistema de la tienda; los detalles se evaluan con un 83,3% de acierto en conversaciones no vistas.
- Gestion de conversaciones de reservas y soporte de aerolineas y retail con herramientas: el adaptador `agent` obtiene un 100% de llamadas a herramientas validas en tau2-bench, lo que permite integrarlo como generador de acciones en un bucle de agente supervisado.
- Enrutado de tickets en mesas de ayuda: clasificar la intencion del cliente y generar la accion o el formulario correspondiente en el sistema interno, con un umbral de confianza que descarta las predicciones dudosas y deja que un humano las revise.
- Despliegue local en portatil o estacion de trabajo sin GPU dedicada: la version GGUF Q4_K_M de 1,3 GB responde en menos de un segundo por respuesta en un MacBook M4, util para pruebas, demos o entornos con requisitos de privacidad de datos.
- Generacion de conjuntos de datos sinteticos de soporte: usar `chats` como anotador sobre transcripciones para preetiquetar acciones antes de la revision humana, dado su 87,6% de acierto en conversaciones no vistas.
- Asistentes dentro de pipelines de agentes multi-paso con politica escrita: el adaptador `agent` sigue una politica en el prompt del sistema y produce llamadas a herramientas validas, aunque en el examen de 100 tareas inventadas resuelve el 52,0% frente al 65,0% de GPT-6 Luna.

## Benchmarks y rendimiento

Evaluacion del adaptador `chats` sobre 1.004 conversaciones no vistas y 3.608 acciones (intervalos de confianza del 95%):

| Modelo | Accion correcta | Accion y detalles correctos |
|---|---:|---:|
| 2B sin entrenar | 34,6% (33% a 36%) | 14,3% (13% a 15%) |
| 4B sin entrenar | 62,3% (60% a 64%) | 44,4% (43% a 46%) |
| GPT-6 Luna (300 chats) | 79,1% (76% a 82%) | 64,3% (61% a 68%) |
| GPT-6 Luna, 12 ejemplos (600 chats) | 80,0% (77% a 83%) | 72,0% (69% a 75%) |
| Switchboard 2B `chats` | 87,6% (86% a 89%) | 83,3% (81% a 85%) |
| Switchboard 2B `chats` GGUF Q4_K_M en MacBook (300 chats) | 89,6% (87% a 92%) | 84,5% (81% a 88%) |

Diferencias por accion y detalle en los mismos chats: 2B entrenado frente a 2B sin entrenar, +69,0 puntos (+67,0 a +70,9); frente a GPT-6 Luna con 12 ejemplos, +12,2 puntos (+10,5 a +13,9); GGUF Q4_K_M frente a 2B entrenado, -0,1 puntos (-0,9 a +0,7).

Evaluacion del adaptador `agent` en 100 tareas inventadas con dos a cuatro peticiones cada una (intervalos del 95%):

| Modelo | Resueltas | Resueltas dos veces seguidas | Retail | Aerolinea | Llamadas validas |
|---|---:|---|---:|---:|---:|
| 2B sin entrenar | 43,0% (33% a 53%) | intentado una vez | 25% | 75% | 100,0% |
| Switchboard 2B `agent` | 52,0% (42% a 62%) | intentado una vez | 42% | 69% | 100,0% |
| GPT-6 Luna | 65,0% (55% a 74%) | intentado una vez | 56% | 81% | 100,0% |

Diferencia por tareas: 2B entrenado frente a 2B sin entrenar, +9,0 puntos (-2,0 a +20,0); frente a GPT-6 Luna, -13,0 puntos (-25,0 a -1,0). El autor indica que la mejora en `agent` no alcanza significacion estadistica y que para conversaciones completas el Qwen3.5-4B sin entrenar con buenas instrucciones rindio mejor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; con 2B parametros en el base, la cuantizacion Q4_K_M ocupa 1,3 GB en disco y el adaptador se aplica sobre el modelo base cargado en memoria. Para safetensors en fp16 se estima un requerimiento del orden de 4 GB considerando pesos y activaciones, pero el autor no publica medida de VRAM.
- GPU de entrenamiento: NVIDIA A100 SXM de 80 GB fue la utilizada para ambos adaptadores.
- GPU de inferencia recomendadas: no se especifican en la documentacion. Por tamano del modelo, cabe en GPUs de consumo con al menos 4 a 6 GB de VRAM; no se indica un modelo concreto.
- Ejecucion en portatil: el autor reporta menos de un segundo por respuesta en un MacBook M4 con la version GGUF Q4_K_M de 1,3 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--jinja` y `-c 16384`; compatibilidad declarada con Ollama y LM Studio por el formato GGUF; PEFT con `transformers` para los adaptadores en safetensors; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, sin detalle adicional.
- Latencia y throughput: la unica cifra publicada es menos de un segundo por respuesta en MacBook M4; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea `chats` (accion y detalles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Switchboard 2B `chats` | ~2B | 16.384 tokens | 83,3% | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen3.5-2B (sin adaptar) | ~2B | no disponible | 14,3% | no disponible | Hugging Face (base) |
| GPT-6 Luna (12 ejemplos) | no disponible | no disponible | 72,0% | propietaria | API |
| Qwen3.5-4B sin entrenar | ~4B | no disponible | 44,4% | no disponible | Hugging Face (base) |

En la tarea `agent` (100 tareas inventadas), Switchboard 2B obtiene el 52,0% de tareas resueltas frente al 43,0% del 2B sin entrenar y el 65,0% de GPT-6 Luna. No se dispone de comparativas con otros modelos especializados en soporte al cliente dentro de la documentacion proporcionada.

## Limitaciones y advertencias

- `chats` esta especializado en el manual de reglas y los habitos de una unica tienda: para otro negocio debe reentrenarse con sus propias conversaciones.
- Los clientes de las conversaciones de ABCD son actores pagados: sus palabras son reales, pero los problemas fueron asignados artificialmente, lo que puede introducir sesgos distributivos.
- `agent` se entreno y evaluo en las tiendas, aerolinea y compania telefonica de tau2-bench, en ingles, y el examen se genero con el mismo programa que la mayoria de las tareas de practica, solo cambiando los clientes; el riesgo de sobreajuste al generador de tareas es relevante.
- La mejora de `agent` sobre el 2B sin entrenar no es estadisticamente significativa (+9,0 puntos con intervalo de -2,0 a +20,0), y el modelo queda 13,0 puntos por debajo de GPT-6 Luna en la misma prueba.
- El modelo comete errores: el autor advierte explicitamente de que no debe permitirse que modifique pedidos reales sin verificacion humana.
- Soporte linguistico limitado a ingles; no se declaran capacidades multilingues.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial depende tambien de la licencia y condiciones del modelo base Qwen/Qwen3.5-2B, que no se detallan en la informacion disponible.
- El recuento de parametros indicado (2B) no esta verificado por la plataforma; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HariXsumathi/switchboard-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de practica: https://huggingface.co/datasets/HariXsumathi/switchboard-practice
- Repositorio de codigo y documentacion de entrenamiento: https://github.com/HXRIkumar/switchboard
- Documento de entrenamiento: https://github.com/HXRIkumar/switchboard/blob/main/docs/TRAINING.md
- Reglas y plantilla de evaluacion: https://github.com/HXRIkumar/switchboard/blob/main/bench/src/switchboard_bench/humans.py
- Corpus ABCD: https://github.com/asappresearch/abcd
- Benchmark tau2-bench: https://github.com/sierra-research/tau2-bench
- Perfil del autor en Hugging Face: https://huggingface.co/HariXsumathi/models
