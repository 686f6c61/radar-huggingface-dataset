# fraQtl/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B es un modelo de lenguaje desarrollado por NVIDIA, distribuido originalmente en formato BF16 bajo el identificador `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. Esta ficha documenta la version cuantizada a GGUF publicada por el usuario fraQtl, pensada para su ejecucion con llama.cpp en hardware de consumo. El modelo base cuenta con 7.518.069.290 parametros totales, lo que lo situa en la franja de los modelos de aproximadamente 7.500 millones de parametros.

La relevancia de esta publicacion concreta reside en el trabajo de cuantizacion: el autor compara su fichero Q4_K (5.060.482.208 bytes) con la cuantizacion oficial de NVIDIA Q4_K_M (6.180.446.208 bytes) y con la de unsloth UD-Q4_K_XL (5.060.482.240 bytes), midiendo la desviacion de respuestas respecto al modelo original en BF16 sobre MMLU-Pro y el rendimiento en tool calling sobre BFCL v4. El resultado es un fichero un 18,1 % mas pequeno que el Q4_K_M de NVIDIA que reduce a menos de la mitad las respuestas alteradas respecto al original.

El repositorio incluye unicamente los pesos del modelo de lenguaje: el proyector de vision no esta incluido, por lo que las capacidades multimodales del modelo base no estan disponibles en esta distribucion. La licencia declarada es openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (fichero publicado); el modelo base se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, posible mezcla de expertos ni composicion del dataset de entrenamiento). El dato objetivo es el recuento de parametros del fichero safetensors del modelo base: 7.518.069.290 parametros. Tampoco se documentan en la informacion proporcionada las etapas de alineacion (RLHF, DPO u otras) ni el volumen de tokens de entrenamiento.

Lo que si esta documentado con detalle es el proceso de cuantizacion de esta publicacion. El autor parte del mapa de tipos de tensores del fichero UD-Q4_K_XL de unsloth (32 bytes mas pequeno que el de unsloth) y construye una matriz de importancia a partir de una mezcla propia de calibracion con conversaciones y llamadas a herramientas. Sobre ese mapa aplica un paso de redondeo propio a los tensores que representan aproximadamente el 55 % de los bytes del fichero; el resto, incluida la cabeza de salida con embeddings atados, conserva los codigos estandar de llama.cpp. Un build de control sin el redondeo de fraQtl altera 1.106 respuestas frente a las 1.150 de este fichero, diferencia no significativa (p = 0,21), lo que indica que la mejora frente al Q4_K_M de NVIDIA proviene del mapa de tipos y de la calibracion, no del redondeo.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como conversacional y se ha evaluado con decodificacion greedy sobre preguntas de opcion multiple.
- Tool calling / function calling: evaluado sobre BFCL v4 con 1.240 prompts, con una puntuacion de 1.112 para este fichero.
- Razonamiento y conocimiento general: medido sobre MMLU-Pro con 12.032 preguntas; el fichero cuantizado obtiene 4.894 respuestas correctas frente a 4.992 del modelo BF16 original.
- Capacidades de vision: el modelo base dispone de proyector de vision, pero no esta incluido en este repositorio, por lo que no estan disponibles en esta distribucion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional: el fichero Q4_K de 5,06 GB cabe en GPUs de consumo con 8 GB o mas de VRAM y permite ejecutar un modelo de 7.500 millones de parametros en llama.cpp sin depender de servicios en la nube.
- Agentes con llamadas a herramientas: la puntuacion de 1.112 sobre BFCL v4, a la par de las cuantizaciones de NVIDIA y unsloth, lo hace adecuado para pipelines de agentes que invocan APIs y funciones estructuradas en produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta metodologia y resultados frente a dos alternativas, lo que lo convierte en una referencia util para quien necesite elegir un fichero GGUF con criterios medibles y no solo por tamano.
- Prototipado en estaciones de trabajo sin GPU dedicada: al ser GGUF, puede ejecutarse en CPU con llama.cpp, lo que permite validar flujos conversacionales y de tool calling antes de invertir en hardware.
- Respuestas a preguntas de opcion multiple y tareas de conocimiento: con 4.894 aciertos sobre 12.032 en MMLU-Pro, es utilizable para clasificacion y seleccion de respuestas en dominios generales, siempre con verificacion posterior.
- Integracion en entornos con restricciones de memoria: el ahorro del 18,1 % frente al Q4_K_M de NVIDIA reduce el espacio en disco y la memoria necesaria, relevante en despliegues con varios modelos cargados o en dispositivos con VRAM limitada.

