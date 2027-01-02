# Jerohuggin/scout-tiny

## Resumen

scout-tiny es un modelo de embeddings de texto muy pequeno (13,97 millones de parametros en su descripcion interna, aunque la model card indica 3.970.624 numeros en un archivo de un byte cada uno, lo que corresponde a pesos cuantizados a 8 bits) desarrollado por Jerohuggin, autor del proyecto Scout, un fork no oficial de T3 Code. Su funcion es convertir una peticion de programacion en un vector de 256 dimensiones para localizar cambios y archivos historicos semanticamente relacionados, pensado para ejecutarse en CPU en cada pulsacion de tecla con una latencia de aproximadamente 0,1 ms por texto.

El modelo se distingue por su enfoque de destilacion en dos fases: primero imita las respuestas de Qwen3-Embedding-0.6B (Apache 2.0) sobre 57.749 textos cortos y despues se especializa en emparejar peticiones de codigo, incluso con errores tipograficos o escritas a medias, con commits y rutas de archivo de 13 proyectos publicos (Ghost, Astro, Documenso, Formbricks, Hono, Immich, Langfuse, Outline, Pydantic, T3 Code, tldraw, uv y Vite). Es relevante porque permite busqueda de codigo en tiempo real sin GPU y sin depender de un modelo de chat, reduciendo el coste de infraestructura para agentes de programacion preemptivos.

Arquitectura: promedio ponderado de piezas (palabras y fragmentos de 3 y 4 letras) seguido de dos capas lineales pequenas, con salida normalizada de 256 numeros. No es un transformer generativo ni un modelo de chat; su unico uso es la similitud de textos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de texto: promedio ponderado de piezas (palabras y fragmentos de 3 y 4 letras) mas dos capas lineales pequenas, salida de 256 dimensiones normalizadas |
| Parametros totales | 3.970.624 numeros (un byte cada uno, pesos a 8 bits); equivalente a aproximadamente 13,97 millones de bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de textos cortos: palabras y fragmentos de 3 y 4 letras) |
| Tipos de cuantizacion | 8 bits por peso en el binario distribuido (`scout-tiny.bin`); no se documentan otros formatos |
| Idiomas soportados | Ingles (`en`), con mejor cobertura en vocabulario de proyectos web, Python y Rust |
| Licencia | MIT |
| Formato de pesos | Binario personalizado `scout-tiny.bin` (3.970.624 bytes); inferencia con `scout_tiny.py` y numpy; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no emplea un transformer clasico. Tokeniza la entrada en palabras y en fragmentos de 3 y 4 letras para que un error tipografico solo afecte a una parte de la palabra, calcula un promedio ponderado de esas piezas y lo pasa por dos capas lineales pequenas que producen un vector de 256 dimensiones normalizado. El resultado se usa como similitud coseno entre textos (producto escalar de vectores de norma 1).

El entrenamiento tuvo dos etapas: (1) destilacion de Qwen3-Embedding-0.6B sobre 57.749 textos cortos para replicar sus similitudes; (2) ajuste especifico para emparejar peticiones de programacion (incluidas variantes con errores y medianamente escritas) con commits pasados que tocaron los mismos archivos. Los datos provienen de commits de 13 proyectos open source; se usaron titulos de commit, rutas de archivo y descripciones cortas generadas a partir de comentarios y nombres en el codigo. El autor indica que algunos proyectos usan licencias AGPL o no open source, por lo que los textos de entrenamiento no se publican. El codigo de entrenamiento esta en el repositorio de Scout. Ademas del modelo de embeddings se distribuye `scout-rank.json`, un segundo modelo de 14 KB que ordena los archivos encontrados y requiere las senales del motor de busqueda de Scout para funcionar.

## Capacidades

