# Lemonbuds/T-Qwen3.8-Flash-Next-CPU-LLMs

## Resumen

T-Qwen3.8-Flash-Next con el motor CPU-LLMs es un repositorio de Lemonbuds que no contiene pesos: describe un motor en C++ con Python que ejecuta el modelo ternario T-Qwen3.8-Flash-Next de TernaryNet (126B de parametros, derivado de Qwen 3.8 Flash Next de Alibaba Cloud) sobre CPU, sin GPU y con entre 5,5 y 11 GB de memoria RAM. La mayor parte de los pesos permanece en la SSD y el motor lee bajo demanda las filas necesarias para cada token, lo que permite ejecutar un modelo MoE de 126B en un Apple M1 Max o en un Xeon con AMX.

El relevante tecnico esta en combinar cuantizacion ternaria (pesos de tres y cinco valores), lectura selectiva de expertos desde disco y decodificacion especulativa con una capa de prediccion redondeada a 27 valores. Con 11 GB de memoria y un SSD rapido de unos 2,4 GB/s se miden 13,2 y 13,9 tokens por segundo en historia y codigo en M1 Max, y 12,4 y 13,0 en el servidor Xeon; el cuello de botella es el ancho de banda del disco.

El modelo resuelve, segun las mediciones del autor, 33 de 40 problemas de LiveCodeBench v6 (82,5 %) con thinking a esfuerzo medio, aunque con una media de 9.185 tokens y 981 segundos por respuesta. Es, por tanto, una propuesta para tareas por lotes o en segundo plano donde el coste por token importa mas que la latencia interactiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen 3.8 Flash Next) con pesos ternarios (tres y cinco valores) |
| Parametros totales | 126 mil millones (126B) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens probados en la model card; TernaryNet reporta respuestas de hasta 262.144 tokens |
| Tipos de cuantizacion | Pesos ternarios de tres y cinco valores (formato propio de TernaryNet); capa de prediccion redondeada a 27 valores por el conversor |
| Idiomas soportados | Ingles (en) |
| Licencia | Motor: Apache 2.0. Modelo: qwen-community-1.0 |
| Formato de pesos | GGUF en el repositorio de TernaryNet; el motor de Lemonbuds convierte los ficheros a su propio formato |
| Tamano del repositorio | 0,0 GB (la pagina no aloja pesos) |
| Disco requerido | 71 GB libres en una SSD rapida |
| Requisitos de software | Linux o Mac con Apple Silicon, g++ 13 o clang 18+, Python 3.9+, numpy y tokenizers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen 3.8 Flash Next de Alibaba Cloud, un transformer MoE que TernaryNet reentrena o convierte a pesos de tres y cinco valores. El repositorio de Lemonbuds no reentrena el modelo: implementa un motor de inferencia en C++ que mantiene la mayor parte de los pesos en disco y carga bajo demanda las filas de las matrices de expertos que necesita cada token. Incluye tambien decodificacion especulativa con una capa de prediccion (guessing layer) cuyos pesos redondea el conversor a 27 valores, lo que afecta a la velocidad pero no a las palabras generadas. Las etiquetas de razonamiento (etiquetas think) del modelo original se mantienen, con niveles de esfuerzo controlables (se midio con esfuerzo medio).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO, porque el repositorio no incluye la model card de TernaryNet ni la de Qwen. El autor indica que los pesos y la tabla de grupos de palabras provienen de TernaryNet, que a su vez parte de Qwen 3.8 Flash Next; el motor no esta aprobado ni avalado por ninguno de los dos.

## Capacidades

- Generacion de texto en ingles con el modo thinking del modelo original y niveles de esfuerzo configurables.
- Generacion de codigo: el unico benchmark medido es LiveCodeBench v6, orientado a codigo competitivo.
- Razonamiento de largo alcance: respuestas con media de 9.185 tokens y pensamientos de hasta 28.000 tokens.
- Contexto largo: lectura de documentos de 131.072 tokens antes de generar, con escritura posterior a 8,5-9,9 tokens por segundo.
- Ejecucion en CPU sin GPU, con consumo de memoria entre 5,5 y 11 GB y resolucion por tokens/s segun memoria y disco.
- Decodificacion especulativa: opcion `--late --prefer 0.2` para planificar expertos y escribir entre un 20 y un 40 % mas rapido, a cambio de variaciones en el texto (perdida de ~0,01 sobre 1,02).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio: la model card indica explicitamente que es solo texto y que la parte de imagen del original no esta incluida.

