# MouseWurX/Franken-Ergo-1.1T-A55B-GGUF

## Resumen
Franken-Ergo-1.1T-A55B-GGUF es una cuantizacion GGUF en un solo archivo de 284,7 GB del modelo Ergo de Amazon-FMR, un transformer de mezcla de expertos (MoE) con 1,1 billones de parametros totales y aproximadamente 55.000 millones de parametros activos. El archivo no se ha entrenado ni cuantizado de nuevo: el autor, MouseWurX, ha ensamblado piezas ya cuantizadas de dos publicaciones de terceros (HumanjavaEnterprises y Firworks) seleccionando para cada fragmento el que mejor coincidia con el original de Amazon.

Es relevante porque demuestra un flujo de distribucion de modelos a gran escala en el que la reconstruccion del archivo cuesta menos de una hora de computo sin GPU y unos 0,14 dolares, frente a la descarga completa del modelo y su re-cuantizacion local. Se trata de una publicacion experimental, no oficial, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), basada en Amazon-FMR/Ergo; 63 capas de expertos con 256 expertos por capa |
| Parametros totales | 1.105.550.933.760 |
| Parametros activos | A55B (aproximadamente 55.000 millones, segun la denominacion del modelo) |
| Longitud de contexto | 32.768 tokens (valor empleado en los comandos de prueba; el modelo base puede permitir mas) |
| Tipos de cuantizacion | GGUF mixto, denominado IQ2_XXS en el nombre del archivo; cada fragmento tiene su propio tamano |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | GGUF (archivo unico de 284,7 GB) |

## Arquitectura y entrenamiento
El modelo base, Amazon-FMR/Ergo, es un transformer con mezcla de expertos: 63 capas de expertos con 256 expertos cada una. El archivo Frankenstein conserva todos los expertos, routers, normas y escalas del original, ademas de los expertos compartidos y la capa de embeddings de salida. La publicacion destaca que la cuantizacion no es propia: cada bloque es una copia sin modificar, y la unica aportacion del autor es la seleccion de que fragmento ocupa cada posicion.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. La model card indica que Ergo razona por defecto (etiquetas think en la plantilla de chat) y que el autor ha probado solo el modo sin razonamiento. No consta informacion sobre dataset, numero de tokens, RLHF o DPO. La tecnica destacable es el metodo de ensamblado: comparacion fragmento a fragmento contra el original de Amazon y union de piezas ya cuantizadas; el informe asociado se llama Franken-Quanta y describe la creacion de modelos funcionales a partir de piezas de distintos donantes.

## Capacidades
- Generacion de texto conversacional en ingles (etiqueta conversational en los metadatos).
- Razonamiento en modo thinking activado por defecto en la plantilla de chat del modelo base.
- Modo sin razonamiento mediante `enable_thinking: false` en la plantilla jinja.
- Soporte de plantilla de chat compatible con `--jinja` en llama.cpp y endpoints compatibles.
- Respuestas de matemáticas, ciencia e ingenieria (con resultados bajos en las pruebas del autor).
- Redaccion de textos cortos y mantenimiento de conversaciones multi-turno.
- No se declara soporte de vision, audio ni tool calling en la informacion disponible.
- Multilingue: no disponible.

## Casos de uso
- Evaluacion de arquitecturas MoE de gran escala en hardware modesto: con 95 GiB de VRAM y 263 GiB de RAM se puede ejecutar el modelo a 20,4 tokens/s, lo que permite investigar el comportamiento de Ergo sin acceder al peso completo original.
- Pruebas comparativas de cuantizacion: el archivo permite medir la perdida de calidad de IQ2_XXS frente a IQ2_S y al modelo original en tareas de preguntas faciles, matematicas y redaccion.
- Despliegue en servidores con mucha memoria: llama-server con `-c 32768` y `-np 4` permite atender varias conversaciones concurrentes cuando la memoria agregada ronda los 300 GB.
- Integracion en pipelines de chat con plantilla jinja: los metadatos incluyen `endpoints_compatible` y la plantilla de chat de Amazon, por lo que encaja en servidores GGUF compatibles con la API de chat.
- Investigacion sobre reconstruccion de modelos: sirve de ejemplo reproducible de una tuberia que compara fragmentos y ensambla un modelo completo en menos de una hora por 0,14 dolares.
- Tareas de razonamiento con thinking activado: aunque sin probar por el autor, la plantilla base permite activar la cadena de pensamiento omitiendo `--chat-template-kwargs`.

