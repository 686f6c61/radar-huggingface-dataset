# Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt

## Resumen

Amuse-Glummer-30B-v1-STQ-Basalt es un empaquetado comunitario en formato Basalt del ajuste fino de escritura creativa TheDrummer/Amuse-Glummer-30B-v1, publicado por el usuario Michionlion. Se trata de una cuantizacion STQ (3,50 bits por peso) con atencion en 4 bits que incluye, ademas del decodificador, un asistente DFlash2 de cinco capas entrenado especificamente para ese decodificador y destinado a decodificacion especulativa.

El pack completo ocupa 15,32 GiB e integra decodificador, asistente, tokenizador, plantilla de chat y codificador de vision. Su relevancia radica en que permite ejecutar un modelo de 30B en una GPU de consumo de 16 GB (se probo en una RTX 5070 Ti) gracias a la cuantizacion agresiva, la colocacion automatica de KV en RAM del host y la decodificacion especulativa con asistente afinado, que segun el autor mejora un 3,8 % el throughput de decodificacion emparejado.

El modelo esta orientado a generacion de texto en ingles, con enfasis en escritura creativa, edicion y analisis de manuscritos. La licencia no esta declarada en la ficha de Hugging Face, pero el autor original pide a los usuarios comerciales que le contacten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Muse Glimmer) con decodificacion especulativa DFlash2 |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (limite total configurado: entrada, formato, razonamiento y salida) |
| Tipos de cuantizacion | STQ 3,50 bpw con atencion en 4,00 bits; asistente en NVFP4; KV en INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible (el autor original pide contacto para uso comercial) |
| Formato de pesos | Basalt (pack .basalt); asistente en safetensors NVFP4 |

## Arquitectura y entrenamiento

El decodificador es un transformer de 30B parametros del linaje Muse Glimmer, ajustado por TheDrummer para escritura creativa. Sobre el se anade un asistente DFlash2 de cinco capas, entrenado para predecir los tokens de este decodificador concreto y acelerar la decodificacion especulativa. El asistente comparte los embeddings de entrada y la cabeza de salida con el modelo objetivo, y el pack incluye tambien un codificador de vision, lo que indica soporte multimodal de entrada.

Los datos de entrenamiento declarados en la model card incluyen los conjuntos euclaise/writingprompts, stindardlogic/creative-writing-sft-50k, HuggingFaceH4/ultrachat_200k y openai/gsm8k, lo que sugiere una mezcla de escritura creativa, instrucciones conversacionales y matematicas. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion STQ a 3,50 bits por peso y la atencion en 4 bits son la innovacion principal del empaquetado comunitario, junto con la colocacion automatica de capas KV en RAM del host.

## Capacidades

- Generacion de texto en ingles con enfasis en escritura creativa: redaccion de escenas, continuacion de pasajes y dialogos.
- Edicion y revision de manuscritos: preguntas sobre un texto y feedback sobre revisiones.
- Razonamiento de multiples pasos con modo de razonamiento configurable (bajo, medio y alto; el autor advierte de posibles problemas en el nivel mas alto).
- Decodificacion especulativa con asistente DFlash2 afinado, con ventana de borrador de 16 tokens.
- Soporte multimodal de vision mediante el codificador incluido en el pack.
- Uso en conversaciones multi-turno con hasta 131.072 tokens de contexto total.
- Capacidad matematica derivada de la inclusion de GSM8K en el entrenamiento.
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Escritura creativa asistida: el modelo esta ajustado especificamente para redactar escenas y dialogos; el prompt de ejemplo de la model card pide 200 palabras sobre un tendero con un boton cosido en el abrigo equivocado, aprovechando la ventana de 131.072 tokens para mantener el contexto de una obra larga.
- Edicion y revision de manuscritos: el autor indica que se puede preguntar sobre un texto o pedir feedback sobre una revision; para libros, recomienda anadir preguntas de seguimiento a la conversacion para conservar el prefijo reutilizable en la cache KV.
- Continuacion de pasajes largos: con 131.072 tokens de contexto total y KV en INT8, es adecuado para continuar capitulos o mantener coherencia en documentos extensos.
- Generacion de codigo: no disponible como capacidad declarada; el modelo no esta orientado a programacion.
- Atencion al cliente automatizada: no es un caso de uso declarado; el modelo esta orientado a escritura creativa y el autor no documenta soporte de tool calling.
- Asistente de escritura en local para usuarios con GPU de consumo: el pack de 15,32 GiB cabe en una GPU de 16 GB como la RTX 5070 Ti, lo que permite ejecutar un modelo de 30B sin infraestructura en la nube.
- Analisis de documentos con imagenes: el pack incluye codificador de vision, por lo que puede procesar entradas visuales junto con texto, aunque la model card no detalla tareas concretas.
- Prototipado de decodificacion especulativa: el asistente DFlash2 independiente (1,74 GiB en NVFP4) permite construir packs compatibles y experimentar con tecnicas de aceleracion de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de velocidad en una RTX 5070 Ti con 64 GB de RAM, con 12 prompts de escritura y edicion a temperatura 1, comparando el asistente original con el afinado:

