# agentionai/Qwen4-35B-A3B-Gyro-GGUF

## Resumen

Qwen4-35B-A3B-Gyro-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario agentionai. El modelo base es un transformer de tipo MoE (mixture of experts) con 35.896.231.808 parámetros totales segun los metadatos del Hub y 3B de parámetros activos segun la nomenclatura A3B del identificador. El repositorio ofrece formatos propietarios denominados Gyro-L y Gyro-M, con variantes "fast", que sustituyen la cuantizacion convencional de los expertos enrutados por un codec propio del autor.

La relevancia de este repositorio radica en la compresion: Gyro-L ocupa 16,9 GB de pesos (15,73 GiB en el archivo sin la tabla PLE) y Gyro-M 12,2 GB (11,36 GiB), frente a los 35.896 millones de parámetros del modelo original. El autor publica mediciones de divergencia KL frente a una referencia de 8 bits, indicando menor deriva que cuantizaciones de terceros como unsloth UD-Q2_K_XL, UD-IQ2_M o ISTA-DASLab IQ3_S.

La licencia es Apache 2.0 y el pipeline es text-generation. Los archivos Gyro requieren tipos de tensor que upstream llama.cpp no puede cargar todavia, por lo que el autor remite a su repositorio hermano con formatos estandar (AP-GGUF) para usar con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun tags y nomenclatura del modelo |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (segun la nomenclatura A3B del identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible (se mencionan pruebas con contexto largo de 32k tokens) |
| Tipos de cuantizacion | Gyro-L (16,9 GB), Gyro-M (12,2 GB), Gyro-L fast (16,1 GB), Gyro-M fast (11,4 GB); tabla PLE Q8_0 (20,27 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos de tensor propietarios Gyro; no cargables en upstream llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos, con 35.896 millones de parametros totales y 3B activos por token segun el identificador. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se menciona que los archivos incluyen la capa de prediccion multi-token (multi-token prediction layer) de Qwen, empleada para drafting en decodificacion especulativa.

La innovacion tecnica principal del repositorio es el codec "Gyro": los expertos enrutados se almacenan con un esquema de cuantizacion propio del autor en lugar de los tipos GGUF habituales. Los archivos Gyro requieren cargar por separado una tabla n-gram (PLE) de 20,27 GiB publicada en el repositorio hermano AP-GGUF. Las variantes "fast", publicadas el 17 de diciembre de 2026, usan un encoder propio que reduce el tamano en 0,8 GB y acelera la decodificacion aproximadamente un 18% (Gyro-L fast) y un 23% (Gyro-M fast), con un aumento de drift del 4 al 12% en Gyro-L fast y dentro del 4% en Gyro-M fast.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo "thinking" activado por defecto, segun la model card.
- Generacion de codigo: el autor reporta 121 y 119 tareas superadas de 152 en dos ejecuciones de un test de coding-agent.
- Uso en agentes: el autor reporta 90 sesiones de agente sin bucles de repeticion con Gyro-M.
- Tool calling: se mencionan transcripciones de tool-call como categoria de evaluacion del drift.
- Prediccion multi-token (MTP) incluida en los archivos para decodificacion especulativa.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue en equipos con memoria limitada: Gyro-M ocupa 11,36 GiB de pesos (mas la tabla PLE de 20,27 GiB), lo que permite ejecutar un MoE de 35.896 millones de parametros en estaciones de trabajo con 32-48 GB de memoria unificada, como la Strix Halo empleada por el autor en sus mediciones.
- Agentes de codigo autonomos: el autor valida el modelo con 152 tareas de coding-agent en dos ejecuciones, con 121 y 119 aciertos, y sin bucles de repeticion en 90 sesiones, lo que lo hace adecuado para pipelines de edicion de codigo multi-paso.
- Asistentes conversacionales con tool calling: las transcripciones de tool-call son una de las categorias medidas; Gyro-L obtiene KL de 0,1813 frente a 0,2734 de UD-Q2_K_XL, lo que reduce la deriva en flujos donde el modelo emite llamadas a funciones.
- Generacion de codigo en produccion: la deriva en codigo de Gyro-L es de 0,0306 (KL), la mas baja de las cuantizaciones comparadas, con un 96,8% de coincidencia en el token top-1 frente a la referencia de 8 bits.
- Procesamiento de contexto largo: el autor mide drift en textos de 32k tokens, por lo que el modelo es apto para tareas de resumen o analisis sobre documentos extensos dentro de ese rango.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metodologia reproducible (divergencia KL sobre siete tipos de texto, misma build y ajustes), util para investigadores que comparan esquemas de compresion en modelos MoE.
- Inferencia acelerada en local: las variantes "fast" ofrecen entre un 18% y un 23% mas de velocidad de decodificacion con archivos 0,8 GB menores, adecuadas para entornos interactivos donde la latencia importa mas que la fidelidad ultima.

## Benchmarks y rendimiento

El autor no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Publica mediciones de divergencia KL de la distribucion del siguiente token frente a una referencia de 8 bits (menor es mejor):

| Texto | Gyro-L | unsloth UD-Q2_K_XL | unsloth UD-IQ2_M | ISTA-DASLab IQ3_S |
|---|---:|---:|---:|---:|
| Texto held-out | 0,0713 | 0,0864 | 0,1010 | 0,1045 |
| Codigo | 0,0306 | 0,0356 | 0,0410 | 0,0405 |
| Transcripciones tool-call | 0,1813 | 0,2734 | 0,3249 | 0,3232 |
| Web | 0,0539 | 0,0715 | 0,0843 | 0,0741 |
| Out-of-domain | 0,0644 | 0,0861 | 0,0995 | 0,0858 |
| Peso del archivo (sin tabla PLE) | 16,9 GB | 16,2 GB | 15,1 GB | 16,6 GB* |

\* incluye un embedding de precision completa de 1,0 GB.

Coincidencia del token top-1 con la referencia para Gyro-L: 88,4% en held-out, 96,8% en codigo, 89,2% en tool calls, 89,7% en web y 90,6% en out-of-domain. El archivo AP-Q4_K_XL del mismo autor (23,1 GB, compatible con upstream llama.cpp) obtiene 0,0364 en held-out.

Comparativa Gyro-L frente a Gyro-M (misma metodologia):

| Texto | Gyro-L (16,9 GB) | Gyro-M (12,2 GB) |
|---|---:|---:|
| Held-out | 0,0713 | 0,1828 |
| Codigo | 0,0306 | 0,0770 |
| Tool-call | 0,1813 | 0,2950 |
| Web | 0,0539 | 0,1742 |
| Out-of-domain | 0,0644 | 0,1946 |

Rendimiento de las variantes fast: Gyro-L fast decodifica aproximadamente un 18% mas rapido (+10% con prediccion multi-token) y Gyro-M fast un 23% (+19% con MTP); el drift de Gyro-L fast es 4-12% mayor, y el de Gyro-M fast queda dentro del 4% en todos los textos. En el test de coding-agent de 152 tareas, Gyro-L fast no muestra regresion y Gyro-M fast queda dentro del ruido entre ejecuciones (unas 8 tareas).

## Requisitos de hardware

- VRAM/memoria para inferencia: Gyro-L requiere 15,73 GiB (16,9 GB) de pesos mas la tabla PLE de 20,27 GiB; Gyro-M requiere 11,36 GiB (12,2 GB) mas la misma tabla PLE. Las variantes fast reducen 0,8 GB cada una.
- GPU recomendadas: no disponible de forma explicita; el autor midio velocidades en una maquina Strix Halo (memoria unificada), lo que sugiere despliegue en APU o estaciones con memoria unificada de 48 GB o mas.
- Cabe en GPU de consumo: Gyro-M (11,36 GiB) mas la tabla PLE (20,27 GiB) suma unos 31,6 GiB, por lo que no cabe en GPUs de 24 GB como la RTX 4090 sin descargar la tabla PLE a RAM del sistema.
- Opciones de despliegue: los archivos Gyro no son cargables en upstream llama.cpp todavia; el autor indica que el soporte en otros motores esta en progreso. Para llama.cpp v1.1.1 o superior debe usarse el repositorio hermano AP-GGUF (AP-Q4_K_XL, 23,1 GB).
- Latencia y throughput: el autor reporta mejoras relativas (+18% y +23% en decodificacion para las variantes fast), pero no publica tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva (KL held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Gyro-L | 35,896B totales / 3B activos | no disponible (medido a 32k) | 0,0713 | Apache 2.0 | GGUF propietario, no cargable en llama.cpp upstream |
| Qwen4-35B-A3B Gyro-M | 35,896B totales / 3B activos | no disponible | 0,1828 | Apache 2.0 | GGUF propietario, 11,36 GiB |
| Qwen4-35B-A3B AP-Q4_K_XL | 35,896B totales / 3B activos | no disponible | 0,0364 | Apache 2.0 | GGUF estandar, llama.cpp v1.1.1+ |
| unsloth UD-Q2_K_XL | 35,896B totales / 3B activos | no disponible | 0,0864 | Apache 2.0 | GGUF estandar |
| ISTA-DASLab IQ3_S | 35,896B totales / 3B activos | no disponible | 0,1045 | Apache 2.0 | GGUF estandar |

## Limitaciones y advertencias

- Los archivos Gyro usan tipos de tensor propietarios que upstream llama.cpp no puede cargar; el soporte en otros motores esta en progreso segun el autor.
- Requieren descargar y cargar por separado la tabla n-gram PLE (20,27 GiB) del repositorio AP-GGUF, lo que anade complejidad operativa y memoria.
- Gyro-M presenta una deriva notablemente mayor que Gyro-L (0,1828 frente a 0,0713 en held-out); el autor recomienda Gyro-L si la memoria lo permite.
- Las variantes fast sacrifican fidelidad: Gyro-L fast incrementa el drift entre un 4% y un 12%.
- El modo "thinking" esta activado por defecto; debe ajustarse segun el caso de uso para controlar latencia y consumo de tokens.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; debe evaluarse de forma independiente antes de produccion.
- Idiomas soportados: no disponible.
- Las mediciones de drift y velocidad son del autor, en una unica maquina Strix Halo y con una build concreta; no hay replicacion independiente publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B deben verificarse en su propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-Gyro-GGUF
- Repositorio hermano con formatos estandar (AP-GGUF): https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://www.agention.ai/
