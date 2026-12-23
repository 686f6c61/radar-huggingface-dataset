# Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B GGUF es una cuantizacion comunitaria, no oficial de NVIDIA, del modelo Nemotron-Labs-Dory2.0-4B en formato GGUF para llama.cpp. El autor, Me-Daniel, publica dos ficheros (2,7 GB y 3,0 GB) con una mezcla de bits por capa optimizada mediante importance matrix (imatrix) y un esquema que el autor denomina DMix. El modelo subyacente tiene 4.116.202.816 parametros y una arquitectura poco habitual: de sus 52 capas, 24 son capas "looped" que se ejecutan hasta cuatro veces por token sobre los mismos pesos, de modo que el usuario decide cuanto computo dedica a cada respuesta.

La relevancia de esta publicacion es doble. Por un lado, permite ejecutar un modelo de 4B en hardware de consumo (tarjetas de 4 GB o Macs de 8 GB) con una perdida de calidad frente al BF16 original notablemente menor que la de una cuantizacion Q4_K_M o Q5_K_M estandar del mismo tamano: segun el autor, un 50% menos de KL en el fichero de 2,7 GB y un 22% menos en el de 3,0 GB sobre las respuestas de chat generadas por el propio modelo. Por otro lado, el mecanismo de bucles anidados introduce un dial de calidad/latencia que no existe en transformers convencionales.

El modelo esta orientado a generacion de texto en ingles, con soporte conversacional y de tool calling, y se distribuye bajo licencia OpenMDW 1.1. Requiere, por el momento, una build especifica de llama.cpp de NVIDIA para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas looped (52 capas: 14 de entrada, 24 looped que se ejecutan 1 a 4 veces, 14 de salida) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor reporta mediciones con contexto de 8K y 32K) |
| Tipos de cuantizacion | GGUF DMix: 2,7 GB (36% de pesos de capa a 4 bits, 56% a 5, 7% a 6, 1% a 8) y 3,0 GB (72% a 5 bits, 27% a 6, 1% a 8) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |
| Tamano del repositorio | 5,7 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Libreria | llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura de Dory2.0-4B es un transformer de 52 capas con una particularidad estructural: 14 capas de entrada, 24 capas looped que se ejecutan entre una y cuatro veces por token reutilizando los mismos pesos, y 14 capas de salida. Esto convierte el numero de bucles en un parametro de inferencia que intercambia latencia por capacidad de computo, sin cambiar el modelo ni la memoria de pesos. Cada bucle adicional mantiene su propia cache de contexto, por lo que mas bucles implican tambien mas memoria.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del autor de la cuantizacion no detalla el proceso de entrenamiento del modelo base, solo el proceso de cuantizacion: mezcla de precisiones por capa guiada por importance matrix, con evaluacion de la divergencia KL respecto al BF16 en texto retenido y en respuestas generadas por el propio modelo. El autor indica que las cuantizaciones DMix se comparan favorablemente con Q4_K_M y Q5_K_M estandar y con alternativas publicas de maternion y superbolt-labs del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo "thinking" (etiquetas think) segun las evaluaciones del autor sobre respuestas de chat con thinking activado.
- Tool calling / function calling: el autor evalua explicitamente un conjunto de tool calls generados por el modelo.
- Razonamiento multi-paso y uso como agente: el modo thinking y el soporte de tool calls lo habilitan, aunque no se detallan capacidades de agente mas alla de eso.
- Control de computo por token mediante el numero de bucles (1 a 4), ajustable en tiempo de inferencia.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional local en equipos modestos: con el fichero de 2,7 GB a 2 bucles y contexto de 8K, el modelo ocupa unos 3,09 GB de memoria GPU, lo que permite ejecutarlo en un Mac de 8 GB o en una tarjeta grafica de 4 GB (con margen ajustado). Es adecuado para prototipos de chat en ingles sin depender de la nube.
- Generacion de codigo asistida en local: el autor reporta una KL de 0,0074 frente al BF16 en el conjunto de codigo para el fichero de 2,7 GB, lo que indica que la cuantizacion preserva razonablemente el comportamiento en codigo; util para autocompletado o generacion de fragmentos en entornos sin GPU dedicada.
- Automatizacion de tool calling en pipelines internos: el modelo soporta function calling y el fichero de 2,7 GB mantiene una KL de 0,0016 en tool calls, la mas baja de las alternativas comparadas; sirve para orquestar llamadas a APIs en agentes ligeros.
- Despliegue con llama-server para equipos de desarrollo: el autor documenta el uso con llama-server (cuatro slots por defecto, 3,15 GB a 2 bucles y 8K), adecuado para servir el modelo a un equipo pequeno via API compatible con endpoints.
- Decodificacion especulativa: el autor menciona que la cuantizacion IQ4_XS de superbolt-labs se publica como modelo draft para decodificacion especulativa; el modelo Dory con 1 bucle puede actuar como draft de si mismo o de variantes mayores, aprovechando el control de bucles.
- Evaluacion de cuantizaciones y experimentacion con arquitecturas looped: investigadores interesados en el trade-off calidad/latencia de capas recurrentes pueden usar estos ficheros para medir el efecto de 1, 2 y 4 bucles sobre la KL frente al BF16.
- Razonamiento con presupuesto de computo variable: en escenarios donde la latencia importa mas que la calidad (1 bucle, ~80 tokens/s en M5 Pro) frente a escenarios donde prima la calidad (4 bucles, ~34 tokens/s), el mismo fichero cubre ambos extremos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente metricas de fidelidad de la cuantizacion (divergencia KL frente al BF16) y de rendimiento en un Apple M5 Pro con 48 GB.

