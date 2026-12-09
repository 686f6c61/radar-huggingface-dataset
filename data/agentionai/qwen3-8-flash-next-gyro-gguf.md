# agentionai/Qwen3.8-Flash-Next-Gyro-GGUF

## Resumen

Qwen3.8-Flash-Next Gyro es una familia de cuantizaciones experimentales del modelo base Qwen/Qwen3.8-Flash-Next, un transformer de tipo mezcla de expertos (MoE) con 125.743.653.760 parametros totales, publicado por el colectivo agentionai. El objetivo declarado es permitir ejecutar un modelo de 126B en una sola GPU de consumo: la variante Gyro-S ocupa 27,64 GiB y esta pensada para tarjetas de 32 GB como la RTX 5090 o la R9700, mientras que Gyro-M (34,98 GiB) apunta a 48 GB y Gyro-L (50,21 GiB) a equipos con 64 GB de memoria unificada como Strix Halo.

La particularidad tecnica es el uso de un formato propio de cuantizacion denominado Agention Precision Rotor (APR), que almacena los expertos enrutados en una base rotada y emplea tipos trellis (TQK6/TQK7, TQ2_T, TQP5-7) en lugar de los tipos GGUF convencionales; las etiquetas TQ1_0, TQ2_0 y TQ3_0 de los nombres solo indican la clase de tamano en el Hub. Ademas, el modelo conserva una tabla de n-gramas en disco para decodificacion especulativa, lo que permite mantener el peso de las matrices en VRAM sin renunciar al mecanismo de aceleracion.