## Benchmarks y rendimiento

Resultados publicados por el autor del repositorio, decodificacion greedy con llama.cpp y el mismo harness para todos los ficheros.

| Fichero | Bytes | Respuestas alteradas vs BF16 original (MMLU-Pro) | Respuestas correctas (MMLU-Pro) | BFCL v4 (1.240 prompts) |
|---|---|---|---|---|
| BF16 original | no disponible | 0 | 4.992 | no disponible |
| NVIDIA Q4_K_M | 6.180.446.208 | 2.522 | 4.819 | 1.121 |
| unsloth UD-Q4_K_XL | 5.060.482.240 | 1.031 | 4.980 | 1.115 |
| fraQtl Q4_K (este repo) | 5.060.482.208 | 1.150 | 4.894 | 1.112 |

El autor senala que la diferencia frente al Q4_K_M de NVIDIA es significativa (p = 3,4e-180) y se mantiene en la mitad preestablecida del conjunto de evaluacion (260 frente a 978). Frente al fichero de unsloth, este fichero altera mas respuestas (1.150 frente a 1.031) y acierta menos (4.894 frente a 4.980). En BFCL, las tres cuantizaciones se consideran equivalentes bajo un margen de no inferioridad preestablecido.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 5.060.482.208 bytes (aproximadamente 4,7 GiB); con la cache KV y el contexto, un despliegue practico requiere del orden de 6 a 8 GB de memoria, aunque el autor no publica cifras de consumo en ejecucion.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el fichero es apto para GPUs de consumo con 8 GB o mas de VRAM.
- GPU de consumo: si, cabe en tarjetas de 8 GB en adelante; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp es el runtime con el que se han generado todos los resultados; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fraQtl Q4_K (este repo) | 7.518.069.290 (modelo base) | no disponible | GGUF Q4_K | openmdw-1.1 | 4.894 aciertos en MMLU-Pro; BFCL 1.112 |
| NVIDIA Q4_K_M | 7.518.069.290 (modelo base) | no disponible | GGUF Q4_K_M | openmdw-1.1 | 4.819 aciertos en MMLU-Pro; BFCL 1.121; 6,18 GB |
| unsloth UD-Q4_K_XL | 7.518.069.290 (modelo base) | no disponible | GGUF Q4_K_XL | openmdw-1.1 | 4.980 aciertos en MMLU-Pro; BFCL 1.115; 5,06 GB |

Las tres opciones son cuantizaciones del mismo modelo base, por lo que comparten parametros y licencia; las diferencias estan en el tamano del fichero y en la fidelidad medida frente al BF16 original.

## Limitaciones y advertencias

- El repositorio no incluye el proyector de vision: las capacidades multimodales del modelo base no estan disponibles.
- La ficha del autor reconoce que este fichero altera mas respuestas que el de unsloth (1.150 frente a 1.031) y acierta menos en MMLU-Pro (4.894 frente a 4.980), por lo que no es la opcion mas fiel al original.
- Los resultados se han medido con decodificacion greedy y un unico harness; no se documentan otros regimenes de decodificacion ni temperaturas.
- El autor indica que el metodo de redondeo solo se aplica parcialmente en este fichero y que los resultados describen exclusivamente este fichero.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento multilingue en la informacion proporcionada.
- La licencia openmdw-1.1 debe revisarse antes de un uso comercial; el campo `license` de la model card figura como `other`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados publicados.
- Los datos de la model card son afirmaciones del autor del repositorio y no han sido verificados de forma externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Cuantizacion oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Cuantizacion de unsloth: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