## Casos de uso

- Procesamiento por lotes de codigo en local: el modelo resuelve problemas tipo LiveCodeBench con 82,5 % de aciertos en 40 problemas, a 9,4 tokens/s y 981 segundos de media por respuesta. Encaja en pipelines nocturnos o en segundo plano donde la latencia no es critica.
- Revision de documentos largos sin GPU: con 131.072 tokens de contexto y 8,7 tokens/s tras leer un documento completo, sirve para resumen o analisis de contratos, informes o ficheros de codigo extensos en una maquina de escritorio.
- Prototipado en Apple Silicon con memoria limitada: 7 GB de memoria en un M1 Max dan 9,8 y 11,7 tokens/s, suficiente para desarrollo interactivo sin monetizar una GPU.
- Inferencia en servidores Xeon sin acelerador: cuatro nucleos virtuales con AMX y un disco de 2 GB/s alcanzan 12,4 y 13,0 tokens/s con 11 GB, util en entornos donde solo hay CPU.
- Experimentacion con cuantizacion ternaria y decodificacion especulativa: el motor expone opciones (`--late`, `--prefer`) y comparativas detalladas para investigar el equilibrio entre velocidad, memoria y calidad.
- Creacion de asistente de codigo de escritorio para un usuario individual: con 5,5 GB se obtienen 7,7-9,5 tokens/s, suficiente para autocompletado o generacion de funciones sin conexion ni GPU.
- Ensayo de despliegue de un MoE de 126B en hardware no convencional: el repositorio incluye resultados de servidor con distintos anchos de banda de disco (0,7, 1,4 y 2,4 GB/s) que permiten planificar infraestructura.

## Benchmarks y rendimiento

| Benchmark | T-Qwen3.8-Flash-Next (motor CPU-LLMs) | Qwen 3.8 Flash Next | Inkling 2 Mini | Qwen 3.8 27B | Qwen4 35B |
|---|---|---|---|---|---|
| LiveCodeBench v6 (40 problemas) | 33/40, 82,5 % (rango 95 %: 68-91) | 33/40 | 31/40 | 28/40 | 23/40 |
| LiveCodeBench v6 (TernaryNet, todos los problemas) | 87,1 % con respuestas de hasta 262.144 tokens | No disponible | No disponible | No disponible | No disponible |

El resto de modelos se midieron en los mismos 40 problemas de LiveCodeBench v6; los valores reflejan problemas resueltos sobre 40, no porcentajes oficiales de Qwen. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion proporcionada. Tampoco se probo llama.cpp como referencia.

Rendimiento en tokens por segundo (un usuario, una ejecucion):

| Memoria | M1 Max (historia / codigo) | Xeon con AMX (historia / codigo) |
|---|---|---|
| 5,5 GB | 7,7 / 9,5 | No disponible |
| 7 GB | 9,8 / 11,7 | 7,9 / 8,8 |
| 9 GB | 11,9 / 13,5 | 10,6 / 10,8 |
| 11 GB | 13,2 / 13,9 | 12,4 / 13,0 |

Lectura de un documento de 131.072 tokens: 176 y 185 tokens/s en M1 Max con 7 GB. Generacion tras el documento: 8,5 y 8,7 tokens/s en historia y 9,8 y 9,9 en codigo, con 10,8 GB y disco de 2,4 GB/s. Con `--late --prefer 0.2` en M1 Max con 7-8 GB: 12-13 tokens/s en historia y 16-19 en codigo, un 20-40 % mas rapido.

## Requisitos de hardware

