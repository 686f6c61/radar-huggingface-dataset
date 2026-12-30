# flintglass/PrismC-9B-GGUF

## Resumen

PrismC-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismC-9B, un especialista en programacion de sistemas en ISO C17 desarrollado por flintglass. Se trata de un ajuste fino mediante PEFT LoRA sobre Qwen/Qwen3.5-9B, entrenado exclusivamente con el corpus sintetico flintglass/PrismC-Hard-Corpus, cuyas soluciones fueron compiladas y ejecutadas en vivo con GCC bajo el estandar C17 y con comprobacion de comportamiento indefinido (UBSan) y tratamiento de avisos como errores.

Su relevancia radica en que demuestra que un ajuste fino especifico de dominio sobre un modelo denso de 9B parametros puede superar en tareas de C17 verificado a modelos mucho mayores, incluidos modelos MoE de 120B o densos de 31B en algunos ejes, con un coste de inferencia y un numero de tokens generados notablemente menor. La version GGUF incluida en este repositorio pesa 5,7 GB (archivo Q4_K_M de 5,29 GB) y esta pensada para ejecutarse en llama.cpp y Ollama, lo que permite desplegarla en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso de llama.cpp emplea -c 8192 |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismC-9B-Q4_K_M.gguf, 5,29 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa del Qwen/Qwen3.5-9B y se adapta mediante PEFT LoRA, cuyo adaptador se publica por separado en flintglass/PrismC-9B. El entrenamiento se realizo sobre el dataset sintetico flintglass/PrismC-Hard-Corpus, generado con el modelo google/gemma-4-26b-a4b-it (licencia Apache-2.0) y filtrado mediante un bucle de verificacion en vivo: cada solucion se compila con GCC usando las opciones -std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm y se ejecuta contra pruebas unitarias visibles y pruebas adversarias ocultas.

La seleccion de checkpoint se hizo exclusivamente mediante el conjunto de validacion (best_epoch=2), evitando fuga de informacion del conjunto de test. El resultado es un modelo orientado a producir codigo C17 que compila sin avisos y sin fallos del sanitizador de comportamiento indefinido, con una reduccion del 26,1% en el numero medio de tokens generados respecto al modelo base. No se documenta en la informacion disponible el uso de RLHF ni de DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de codigo C17 estandar y de biblioteca estandar de C.
- Razonamiento sobre problemas de sistemas y algoritmos implementados en C.
- Produccion de codigo que compila sin avisos bajo -Wall -Wextra -Werror -Wshadow.
- Reduccion de comportamiento indefinido: el entrenamiento penaliza soluciones que disparan UBSan.
- Cumplimiento estricto del estandar C17 (uso de la opcion -std=c17).
- Capacidad conversacional segun los tags del modelo en el Hub.
- Compatibilidad con endpoints y con el ecosistema llama.cpp y Ollama.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion automatica de implementaciones C17 en pipelines de verificacion continua: el modelo puede integrarse en un paso de CI que recibe una especificacion funcional y devuelve un fuente que se compila con -Werror y se valida con UBSan antes de aceptar el commit, aprovechando su tasa de compilacion sin avisos del 76,7%.
- Tutorizacion para desarrolladores de sistemas: el ajuste penaliza escrituras fuera de limites y desbordamientos, por lo que resulta idoneo para explicar o corregir codigo que falla con UBSan y para ensenar patrones seguros de C17.
- Migracion y modernizacion de codigo C: reescritura de fragmentos que usan construcciones permisivas hacia C17 estricto con compilacion limpia de avisos.
- Generacion de algoritmos y estructuras de datos autoconcatenas: el corpus de entrenamiento cubre cabeceras estandar y algoritmos, ambito en el que el modelo muestra su mayor tasa de acierto (54,9% visible, 28,1% oculta).
- Despliegue local en puesto de trabajo: con el archivo Q4_K_M de 5,29 GB puede servirse con llama-server o con Ollama en una maquina de desarrollo, con un consumo de tokens medio de 881, lo que abarata la generacion.
- Evaluacion comparativa interna de modelos: la existencia de una bateria de pruebas con resultados publicados permite usar el modelo como referencia (baseline) de calidad para modelos de codigo en C dentro de una organizacion.
- Asistencia en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse en local via llama.cpp u Ollama con licencia Apache-2.0, el codigo fuente no sale del perimetro corporativo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto hard_test (n=313), comparando el modelo entrenado con el base identico y con otros modelos de referencia:

| Modelo | Pass@1 C17 (Werror + UBSan) | Compilacion sin avisos | Pass visible | Pass oculta | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 43,13% | 78,0% | 73,8% | 43,1% | 1310,6 |
| DeepSeek-V3.2 | 37,06% | 73,2% | 60,4% | 37,1% | 1117,7 |
| PrismC-9B (9B denso) | 28,12% | 76,7% | 54,9% | 28,1% | 881,0 |
| Qwen3.8-27B | 24,28% | 50,2% | 43,5% | 24,3% | 1600,4 |
| GPT-OSS-120B | 17,57% | 26,2% | 26,8% | 17,6% | 1952,5 |
| Qwen3.6-35B-A3B | 14,06% | 34,8% | 26,5% | 14,1% | 1586,9 |
| Base identico (Qwen/Qwen3.5-9B) | 7,99% | 42,8% | 17,6% | 8,0% | 1191,4 |

