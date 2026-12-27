# dgjy/Qwen4-35B-A3B-ZeroDRAM

## Resumen

Qwen4-35B-A3B-ZeroDRAM es una reempaquetado del modelo Qwen/Qwen4-35B-A3B preparado por el usuario dgjy para el runtime ZeroDRAM, un motor de inferencia disenado para ejecutar modelos MoE grandes en equipos sin GPU y con poca RAM. El archivo resultante ocupa 17,8 GB frente a los 114 GB de los pesos originales, y se carga dividiendo el modelo entre RAM y SSD. Segun el autor, los pesos han sido redondeados y reajustados por el compresor de ZeroDRAM, por lo que no son los pesos originales y no son compatibles con llama.cpp, Transformers ni otros programas.

El modelo base Qwen4-35B-A3B mantiene una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, con 256 expertos por capa y 40 capas de las cuales solo 8 expertos se usan por token. Tres de cada cuatro capas emplean un mecanismo de memoria de estado fijo en lugar de atencion, de modo que la longitud de la secuencia afecta poco al coste de inferencia.

La relevancia practica es que permite ejecutar un modelo de razonamiento de 35B en portatiles como un MacBook Air M4 de 16 GB sin tarjeta grafica. El autor reporta 25-31 tokens/s con un limite de 8 GB y hasta 5,5 tokens/s con solo 2 GB de RAM. Este archivo lee solo texto: se ha omitido la parte multimodal y la de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 40 capas, 256 expertos por capa, 8 activos por token; tres de cada cuatro capas con memoria de estado fijo en lugar de atencion |
| Parametros totales | 35.000 millones (base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Redondeo y reajuste propio mediante el compresor de ZeroDRAM; formato .zdram |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | .zdram (exclusivo de ZeroDRAM >= 3.0), 17,8 GB, SHA-256 e8234bdca288b2ac2db40c14cab9610dcaf598c1df24474017a9c82a4b3bf266 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos por capa y un ratio de activacion de 8 expertos por token (3B activos sobre 35B totales). Tres de cada cuatro capas sustituyen la atencion clasica por un mecanismo de memoria de tamano fijo, lo que amortigua el crecimiento de la latencia con la longitud de la secuencia. El archivo se ha generado por redondeo y reajuste de los pesos originales mediante el compresor de ZeroDRAM, no por cuantizacion Post-Training convencional (GGUF, AWQ, GPTQ). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

El runtime ZeroDRAM explota la dispersion de activaciones: cada token necesita solo 8 de los 256 expertos de cada capa y un fragmento reducido de la tabla de embeddings de las ultimas dos o tres palabras. El resto de expertos permanece en SSD hasta que se solicita. La opcion `--prefer 1`, que elige expertos ya cargados en memoria si su afinidad es casi equivalente, es la unica que altera ligeramente las respuestas.

## Capacidades

- Generacion de texto y razonamiento (modo pensamiento activable con `--think` o boton en la interfaz de chat).
- Razonamiento multi-turno con contexto extendido, favorecido por las capas de memoria de tamano fijo.
- Chat conversacional y generacion de codigo y texto en ingles, chino, italiano, frances, aleman y espanol.
- Servidor compatible con API de estilo OpenAI para integracion con programas externos (`serve qwen4-35b --open`).
- App de escritorio para macOS que descarga el archivo automaticamente.
- Solo texto: la parte multimodal para imagenes del modelo base esta excluida.
- Sin decodificacion especulativa: la parte para adivinar varios tokens esta excluida.
- No soporta tool calling ni function calling en esta distribucion.

## Casos de uso

- **Inferencia en portatiles sin GPU**: un MacBook Air M4 de 16 GB ejecuta el modelo con 25-31 tokens/s a un limite de 8 GB, permitiendo trabajo local con un modelo de 35B sin tarjeta grafica ni servidor.
- **Chat local via terminal o navegador**: el comando `serve qwen4-35b --open` levantа una interfaz de chat con API estilo OpenAI, util como asistente personal en maquinas de un solo usuario.
- **Procesado en equipos de borde con RAM limitada**: con un limite de 2 GB se mantienen 5,5 tokens/s, adecuado para respuestas cortas en dispositivos de bajo consumo o contenedores con cupo estricto de memoria.
- **Prototipado de agentes conversacionales**: la API compatible con OpenAI permite sustituir un endpoint remoto por uno local durante desarrollo, sin cuotas de tokens ni dependencia de red.
- **Generacion de codigo y documentacion multilingue**: el modelo cubre espanol, frances, aleman, italiano, chino e ingles, lo que permite redactar borradores o traducir entre esos idiomas en local.
- **Servicio batch sobre textos largos**: las capas de memoria de tamano fijo evitan degradacion de latencia con secuencias extensas, lo que resulta util para resumen de documentos o analisis de logs.
- **Entornos aislados sin salida a internet**: al requerir solo el archivo de 17,8 GB y el runtime ZeroDRAM, se puede operar en redes aisladas donde no se permite subir datos a servicios en la nube.

## Benchmarks y rendimiento

Datos del autor (ZeroDRAM, `docs/results.md`) frente al modelo original:

| Modelo | Tamano | Divergencia | Loss | MMLU (489 preguntas) |
|---|---|---|---|---|
| Original Qwen4-35B-A3B | 114 GB | 0 | 2.063 | 77,7 % |
| Este archivo | 17,8 GB | 0,213 | 2.083 | 76,9 % |

Rendimiento en un MacBook Air M4 de 16 GB sin ventilador, servidor persistente:

| Limite de RAM | Tokens/s | Primer token |
|---|---|---|
| 8 GB | 25-31 | 0,4-0,9 s |
| 6 GB | 21 | 1,2 s |
| 4 GB | 15 | 1,5 s |
| 3 GB | 11 | 1,6 s |
| 2 GB | 5,5 | 1,7 s |
| 1 GB | 1,5 | 2,3 s |
| 4 GB con `--prefer 1` | 21 | 1,5 s |
| 3 GB con `--prefer 1` | 19 | 1,6 s |

La divergencia es mayor que la de otros modelos de la familia ZeroDRAM, sobre todo en textos enciclopedicos y en idiomas distintos del ingles (0,33-0,40), mientras loss y MMLU se mantienen cercanos al original. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **RAM**: entre 1 GB y 8 GB como limite configurable; el autor recomienda 8 GB para 25-31 tokens/s y funciona desde 1 GB con 1,5 tokens/s.
- **Almacenamiento**: 17,8 GB en SSD rapido interno al equipo; ni el proceso ni el archivo se conciben sin disco de lectura rapida.
- **GPU**: no requiere GPU; el autor reporta un MacBook Air M4 de 16 GB sin ventilador como plataforma de referencia.
- **SO**: macOS (app de escritorio) y macOS/Linux via terminal con `build.sh`.
- **Motor**: exclusivamente ZeroDRAM >= 3.0; no compatible con llama.cpp, Ollama, vLLM, TGI ni Transformers.
- **Latencia**: primer token de 0,4 a 2,3 s segun limite de RAM; throughput de 1,5 a 31 tokens/s.
- **Opcion `--prefer 1`**: mejora el throughput con el mismo limite de RAM (por ejemplo 3 GB pasa de 11 a 19 tokens/s) a cambio de variar ligeramente las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Runtime | Divergencia vs. original |
|---|---|---|---|---|---|---|
| dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B (3B activos) | no disponible | no disponible | Apache-2.0 | ZeroDRAM | 0,054 |
| dgjy/Qwen4-35B-A3B-ZeroDRAM | 35B (3B activos) | 17,8 GB | no disponible | Apache-2.0 | ZeroDRAM | 0,213 |
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) | 114 GB | no disponible | Apache-2.0 | Transformers, vLLM, etc. | 0 |

