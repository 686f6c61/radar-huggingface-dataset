# kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF

## Resumen

Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF es una cuantizacion de 4 bits del modelo JetBrains/Mellum2-12B-A2.5B-Thinking, un transformer de tipo mixture-of-experts (MoE) orientado a generacion de codigo y completado de codigo. El modelo completo tiene 12.149.923.072 parametros según los metadatos del Hub y, por el nombre del checkpoint, 2.500 millones de parametros activos por token. La cuantizacion la ha publicado el usuario kingjones777 y esta disenada especificamente para GPUs AMD con arquitectura gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), usando el formato ROCmFP4 del ecosistema ROCmFPX.

El archivo principal ocupa 6,4907 GiB con una media de 4,59 bits por peso, y segun el autor alcanza 104,99 tok/s de decodificacion en un Ryzen AI MAX+ 395 con 128 GB de memoria unificada, un 6,9 % mas rapido que un Q4_K_M convencional en la misma maquina. Es relevante ahora porque permite ejecutar un MoE de 12B en hardware AMD consumer con una velocidad de decodificacion superior a 100 tok/s, aunque con una dependencia importante: requiere un fork de llama.cpp que no existe en upstream.

La model card es muy transparente sobre lo que no se ha medido: no hay perplexity, no hay comparativa de calidad frente al modelo base, no hay pruebas de contexto largo ni de tool calling. El modelo hereda la licencia Apache 2.0 del modelo base y solo declara ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura `mellum` en llama.cpp, no integrada en upstream) |
| Parametros totales | 12.149.923.072 (segun metadatos del Hub) |
| Parametros activos | 2.500 millones (segun el nombre del checkpoint, A2.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFP4 4 bits (4,5 bits por peso) para expertos y atencion; Q6_K (6,56 bits) para cabeza de salida y embeddings de entrada; F32 para routers, normas y escalas. Variantes 8 bits Q8_0/ROCmFPX en repos hermanos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 102 `Q4_0_ROCMFP4_COHERENT`; ftp 111 y 115 en las variantes de 8 bits). `tie_word_embeddings` = false |

Detalles del archivo principal:

| Parametro | Valor |
|---|---|
| Nombre del archivo | `Mellum2-12B-A2.5B-Thinking-Q4_0_ROCMFP4_COHERENT.gguf` |
| Tamano | 6,4907 GiB (6,97 GB segun la model card) |
| Bits por peso (media) | 4,59 |
| Numero de tensores | 339 |
| Tamano total del repo | 32,3 GB (incluye las variantes de 8 bits) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 12.150 millones de parametros totales con, segun el nombre del checkpoint, 2.500 millones de parametros activos por token. La model card del repositorio no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento; solo confirma que la arquitectura se denomina `mellum` en el codigo de llama.cpp y que su soporte existe como PR #23966 en el repositorio ggml-org/llama.cpp, todavia sin fusionar en la rama principal.

La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en la cuantizacion. ROCmFP4 es un formato de 4 bits disenado para GPUs AMD que almacena 4,5 bits por peso con dos escalas por cada 32 pesos. La cuantizacion parte de un GGUF BF16 de 22,6 GiB, es decir, de una fuente sin perdida y no de una recuantizacion de un build de menos bits. Los routers, las normas y las escalas se mantienen en FP32. El autor indica que el modelo no tiene cabeza MTP (multi-token prediction), por lo que la decodificacion especulativa con draft no aplica en esta familia. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Completado y generacion de codigo (tags `code` y `code-completion`).
- Modo de razonamiento explicito segun el nombre del checkpoint y las etiquetas think que el propio modelo base emplea en su model card; en esta ficha no se reproducen esas etiquetas.
- Generacion de texto autoregresiva estandar con `llama-server` (endpoint compatible con OpenAI, tag `endpoints_compatible`).
- Soporte de tool calling y de agentes: no evaluado en esta publicacion; la model card indica explicitamente que no se ha probado.
- Capacidades multilingues: limitadas a ingles segun los metadatos.
- Vision o audio: no disponibles.
- Aritmetica basica verificada en pruebas manuales: 17 x 23 = 391, mayuscula de Japon = Tokio, dias de 2024 = 366.

## Casos de uso

- Autocompletado de codigo en el IDE sobre un equipo AMD Strix Halo: con 104,99 tok/s de decodificacion y 6,49 GiB de peso, el modelo se puede mantener cargado en memoria unificada y servir peticiones de completado con latencia baja sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: el tag `code-completion` y el formato GGUF con `llama-server` permiten exponerlo como endpoint HTTP compatible con OpenAI y conectarlo a tareas de revision o generacion de parches.
- Asistente de programacion local para desarrolladores con privacidad de codigo: al ejecutarse en local sobre GPU AMD, el codigo del cliente no sale del equipo, lo cual es util en sectores regulados.
- Prototipado rapido de aplicaciones de chat en ingles: el modelo es conversacional y de 12B, con una ventana que el autor no ha medido, por lo que es adecuado para conversaciones multi-turno cortas y consultas tecnicas.
- Experimentacion con decodificacion a alta velocidad en hardware AMD: es un buen banco de pruebas para el formato ROCmFP4 y para comparar rendimiento frente a Q4_K_M en gfx1151.
- Tareas de razonamiento corto con el modo think: el checkpoint es la variante Thinking del modelo base, util para problemas de matematicas o logica de dificultad media.
- Despliegue en equipos con memoria unificada limitada: la variante de 4 bits (6,49 GiB) frente a las de 8 bits (11,88 y 11,70 GiB) permite cargar el modelo completo en un Ryzen AI MAX+ 395 con 32 GB o 64 GB de RAM unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de decodificacion en una unica maquina (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4, mediana de 3 ejecuciones, descartando el calentamiento):

