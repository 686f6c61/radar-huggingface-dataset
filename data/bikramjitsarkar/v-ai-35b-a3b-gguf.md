# bikramjitsarkar/V-AI-35B-A3B-GGUF

## Resumen

V-AI-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo V-AI-35B-A3B, un modelo multimodal de tipo mixture-of-experts (MoE) orientado a programacion, uso de herramientas y razonamiento en local, creado por Vikramjit Sarkar (usuario `bikramjitsarkar`). El modelo esta pensado para ejecutarse en el propio ordenador del usuario sin depender de servicios en la nube, y la model card lo presenta como un asistente de codigo que puede leer imagenes, escribir codigo, construir aplicaciones y consumir herramientas mediante function calling.

El repositorio ofrece dos niveles de cuantizacion principales: un Q4_K_M de 32,7 GB en un unico archivo y un Q8_0 de 60 GB repartido en dos partes, ademas de un proyector multimodal separado (0,9 GB) para habilitar la vision y un modulo opcional Vikram-MTP para acelerar la decodificacion. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, tamano coherente con el nombre comercial de 35B si se entiende en terminos de parametros activos aproximados, si bien la model card no detalla la arquitectura interna.

Su relevancia actual radica en que propone un flujo de trabajo completamente local para tareas de agente y codigo con una ventana declarada de 1 millon de tokens, bajo licencia Apache 2.0, y con soporte directo en llama.cpp (build b13043 o superior). El modelo se presenta como ajuste del modelo base del mismo autor, entrenado con una coleccion reducida de 474 ejemplos propios de codigo, correccion de errores y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) derivada de la familia Qwen4; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; la nomenclatura comercial indica 35B |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | 1.000.000 de tokens segun la model card; no verificado en benchmarks |
| Tipos de cuantizacion | Q4_K_M (4 bits, 32,7 GB) y Q8_0 (8 bits, 60 GB en dos partes); proyector multimodal F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo `mmproj` separado para vision |

## Arquitectura y entrenamiento

La model card identifica el modelo como una variante MoE basada en Qwen4 (`qwen4-35b-a3b` en las etiquetas) y cuantizada con llama.cpp empleando una matriz de importancia (`imatrix`) para las cuantizaciones de 4 y 8 bits. Se publica un proyector multimodal independiente en F16 de 0,9 GB que habilita la entrada de imagenes (pipeline `image-text-to-text`) y un modulo Vikram-MTP de 1 GB que actua como cabecera de prediccion multi-token para acelerar la generacion. No se detallan en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion ni el numero de expertos.

El entrenamiento se describe como propio del autor sobre 474 ejemplos de codigo, correccion de errores y uso de herramientas, generados y verificados en su equipo. Como unica evidencia cuantitativa de dicho ajuste, la model card reporta que en una prueba interna el modelo resolvio 127 de 160 tareas de codigo frente a 122 del modelo base, con un tiempo total de 31 minutos frente a 36. El repo incluye referencias a niveles de razonamiento configurables (`reasoning_effort` en valores `low` y `high`) gestionados mediante el chat template, aunque no se describe si el ajuste empleo RLHF, DPO u otra tecnica de alineamiento.

## Capacidades

- Generacion de codigo y desarrollo de aplicaciones, webs y juegos segun la model card.
- Correccion de errores (bug fixing) y trabajo iterativo sobre bases de codigo.
- Razonamiento configurable con niveles de esfuerzo (`low` y `high`) mediante parametros del chat template.
- Uso de herramientas y function calling, con compatibilidad de API OpenAI (`/v1`) en llama-server, apto para agentes de codigo.
- Capacidad multimodal de vision: lectura de imagenes mediante el archivo `mmproj` separado, compatible con las cuantizaciones de 4 y 8 bits.
- Modo sin razonamiento explicito para respuestas rapidas.
- Decodificacion especulativa acelerada mediante el modulo opcional Vikram-MTP.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en editores y agentes de codigo mediante la API compatible con OpenAI en `http://localhost:8080/v1`, de modo que el codigo del usuario no sale de su maquina y no se requiere cuenta ni suscripcion.
- Correccion automatica de errores en pipelines de desarrollo: dado su ajuste especifico en bug fixing y su ventana declarada de 1 millon de tokens, puede recibir el contenido de varios archivos y localizar el defecto sin recortar el contexto.
- Agentes con tool calling: el soporte de function calling y la compatibilidad de API permiten conectar el modelo a scripts, frameworks de agentes o herramientas CLI en flujos de varios pasos.
- Generacion de prototipos de aplicaciones y webs: la model card indica que V Studio emplea el modelo para construir apps, webs y juegos, por lo que encaja en entornos de prototipado rapido sin conexion.
- Analisis de capturas de pantalla y diagramas: con el proyector multimodal `mmproj` cargado, puede describir o interpretar imagenes junto a la conversacion, util para revisar interfaces, mensajes de error en pantalla o esquemas.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M (32,7 GB) permiten ejecutar el modelo en maquinas con 32-48 GB de memoria de GPU, o en configuraciones hibridas CPU+GPU mediante llama.cpp, para entornos sin acceso a la nube por motivos de privacidad.
- Experimentacion academica o de investigacion local: el formato GGUF y la licencia Apache 2.0 facilitan la reproduccion de pruebas y la comparacion con otros modelos en el mismo servidor llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta una evaluacion interna propia descrita en el texto del autor:

| Metrica | V-AI-35B-A3B | Modelo base |
|---|---|---|
| Tareas de codigo resueltas | 127 de 160 | 122 de 160 |
| Tiempo total de la prueba | 31 minutos | 36 minutos |