## Benchmarks y rendimiento
El autor no ha completado la puntuacion de texto habitual. Los resultados disponibles son pruebas rapidas propias, de un solo intento y con razonamiento desactivado, comparando el archivo de partida de HumanjavaEnterprises con el archivo ensamblado:

| Prueba | Archivo de partida | Franken-Ergo |
|---|---|---|
| Preguntas faciles acertadas | 4 de 4 | 4 de 4 |
| Preguntas de matematicas, ciencia e ingenieria acertadas | 6 de 13 | 5 de 13 |
| Redacciones sin fallos detectados por el programa de prueba | 6 de 6 | 5 de 6 |
| Chats cortos sin fallos detectados por el programa de prueba | 1 de 2 | 2 de 2 |

Las 13 preguntas dificiles se eligieron entre las que el archivo de partida respondia con menos palabras, por agotamiento del presupuesto de evaluacion. No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada: alrededor de 300 GB entre VRAM y RAM total, calculado a partir del tamano del archivo, no medido. Si no cabe, llama.cpp lee el resto desde disco con una penalizacion severa.
- Configuracion de prueba del autor: una RTX PRO 6000 Blackwell de 95 GiB y 263 GiB de RAM, sobre una maquina alquilada.
- Cabe en consumer GPU: no; el archivo de 284,7 GB excede la VRAM de cualquier GPU domesticada. Tampoco parece disenado para offload parcial (consume disco en cada token).
- Opciones de despliegue: llama.cpp, concretamente Lamplight 59 (compilacion propia del autor); llama.cpp estandar deberia abrirlo aunque no esta probado. No constan vLLM, Ollama ni TGI.
- Rendimiento: 20,4 tokens/s por chat, una conversacion a la vez, con `-np 4 -kvu -b 2048 -ub 2048 --cache-ram 0 --prompt-odds-max 1024` y un ayudante para lecturas rapidas en red.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano del repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Franken-Ergo-1.1T-A55B-GGUF (MouseWurX) | 1,1T totales, ~55B activos | 32.768 tokens en pruebas | GGUF mixto IQ2_XXS | 284,7 GB | Amazon Ergo open weights | Publicado, 0 descargas |
| Ergo-IQ2_XXS-onecard (HumanjavaEnterprises) | 1,1T totales | no disponible | GGUF IQ2_XXS | 285,0 GB | Amazon Ergo open weights | Publicado |
| Ergo-IQ2_S (Firworks) | 1,1T totales | no disponible | GGUF IQ2_S | 361,2 GB | Amazon Ergo open weights | Publicado; el autor recomienda esta version si hay espacio |
| Amazon-FMR/Ergo (originales) | 1,1T totales | no disponible | safetensors, presumiblemente | no disponible | Amazon Ergo open weights | Publicado |

## Limitaciones y advertencias
- Publicacion no oficial: ni Amazon ni los autores de los archivos de origen la respaldan.
- Es una copia ensamblada de cuantizaciones de terceros; no sera mas fiel al original que Firworks IQ2_S (361,2 GB), segun el propio autor.
- La evaluacion queda incompleta: empate en preguntas faciles, pero caida en ciencia y matematicas (5/13 frente a 6/13) y en redaccion (5/6 frente a 6/6); no es un modelo de referencia.
- Riesgo de alucinacion no medido; la cuantizacion agresiva IQ2_XXS suele degradar tareas de razonamiento.
- Son solo texto, sin vision ni audio; idiomas no declarados.
- Licencia amazon-ergo-open-weights-license; las condiciones comerciales deben revisarse en LICENSE.md antes de usar en produccion.
- Requisito de memoria muy alto (~300 GB) y penalizacion fuerte si no cabe en memoria.
- Estado experimental: 0 descargas, 0 likes, creado el 29 de diciembre de 2026.
- El modo thinking del modelo base no ha sido probado en este archivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Franken-Ergo-1.1T-A55B-GGUF
- Licencia: https://huggingface.co/MouseWurX/Franken-Ergo-1.1T-A55B-GGUF/blob/main/LICENSE.md
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Artículo Franken-Quanta: https://huggingface.co/spaces/MouseWurX/Franken-paper
- Publicacion de HumanjavaEnterprises: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Publicacion de Firworks: https://huggingface.co/Firworks/Ergo-IQ2_S-GGUF
- Lamplight (build de llama.cpp): https://github.com/MouseWurX/lamplight
- Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor: https://huggingface.co/MouseWurX
