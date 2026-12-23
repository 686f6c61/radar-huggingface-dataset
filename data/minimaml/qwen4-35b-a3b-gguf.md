# MinimaML/Qwen4-35B-A3B-GGUF

## Resumen

MinimaML/Qwen4-35B-A3B-GGUF es una cuantizacion de 4 bits en formato GGUF del modelo Qwen4-35B-A3B de Qwen, desarrollada por Minima Machine Learning. El objetivo declarado es producir una version de 4 bits que se comporte lo mas fielmente posible al modelo original en 16 bits, aplicando redondeo cuidadoso de los expertos y entrenamiento de pequenas partes para imitar las salidas del modelo de referencia.

El modelo base es un MoE (mixture of experts) con 56,4 mil millones de parametros totales segun los metadatos del Hub, de los que 3B estarian activos por token (segun la nomenclatura A3B del nombre). La cuantizacion se distribuye en dos ficheros GGUF: la parte 1 (23,59 GB) contiene los pesos cuantizados a Q4_K_M y la parte 2 (21,76 GB) contiene la tabla de n-gramas del modelo en 8 bits. Es ejecutable en llama.cpp estandar y esta pensada para despliegue local en GPU de consumo.

Su relevancia actual radica en que, segun los datos del autor, esta cuantizacion queda un 8,8% mas cerca del modelo de 16 bits que la alternativa UD-Q4_K_M de Unsloth (medido en divergencia KL), manteniendo velocidades de generacion comparables en una RTX 5080 de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; capa MTP integrada (tomada sin cambios del GGUF de Unsloth) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | Hasta 32.000 tokens en las pruebas del autor; ejemplo de ejecucion con 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (pesos) + tabla de n-gramas en 8 bits (parte 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos partes: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: de los ~56,4 mil millones de parametros totales, solo ~3B se activan por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. La cuantizacion GGUF incorpora una capa MTP (multi-token prediction) tomada sin modificaciones del GGUF de Unsloth, que habilita decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`.

El proceso de cuantizacion de MinimaML combina redondeo cuidadoso de los expertos con entrenamiento de pequenas partes para copiar el comportamiento del modelo de 16 bits. Los datos usados para redondeo y entrenamiento incluyen muestras de github-code-clean (ficheros con licencias permisivas), OpenCodeInstruct, OpenCodeReasoning, OpenMathReasoning (NVIDIA, CC BY 4.0), Magicoder-OSS-Instruct, trayectorias SWE-smith y SWE-Gym, UltraChat 200k (MIT), Glaive function calling v2, NuminaMath-CoT (Apache-2.0) y respuestas generadas por el propio Qwen4-35B-A3B a prompts de esos conjuntos. Se eliminaron las muestras solapadas con benchmarks comunes. El autor indica que el proceso de cuantizacion uso imatrix (etiqueta `imatrix` en el Hub).

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento (etiquetas think), segun las pruebas con "thinking on".
- Razonamiento matematico avanzado: el autor reporta 91,1 en AIME y 85,2 en GPQA para la version Q4_K_M.
- Generacion y resolucion de codigo: 62,3 en LiveCodeBench para la version Q4_K_M.
- Function calling y tool calling: el dataset de cuantizacion incluye Glaive function calling v2, lo que sugiere soporte entrenado para llamadas a funciones.
- Razonamiento multi-paso y agentes: los datos incluyen trayectorias SWE-smith y SWE-Gym, orientadas a tareas de ingenieria de software agentica.
- Decodificacion especulativa mediante capa MTP (`--spec-type draft-mtp`), con hasta 2 tokens draft por paso.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 16 GB: el modelo cabe usando `-ncmoe 24` para mantener parte de los expertos en RAM, con contexto de 16K y velocidad reportada de 93,1 tok/s de escritura y 696 tok/s de lectura en una RTX 5080. Es adecuado para desarrolladores que quieren un MoE de gran tamano sin servidor dedicado.
- Asistente de programacion en IDE: el modelo mantiene 62,3 en LiveCodeBench frente a 64,1 del 16-bit, por lo que es viable como backend local de autocompletado y resolucion de tareas de codigo con contexto de hasta 32K tokens.
- Resolucion de problemas matematicos y cientificos: con 91,1 en AIME y 85,2 en GPQA, sirve para tutoria o verificacion de problemas de competicion y preguntas de posgrado en modo thinking.
- Agentes de ingenieria de software: al haberse cuantizado con trayectorias SWE-smith y SWE-Gym y soportar tool calling, puede integrarse en pipelines que editen repositorios, ejecuten pruebas y resuelvan issues de forma iterativa.
- Atencion al cliente y conversacion multi-turno: el contexto de 16K-32K tokens y el modo conversacional permiten gestionar historiales largos en local, sin enviar datos a terceros.
- Servidor de inferencia compatible con API de endpoints: la etiqueta `endpoints_compatible` y el soporte de llama-server con `--jinja` permiten exponerlo como API compatible con clientes tipo OpenAI para prototipado interno.
- Evaluacion comparativa de cuantizaciones: por su metodologia publicada (KL sobre 45 ventanas de 8.192 tokens), sirve como referencia reproducible para estudiar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor (modo thinking activado, limite de 60.000 tokens, mismas preguntas para todos los modelos):

| Modelo | AIME | GPQA | LiveCodeBench | Media |
|---|---|---|---|---|
| Original, 16-bit | 93,1 | 83,8 | 64,1 | 80,3 |
| MinimaML Q4_K_M | 91,1 | 85,2 | 62,3 | 79,5 |
| Unsloth UD-Q4_K_M | 90,8 | 86,5 | 64,1 | 80,5 |

Metricas de fidelidad y velocidad (RTX 5080 16 GB, llama.cpp b13171, MTP activado, 24 capas de expertos en RAM, contexto 16K, mediana de 4 ejecuciones intercaladas):

| Fichero | Tamano (parte 1) | KL | Velocidad de escritura | Velocidad de lectura |
|---|---|---|---|---|
| MinimaML Q4_K_M | 23,59 GB | 0,0367 | 93,1 tok/s [91,9; 93,6] | 696 tok/s [656; 701] |
| Unsloth UD-Q4_K_M | 23,66 GB | 0,0403 | 94,5 tok/s [93,3; 95,3] | 671 tok/s [631; 680] |

El autor reporta que la KL se midio sobre 45 ventanas de 8.192 tokens de respuestas del modelo de 16 bits (codigo, matematicas y texto general, con igual peso), texto no usado en entrenamiento. La mejora frente a UD-Q4_K_M es del 8,8% (rango del 95%: 5,2% a 12,7%): 15% en codigo, 8% en matematicas y 5% en texto general. Una segunda comprobacion sobre 24 respuestas largas (tokens 4.000 a 32.000) da entre un 8% y un 11% de mejora, salvo en ciencia (3% a 6%).

## Requisitos de hardware

- VRAM estimada: la parte 1 pesa 23,59 GB y la parte 2 (tabla de n-gramas en 8 bits) 21,76 GB; el repo completo ocupa 45,4 GB. Con `-ncmoe 24` se descargan 24 capas de expertos a RAM, lo que permite ejecutar en una GPU de 16 GB.
- GPU recomendadas: el autor valida con RTX 5080 de 16 GB. Con mas VRAM (24 GB o superior, p. ej. RTX 4090) se puede reducir o eliminar `-ncmoe`; para cargar todo en GPU se necesitan al menos ~24 GB para la parte 1 mas el contexto.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con descarga parcial de expertos a RAM.
- Opciones de despliegue: llama.cpp (binario b13171 o posterior; `llama-server` con `--jinja` y decodificacion especulativa MTP), y cualquier runtime compatible con GGUF que soporte MoE y MTP.
- Latencia y throughput: 93,1 tok/s de escritura y 696 tok/s de lectura en RTX 5080 16 GB con MTP activado y contexto de 16K, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | KL vs 16-bit | AIME / GPQA / LCB (media) | Licencia |
|---|---|---|---|---|---|---|
| MinimaML Qwen4-35B-A3B Q4_K_M | 56,4B totales, 3B activos | Q4_K_M + n-gramas 8-bit | hasta 32K en pruebas | 0,0367 | 91,1 / 85,2 / 62,3 (79,5) | Apache-2.0 |
| Unsloth UD-Q4_K_M | 56,4B totales, 3B activos | Q4_K_M (Unsloth Dynamic) | no disponible | 0,0403 | 90,8 / 86,5 / 64,1 (80,5) | Apache-2.0 |
| Qwen4-35B-A3B original | 56,4B totales, 3B activos | 16-bit | no disponible en la informacion | referencia | 93,1 / 83,8 / 64,1 (80,3) | Apache-2.0 |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad frente al modelo 16-bit: la media de benchmarks baja de 80,3 a 79,5 y AIME cae de 93,1 a 91,1.
- En LiveCodeBench esta version obtiene 62,3 frente a 64,1 del original y del UD-Q4_K_M de Unsloth; en GPQA, 85,2 frente a 86,5 de Unsloth. No domina en todas las metricas.
- La parte 2 (21,76 GB) es la tabla de n-gramas en 8 bits: hay que descargar ambos ficheros en la misma carpeta y abrir el primero, lo que incrementa el espacio en disco a 45,4 GB.
- El ejemplo de ejecucion requiere `-ncmoe 24` en GPU de 16 GB, lo que descarga expertos a RAM y puede degradar el rendimiento si la RAM es lenta.
- La decodificacion especulativa MTP depende de una capa tomada del GGUF de Unsloth; la compatibilidad con versiones antiguas de llama.cpp no esta garantizada.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Riesgo de alucinacion: no se reportan tasas especificas; el autor solo documenta la divergencia KL respecto al 16-bit, no la veracidad de las respuestas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero al ser una version modificada del modelo de Qwen conviene conservar los avisos de licencia y atribucion al proyecto original.
- Los resultados de velocidad y KL provienen de una unica configuracion de hardware (RTX 5080 16 GB) y de un unico entorno de software; no hay datos de reproducibilidad en otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MinimaML/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de Unsloth (origen de la capa MTP): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sitio del autor: https://minimaml.com
- Contacto del autor: contact@minimaml.com