Los datos corresponden a una prueba no documentada en metodologia, sin especificacion de hardware ni de conjunto de tareas, por lo que deben tomarse como indicativos y no comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM orientativa para el Q4_K_M (32,7 GB de pesos): al menos ~36-40 GB de memoria total entre GPU y RAM para una carga completa; con el proyector de vision anadir ~1 GB.
- VRAM orientativa para el Q8_0 (60 GB en dos archivos): requiere ~64 GB o mas entre GPU y RAM, inviable en una unica GPU consumer salvo configuraciones con memoria unificada o descarga a CPU.
- GPU recomendadas: GPUs de datacenter (A100 80 GB, H100) pueden alojar el Q8_0 o el Q4_K_M completos; para Q4_K_M son razonables GPUs consumer de 24-32 GB (por ejemplo, RTX 4090 con descarga parcial a RAM) y especialmente GPUs de 48 GB o sistemas Apple Silicon con memoria unificada amplia, si bien la model card no detalla modelos concretos probados.
- Ejecucion en hardware modesto: la familia ofrece variantes aparte, V AI Lite (17,9 GB, 2 bits) y V AI Mini (15,0 GB, 2 bits), pensadas para equipos con menos memoria.
- Opciones de despliegue: llama.cpp (build b13043 o superior) mediante `llama-server -m V-AI-35B-A3B-v2-Q4_K_M.gguf --jinja --port 8080`; la aplicacion V Studio (Mac y Windows) automatiza la ejecucion; existe una version comunitaria en formato NVFP4 para el motor Basalt.
- Latencia y throughput: no disponibles de forma publicada; la model card solo indica que el modulo Vikram-MTP acelera ligeramente la generacion y que un archivo de 4 bits es mas rapido que el de 8 bits.
- Nota de memoria: el repositorio completo ocupa 93,5 GB, pero solo es necesario descargar uno de los archivos de pesos principales.

## Comparativa con modelos similares

No hay comparativas oficiales con modelos de la misma categoria en la informacion disponible. A partir de las etiquetas del repositorio (base Qwen4 35B-A3B) y de la familia Qwen, se puede ofrecer el siguiente nivel minimo de comparacion, con datos unicamente disponibles para este modelo:

| Modelo | Parametros totales | Contexto | Licencia | Estado |
|---|---|---|---|---|
| V-AI-35B-A3B-GGUF | 56.376.690.560 (metadatos Hub) | 1.000.000 declarados | Apache 2.0 | Publicado en Hugging Face |
| Modelo base V-AI-35B-A3B | No disponible | No disponible | No disponible | Base del proceso de cuantizacion y ajuste |
| Variantes comunitarias y derivadas (V AI Lite, V AI Mini, V AI Basalt NVFP4) | No disponible | No disponible | No disponible | Referenciadas en la model card |
| Otros modelos Qwen4 35B-A3B | No disponible | No disponible | No disponible | Solo sugeridos por las etiquetas `qwen4` y `qwen4-35b-a3b` |

## Limitaciones y advertencias

- El conjunto de ajuste es muy pequeno (474 ejemplos), lo que limita la generalizacion de las mejoras frente al base y aumenta el riesgo de sobreajuste a los tipos de tarea probados.
- La evaluacion reportada (127/160 frente a 122/160) es una prueba interna del autor sin metodologia publicada ni hardware especificado; no constituye evidencia reproducible.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- La ventana de 1 millon de tokens procede de la model card y no se acompana de mediciones de degradacion por longitud; conviene validarla antes de uso en produccion.
- Riesgo de alucinacion en tareas de codigo y tool calling no evaluado publicamente; recomiendan revisar el codigo generado antes de ejecutarlo.
- Sesgos desconocidos: no hay informacion sobre composicion del dataset de preentrenamiento ni sobre mitigaciones de sesgo; los datos de ajuste son del propio autor.
- Requiere una discriminacion cuidadosa entre el archivo de pesos y el proyector de vision; sin el `mmproj` no hay vision.
- Guardar ambos archivos del Q8_0 en la misma carpeta y usar el nombre de la parte 1, segun la model card; no usar ambos archivos de pesos simultaneamente.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no detalla obligaciones adicionales y conviene conservar el aviso de licencia en redistribuciones.
- Existen muchas variantes asociadas (Lite, Mini, MTP, Basalt) con configuraciones y tamaños distintos; no confundir sus requisitos de hardware con los del Q4_K_M/Q8_0 principales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- Modelo base: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- Descarga directa Q4_K_M (32,7 GB): https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/resolve/main/V-AI-35B-A3B-v2-Q4_K_M.gguf?download=true
- Descarga Q8_0, parte 1: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/resolve/main/V-AI-35B-A3B-v2-Q8_0-00001-of-00002.gguf?download=true
- Descarga Q8_0, parte 2: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/resolve/main/V-AI-35B-A3B-v2-Q8_0-00002-of-00002.gguf?download=true
- Proyector de vision (0,9 GB): https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/resolve/main/mmproj-V-AI-35B-A3B-v2-F16.gguf?download=true
- Modulo Vikram-MTP (1 GB): https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Variante V AI Lite (2 bits): https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF
- Variante V AI Mini (2 bits): https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF
- Version comunitaria para Basalt (NVFP4): https://huggingface.co/GoofyFarmer/V-AI-35B-A3B-Basalt-NVFP4
- Aplicacion V Studio: https://myvstudio.xyz
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Foro de comunidad (discussions): https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/discussions
- Canal de YouTube del autor: https://www.youtube.com/@IamVikramjit
- Discord: https://discord.gg/C2HHMeweh9