Puntos clave reportados: mejora de +20,13 puntos en Pass@1 respecto al base, paso de 42,8% a 76,7% en tasa de compilacion sin avisos, mejora en pass visible (17,6% a 54,9%) y oculta (8,0% a 28,1%), y reduccion del 26,1% en tokens medios generados (1191,4 a 881,0). No se han publicado en la informacion disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia con el unico archivo publicado, Q4_K_M (5,29 GB): cabe en tarjetas consumer de 8 GB de VRAM (RTX 3060 8 GB, RTX 4060, RTX 2070) siempre que se deje margen para la ventana de contexto; en 6 GB el margen es muy justo y conviene reducir el contexto.
- Tarjetas recomendadas: RTX 4090, RTX 3090 o RTX 4080 para uso comodo con contextos largos; A100 40/80 GB o H100 para despliegues concurrentes en servidor.
- Despliegue: llama.cpp (llama-server -hf flintglass/PrismC-9B-GGUF:Q4_K_M --port 8080 -c 8192) y Ollama (ollama run hf.co/flintglass/PrismC-9B-GGUF:Q4_K_M). Al ser un GGUF, tambien es compatible con cualquier runtime basado en llama.cpp.
- No se documentan en la informacion disponible valores medidos de latencia ni de throughput en tokens por segundo; como referencia indirecta, la model card reporta una media de 881 tokens generados por solucion, un 26,1% menos que el modelo base.
- Para cuantizaciones distintas de Q4_K_M seria necesario cuantizar el adaptador o el modelo a partir del adaptador PEFT publicado, ya que este repositorio solo incluye la variante Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 C17 | Compilacion sin avisos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismC-9B (este) | 9B denso | No disponible | 28,12% | 76,7% | Apache-2.0 | GGUF y adaptador PEFT |
| Qwen/Qwen3.5-9B (base) | 9B denso | No disponible | 7,99% | 42,8% | No disponible en la informacion | Hub de Qwen |
| Qwen3.8-27B | 27B denso (segun nomenclatura) | No disponible | 24,28% | 50,2% | No disponible en la informacion | Hub de Qwen |
| DeepSeek-V3.2 | No disponible | No disponible | 37,06% | 73,2% | No disponible en la informacion | Disponible via API/proveedor |
| Gemma-4-31B-IT | 31B (dense segun nomenclatura) | No disponible | 43,13% | 78,0% | No disponible en la informacion | Hub de Google |

La comparativa solo es valida dentro de la distribucion evaluada (C17 puro con biblioteca estandar); los modelos mayores logran mejor Pass@1 absoluto, pero con un coste por token y por consulta mucho mayor, y el modelo de 9B mantiene una tasa de compilacion sin avisos proxima a Gemma-4-31B-IT con un 32,8% menos de tokens generados.

## Limitaciones y advertencias

- La evaluacion se limita a problemas sinteticos de C17 puro con cabeceras de la biblioteca estandar; los sistemas de construccion multiarchivo, sockets POSIX y bibliotecas de terceros quedan fuera de la distribucion evaluada, como admite el propio autor.
- Los resultados provienen de un unico conjunto de pruebas (n=313) generado de forma sintetica, lo que puede inducir sobreajuste a ese estilo de enunciados y no garantiza generalizacion a codigo real de produccion.
- El dataset de entrenamiento lo genera otro modelo (google/gemma-4-26b-a4b-it), por lo que puede heredar sesgos y errores del generador, aunque el filtrado con GCC y UBSan reduce el riesgo de codigo incorrecto.
- Riesgo de alucinacion de APIs no presentes en la biblioteca estandar o de comportamientos no definidos por el estandar, no detectados por la bateria de pruebas.
- No se documentan los idiomas soportados; todas las evidencias de entrenamiento y evaluacion son en ingles, y no hay garantia de calidad en castellano u otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero no se detalla la procedencia de los pesos del modelo base Qwen/Qwen3.5-9B en la informacion proporcionada; convendria revisar la licencia del modelo base antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-30, por lo que no existe validacion independiente de terceros; la evaluacion publicada es autoinformada y no ha sido reproducida externamente.
- No se documentan en la informacion disponible el contexto maximo nativo ni si el modelo dispone de modo de razonamiento explicito con etiquetas think, que en la familia base podrian existir; el ejemplo del autor usa 8192 tokens de contexto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismC-9B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismC-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo generador del corpus (referenciado en la model card): google/gemma-4-26b-a4b-it
- Otros modelos de la comparativa (referenciados en la model card): google/gemma-4-31b-it, deepseek/deepseek-v3.2, qwen/qwen3.5-27b, openai/gpt-oss-120b, qwen/qwen3.5-35b-a3b
