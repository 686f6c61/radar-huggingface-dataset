# badgaitintin/talk2me-lucky

## Resumen

Talk2Me, Lucky es un modelo de lenguaje conversacional en ingles, entrenado desde cero por el usuario badgaitintin, con 23,94 millones de parametros en total. Su rasgo diferencial es que el decodificador prescinde por completo de self-attention: el contexto se gestiona mediante convoluciones depthwise causales y un resumen del mensaje del usuario condiciona cada bloque a traves de FiLM (feature-wise linear modulation). Emplea un tokenizador a nivel de palabra con 17.097 entradas y maneja ventanas de contexto de 160 tokens con respuestas limitadas a 40 tokens.

El modelo se presenta como sucesor experimental de Talk2Me, Robyn (Immediately) y esta orientado a investigacion con modelos pequenos, no a uso factual ni orientado a tareas. Se publica bajo licencia Apache-2.0 en Hugging Face y es una pieza interesante para quienes estudian arquitecturas alternativas a la atencion en el ambito conversacional, aunque su caracter es claramente de prototipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer modificado sin atencion (causal depthwise conv + FiLM) |
| Parametros totales | 23,94 M (21,48 M decodificador + 2,46 M codificador de usuario) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160 tokens de contexto / 40 tokens de respuesta |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (library_name: pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida atencion-free. El pipeline es: mensaje del usuario -> codificador de usuario convolucional -> vector z -> KMeans suave sobre 64 centroides -> fusion con compuerta -> FiLM de 64 dimensiones. El decodificador consta de 12 bloques de anchura 384, cada uno con una convolucion depthwise causal de kernel 7 y dilataciones 1, 2, 4 y 8 repetidas tres veces, seguida de una FFN con compuerta (estilo SwiGLU) de 1.024 dimensiones ocultas. La condicionamiento FiLM se aplica en todos los bloques a partir de un vector de usuario de 128 dimensiones.

El entrenamiento se hizo con 50.000 pares contexto-respuesta extraidos de SODA y OASST1, divididos por conversacion; las respuestas previas del bot no se realimentan como contexto. El codificador de usuario se entrenó de forma contrastiva sobre los mismos pares y después se congeló. El decodificador se entrenó con AdamW (learning rate 4e-4, warmup y cosine decay), unas 10 epochs, batch size 128, dropout 0,3 y word dropout 0,15, sin weight decay en embeddings, biases ni normas. La validación reporta NLL de 2,669 por palabra (perplejidad 14,4), excluyendo palabras desconocidas.

## Capacidades

- Generacion de texto conversacional de un solo turno (sin persistencia de turnos previos del bot en contexto).
- Respuestas en ingles con vocabulario cerrado de 17.097 palabras a nivel de palabra.
- Condicionamiento del estilo y tono de la respuesta a partir del mensaje del usuario mediante FiLM.
- Generacion determinista (greedy) y con muestreo.
- No dispone de tool calling, function calling ni soporte de agentes.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.
- No apto para tareas factuales, matematicas o de codigo (limitacion explicita del autor).

## Casos de uso

- Investigacion de arquitecturas sin atencion: sirve como referencia reproducible para comparar convoluciones depthwise causales frente a self-attention en tareas conversacionales de bajo coste.
- Generacion de dialogos sinteticos para aumento de datos: puede producir respuestas genericas a partir de prompts conversacionales en ingles y usarse para prototipado de datasets.
- Experimentacion con FiLM y KMeans como mecanismo de condicionamiento: util para estudiar alternativas ligeras a la cross-attention.
- Docencia y aprendizaje sobre modelos causales: al ser un modelo de 23,94 M entrenado desde cero, cabe en una GPU consumer y permite inspeccionar el pipeline completo (tokenizador a palabra, conv, FiLM).
- Baselines rapidos en benchmarks de dialogo como DailyDialog y SODA: el autor publica metricas de referencia (Unigram F1, Rank PMI, Distinct-2) utiles para contrastar.
- Prototipado de chatbots de juguete en entornos limitados de memoria, dado el reducido tamano del modelo.
- Estudio de sesgos de tono y sarcasmo en modelos pequenos: el caso documentado ("The food was cold...") lo convierte en un ejemplo de fallo util para analisis cualitativo.

## Benchmarks y rendimiento

### DailyDialog test

| Metrica | Lucky (greedy) | Robyn (greedy) | Robyn (sampling) |
|---|---|---|---|
| Unigram F1 | 0,086 | 0,085 | 0,096 |
| Rank PMI | 0,137 | 0,120 | No disponible |
| Distinct-2 | 0,249 | 0,177 | 0,407 |
| Unique replies | 0,770 | 0,790 | 0,902 |
| Replies with repeated bigram | 0,074 | 0,256 | 0,070 |

### SODA test

| Metrica | Lucky (greedy) | Robyn (greedy) | Robyn (sampling) |
|---|---|---|---|
| Unigram F1 | 0,180 | 0,155 | 0,161 |
| Rank PMI | 0,407 | 0,173 | No disponible |
| Distinct-2 | 0,252 | 0,203 | 0,392 |
| Unique replies | 0,846 | 0,706 | 0,924 |
| Replies with repeated bigram | 0,106 | 0,184 | 0,052 |

Las diferencias en SODA estan probablemente influidas por el uso mayoritario de SODA en los datos de Lucky. El autor advierte que estos resultados no demuestran que la convolucion sea superior a la atencion, porque los modelos difieren en datos, tamano y tokenizador.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para 23,94 M de parametros; en la practica cabe comodamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4090, A100, H100). No requiere aceleradores de centro de datos.
- Tambien ejecutable en CPU por su reducido tamano, aunque el autor no publica latencias.
- Opciones de despliegue: el script de carga e inferencia estaba en preparacion segun la model card; no hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI. Al estar en PyTorch, se puede ejecutar directamente con launch de PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talk2Me, Lucky | 23,94 M | 160 tokens | Causal conv + FiLM (sin atencion) | Apache-2.0 | Hugging Face |
| Talk2Me, Robyn (Immediately) | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |
| Modelos conversacionales pequenos generales (p. ej. DistilGPT2, TinyLlama) | 82 M - 1,1 B segun variante | 1024 - 2048 tokens | Transformer con atencion | Distintas licencias | Ampliamente disponibles |

La comparativa con Robyn solo es posible a traves de las metricas publicadas; el autor no detalla tamano ni arquitectura de Robyn. Frente a modelos conversacionales pequenos convencionales, Lucky destaca por prescindir de atencion, pero ofrece un contexto muy limitado (160 tokens) y un vocabulario cerrado que restringe su aplicabilidad.

## Limitaciones y advertencias

- Tono: el modelo malinterpreta quejas y sarcasmo; el ejemplo documentado ("The food was cold and the service was slow.") produce una respuesta improcedente.
- Vocabulario cerrado a nivel de palabra: los nombres y palabras fuera del vocabulario no pueden ni leerse ni generarse.
- Estilo de salida: el texto se genera en minusculas salvo el pronombre "I".
- Respuestas genericas e inadecuadas para preguntas factuales o consejos.
- Evaluacion limitada: una sola semilla, sin valoracion humana, y sin aislar la contribucion del condicionamiento KMeans.
- Contexto muy corto (160 tokens) que impide conversaciones multi-turno largas.
- Limitado al ingles.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0, pero los datasets de entrenamiento (SODA, OASST1) tienen sus propias licencias que hay que respetar.
- No apto para produccion: el autor lo presenta explicitamente como modelo de investigacion. El script de inferencia estaba en preparacion en el momento de la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/badgaitintin/talk2me-lucky
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la informacion proporcionada.