| Build | Tamano | Decode (mediana, tok/s) | Rango | ftype |
|---|---|---|---|---|
| 4-bit COHERENT (este repo) | 6,49 GiB | 104,99 | 104,96 – 105,73 | 102 |
| 8-bit plain | 11,70 GiB | 75,72 | 75,72 – 75,73 | 111 |
| 8-bit AGENT | 11,88 GiB | 74,41 | 74,36 – 74,42 | 115 |
| Q4_K_M (referencia) | no disponible | 98,17 | 98,16 – 98,87 | no disponible |

La ganancia del 4-bit frente a Q4_K_M es de +6,9 % con rangos disjuntos. En cambio, la variante AGENT en 8 bits es ligeramente mas lenta (74,41 frente a 75,72 tok/s) que la 8-bit simple; el autor explica que en este modelo no hay cabeza MTP, por lo que la mayor precision de los tensores no aporta nada al draft acceptance.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: 6,49 GiB para la variante 4-bit; 11,70 – 11,88 GiB para las variantes 8-bit. Hay que sumar el espacio del contexto que se solicite; el autor no lo cuantifica.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), con 128 GB de memoria unificada en la configuracion medida. No hay datos de rendimiento en otras GPUs ROCm ni en NVIDIA.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo con memoria unificada suficiente (la variante 4-bit cabe en configuraciones de 32 GB o 64 GB). No hay datos de ejecucion en RTX 4090 ni en otras GPU consumer.
- Opciones de despliegue: el unico runtime verificado es el fork `kingjones30/ROCmFPX` branch `main` (fork de `charlie12345/ROCmFPX`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp upstream no carga el modelo, ni por la arquitectura `mellum` (PR #23966 sin fusionar) ni por los tipos ROCmFP4 (ftype 102). Se usan los binarios `llama-server` y `llama-quantize`.
- Latencia y throughput: 104,99 tok/s de decodificacion en la maquina indicada. No se reportan datos de prompt processing ni de latencia de primera respuesta.
- Verificacion del autor: build limpio en gfx1151 comprobado el 2026-08-27 con 0 errores y generacion de texto coherente.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables directamente (otros MoE de ~12B en GGUF ROCmFP4 para Strix Halo) en la informacion proporcionada. Comparativa limitada a las variantes de la misma familia:

| Modelo / variante | Parametros | Tamano | Decode (tok/s) | Licencia | Notas |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Thinking ROCmFP4 4-bit | 12,15B totales / 2,5B activos | 6,49 GiB | 104,99 | Apache 2.0 | Requiere fork ROCmFPX con arquitectura `mellum` |
| Mellum2-12B-A2.5B-Thinking ROCmFPX Q8_0 | idem | 11,70 GiB | 75,72 | Apache 2.0 | Idem runtime |
| Mellum2-12B-A2.5B-Thinking ROCmFPX Q8_0 AGENT | idem | 11,88 GiB | 74,41 | Apache 2.0 | Idem runtime |
| Mellum2-12B-A2.5B-Thinking Q4_K_M | idem | no disponible | 98,17 | Apache 2.0 | Referencia en la misma maquina |

## Limitaciones y advertencias

- Runtime no estandar: ni llama.cpp upstream ni la mayoria de herramientas que empaquetan llama.cpp cargan este GGUF. Hay que compilar el fork `kingjones30/ROCmFPX` con soporte de `mellum` y de ftype 102. Las instrucciones autogeneradas de "Use this model" de Hugging Face no son validas.
- Especifico de AMD gfx1151: el formato ROCmFP4 es propio de la ruta HIP/ROCm; no hay pruebas en GPU NVIDIA ni en otras arquitecturas AMD.
- Sin evaluacion de calidad: el autor reconoce que no hay perplexity ni A/B frente al modelo base o a la fuente BF16. Las pruebas de 17x23, Tokio y 366 son preguntas memorizadas y no son suficientes para validar integridad.
- Sin pruebas de contexto largo: no se conoce la ventana efectiva ni el comportamiento mas alla de ella.
- Sin pruebas de tool calling ni de uso como agente, a pesar de que el modelo base esta orientado a codigo.
- Idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Sesgos y alucinaciones: no hay informacion sobre sesgos evaluados; la ausencia de benchmarks de calidad impide cuantificar el riesgo de alucinacion.
- Licencia: Apache 2.0 heredada del modelo base; el uso comercial es en principio posible, pero conviene verificar la licencia y terminos del modelo base original antes de desplegar.
- El repo ocupa 32,3 GB porque incluye todas las variantes; para uso en produccion conviene descargar solo el archivo GGUF necesario.
- La model card no detalla la cuantizacion de los tensores de atencion mas alla de ROCmFP4 y Q6_K, y no se especifica el metodo de calibracion.

## Enlaces

- Repositorio Hugging Face (4-bit): https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF
- Repo 8-bit AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF
- Repo 8-bit plain: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF
- Modelo base: JetBrains/Mellum2-12B-A2.5B-Thinking (referenciado en los metadatos del Hub; no se incluye URL directa en la informacion disponible)
- Fork runtime ROCmFPX con soporte `mellum`: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR de soporte `mellum` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/23966