No se dispone de comparativa con modelos de la misma categoria fuera de la familia ZeroDRAM en la informacion proporcionada. El autor indica que si se busca la copia mas fiel al original conviene Qwen3-30B-A3B-Instruct-2507-ZeroDRAM por su divergencia de 0,054 frente a 0,213 de este archivo.

## Limitaciones y advertencias

- **No son los pesos originales**: los pesos de Qwen/Qwen4-35B-A3B han sido redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas pueden diferir de las del modelo base.
- **Divergencia elevada en textos enciclopedicos e idiomas no ingleses**: 0,33-0,40 frente a 0,213 global, lo que implica mayor riesgo de alucinacion en ese tipo de contenido.
- **Exclusividad de runtime**: solo funciona con ZeroDRAM >= 3.0; no es utilizable con llama.cpp, Ollama, vLLM, TGI ni Transformers.
- **Multimodalidad eliminada**: la parte de vision del modelo base se ha omitido; el modelo procesa solo texto.
- **Sin decodificacion especulativa**: se ha excluido la parte que predice varios tokens de golpe, lo que reduce el throughput frente al modelo original.
- **No verificado por el fabricante**: no esta revisado ni avalado por Alibaba ni por el equipo de Qwen.
- **Dependencia de SSD rapido**: el rendimiento cae drasticamente si el archivo reside en discos lentos o unidades externas.
- **Solo 1 like y 0 descargas en el momento de escribir la ficha**: se trata de una distribucion recien publicada (creada el 24 de diciembre de 2026) sin aval comunitario consolidado.
- **Licencia Apache-2.0**: permite uso comercial, pero conviene revisar el archivo `LICENSE` y las modificaciones declaradas (redondeo y reajuste de pesos, exclusion de vision y de decodificacion especulativa).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados y metricas: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#qwen4-35b
- App para macOS: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Alternativa con menor divergencia (Qwen3-30B-A3B-Instruct-2507-ZeroDRAM): https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
