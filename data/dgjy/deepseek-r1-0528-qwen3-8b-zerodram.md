# dgjy/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM

## Resumen

DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM es una recuantizacion del modelo de razonamiento deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, publicada por el usuario dgjy para el runtime ZeroDRAM. Se trata de un transformer de 8.000 millones de parametros, derivado de la familia Qwen3, especializado en cadena de razonamiento previa a la respuesta (matematicas, logica y codigo) y con soporte de conversacion multilingue en ingles y chino.

El unico valor diferencial es la compresion: los pesos originales de 16,4 GB se reducen a un unico archivo de 3,6 GB (un 78 % menos), pensado para ejecutarse con un limite de memoria de unos 4 GB en equipos sin GPU dedicada. Segun el autor, la divergencia frente a las probabilidades del modelo original es de 0,096 y la precision en una evaluacion de 979 preguntas de MMLU sube del 68,9 % al 69,2 %.

Su relevancia practica es acotada: demuestra que un modelo de razonamiento de 8B puede caber en el perfil de memoria de un portatil convencional, pero el formato es propietario del runtime ZeroDRAM (version 2.1 o superior) y no es compatible con llama.cpp, Transformers ni ningun otro motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (base: DeepSeek-R1-0528-Qwen3-8B) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario ZeroDRAM (archivo .zdram, 3,6 GB); no disponible el detalle de esquema de cuantizacion |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Propietario ZeroDRAM (.zdram); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo es una recuantizacion, no un reentrenamiento, del checkpoint deepseek-ai/DeepSeek-R1-0528-Qwen3-8B. Segun la model card, el compresor de ZeroDRAM redondea y reajusta los pesos originales para reducirlos de 16,4 GB a 3,6 GB; el resultado son pesos distintos de los originales y respuestas que difieren de las del modelo de referencia. No se publica informacion sobre la arquitectura interna concreta del transformer base, el numero de capas, la dimension oculta ni los datos de entrenamiento del modelo original (tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible.

La innovacion tecnica reside en el esquema de compresion y en el runtime ZeroDRAM, que carga el archivo completo en memoria y ejecuta el modelo con un tope de memoria configurable (`--memory`, en MB). El limite de memoria afecta a la velocidad, no a la respuesta generada. El propio autor advierte de que cada token requiere todos los pesos del modelo, por lo que con menos memoria el rendimiento cae hasta aproximarse a la velocidad de lectura del disco. El modelo conserva el comportamiento de razonamiento de la serie R1: genera etiquetas think antes de la respuesta final.

## Capacidades

- Generacion de texto en ingles y chino con modo de razonamiento explicito (etiquetas think) previo a la respuesta.
- Razonamiento matematico y logico, segun la model card centrada en "matematicas, logica y codigo".
- Generacion de codigo (capacidad heredada del modelo base Qwen3-8B; sin evaluacion especifica publicada para este archivo).
- Modo conversacional multiturno (`zerodram chat`).
- Servidor con interfaz compatible con OpenAI (`zerodram serve`), lo que permite integrarlo en aplicaciones que ya hablan la API de OpenAI.
- Ejecucion en CPU sin tarjeta grafica, con opcion de aceleracion por GPU mediante la flag `--gpu` (medicion disponible para NVIDIA A100 77).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes de razonamiento en portatiles sin GPU: el modelo cabe en un archivo de 3,6 GB y opera con un limite de memoria de 4000 MB, por lo que permite resolver problemas de matematicas y logica en equipos de sobremesa con 8 GB de RAM.
- Servidor local compatible con OpenAI: `zerodram serve deepseek-r1-8b` expone una API estilo OpenAI para integrar el modelo en prototipos y herramientas internas sin necesidad de infraestructura cloud.
- Analisis de codigo y generacion de scripts: al tratarse de un derivado de Qwen3-8B con razonamiento previo, se usa para explicar fragmentos de codigo, proponer correcciones o generar funciones pequenas en entornos de desarrollo aislados.
- Tutoria y resolucion de problemas paso a paso: la cadena de razonamiento explicita permite depurar la traza de pensamiento del modelo en contextos educativos y tareas de verificacion de respuestas.
- Evaluacion y benchmarking de esquemas de compresion: el propio autor publica divergencia frente al original (0,096) y precision en 979 preguntas de MMLU (69,2 %), por lo que el archivo sirve como referencia para estudios de compresion de modelos.
- Despliegue en entornos con almacenamiento limitado: el archivo unico de 3,6 GB simplifica la distribucion y el versionado en maquinas con poco espacio en disco.
- Aplicaciones multilingues en ingles y chino: conversacion y redaccion en ambos idiomas, con soporte de contexto conversacional multiturno.

## Benchmarks y rendimiento

| Modelo | Tamano del archivo | Divergencia frente al original | MMLU (979 preguntas) |
|---|---|---|---|
| Original (DeepSeek-R1-0528-Qwen3-8B) | 16,4 GB | 0 | 68,9 % |
| Este archivo (ZeroDRAM) | 3,6 GB | 0,096 | 69,2 % |

La divergencia mide la distancia entre las probabilidades predichas y las del original (0 = iguales), evaluada sobre textos no utilizados para construir el archivo. La evaluacion de MMLU se realiza sobre 979 preguntas. El autor remite a `docs/results.md` del repositorio de ZeroDRAM para comparativas con archivos de llama.cpp.

Rendimiento de inferencia publicado: 8,7 tokens por segundo con 8 hilos de un Intel Xeon a 2,2 GHz y 8,7 tokens por segundo en una NVIDIA A100 77 (segun la redaccion de la model card; el detalle de la medicion con GPU no esta completo en la informacion disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el modelo se ejecuta en memoria del sistema con un limite de unos 4 GB (`--memory 4000`). Tamano del archivo: 3,6 GB.
- GPU recomendadas: NVIDIA A100 77 (medicion realizada por el autor con la opcion `--gpu`); no se dispone de datos para otros aceleradores grafcos.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: exclusivamente el runtime ZeroDRAM (version 2.1 o superior), disponible como aplicacion de escritorio para macOS, Windows 10/11 y Linux (x86-64 y arm64), y como CLI (`zerodram get`, `zerodram chat`, `zerodram serve`). No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput estimados: 8,7 tokens por segundo en CPU Xeon de 2,2 GHz con 8 hilos; 8,7 tokens por segundo en A100 77. Con menos de ~4 GB de memoria asignada, la velocidad se degrada a la tasa de lectura del archivo en disco por token.
- Alternativa recomendada por el autor para entornos con poca memoria: Qwen3-30B-A3B-Instruct-2507-ZeroDRAM, de mayor tamano pero MoE y, por tanto, con menor consumo de memoria por token.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM (este) | 8B | 3,6 GB | no disponible | MMLU 69,2 % (979 preguntas), divergencia 0,096 | MIT | Solo runtime ZeroDRAM |
| DeepSeek-R1-0528-Qwen3-8B (original) | 8B | 16,4 GB | no disponible | MMLU 68,9 % (979 preguntas) | MIT | Transformers, llama.cpp, otros |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B (MoE) | no disponible | no disponible | no disponible | no disponible | Solo runtime ZeroDRAM |

El archivo original es el unico comparable directo con datos publicados, ya que este es una recuantizacion suya. La alternativa MoE de ZeroDRAM aparece mencionada por el autor para entornos con memoria limitada, pero los datos de tamano, contexto, rendimiento y licencia no figuran en la informacion disponible.

## Limitaciones y advertencias

- No son los pesos originales: el compresor de ZeroDRAM redondea y reajusta los pesos, por lo que las respuestas difieren del modelo de referencia; la divergencia medida es de 0,096.
- Formato propietario: el archivo .zdram solo funciona con ZeroDRAM 2.1 o superior. No puede cargarse con llama.cpp, Ollama, vLLM, TGI ni Transformers.
- Canonico de verificacion: el autor publica el SHA-256 del archivo (f2c8c8bd3c252c825748277a096ecea5cd23249caa865046acd874cd7ae8ac50) y conviene verificarlo tras la descarga.
- No esta hecho ni revisado por DeepSeek: se trata de una publicacion de terceros (usuario dgjy) y no cuenta con validacion del laboratorio original.
- Rendimiento degradado con memoria escasa: cada token necesita todos los pesos del modelo, por lo que en maquinas con menos de ~4 GB disponibles la generacion se ralentiza hasta la velocidad de lectura del disco.
- Idiomas limitados: solo ingles y chino; no hay evaluacion publicada en castellano.
- Sin datos sobre longitud de contexto, sesgos, tasa de alucinacion o comportamiento en tool calling, ya que la model card no los documenta.
- Popularidad practicamente nula: 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia externa de uso en produccion.
- Licencia MIT heredada del modelo base, permisiva para uso comercial, pero condicionada a que el usuario disponga del runtime ZeroDRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgjy/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Resultados y mediciones: https://github.com/zerodram/zerodram/blob/main/docs/results.md#large-models
- Descarga macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Descarga Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Descarga Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Descarga Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
- Alternativa MoE: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