Metricas de fidelidad (KL media frente al BF16, 2 bucles, menor es mejor):

| Conjunto | 2,7 GB DMix | Q4_K_M estandar | Q4_K_M maternion | IQ4_XS superbolt-labs |
|---|---|---|---|---|
| Chat generado por el modelo (thinking on) | 0,0062 | 0,0122 | 0,0125 | 0,0122 |
| Tool calls generados por el modelo | 0,0016 | 0,0045 | 0,0054 | 0,0061 |
| Wikipedia en ingles | 0,0128 | 0,0232 | 0,0255 | 0,0233 |
| Codigo | 0,0074 | 0,0135 | 0,0145 | 0,0136 |
| Prosa de libros | 0,0119 | 0,0195 | 0,0210 | 0,0208 |

| Conjunto | 3,0 GB DMix | Q5_K_M estandar | Q5_K_M maternion | SB-Q4_K_XL superbolt-labs |
|---|---|---|---|---|
| Chat generado por el modelo (thinking on) | 0,0027 | 0,0035 | 0,0036 | 0,0070 |
| Tool calls generados por el modelo | 0,0008 | 0,0011 | 0,0010 | 0,0019 |
| Wikipedia en ingles | 0,0068 | 0,0073 | 0,0079 | 0,0152 |
| Codigo | 0,0028 | 0,0035 | 0,0036 | 0,0067 |
| Prosa de libros | 0,0046 | 0,0054 | 0,0061 | 0,0121 |

Rendimiento medido en Apple M5 Pro (48 GB, 23 de diciembre de 2026):

| Fichero | Bucles | Memoria GPU 8K | Memoria GPU 32K | Lectura de prompt (1.176 tokens) | Escritura |
|---|---|---|---|---|---|
| 2,7 GB | 1 | 2,98 GB | 3,61 GB | 1.282 tokens/s | 80 tokens/s |
| 2,7 GB | 2 | 3,09 GB | 4,02 GB | 875 tokens/s | 55 tokens/s |
| 2,7 GB | 4 | 3,31 GB | 4,85 GB | 533 tokens/s | 34 tokens/s |
| 3,0 GB | 1 | 3,27 GB | 3,90 GB | 1.283 tokens/s | 70 tokens/s |
| 3,0 GB | 2 | 3,38 GB | 4,31 GB | 871 tokens/s | 49 tokens/s |
| 3,0 GB | 4 | 3,60 GB | 5,14 GB | 533 tokens/s | 30 tokens/s |

## Requisitos de hardware

