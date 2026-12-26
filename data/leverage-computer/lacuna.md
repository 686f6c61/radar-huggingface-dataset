# leverage-computer/lacuna

## Resumen

Lacuna v1.6.0 (Model v12 / Gen 20) es un modelo de deteccion y redaccion de secretos en texto, desarrollado por leverage-computer y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo: es un modelo de etiquetado de tokens (`token-classification`) especializado en localizar cadenas sensibles —credenciales, claves de API, tokens, PII— en prompts, adjuntos de texto y salidas de herramientas de agentes de IA, y en delimitar su extension exacta para sustituirlas de forma quirurgica.

El modelo parte de `jhu-clsp/mmBERT-base` (112,2 M de parametros activos no de embedding, 22 capas, dimension oculta 768) y anade en FP32 exacto una Char-CNN sobre bytes UTF-8 (`Conv2d`), una CRF lineal de cadena con 21 estados, una cabeza de fronteras de bytes para subtokens y una cabeza de rubrica multietiqueta. El resultado es un detector multilingue (nueve idiomas) sin expresiones regulares ni heuristicas: todo el reconocimiento, el rechazo de cebos y los limites de los fragmentos se aprenden de extremo a extremo.

Su relevancia ahora radica en el despliegue como guarda previa a la inferencia en agentes locales: pesa 308,1 MB en ONNX INT8 (QAT) y se ejecuta con `onnxruntime` + `tokenizers` + `numpy`, sin PyTorch en tiempo de ejecucion, o mediante un CLI nativo en Rust. Los autores reportan entre el 94,4 % y el 100 % de F1 con 0,0 % de FPR en buena parte de sus 21 suites congeladas, frente a valores entre el 0 % y el 88 % de F1 de herramientas basadas en reglas como Gitleaks, TruffleHog o Betterleaks v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `jhu-clsp/mmBERT-base` (transformer encoder, 22 capas, 768 d) + Char-CNN sobre bytes UTF-8 (`Conv2d`) + CRF lineal de cadena de 21 estados + cabeza de fronteras de bytes + cabeza de rubrica multietiqueta |
| Parametros totales | no disponible (se indican 112,2 M activos no de embedding) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 QAT de serie en ONNX (308,1 MB); exportaciones adicionales no disponibles |
| Idiomas soportados | en, de, fr, es, pt, ja, zh, ko, tr |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (exportacion optimizada para CPU) |

## Arquitectura y entrenamiento

La base es el encoder `jhu-clsp/mmBERT-base`, con 112,2 M de parametros activos no de embedding, 22 capas y 768 dimensiones. Sobre esa representacion se apilan cuatro componentes que operan en dominios distintos: una Char-CNN (`Conv2d`) que procesa bytes UTF-8 sin tokenizar para fijar los limites exactos de cada fragmento sensible; una CRF lineal de cadena de 21 estados que modela la coherencia entre etiquetas consecutivas; una cabeza de fronteras de bytes sensible al contexto que refina los subtokens; y una cabeza de rubrica multietiqueta que actua como compuerta. La generacion del modelo corresponde al "Gen 20 80/20 soup" con temperatura `T = 1.70`.

La exportacion aplica optimizaciones de grafo ONNX de nivel Tier-1: fusion `CharCNNFusion` con `Conv2d(N=B)`, 66 reescrituras emparejadas `Slice -> Split` sobre GeGLU y `rotate_half` de RoPE, y poda de 1.012 nodos muertos, con una deriva INT8 declarada de `0.00e+00` tanto en ARM64 como en x86_64 AVX2. Las cabezas de clasificacion, la Char-CNN y las proyecciones `mlp/Wo` con valores atipicos extremos se mantienen en FP32. Ademas se aplica una compuerta de rubrica con 0,75 de peso sobre tramos de 0 etiquetas. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del corpus ni sobre el uso de RLHF o DPO.

## Capacidades

- Deteccion de secretos y credenciales en texto libre, codigo fuente, diffs de git y presentes y salidas de herramientas.
- Redaccion quirurgica de los fragmentos detectados conservando la sintaxis del texto circundante (el propio model card reporta 100,0 % de sintaxis correcta en la suite `X8`).
- Delimitacion exacta a nivel de byte en cadenas con delimitadores, comillas o codificacion multibyte.
- Rechazo de cebos y falsos positivos plausibles (UUID, SHA, IBAN, identificadores de entidad, cadenas aleatorias no secretas).
- Clasificacion multietiqueta por rubrica mediante la cabeza de compuerta asociada.
- Cobertura multilingue en nueve idiomas: ingles, aleman, frances, espanol, portugues, japones, chino, coreano y turco.
- Ejecucion local en CPU con `onnxruntime`, `tokenizers` y `numpy`, sin PyTorch.
- Modo servidor y de linea de comandos mediante el CLI nativo en Rust (`lacuna`, `lacuna --serve`).
- No dispone de capacidades generativas, de vision, audio, tool calling ni razonamiento multi-paso propiamente dicho; su funcion es analitica sobre texto ya existente.

