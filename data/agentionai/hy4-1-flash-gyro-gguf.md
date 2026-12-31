# agentionai/Hy4.1-flash-Gyro-GGUF

## Resumen

Hy4.1-flash-Gyro-GGUF es una cuantizacion de tipo GGUF del modelo multimodal Hy4.1-flash de Tencent Hy, publicada por AgentionAI. El modelo base es un MoE multimodal con unos 218.900 millones de parametros totales y aproximadamente 12.000 millones de parametros activos por token, orientado a tareas de razonamiento multimodal (image-text-to-text) y a conversacion con herramientas. Esta version aplica el formato propietario Gyro para comprimir los expertos enrutados a 2,125 bits por peso, reduciendo el fichero a 112,7 GB frente a los 160,7 GB de la variante AP-Q4_K_XL.

Su relevancia radica en que permite ejecutar un modelo de casi 220.000 millones de parametros en una maquina de 64 GB de RAM/VRAM, manteniendo una calidad declarada equivalente a una cuantizacion de 4 bits con un 7% menos de tokens de salida y un 10% mas de velocidad de decodificacion. El formato Gyro esta publicado con especificacion y decoders de referencia bajo Apache-2.0, lo que facilita su soporte externo.

La licencia del modelo es la Tencent Hy License v1.0, con restricciones comerciales relevantes para proveedores de servicios gestionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados); arquitectura concreta: no disponible |
| Parametros totales | 218.938.353.741 (~218,9 mil millones) |
| Parametros activos | ~12 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Gyro-M: expertos enrutados en TQ2_T (2,125 bits por peso); resto de tensores en tipos estandar de llama.cpp (equivalentes a AP-Q4_K_XL); proyector de vision F16 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (etiquetada como "other" / tencent-hy-license) |
| Formato de pesos | GGUF (Hy4.1-flash-Gyro-M-TQ2_0.gguf, 112,7 GB) + mmproj-Hy4.1-flash-F16.gguf (0,97 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent Hy. El repositorio solo documenta la distribucion de parametros (unos 218,9 mil millones totales y alrededor de 12 mil millones activos por token), el pipeline image-text-to-text y la existencia de una tabla n-gram denominada Engram que permanece fuera de la GPU y puede leerse desde disco. No se dispone de informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion.

La innovacion destacable de esta version es el formato tensor Gyro (tipo TQ2_T) utilizado para los expertos enrutados, descrito en el repositorio agention-gyro bajo Apache-2.0, con especificacion y decoders de referencia. Los expertos enrutados se almacenan a 2,125 bits por peso; el resto del modelo conserva los tipos estandar de llama.cpp. El archivo se describe como orientado a maquinas con 64 GB de memoria, ya que aproximadamente 46 GB de pesos se cargan en GPU y la tabla n-gram permanece accesible desde disco.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado: image-text-to-text).
- Razonamiento multimodal con entrada de imagenes, mediante el proyector de vision mmproj-Hy4.1-flash-F16.gguf. El autor indica que el modelo puede razonar a cierta longitud antes de responder a partir de imagenes, por lo que recomienda no fijar un limite bajo de tokens de salida en peticiones de imagen.
- Soporte de tool calls / function calling; el autor lo verifica explicitamente en sus pruebas ("chat, tool calls e image input").
- Uso como agente de codigo: se reporta una prueba de agente de programacion con 152 tareas y 137 aprobadas (media de 2 ejecuciones).
- Lectura de texto en imagen: en la prueba mencionada se describe correctamente una imagen de 1600×1000 y se lee todo el texto en pantalla.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Agente de programacion local: el modelo ha superado 137 de 152 tareas de un test de agente de codigo manteniendo el rendimiento de la variante AP-Q4_K_XL, por lo que es adecuado para automatizacion de cambios de codigo en repositorios con tool calling sobre una maquina de 64 GB.
- Analisis de documentos con imagen y OCR: la capacidad de describir imagenes de 1600×1000 leyendo todo el texto en pantalla lo hace viable para extraccion y revision de facturas, capturas o escaneos dentro de un pipeline conversacional.
- Asistentes internos de consulta sobre codigo y documentacion: con contexto de conversacion y tool calls, encaja en despliegues internos donde la licencia exime de requisitos adicionales al uso interno.
- Prototipado de agentes multi-paso con entrada visual: al poder razonar a partir de imagenes antes de responder, sirve para agentes que deben interpretar pantallas, diagramas o tablas antes de ejecutar acciones via funciones.
- Evaluacion comparativa de cuantizaciones: el repositorio aporta mediciones frente a AP-Q4_K_XL, por lo que es util como referencia para un equipo que deba decidir entre 2,125 bits en expertos y una cuantizacion de 4 bits de los mismos pesos.
- Inferencia en servidor de un solo nodo con llama.cpp: al mantener 46 GB de pesos en GPU y poder leer la tabla n-gram desde disco, encaja en despliegues donde la VRAM es limitada pero el almacenamiento y la RAM son amplios.

