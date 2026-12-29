# Lemonbuds/Lemon-Zest-30B-3bit

## Resumen

Lemon Zest 30B 3-bit es una cuantizacion a 3 bits del modelo Muse Glimmer 1.5 30B de Meta, publicada por Lemonbuds el 26 de diciembre de 2026. No es un modelo nuevo ni ha sido reentrenado: es una version comprimida de los pesos originales pensada para generar texto en procesadores de servidor sin GPU, mediante un motor propio de CPU-LLMs que no es compatible con llama.cpp ni con transformers.

Su interes practico esta en el equilibrio entre tamano y fidelidad: ocupa 13,9 GB en disco y 12,30 GB de matrices en memoria, admite hasta 131.072 tokens de contexto (con 118.784 utiles en un servidor de 16 GB) y mantiene una divergencia KL frente al original en BF16 de 50,6 x 1000 en texto plano, por debajo del INT4 de Meta (67,8) y de su hermano Lemon Drop (57,3). En un Xeon con AMX y 4 nucleos virtuales rinde 15,4 tokens/s en tareas variadas y 12,4 tokens/s con 131.619 tokens de contexto.

Autor: Lemonbuds. Licencia Apache 2.0. El modelo solo gestiona texto: la parte de vision del original no esta incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Muse Glimmer 1.5 30B; la model card no detalla el tipo de transformer) |
| Parametros totales | 30B (modelo base); no se indica el numero exacto tras la cuantizacion |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (118.784 utiles en 16 GB de RAM) |
| Tipos de cuantizacion | 3 bits (formato propietario del motor CPU-LLMs, no GGUF ni safetensors estandar) |
| Idiomas soportados | ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propio de CPU-LLMs (engine `glimmer`); no funciona con llama.cpp ni transformers |
| Tamano del repo | 13,9 GB |
| Memoria en inferencia | 12,30 GB de matrices con el drafter incluido |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Relacion con el base | cuantizado (`base_model_relation: quantized`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada; la model card del cuantizado no describe el tipo de transformer, el regimen de atencion ni la composicion del dataset. Lo que si se indica es que el modelo deriva de Muse Glimmer 1.5 30B de Meta, con 52 capas (mencionadas a proposito de la matriz de salida) y una rama de vision que esta cuantizacion omite por completo.

El proceso de entrenamiento aplicado es unicamente una cuantizacion de redondeo a 3 bits, sin fine-tuning ni continuacion del preentrenamiento. La model card destaca dos elementos tecnicos: un esquema de codigos propietario que almacena mas informacion por bit que la version anterior (Lemon Drop), lo que mejora la fidelidad al original a costa de mayor coste de computo por token; y soporte de decodificacion especulativa mediante un drafter incluido en los 12,30 GB de matrices. Tambien se menciona una opcion de muestreo del contexto en x86 (`--sample 0` para desactivarla) que acelera la inferencia un 4-6 %.

## Capacidades

- Generacion de texto en ingles: prosa, razonamiento y respuestas conversacionales multi-turno.
- Generacion de codigo: la model card reporta 8 de 8 programas con tests ocultos resueltos y unos 23 tokens/s en codigo.
- Razonamiento de contexto largo: 28 de 28 preguntas correctas sobre un documento de 131.619 tokens, incluida una variante con un hecho modificado.
- Razonamiento interno: las respuestas incluyen razonamiento privado que cuenta en el computo de tokens.
- Decodificacion especulativa integrada en el motor.
- Solo texto: no incluye vision ni audio.
- Soporte de tool calling, function calling y agentes: no disponible (no se menciona).
- Capacidades multilingues: no disponibles; la etiqueta de idioma del repo es solo `en`, aunque las evaluaciones de KL mencionan "diez lenguas" en el corpus de comparacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos largos adjuntos gracias a sus 131.072 tokens de contexto teoricos (118.784 practicos en 16 GB), lo que permite cargar historiales, politicas y fichas de producto sin truncar.
- Analisis de documentos extensos en servidores sin GPU: preguntas y respuestas sobre informes o expedientes de mas de 130.000 tokens con 28 de 28 aciertos en las pruebas del autor, siendo una alternativa cuando no hay acceso a aceleradores.
- Generacion de codigo en entornos CPU: la model card reporta 8 de 8 programas correctos en tests ocultos y unos 23 tokens/s de salida, adecuado para asistencia de codigo en servidores de desarrollo sin GPU.
- Reescritura y edicion larga: el modo de "cambiar un archivo o un texto y devolverlo entero" alcanza 50,4 tokens/s en 13 peticiones (26.596 tokens) en horas de carga alta y 59,6 en horas tranquilas, util para refactorizaciones masivas o correcciones de estilo.
- Despliegue en infraestructura Intel/AMD: orientado a Xeon Sapphire Rapids o posteriores con AMX y a CPUs con AVX-512 VBMI (Ice Lake o Zen 4 en adelante), con 16 GB de RAM, lo que permite servir el modelo en equipos de oficina o nodos de borde.
- Evaluacion de cuantizaciones en investigacion: el formato sirve como caso de estudio de equilibrio fidelidad/tamano, comparando KL frente a BF16 frente al INT4 de Meta y a Lemon Drop en los mismos corpora.
- Inferencia local en Linux sin dependencias de GPU: el despliegue se hace con un comando de setup que compila el motor en C++ (g++ 13+) y descarga los pesos, sin necesidad de CUDA ni de drivers propietarios.

## Benchmarks y rendimiento

Divergencia KL del siguiente token respecto al original BF16 de Meta, multiplicada por 1.000 (menor es mejor):

| Evaluacion | Este set | INT4 de Meta | Lemon Drop |
|---|---:|---:|---:|
| 8.704 tokens de texto plano (prosa, codigo, diez lenguas) | 50,6 | 67,8 | 57,3 |
| 5.827 tokens de respuestas del propio modelo | 32,8 | 40,5 | 43,4 |
| 60 conversaciones de basalt-quality-v2 (44.281 tokens) | 69,0 | 71,0 | 94,8 |
| Palabras seguras en el original que pierden mas de la mitad de probabilidad por cada 1.000 | 2,8 | 2,9 | 5,7 |

Rendimiento en un Xeon con AMX, 4 nucleos virtuales, un usuario, con 131.619 tokens de contexto:

| Tarea | Tokens | Segundos | Tokens/s | Aciertos |
|---|---:|---:|---:|---:|
| 40 tareas variadas | 18.327 | 1.473 | 12,4 | 18 de 19 verificables |
| 29 preguntas sobre el documento | 4.033 | 298 | 13,5 | 28 de 28 |
| Las mismas con un hecho cambiado | 4.024 | 317 | 12,7 | 28 de 28 con el hecho nuevo |
| 8 programas con tests ocultos | 8.293 | 554 | 15,0 | 8 de 8 |
| Seis fragmentos de prosa inglesa (dos ejecuciones) | 5.838 c/u | 710, 644 | 8,2 y 9,1 | no disponible |
| Lo mismo con el INT4 de Meta | 5.965 c/u | 1.113, 959 | 5,4 y 6,2 | no disponible |

Sin contexto largo, en 40 tareas variadas, el modelo rinde 15,4 tokens/s. En el modo de reescritura de textos largos alcanza 50,4 tokens/s en horas cargadas y 59,6 en horas tranquilas (con las copias largas del motor activadas). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- RAM: 13,9 GB de descarga y 12,30 GB de matrices en memoria con el drafter; el autor recomienda 16 GB. Con 24 GB o mas puede usarse el INT4 de Meta.
- CPU recomendada: Xeon con AMX (Sapphire Rapids o posteriores) o procesador Intel/AMD con AVX-512 VBMI (Intel desde Ice Lake, AMD desde Zen 4).
- CPUs alternativas: con AVX-512 sin VBMI, solo AVX2 o en Mac con Apple Silicon, el autor recomienda Lemon Drop en su lugar por ser mas rapido en esas plataformas.
- GPU: no aplica; el modelo no funciona con llama.cpp ni transformers, y el motor es exclusivamente de CPU.
- Sistemas operativos: Linux sobre x86 de 64 bits, compilador C++ (g++ 13 o posterior) y Python 3.
- Despliegue: motor CPU-LLMs del repositorio de Lemonbuds (directorio `engines/glimmer`), con script de compilacion, test de kernels, descarga y verificacion de pesos; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,4 tokens/s sin contexto largo, 12,4 tokens/s tras 131.619 tokens de contexto, 23 tokens/s en codigo, 8-10 tokens/s en prosa y hasta 50-60 tokens/s en reescritura de textos largos. El autor advierte de variacion de hasta un 20 % en el rendimiento del servidor segun la hora.

## Comparativa con modelos similares

| Modelo | Tamano en memoria | Contexto | Fidelidad al original (KL x 1.000, texto plano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lemon Zest 30B 3-bit | 12,30 GB | hasta 131.072 (118.784 utiles) | 50,6 | Apache 2.0 | Hugging Face, motor CPU-LLMs |
| Lemon Drop 30B 3-bit | 12,95 GB | 65.536 utiles en 16 GB | 57,3 | Apache 2.0 | Hugging Face, motor CPU-LLMs |
| Muse Glimmer 1.5 30B INT4 (Meta) | 14,21 GB | no disponible | 67,8 | no disponible | Hugging Face, motor CPU-LLMs |
| Lemon Twist 30B 3-bit | mismo tamano que Zest | igual que Zest | no disponible (mas cercano al original en ingles y codigo) | Apache 2.0 | Hugging Face, motor CPU-LLMs |

Segun la model card, Lemon Zest se acerca mas al original en texto plano y en respuestas propias, mientras que Lemon Twist lo supera en ingles y codigo (26,6 frente a 36,1 en conversaciones de codigo; 64,1 frente a 68,9 en todas las categorias) y Zest gana en chat en otras lenguas (99,0 frente a 105,3).

## Limitaciones y advertencias

- Solo texto: la rama de vision del modelo original no esta incluida.
- Idioma: etiqueta oficial solo `en`; no hay evaluaciones publicadas de calidad en espanol u otras lenguas distintas de las pruebas de KL.
- Compatibilidad: no funciona con llama.cpp ni transformers; requiere el motor CPU-LLMs y, al menos, una copia del repositorio posterior al 25 de diciembre de 2026.
- Plataforma: esta optimizado para AMX y AVX-512 VBMI; en AVX2, Apple Silicon u otras CPUs el rendimiento relativo empeora frente a Lemon Drop.
- Riesgo de alucinacion: no se han publicado tasas; la model card senala un caso de respuesta incorrecta al limite de 768 tokens, lo que sugiere que el limite de generacion puede truncar razonamientos.
- Deriva de cuantizacion: los codigos de 3 bits degradan las probabilidades, aunque de forma medida (2,8 palabras por cada 1.000 pierden mas de la mitad de su probabilidad en el corpus de conversaciones).
- Reproducibilidad: el rendimiento del servidor del autor varia hasta un 20 % por horas de carga; las comparativas solo son fiables cuando las ejecuciones van intercaladas.
- Proyecto joven: 0 descargas y 0 likes en el momento de la consulta, creado el 26 de diciembre de 2026; el mantenimiento depende de un autor unico.
- Sin afiliacion ni aprobacion de Meta: el modelo no esta avalado por el fabricante del modelo base.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base por si impone condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Lemonbuds/Lemon-Zest-30B-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio del motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Motor especifico del modelo: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Registros de ejecuciones: https://github.com/Lemonbuds/CPU-llms/tree/main/results/runs
- Lemon Drop 30B 3-bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Lemon Twist 30B 3-bit: https://huggingface.co/Lemonbuds/Lemon-Twist-30B-3bit
- Pesos INT4 de Meta: https://huggingface.co/Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs
- Dataset de evaluacion basalt-quality-v2: https://huggingface.co/datasets/jesdga/basalt-quality-v2