## Casos de uso

- Guarda previa a la inferencia en agentes locales: el modelo analiza el prompt que va a enviarse a un LLM y redacta las credenciales antes de salir de la maquina, con 308,1 MB de peso y ejecucion en CPU sin GPU.
- Limpieza de adjuntos de texto (`@file`): procesa documentos de varios KB y ficheros de configuracion antes de incorporarlos al contexto del modelo, donde las reglas basadas en expresiones regulares degradan por ruido y falsos negativos (97,2 % de F1 en la suite de documentos multi-KB `CredDetX`).
- Serializacion de salidas de herramientas de Bash, Read, Grep y diffs de git: elimina token embebidos en el output de comandos y parches, manteniendo intacta la sintaxis del codigo para que el agente pueda seguir interpretando la salida.
- Integracion como filtro en el pipeline de un cliente MCP o WebFetch: intercepta respuestas HTTP antes de que lleguen al contexto, cubriendo el caso de prompts de agente reportado con 100,0 % de F1 y 0,0 % de FPR en la suite `X11`.
- Redaccion de registros y conversaciones en aplicaciones de atencion al cliente con datos personales: la suite `UM-DLP` reporta 68,0 % de F1 con 99,2 % de precision y 0,4 % de FPR en PII financiera, util cuando el requisito es no destruir datos buenos.
- Analisis de repositorios en CI/CD: escaneo de ficheros y de historial en un paso previo al commit o a la publicacion, con 99,2 % de F1 en codigo de GitHub no visto (`CredData`, `n = 500`).
- Auditoria de secretos en prompts de sesion de agente: cubre prompts de sesion completo y una microbiografia amplia de formatos de secreto, con 100,0 % de F1 en la suite `X12`.
- Despliegue como servicio HTTP interno (`lacuna --serve`) para una pasarela corporativa que redacta todas las peticiones salientes hacia APIs de terceros.

## Benchmarks y rendimiento

Los resultados proceden exclusivamente del propio model card del autor. Se presentan tal cual sus cifras; no hay verificacion independiente en la informacion disponible.

| Benchmark | Betterleaks v2 (`all`) | Gitleaks 8.30 | TruffleHog 3.100 | Lacuna v1.6.0 |
|---|---|---|---|---|
| Codigo real de GitHub no visto (`CredData`, `n=500`) | 67,9 % F1 | 57,9 % F1 | 0,0 % F1 | 99,2 % F1 (0,0 % FPR, 95,5 % exacto) |
| Bordes adoptados Betterleaks v2 (`n=76`) | 88,0 % F1 | 23,8 % F1 | 26,1 % F1 | 97,1 % F1 (0,0 % FPR, 94,6 % exacto) |
| Prompts de agente en 8 idiomas (`n=516`) | 58,3 % F1 | 50,0 % F1 | 32,1 % F1 | 100,0 % F1 (0,0 % FPR, 91,0 % exacto) |
| Codigo con sintaxis preservada (`X8`, `n=240`) | 97,4 % F1 | — | — | 100,0 % F1 (100 % sintaxis OK, 97,4 % exacto) |
| IDs de chat, UUID, SHA, IBAN (`X9`, `n=270`) | 75,0 % F1 | 69,6 % F1 | — | 100,0 % F1 (100 % rec, 0,0 % FPR) |
| Pares contrastivos de 10 clases (`X10`, `n=400`) | 87,9 % F1 | 77,4 % F1 | — | 100,0 % F1 (99,0 % exacto) |
| Prompts y salidas de herramientas (`X11`, `n=440`) | 61,3 % F1 | 44,6 % F1 | — | 100,0 % F1 (98,2 % exacto) |
| Prompts de sesion y amplitud de secretos (`X12`, `n=520`) | 80,8 % F1 | 59,0 % F1 | — | 100,0 % F1 (95,2 % exacto) |
| Tamarillo Phi-4 OOD (`X13`, `n=312`) | 72,0 % F1 | 79,7 % F1 | — | 100,0 % F1 (96,6 % exacto) |
| CredDetX multi-KB (`X5`, `n=600`) | — | — | — | 97,2 % F1 (2,7 % FPR) |
| UM-DLP PII financiera (`X4`, `n=448`) | 3,5 % F1 | 3,5 % F1 | 2,6 % F1 | 68,0 % F1 (99,2 % prec, 0,4 % FPR) |
| Arthur-AI prompts empresariales (`X2`, `n=588`) | 12,6 % F1 | 12,1 % F1 | 0,0 % F1 | 94,4 % F1 (93,4 % exacto) |
| egemma secretos con contexto (`X6`, `n=219`) | 39,6 % F1 | — | — | 98,9 % F1 (100 % prec, 0,0 % FPR) |
| egemma parecidos dificiles (`X7`, `n=464`) | 85,7 % F1 | — | — | 100,0 % F1 (94,8 % exacto) |