## Benchmarks y rendimiento

El repositorio no publica benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.). Solo se ofrecen comparativa internas frente a la cuantizacion AP-Q4_K_XL del mismo modelo base:

| Metrica | Gyro-M |
|---|---|
| Tamano del fichero | 112,7 GB (frente a 160,7 GB de AP-Q4_K_XL fast; ~30% menor) |
| Test de agente de codigo (152 tareas) | 137 aprobadas, media de 2 ejecuciones (igual que AP-Q4_K_XL) |
| Tokens de salida en ese test | ~7% menos que AP-Q4_K_XL |
| Velocidad de decodificacion | ~10% mas rapida que AP-Q4_K_XL fast |
| Pruebas funcionales | chat, tool calls e imagen 1600×1000 verificados |

Las mediciones de velocidad fueron realizadas en una sola maquina, con los mismos ajustes en ambos ficheros y una build propia de llama.cpp del autor. No se indican GPU, longitud de contexto efectiva ni el framework de evaluacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 46 GB de pesos del modelo en GPU; el fichero completo ocupa 112,7 GB y la tabla n-gram (Engram) puede leerse desde disco, por lo que el autor apunta a maquinas con 64 GB de memoria total.
- Proyector de vision: 0,97 GB adicionales (F16) cuando se usan imagenes.
- GPU recomendadas: no disponibles en la model card. Por volumen de pesos, una GPU de 48 GB (A6000, L40S, A40) cubre los pesos GPU; configuraciones de 64 GB (H100 NVL, MI250X o nodo multi-GPU con offload) dan margen para KV cache y la tabla de disco.
- Cabe en GPU de consumo: no disponible. Con GPU consumer de 24 GB o 32 GB seria necesaria una carga parcial con offload a CPU, no medida ni reportada por el autor.
- Opciones de despliegue: llama.cpp (requiere soporte del tipo tensor TQ2_T / Gyro, disponible como especificacion y decoders de referencia en el repositorio agention-gyro); vLLM, Ollama y TGI: no se confirma compatibilidad.
- Latencia y throughput: no se publican valores absolutos. Se indica que la decodificacion es aproximadamente un 10% mas rapida que AP-Q4_K_XL fast en la misma maquina, con ajustes identicos y build propia de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia |
|---|---|---|---|---|---|
| Hy4.1-flash-Gyro-GGUF (esta version) | ~218,9B totales, ~12B activos | no disponible | GGUF (Gyro TQ2_T + estandar) | 112,7 GB | Tencent Hy License v1.0 |
| Hy4.1-flash-AP-Q4_K_XL (mismo modelo base, AP-GGUF) | ~218,9B totales, ~12B activos | no disponible | GGUF cuantizacion 4 bits | 160,7 GB (fast) | Tencent Hy License v1.0 |
| tencent/Hy4.1-flash (pesos originales) | ~218,9B totales, ~12B activos | no disponible | no disponible | no disponible | Tencent Hy License v1.0 |
| Otros MoE multilingues/multimodales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia: Tencent Hy License v1.0 con clausula de escala (seccion 10). Si se opera como Model-as-a-Service, se requiere licencia escrita adicional de Tencent al superar 50 millones de dolares de ingresos en cualquier periodo de 12 meses, o antes de usar el modelo en un producto con mas de 100 millones de usuarios activos mensuales. El uso exclusivamente interno esta exento. Los ficheros GGUF son versiones modificadas de los pesos originales y les aplica la misma licencia.
- Cuantizacion agresiva: los expertos enrutados estan a 2,125 bits por peso; aunque el autor reporta calidad equivalente a una cuantizacion de 4 bits en su test de agente de codigo, no hay evaluaciones independientes por tarea (razonamiento, matematicas, vision, idiomas).
- Formato no estandar: la lectura de los tensores TQ2_T exige una build de llama.cpp con soporte Gyro; no se ha confirmado compatibilidad con vLLM, TGI u Ollama.
- Memoria: el modelo no cabe en GPU de consumo sin offload; la tabla n-gram se lee desde disco, lo que introduce dependencia de I/O de almacenamiento.
- Vision: el autor recomienda no fijar un limite bajo de tokens de salida en peticiones con imagen, porque el modelo razona extensamente antes de responder; esto incrementa coste y latencia.
- Idiomas, contexto, sesgos y riesgo de alucinacion: no se documenta informacion especifica; al ser una cuantizacion de un modelo base, hereda los sesgos y errores del modelo original.
- Cifras de rendimiento: todas las mediciones proceden del propio autor, en una unica maquina y con una build propia; no hay replicacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Hy4.1-flash-Gyro-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio de cuantizacion AP-Q4_K_XL del mismo modelo: https://huggingface.co/agentionai/Hy4.1-flash-AP-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/agentionai
- Perfil de Tencent Hy en Hugging Face: https://huggingface.co/tencent
- Especificacion y decoders de referencia del formato Gyro (Apache-2.0): https://gitlab.com/agentionai-group/agention-gyro