| Metrica (temperatura 1) | Asistente original | Asistente afinado |
|---|---:|---:|
| Tokens de decodificacion por segundo | 136,3 | 141,4 |
| Tokens de texto visible por segundo (estimado) | 137,5 | 138,6 |
| Tokens por ventana de verificacion | 3,33 | 3,45 |
| Propuestas aceptadas | 15,81 % | 16,66 % |
| Tiempo mediano hasta texto visible | 5,02 s | 4,86 s |
| Tiempo mediano total de peticion | 8,20 s | 7,97 s |

La mejora emparejada declarada es del 3,8 % en throughput de decodificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack completo ocupa 15,32 GiB; en una GPU de 16 GB el autor advierte que la memoria es ajustada y que la colocacion automatica de KV puede mover capas a la RAM del host.
- GPU probada: GeForce RTX 5070 Ti (16 GB) en Windows, con 64 GB de RAM del sistema y sin otra carga de computo.
- Cabe en GPU de consumo de 16 GB; no se documentan pruebas en GPUs de 24 GB o superiores ni en A100/H100.
- Opciones de despliegue: servidor Basalt (revision concreta del repositorio de Michionlion con soporte de Muse Glimmer STQ PAIR1, NVFP4 DFlash2 y colocacion automatica de KV). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- En Windows se requiere la variable de entorno BASALT_WDDM_EXTRA_MIB=720 en la lanzadera probada.
- Latencia y throughput: 141,4 tokens/s de decodificacion y 4,86 s de tiempo mediano hasta texto visible en la RTX 5070 Ti con el asistente afinado, para peticiones calientes y de una sola peticion.
- El servidor configurado admite una peticion en ejecucion a la vez; para prompts largos el autor recomienda reducir el limite de contexto si la ejecucion se vuelve lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-STQ-Basalt | 30B | 131.072 tokens | STQ 3,50 bpw, atencion 4 bits, KV INT8 | no disponible | Hugging Face, formato Basalt |
| TheDrummer/Amuse-Glummer-30B-v1 (base) | 30B | no disponible | pesos sin cuantizar | el autor pide contacto para uso comercial | Hugging Face |
| Alternativas de 30B en formato GGUF o similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base sin cuantizar de TheDrummer, del que este pack es una version cuantizada y con asistente especulativo afinado. No se dispone de datos de rendimiento de calidad para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada en Hugging Face; el autor original pide a los usuarios comerciales que le contacten, por lo que el uso comercial requiere verificacion previa.
- La politica de uso de Meta citada en el repositorio indica que Muse Glimmer no esta destinado a personas menores de 18 anos.
- Solo soporta ingles; no se documenta multilingue.
- El nivel de razonamiento `xhigh` puede presentar problemas segun el autor.
- La memoria es ajustada en GPUs de 16 GB; el rendimiento depende de la VRAM disponible, los drivers, el uso del escritorio y la longitud de contexto.
- El servidor de referencia admite una sola peticion en ejecucion, lo que limita el despliegue en produccion con concurrencia.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un ajuste de escritura creativa, la fidelidad factual no esta garantizada.
- El modelo esta orientado a escritura creativa y no se documentan capacidades de tool calling, agentes o programacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el empaquetado depende de una revision concreta del servidor Basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Repositorio Basalt (revision probada): https://github.com/Michionlion/basalt/tree/a9bec1f1291418f58ef8cf83856876a64a1eaa74
- Instrucciones de instalacion de Basalt: https://github.com/Michionlion/basalt/blob/a9bec1f1291418f58ef8cf83856876a64a1eaa74/docs/install.md
- Politica de uso: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/blob/main/USAGE_POLICY.md
- Avisos upstream: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/blob/main/NOTICE
- Digests SHA-256: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/blob/main/SHA256SUMS
- Mediciones: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/blob/main/benchmarks.json
- Notas de entrenamiento: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/blob/main/TRAINING.md
- Indice de prompts: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/blob/main/training_manifest.json
- Configuracion del servidor: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/blob/main/basalt_config.json
- Asistente independiente: https://huggingface.co/Michionlion/Amuse-Glummer-30B-v1-STQ-Basalt/tree/main/assistant
