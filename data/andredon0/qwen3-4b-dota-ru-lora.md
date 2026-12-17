# AndreDon0/qwen3-4b-dota-ru-lora

## Resumen

`AndreDon0/qwen3-4b-dota-ru-lora` es un adaptador LoRA (PEFT) publicado por AndreDon0 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es reescribir descripciones breves en ruso de eventos de Dota 2 con el estilo del chat del juego, incluyendo jerga y lenguaje malsonante. No es un modelo completo, sino un conjunto de parametros LoRA (rango 16, alpha 32) que se carga junto con los pesos del modelo base.

El adaptador se entreno con 9.904 pares derivados de 9.367 partidas del dataset GOSU.AI Dota 2 Game Chats, donde las salidas objetivo eran mensajes archivados de jugadores y las entradas neutras fueron generadas por el propio Qwen base. El entrenamiento se realizo en BF16 con DeepSpeed ZeRO-2 sobre una unica RTX 4090, y el mejor checkpoint de validacion fue el paso 414.

Su relevancia es acotada: se trata de un experimento de dominio muy especifico (chat de Dota 2 en ruso) con evaluaciones en muestras pequenas, orientado a demostrar la viabilidad de un ajuste fino ligero para reescritura estilistica. El repositorio ocupa 0,1 GB y no incluye los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; rango 16, alpha 32) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (entrenado en BF16; el adaptador se carga en BF16) |
| Idiomas soportados | ru (ruso) |
| Licencia | no disponible (el modelo base Qwen3-4B-Instruct-2507 es Apache 2.0; el dataset GOSU.AI figura como Unknown) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros. El entrenamiento se llevo a cabo en precision BF16 con DeepSpeed ZeRO-2 sobre una sola NVIDIA RTX 4090. El mejor checkpoint de validacion se selecciono en el paso 414.

Los datos de entrenamiento son 9.904 pares extraidos de 9.367 partidas del dataset GOSU.AI Dota 2 Game Chats (publicado por Peter Romov en Kaggle). Las salidas objetivo son mensajes archivados de jugadores y las entradas neutras fueron generadas por el Qwen base. El dataset se dividio en 9.904 pares de entrenamiento, 569 de validacion y 575 de test, publicados como Parquet en AndreDon0/dota-ru-rewrite-splits. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor indica que el proyecto local tambien probo conversacion experimental con una escala de adaptador reducida.

## Capacidades

- Reescritura de frases cortas en ruso con estilo de chat de Dota 2.
- Generacion de lenguaje malsonante y repeticion de muletillas propias del chat del juego.
- Preservacion del significado de la entrada en la mayoria de los casos evaluados (57/60 en el conjunto de situaciones redactadas por el autor).
- Capacidad de cambiar el significado de la entrada de forma deliberada, segun advierte el autor.
- Generacion de texto en ruso (unico idioma declarado).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Prototipado de chatbots de comunidad de Dota 2: el adaptador puede generar respuestas con el registro y la jerga tipica del chat del juego para experimentar con bots de comunidad en ruso.
- Generacion de datos sinteticos de chat toxico para investigacion: permite producir ejemplos etiquetados de lenguaje malsonante y jerga para entrenar o evaluar clasificadores de moderacion.
- Aumento de datos para modelos de moderacion en ruso: a partir de descripciones neutras de eventos de partida se pueden generar variantes coloquiales que amplien la cobertura del corpus de entrenamiento.
- Investigacion sobre reescritura estilistica con LoRA: sirve como caso de estudio reproducible de ajuste fino ligero (rango 16, una sola RTX 4090) sobre un modelo base de 4B.
- Simulacion de conversaciones de jugadores para pruebas de UX de plataformas de gaming: genera mensajes realistas para validar interfaces de chat o sistemas de notificaciones.
- Evaluacion de robustez frente a lenguaje ofensivo: el adaptador produce salidas con profanidad de forma controlada, util para medir la sensibilidad de filtros y clasificadores.
- Demostracion de inferencia con PEFT en CUDA BF16: el repositorio incluye un ejemplo completo con Transformers 5.27.0 y PEFT 0.22.0 que sirve como plantilla de despliegue.

## Benchmarks y rendimiento

| Evaluacion | LoRA | Diccionario de ediciones aprendidas |
|---|---|---|
| Partidas held-out de GOSU.AI, redaccion original recuperada | 301/575 | 236/575 |
| Archivo held-out de YASP, redaccion original recuperada | 61/133 | 54/133 |
| 60 situaciones redactadas por el autor, significado preservado y profanidad presente | 57/60 | 5/60 (modelo base) |

El autor advierte que las pruebas usan muestras pequenas o filtradas y no establecen como se comporta el adaptador en todo el chat ni con que frecuencia reproduce texto de entrenamiento. En la tercera evaluacion, ambos evaluadores de IA debian coincidir en que se preservaba el significado y un diccionario detectaba la profanidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador se carga en BF16 junto con el modelo base Qwen3-4B-Instruct-2507, por lo que el requisito dominante es el del modelo base (aproximadamente 8 GB en BF16, estimacion orientativa no confirmada en la informacion proporcionada).
- GPU recomendadas: el autor verifico el adaptador en una RTX 4090 con CUDA y BF16.
- Cabe en GPU de consumo: si, en tarjetas con suficiente VRAM para el modelo base en BF16 (el autor uso una RTX 4090).
- Opciones de despliegue: PEFT con Transformers, Accelerate y PyTorch; el autor verifico Transformers 5.27.0 y PEFT 0.22.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AndreDon0/qwen3-4b-dota-ru-lora | Adaptador LoRA sobre 4B | no disponible | 301/575, 61/133 y 57/60 en las evaluaciones del autor | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 5/60 en la evaluacion de situaciones del autor | Apache 2.0 | Hugging Face |
| Diccionario de ediciones aprendidas (linea base del autor) | no aplica | no aplica | 236/575, 54/133 | no disponible | no disponible |

No se dispone de comparativas con otros adaptadores LoRA de dominio Dota 2 en ruso en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador puede generar lenguaje malsonante, repetir frases o cambiar el significado de la entrada; el autor lo advierte explicitamente.
- Riesgo de reproduccion de texto de entrenamiento: el autor senala que las pruebas no establecen con que frecuencia se reproduce texto del dataset.
- Evaluaciones realizadas sobre muestras pequenas o filtradas; no hay garantia de comportamiento general en todo el chat.
- Idioma limitado a ruso; no se declara soporte multilingue.
- Licencia del adaptador no disponible; el dataset GOSU.AI figura como Unknown, lo que introduce incertidumbre para uso comercial.
- El modelo base Qwen3-4B-Instruct-2507 es Apache 2.0, pero el adaptador no declara licencia propia.
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso.
- El repositorio no contiene los pesos del modelo base ni los chats de entrenamiento; es necesario descargar Qwen3-4B-Instruct-2507 por separado.
- El autor indica que el proyecto local probo conversacion experimental con escala de adaptador reducida, sin datos de evaluacion publicados para ese uso.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AndreDon0/qwen3-4b-dota-ru-lora
- Dataset de splits: https://huggingface.co/datasets/AndreDon0/dota-ru-rewrite-splits
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Dataset original GOSU.AI Dota 2 Game Chats: https://www.kaggle.com/datasets/romovpa/gosuai-dota-2-game-chats