- VRAM estimada: 2,98 a 3,31 GB para el fichero de 2,7 GB (8K de contexto, 1 a 4 bucles) y 3,27 a 3,60 GB para el de 3,0 GB; con 32K de contexto sube a 3,61-4,85 GB y 3,90-5,14 GB respectivamente. La memoria incluye modelo, cache de contexto y buffers de computo; el embedding de tokens (0,23 GB) permanece en memoria normal.
- GPU recomendadas: el autor mide en Apple M5 Pro de 48 GB; no se publican mediciones en A100, H100 ni RTX 4090. En tarjetas de 4 GB el fichero de 2,7 GB a 2 bucles y 8K ocupa 3,1 GB, con margen muy justo (el autor advierte que CUDA puede necesitar mas que las cifras medidas en Mac).
- Cabe en GPU de consumo: si, en tarjetas de 4 GB con margen ajustado y en Macs de 8 GB (el autor estima unos 5,7 GB disponibles para GPU en macOS, asumiendo dos tercios de la memoria). Para 32K de contexto en 4 GB el autor lo califica de "demasiado justo".
- Opciones de despliegue: llama.cpp con la build de NVIDIA (requerida por ahora), llama-server (cuatro slots por defecto; 3,15 GB a 2 bucles y 8K para el fichero de 2,7 GB), y cualquier frontend compatible con GGUF y endpoints.
- Latencia y throughput: segun la tabla anterior, entre 80 tokens/s (1 bucle, 2,7 GB) y 30 tokens/s (4 bucles, 3,0 GB) en escritura, y 533 a 1.283 tokens/s en lectura de prompt, medido en M5 Pro.

## Comparativa con modelos similares

| Modelo / fichero | Parametros | Contexto | Calidad relativa (KL a BF16, chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0 4B DMix 2,7 GB (este) | 4,1B | 8K/32K probados | 0,0062 | OpenMDW 1.1 | GGUF en HF |
| Dory2.0 4B Q4_K_M estandar | 4,1B | 8K/32K probados | 0,0122 | OpenMDW 1.1 | GGUF en HF |
| Dory2.0 4B Q4_K_M maternion | 4,1B | no disponible | 0,0125 | OpenMDW 1.1 | GGUF en HF |
| Dory2.0 4B IQ4_XS superbolt-labs | 4,1B | no disponible | 0,0122 | OpenMDW 1.1 | GGUF en HF |
| Dory2.0 4B DMix 3,0 GB (este) | 4,1B | 8K/32K probados | 0,0027 | OpenMDW 1.1 | GGUF en HF |
| Dory2.0 4B Q5_K_M estandar | 4,1B | 8K/32K probados | 0,0035 | OpenMDW 1.1 | GGUF en HF |
| Dory2.0 4B SB-Q4_K_XL superbolt-labs | 4,1B | no disponible | 0,0070 | OpenMDW 1.1 | GGUF en HF |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base; no se dispone de comparativas frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no una publicacion de NVIDIA; el autor lo indica explicitamente y cualquier incidencia debe reportarse al autor de la cuantizacion, no a NVIDIA.
- Requiere por ahora una build especifica de llama.cpp de NVIDIA; el soporte en builds estandar de llama.cpp no esta garantizado.
- Solo ingles: los metadatos declaran unicamente el idioma "en".
- La longitud maxima de contexto no se documenta; las mediciones se limitan a 8K y 32K, y con 32K en tarjetas de 4 GB el margen de memoria es insuficiente.
- Las metricas de calidad son de fidelidad frente al BF16 (KL), no benchmarks de tarea; no hay datos de MMLU, HumanEval o GSM8K que permitan comparar con modelos de otros fabricantes.
- El conjunto de tool calls tiene pocas palabras puntuadas, segun el propio autor; en el fichero de 3,0 GB la diferencia frente a Q5_K_M en tool calls queda dentro de la incertidumbre.
- El numero de bucles afecta a la memoria (cada bucle mantiene su propia cache) y a la latencia; hay que elegirlo segun el presupuesto de hardware.
- Licencia OpenMDW 1.1: es necesario revisar los terminos para uso comercial, ya que el Hub la etiqueta como "other" y la model card remite al texto de la licencia.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- El modelo base tiene una arquitectura looped poco comun; el comportamiento de herramientas, plantillas de chat y soporte de ecosistema puede diferir del de transformers convencionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