- Memoria RAM: minimo 5,5 GB, recomendado 11 GB para el mejor rendimiento; entre 7 y 11 GB segun el diseno.
- Disco: 71 GB libres en SSD rapida; almacenamiento en HDD descartado explicitamente por el autor.
- Ancho de banda de disco: determina el rendimiento. Con 7,5 GB en servidor: 2,9 tokens/s a 0,7 GB/s, 5,5 tokens/s a 1,4 GB/s y 8,3 tokens/s a 2,4 GB/s.
- CPU: Apple M1 Max (con sus programas en marcha) y Xeon con 4 nucleos virtuales y AMX. No hay datos para otras GPU porque el motor no usa GPU.
- No cabe ni se plantea en consumer GPU; el diseno es exclusivamente CPU y disco.
- Opciones de despliegue: motor propio `CPU-llms` en C++ con `setup.py` y `chat.py`, usando numpy y tokenizers. No se ha probado llama.cpp, vLLM, TGI ni Ollama.
- Latencia: ~981 segundos de media por problema de LiveCodeBench (mitad por debajo de 255 s) a 9,4 tokens/s con 7-11 GB. No hay mediciones de throughput en batallas concurrentes ni multi-usuario.
- El autor advierte que un Mac y un servidor, con pocas ejecuciones, son la unica base de los datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 (40 problemas) | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-Qwen3.8-Flash-Next (CPU-LLMs) | 126B MoE, pesos ternarios | 131.072 tokens probados | 33/40 (82,5 %) | 5,5-11 GB | qwen-community-1.0 (modelo), Apache 2.0 (motor) | Hugging Face + GitHub |
| Qwen 3.8 Flash Next | 126B MoE (formato original) | Hasta 262.144 tokens | 33/40 | No disponible | qwen-community-1.0 | Hugging Face (Qwen) |
| Lemon Drop 30B 3bit | 30B, pesos de 3 bits | No disponible | 33/40 | Todo en 13 GB | No disponible | Hugging Face (Lemonbuds) |
| Qwen 3.8 27B | 27B | No disponible | 28/40 | No disponible | No disponible | Hugging Face (Qwen) |
| Qwen4 35B | 35B | No disponible | 23/40 | No disponible | No disponible | Hugging Face (Qwen) |

Solo se dispone del benchmark de LiveCodeBench v6 y de la memoria de Lemon Drop; no hay datos de contexto ni de otros benchmarks para los modelos comparados.

## Limitaciones y advertencias

- Solo texto: la parte de imagen del modelo original no esta incluida.
- Solo ingles: el repositorio declara `en` como unico idioma.
- Repositorio sin pesos: la pagina de Hugging Face no aloja los ficheros; hay que descargar los GGUF de TernaryNet (71 GB) mediante el script del motor.
- Cuello de botella en disco: con menos de 2 GB/s el rendimiento cae a 2,9-8,3 tokens/s; un HDD es inviable.
- Mediciones limitadas: un Mac M1 Max y un servidor Xeon con pocas ejecuciones; el M1 Max tenia otros programas en marcha.
- La decodificacion especulativa (`--late --prefer 0.2`) altera las palabras generadas y eleva la perdida en 0,01 sobre 1,02; el autor no ha probado si empeora la calidad de las respuestas.
- El redondeo de la capa de prediccion a 27 valores cambia la velocidad pero no los pesos ni las palabras.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en el repositorio sobre sesgos sociales ni tasa de alucinacion.
- Licencia qwen-community-1.0: exige leer el termino antes de uso comercial; el motor es Apache 2.0 pero los pesos no.
- Ni TernaryNet ni Qwen han fabricado ni aprobado el motor: el autor lo declara explicitamente.
- Instalacion compleja: requiere compilador C++ moderno (g++ 13 o clang 18+) y una conversion inicial que consume tiempo y disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/T-Qwen3.8-Flash-Next-CPU-LLMs
- Pesos GGUF de TernaryNet: https://huggingface.co/TernaryNet/T-Qwen3.8-Flash-Next-GGUF
- Modelo original Qwen 3.8 Flash Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia qwen-community-1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Documentacion del motor ternario para Flash Next: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary/qwen4#flash-next
- Condiciones de las mediciones: https://github.com/Lemonbuds/CPU-llms/blob/main/results/runs/README.md#flash-next-after-a-long-document
- Resultados con disco lento: https://github.com/Lemonbuds/CPU-llms/blob/main/results/runs/flash-next-slow-disk.csv
- Log M1 Max con decodificacion especulativa: https://github.com/Lemonbuds/CPU-llms/blob/main/results/runs/flash-next-m1max.log
- Tablas de benchmarks comparados: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Repositorio Lemon Drop 30B 3bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