El interes actual del modelo es doble: por un lado, demuestra que un MoE de 126B con hasta 128k de contexto puede caber en hardware de gama alta de consumo; por otro, la variante Signal 2 incorpora un ajuste especifico para agentes de programacion que reduce un 27% los tokens de salida en tareas de coding agent. La contrapartida es que los ficheros no cargan en llama.cpp upstream y requieren runtimes modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 125.743.653.760 (126B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128k tokens |
| Tipos de cuantizacion | TQ1_0 (Gyro-S, 27,64 GiB), TQ2_0 (Gyro-M, 34,98 GiB), TQ3_0 (Gyro-L, 50,21 GiB); expertos en tipos trellis TQK6/TQK7, TQ2_T y TQP5-7; variantes -noPLE sin tabla de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (con rotor APR propietario) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos de 126B parametros totales, del que no se detalla el numero de parametros activos por token ni la composicion del dataset de entrenamiento en la informacion disponible. El contexto maximo declarado es de 128k tokens. La model card menciona un draft MTP (multi-token prediction) que se descarga junto al fichero principal y que el runtime agentionai/llama.cpp puede ejecutar para decodificacion especulativa.

La innovacion principal de esta publicacion no esta en el entrenamiento sino en la compresion: los expertos enrutados se almacenan en una base rotada mediante el codigo Agention Precision Rotor (APR), y la tabla de n-gramas usada para decodificacion especulativa se mantiene en disco en lugar de en VRAM. Esto explica que un modelo de 126B quepa en 27,64 GiB. Las versiones Gyro-S v3 y Gyro-M v2 se publicaron bajo los mismos nombres de fichero que sus predecesoras, con identico tamano, tipos de tensor y layout, de modo que sustituyen a v1 y v2 sin cambios de infraestructura; las revisiones anteriores siguen accesibles (v2 como `fb134ad6`, v1 como `bdd06693`, Gyro-M v1 como `cd23c647`). No se especifican en la informacion disponible detalles sobre RLHF, DPO ni el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado image-text-to-text (entrada de imagen y texto).
- Razonamiento y resolucion de tareas de agente multi-paso, con soporte para cadenas de llamadas a herramientas.
- Programacion y tareas de coding agent: la variante Signal 2 esta ajustada sobre trabajo agentico real y supera la puerta de evaluacion del autor con un 27% menos de tokens de salida.
- Contexto largo de hasta 128k tokens, adecuado para repositorios, documentos extensos y sesiones de agente prolongadas.
- Decodificacion especulativa mediante draft MTP y tabla de n-gramas en disco.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card no detalla etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Agentes de programacion en local: con Signal 2 o Gyro-Coder, el modelo puede ejecutar bucles de edicion de codigo, ejecucion de tests y correccion sobre un unico equipo con RTX 5090, reduciendo coste frente a APIs y manteniendo el codigo en la maquina.
- Asistente de revision de repositorios: los 128k tokens de contexto permiten cargar varios ficheros y el historial de cambios para revisiones de codigo coherentes en una sola pasada.
- Despliegue en estaciones de trabajo con memoria unificada: en equipos Strix Halo con 64 GB se puede servir Gyro-L (50,21 GiB) para tareas de razonamiento y generacion de documentacion tecnica sin GPU dedicada.
- Automatizacion de atencion al cliente: conversaciones multi-turno con contexto largo y tool calling para consultar pedidos, estado de cuenta o bases de conocimiento internas.
- Procesamiento de documentacion con imagen: al declarar pipeline image-text-to-text, puede extraer y resumir informacion de capturas, diagramas y documentos escaneados junto con texto.
- Prototipado de investigacion en cuantizacion: el formato APR y las variantes -noPLE sirven para experimentar con compresion extrema de MoE y medir el impacto en KLD y en tareas de agente.
- Inferencia por lotes en una sola GPU: con 221 tok/s en RTX 5090 (medido en v1 con salida JSON) se pueden procesar volumenes moderados de peticiones sin clúster.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a su propia puerta de evaluacion de coding agent (152 tareas) y a metricas de velocidad y divergencia, no a benchmarks academicos estandar.

| Metrica | Gyro-S v3 | Gyro-S v2 | Gyro-S v1 | ISTA IQ2_XS |
|---|---|---|---|---|
| Tareas de coding agent superadas (de 152) | 141 | 134 | 135 | 133 |
| Tokens de salida | 10% menos que v2 | referencia | no disponible | no disponible |

| Metrica | Gyro-M v2 | ISTA IQ3_XXS |
|---|---|---|
| Memoria GPU | 20% menos | referencia |
| Divergencia KLD | 0,249 | 0,311 |

| Metrica de velocidad | Valor |
|---|---|
| Throughput en RTX 5090 con Strata (Gyro-S, salida JSON) | 221 tok/s |
| Throughput en prosa | 140 tok/s |
| Throughput en codigo | 209 tok/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible. Las cifras de velocidad se midieron sobre Gyro-S v1; v3 mantiene el mismo tamano y tipos de tensor.

## Requisitos de hardware

- VRAM para Gyro-S: 27,64 GiB de pesos en GPU; encaja en tarjetas de 32 GB (RTX 5090, R9700) y en equipos con 32 GB de memoria unificada.
- VRAM para Gyro-M: 34,98 GiB; requiere 48 GB en una tarjeta o 2x24 GB, o 64 GB de memoria unificada.
- VRAM para Gyro-L: 50,21 GiB; orientado a 64 GB de memoria unificada (Strix Halo).
- Gyro-Coder: 19,92 GiB, para tarjetas de 24 GB en tareas de codigo.
- Tarjetas de 16-24 GB: Gyro-S con la cache de expertos de Strata.
- La tabla de n-gramas permanece en disco, por lo que no consume VRAM; existe una descarga -noPLE mas pequena sin dicha tabla.
- Runtimes compatibles: Strata 0.2.0 o superior (NVIDIA y AMD RX 7000/RX 9000/R9700), halo-box/strix-llama.cpp master (CPU, Vulkan y HIP para Strix Halo) y agentionai/llama.cpp (CPU, Vulkan y CUDA, con soporte del draft MTP).
- llama.cpp upstream no puede cargar estos ficheros todavia.
- Throughput de referencia: 221 tok/s en RTX 5090 con Strata y salida JSON (medido en v1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Gyro (esta ficha) | 126B MoE | 128k | 27,64 GiB (Gyro-S) | qwen-community-1.0 | GGUF en Hugging Face, runtimes modificados |
| ISTA IQ2_XS (cuantizacion alternativa del mismo base) | 126B MoE | no disponible | no disponible | no disponible | GGUF |
| ISTA IQ3_XXS (cuantizacion alternativa del mismo base) | 126B MoE | no disponible | superior a Gyro-M en un 20% | no disponible | GGUF |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 126B MoE | 128k | no disponible | qwen-community-1.0 | safetensors en Hugging Face |

La comparacion se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion disponible no incluye modelos de otros desarrolladores con los que contrastar. Frente a ISTA IQ2_XS, Gyro-S v3 supera 141 tareas frente a 133; frente a ISTA IQ3_XXS, Gyro-M v2 usa un 20% menos de memoria y presenta un KLD de 0,249 frente a 0,311.

## Limitaciones y advertencias

- Los ficheros no cargan en llama.cpp upstream; es obligatorio usar Strata, halo-box/strix-llama.cpp o agentionai/llama.cpp, lo que limita la portabilidad y complica el despliegue en produccion.
- El formato APR y los tipos trellis son propietarios y no estandar; la interoperabilidad con otras herramientas GGUF no esta garantizada.
- La licencia qwen-community-1.0 impone condiciones adicionales al uso comercial que deben revisarse antes de desplegar el modelo en un producto.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni cobertura idiomatica, por lo que la evaluacion en dominios sensibles requiere pruebas propias.
- Las cifras de calidad proceden de la puerta de evaluacion interna del autor (152 tareas de coding agent) y no de benchmarks academicos independientes; pueden no ser representativas de otros dominios.
- La decodificacion especulativa depende de una tabla de n-gramas en disco y de un draft MTP, lo que anade complejidad operativa y requisitos de I/O.
- Las versiones v3 y v2 reemplazan ficheros anteriores bajo el mismo nombre; conviene fijar la revision concreta para reproducibilidad.
- El estado "experimental" declarado en las etiquetas implica que la API, el formato y los runtimes pueden cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Web del autor: https://www.agention.ai/
- Guia del modelo: https://agention.ai/models/qwen3.8-flash-next/
- Agente de programacion Marshall: https://marshall.agention.ai
- Variante Signal 2: https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF
- Variante Gyro-Coder: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF
- Variante abliterated: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
- Runtime para Strix Halo: https://github.com/halo-box/strix-llama.cpp
- Runtime agentionai/llama.cpp: https://gitlab.com/agentionai-group/llama.cpp
- Fieldwork Ledger: https://www.fieldworkledger.com
