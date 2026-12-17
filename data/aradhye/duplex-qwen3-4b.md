# aradhye/duplex-qwen3-4b

## Resumen

Duplex-Qwen3-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 que convierte un LLM estandar en un modelo de dialogo spoken en modo full-duplex: escucha y habla a la vez. Lo desarrolla el usuario aradhye y se publica bajo licencia Apache 2.0. Su innovacion principal es que opera sobre un reloj de 80 ms por frame (12,5 Hz): en cada frame lee un token del otro hablante y emite un token propio, que puede ser una pieza de palabra o silencio. Esto permite que el modelo empiece a hablar antes de que el interlocutor termine, siga hablando durante un "mm-hmm", se detenga si le interrumpen, espere ante una pausa o resuelva un inicio simultaneo con una frase breve ("Sorry, go ahead.").

El modelo esta pensado como nucleo conversacional de un sistema speech-to-speech full-duplex de codigo abierto: un reconocedor en streaming o un encoder de voz pueden alimentar su canal de entrada, y su salida alineada temporalmente puede conducir un sintetizador en streaming o servir como flujo de texto de un decoder de audio. Cada conversacion de entrenamiento se uso desde ambos lados, por lo que el mismo checkpoint puede hacer de asistente o de usuario segun el system prompt, y dos copias pueden conversar en self-play. No es un modelo de voz completo: no incluye ASR ni TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507 congelado) + adaptadores LoRA + tabla de embeddings de usuario + cabeza de tipo factorizada |
| Parametros totales | No disponible (base congelada + 132,1 M de LoRA + 389,0 M de tabla de usuario + ~18 K nuevos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores y estado en fp32) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (adaptador LoRA en safetensors) + PyTorch state dict (duplex.pt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 congelado y anade: adaptadores LoRA (rango 64, alpha 128, dropout 0,05, sobre q, k, v, o, gate, up y down; 132,1 M de parametros), una tabla de embeddings de usuario U de 151.936 x 2.560 (389,0 M de parametros, inicializada como copia de la tabla E del modelo base), tres vectores especiales de entrada (PAD, EPAD, START) y una cabeza de tipo de 3 vias (PAD, EPAD, WORD). En cada frame, la entrada es la suma de dos embeddings: el token del otro hablante buscado en U y el token previo del propio modelo buscado en E (o en los vectores especiales). La suma no tiene orden, por lo que se necesita una tabla separada para distinguir el "you" del usuario del "you" del modelo.

La cabeza de salida esta factorizada: una cabeza de tipo decide entre PAD (silencio o nada nuevo), EPAD (una palabra llega en el siguiente frame) y WORD; solo en los frames WORD se usa la cabeza de vocabulario del modelo base, congelada y atada a E. Como aproximadamente el 86% de los frames son PAD o EPAD, separar la decision de timing evita que un softmax unico sobre vocabulario y silencio dedique la mayor parte del entrenamiento a bajar los logits de palabras. EPAD sigue la convencion del flujo de texto de Moshi: el frame anterior a una palabra que sigue a silencio es EPAD, de modo que la decision de empezar a hablar se toma explicitamente un frame antes de la primera palabra. El entrenamiento uso 4.237 conversaciones sinteticas (65,8 h) y 1.000 colisiones sinteticas, cada una en ambos roles, con los datasets aradhye/duplex-conversations y aradhye/duplex-frames.

## Capacidades

- Dialogo spoken full-duplex: lee y escribe simultaneamente en frames de 80 ms, con un token de entrada y uno de salida por frame.
- Control de apertura: una linea al final del system prompt decide quien habla primero; si se le pide empezar, arranca en menos de 1 s en el 99-100% de aperturas de validacion; si se le pide esperar, nunca empieza.
- Gestion de colisiones: sin linea de apertura, dos copias en self-play a veces empiezan a la vez; 12 de 14 colisiones se resuelven a un solo hablante, 9 con un backoff hablado, tras un solapamiento mediano de 0,48 s.
- Backchannels y backoffs: 36 de 60 frases de backoff en unos 70 minutos de self-play ocurrieron a menos de 3 s de un solapamiento y 14 respondieron al backoff del otro lado; los backchannels sobre el habla del modelo no disparan backoff.
- Reglas de timing hablado: si se le pide decir "next" cuando el usuario termine, lo hace 0,4-1,1 s despues de cada una de las cuatro siguientes intervenciones del usuario y nunca mientras el usuario habla.
- Doble rol: el mismo checkpoint actua como asistente o como usuario segun el system prompt; dos copias pueden conversar en self-play.
- No incluye vision, audio nativo, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Nucleo de un asistente de voz full-duplex: el modelo recibe tokens de un reconocedor en streaming y emite texto alineado temporalmente que alimenta un sintetizador; su reloj de 80 ms y su capacidad de empezar antes de que el usuario termine permiten respuestas con baja latencia percibida.
- Atencion al cliente por voz: puede gestionar conversaciones multi-turno con interrupciones y backchannels ("mm-hmm"), deteniendose cuando el cliente le interrumpe y esperando ante pausas en frases inacabadas.
- Evaluacion de sistemas conversacionales en self-play: dos copias del modelo conversan entre si para generar datos sinteticos, probar politicas de turn-taking o medir colisiones y backoffs sin necesidad de hablantes humanos.
- Investigacion sobre turn-taking: el modelo expone explicitamente la decision de hablar (EPAD) y el silencio (PAD), lo que facilita estudiar y ajustar la temperatura de la distribucion de timing sin alterar las palabras.
- Prototipado de agentes de voz con control de apertura: la linea de system prompt que fija quien habla primero permite disenar flujos donde el asistente inicia (saludos, encuestas) o espera (recepcion, soporte entrante).
- Generacion de datos de dialogo spoken: el modo replay y self-play de inference.py permite reproducir conversaciones frame a frame y extraer trazas alineadas para entrenar otros componentes (ASR, TTS, audio decoder).
- Base para un modelo speech-to-speech de codigo abierto: al ser un adaptador sobre Qwen3-4B con licencia Apache 2.0, se puede integrar en pipelines de investigacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de comportamiento: 99-100% de aperturas en menos de 1 s cuando se le pide empezar, 12 de 14 colisiones resueltas en self-play, 36 de 60 backoffs a menos de 3 s de un solapamiento y timing de "next" de 0,4-1,1 s tras cada intervencion del usuario.

## Requisitos de hardware

- VRAM estimada: unos 10 GB para inferencia segun la model card (requiere GPU con aproximadamente 10 GB).
- GPU recomendadas: no disponible; por el requisito de ~10 GB, cabria en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, en GPUs con al menos ~10 GB de VRAM.
- Opciones de despliegue: inference.py incluido en el repo (necesita torch, transformers 4.51 o superior y menor que 5.40, y peft); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el diseno opera a 12,5 frames por segundo (80 ms por frame).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Qwen3-4B | Base 4B + 132,1 M LoRA + 389,0 M tabla usuario | No disponible | Si (80 ms/frame) | Apache 2.0 | Hugging Face (aradhye/duplex-qwen3-4b) |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | No | Apache 2.0 | Hugging Face (Qwen/Qwen3-4B-Instruct-2507) |
| Moshi | No disponible | No disponible | Si (convencion EPAD citada) | No disponible | No disponible |

La comparativa se limita a los datos disponibles: el modelo base Qwen3-4B-Instruct-2507 es el punto de partida congelado, y Moshi se cita en la model card por la convencion EPAD de su flujo de texto. No hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- No es un modelo de voz completo: no incluye ASR ni TTS; el reconocedor o encoder de voz y el sintetizador o audio decoder deben aportarse por separado.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas generales no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al derivar de un LLM de 4B, cabe esperar el comportamiento tipico de ese tamano.
- En self-play sin linea de apertura, dos copias pueden empezar a la vez; solo 12 de 14 colisiones se resolvieron a un solo hablante.
- Requiere transformers 4.51 o superior y menor que 5.40; versiones fuera de ese rango pueden no funcionar.
- Los pesos nuevos (duplex.pt y adaptadores) estan en fp32; no se documentan opciones de cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/aradhye/duplex-qwen3-4b
- Informe tecnico: https://huggingface.co/aradhye/duplex-qwen3-4b/blob/main/Duplex-Qwen3-4B-Technical-Report.pdf
- Dataset de conversaciones: https://huggingface.co/datasets/aradhye/duplex-conversations
- Dataset de frames de entrenamiento: https://huggingface.co/datasets/aradhye/duplex-frames
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