- Generacion de embeddings de texto corto: convierte una frase o peticion en 256 numeros normalizados para calcular similitud.
- Busqueda de codigo y emparejamiento historico: relaciona una peticion (por ejemplo, "fix the login page") con titulos de commit, rutas de archivo y descripciones relacionadas.
- Robustez ante errores tipograficos y texto parcial: el tokenizado en fragmentos de 3 y 4 letras permite reconocer palabras mal escritas o a medio escribir.
- Ejecucion en CPU sin GPU: inferencia en enfoque numpy, aproximadamente 0,1 ms por texto en un procesador de Mac.
- Inferencia con solo Python y numpy, sin dependencias de frameworks de deep learning.
- Modulo complementario de ranking de archivos (`scout-rank.json`) para ordenar las sugerencias de busqueda.
- No soporta generacion de texto, razonamiento, chat, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Busqueda de archivos en tiempo real en un IDE o editor: el modelo codifica la peticion en cada pulsacion (aprox. 0,1 ms en CPU) y recupera las rutas mas relacionadas del proyecto sin bloquear la interfaz ni requerir GPU.
- Arranque preemptivo de agentes de programacion: al conocer los archivos probables antes de que el usuario envie la instruccion, el agente puede empezar a cargar contexto mientras se sigue escribiendo, siguiendo la idea del Preemptive Prompter.
- Recuperacion de commits y cambios previos similares: dado un brief ("auth: redirect after sign-in"), localiza commits historicos que tocaron los mismos archivos y facilita entender patrones de cambios repetidos.
- Asistencia en revisiones de codice y PRs: ordena por relevancia los archivos afectados por un cambio descrito en lenguaje natural, reduciendo el tiempo de revision manual en repositorios grandes.
- Indexacion semantica ligera de historicos de repositorios en entornos con recursos limitados: el caracter binario de 4 MB y la ejecucion en CPU lo hacen viable en equipos de desarrollo modestos, portatiles y contenedores.
- Chats o asistentes de programacion con memoria de proyecto: usar sus embeddings para recordar qué decisiones o archivos fueron relevantes ante peticiones similares anteriores, sin desplegar un modelo de embeddings de gran tamano.
- Deteccion de duplicados o similitud entre issues y commits: emparejar descripciones de issues con cambios ya realizados para sugerir duplicados o soluciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes para este modelo. La model card incluye metricas de busqueda de archivos del sistema completo de Scout (busqueda por palabras, historial, este modelo y el ranker), evaluadas sobre 725 commits reales de cinco proyectos no vistos durante el entrenamiento (Actual, Bruno, Vaultwarden, NetBox y Wagtail). La pregunta evaluada es si un archivo modificado por el commit aparece entre las sugerencias:

| Escenario | Primera sugerencia | Top 3 | Top 10 |
|---|---|---|---|
| Peticion completa | 46% | 67% | 83% |
| Con errores tipograficos | no disponible | no disponible | 82% |
| Escrita a medias | no disponible | no disponible | 63% |

El autor precisa que la mayor parte de la mejora respecto a la primera version proviene del ranker, no del modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: 0 GB; el binario de pesos ocupa aproximadamente 4 MB y la inferencia corre en CPU con numpy.
- GPU recomendadas: no requiere GPU; funciona en cualquier procesador moderno. Utiliza aproximadamente 0,1 ms por texto en un procesador de Mac.
- Compatibilidad con GPU de consumo: no aplica, el modelo no esta disenado para aceleracion GPU.
- Opciones de despliegue: `scout_tiny.py` con Python y numpy; integracion en el proyecto Scout (repositorio de Jerry/Scout) como parte de la busqueda de archivos. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 0,1 ms por texto en CPU, lo que permite ejecutar el modelo en cada pulsacion de teclado; el throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scout-tiny | 3.970.624 numeros (8 bits) | No disponible (textos cortos) | 256 | MIT | Hugging Face y repositorio de Scout |
| Qwen3-Embedding-0.6B | 0,6 B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Eco Preemptive Prompter (`ecogpt/preemptive-prompter`) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

Frente a Qwen3-Embedding-0.6B, scout-tiny ocupa unas 150 veces menos espacio (4 MB frente a alrededor de 600 MB en fp16) y se ejecuta en CPU con numpy, pero esta limitado a textos cortos, al ingles y a tareas de busqueda de codigo; el propio autor recomienda Qwen3-Embedding para busqueda general. El Preemptive Prompter de Eco resuelve un problema distinto (iniciar la generacion antes de que el usuario envie el prompt) y no comparte codigo, datos ni pesos con scout-tiny.

## Limitaciones y advertencias

- No escribe ni comprende codigo y no es un modelo de chat: solo compara textos cortos.
- Cobertura linguistica limitada al ingles, y con mejor rendimiento en vocabulario de proyectos web, Python y Rust.
- Riesgo de similitud espuria en textos muy cortos o ambiguos por la dimension reducida (256) y el diseno ligero.
- El modelo no acelera por si mismo a un agente de programacion: en las pruebas del autor, dar al agente Opus los archivos correctos apenas ayudo; lo que aporta mejora es arrancar el agente antes, tarea de la aplicacion.
- `scout-rank.json` depende de las senales del motor de busqueda de Scout y es de poca utilidad fuera de ese codigo.
- Los textos de entrenamiento no se publican por proceder de proyectos con licencias AGPL o no open source, lo que limita la auditabilidad del dataset.
- Licencia MIT: permite uso comercial y modificacion, con la obligacion de incluir el aviso de copyright y la licencia.
- El repositorio no tiene descargas ni likes y el tamano del repo se muestra como 0,0 GB; el proyecto es muy reciente (creado en 2027) y sin validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jerohuggin/scout-tiny
- Repositorio Scout (fork de T3 Code): https://github.com/Jeronimo1567/scout-code
- Codigo fuente de Scout: https://github.com/Jeronimo1567/scout-code/tree/HEAD/scout/src
- Codigo de entrenamiento: https://github.com/Jeronimo1567/scout-code/tree/HEAD/scout/train
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Preemptive Prompter de Eco: https://huggingface.co/ecogpt/preemptive-prompter