## Requisitos de hardware

- VRAM: no aplica en el flujo principal; el checkpoint desplegado es una exportacion ONNX INT8 de 308,1 MB destinada a CPU.
- GPU recomendadas: no disponibles. El model card no menciona GPU; la ejecucion documentada es en CPU (ARM64 y x86_64 AVX2).
- Consumer GPU: el ONNX INT8 cabria con holgura en cualquier GPU consumer, pero no hay datos oficiales de ejecucion en GPU ni del grafo para CUDA/TensorRT.
- Opciones de despliegue: `onnxruntime` + `tokenizers` + `numpy` (sin PyTorch), CLI nativo en Rust (`lacuna`, `lacuna --serve`) instalable con `install.sh`, y el repositorio de Hugging Face (15,7 GB en el repo, frente a los 308,1 MB del checkpoint INT8).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lacuna v1.6.0 | 112,2 M activos no de embedding | no disponible | 94,4-100 % F1 en 13 de las suites citadas; 68,0 % F1 en UM-DLP PII | Apache 2.0 | Hugging Face, ONNX, CLI Rust |
| Betterleaks v2 (`all`) | no disponible | no disponible | 3,5-97,4 % F1 en las suites citadas | no disponible | no disponible |
| Gitleaks 8.30 | no es modelo; herramienta basada en reglas | no disponible | 3,5-79,7 % F1 en las suites citadas | no disponible | no disponible |
| TruffleHog 3.100 | no es modelo; herramienta basada en reglas | no disponible | 0,0-32,1 % F1 en las suites citadas | no disponible | no disponible |

Las tres alternativas son detectores de secretos basados en heuristica y expresiones regulares, no modelos entrenados, por lo que no comparten arquitectura ni parametros con Lacuna. No hay datos disponibles sobre otros modelos neuronales de deteccion de secretos para establecer una comparativa homogenea.

## Limitaciones y advertencias

- Los benchmarks del model card los publica el propio autor sobre 21 suites declaradas como congeladas y sin solapamiento con entrenamiento; no hay evaluacion independiente ni reproducibilidad externa verificada.
- El rendimiento en PII financiera (`UM-DLP`, 68,0 % F1) es notablemente inferior al del resto de suites; no conviene usarlo como unico control de datos personales.
- En CredDetX multi-KB el FPR es del 2,7 % y el exacto del 76,1 % (frente a 95-100 % de exactitud en otras suites): la delimitacion de fragmentos se degrada en documentos largos.
- Los datos de entrenamiento no se detallan: no hay informacion sobre composicion del corpus, riesgo de sobreajuste a formatos de secreto concretos ni sesgos idiomáticos por idioma.
- No se documenta la longitud de contexto maxima, por lo que no se puede garantizar el comportamiento en entradas que excedan la ventana del encoder base.
- El repo de Hugging Face ocupa 15,7 GB, muy superior a los 308,1 MB del ONNX INT8; los artefactos pesados no se describen en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no se documentan condiciones adicionales del modelo base `jhu-clsp/mmBERT-base` mas alla de las que figuren en su propia licencia.
- Al ser un modelo de clasificacion, no razona: una redaccion incorrecta o un falso negativo pasa inadvertido al resto del pipeline, por lo que se recomienda combinar con deteccion adicional en un entorno de produccion.
- La instalacion recomendada en el README ejecuta un script remoto (`curl ... | sh`); conviene revisarlo antes de usarlo en entornos corporativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leverage-computer/lacuna
- Repositorio GitHub: https://github.com/leverage-computer/lacuna
- Script de instalacion: https://raw.githubusercontent.com/leverage-computer/lacuna/main/install.sh
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
