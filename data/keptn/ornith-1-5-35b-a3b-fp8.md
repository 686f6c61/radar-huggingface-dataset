# keptn/ornith-1.5-35b-a3b-fp8

## Resumen

Ornith 1.5 35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Ornith, construido sobre Qwen3.5 (Apache 2.0) y afinado especificamente para tareas de programacion y flujos de trabajo con agentes. Cuenta con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que le permite mantener una ventana de contexto de 262.144 tokens con un coste computacional contenido. La ficha que nos ocupa no es el modelo original, sino una cuantizacion IQ8R (int8) realizada por el usuario keptn para el motor de inferencia radiance 2.0.0 sobre GPUs AMD RDNA4.

El archivo resultante ocupa 35,04 GiB y empaqueta los pesos en un unico fichero `.rad`, con cuantizacion int8 en el tronco, los expertos, las activaciones y la cabeza de salida, aplicando rotacion de Hadamard sobre bloques de 128 y escalas bf16 por fila o por bloque de 128 pesos. Incluye decodificacion especulativa mediante la propia cabeza MTP (multi-token prediction) del modelo con 3 tokens de borrador.

La relevancia de esta publicacion es doble: por un lado, demuestra que un MoE de 35B puede servirse en dos tarjetas de 32 GB (probado en dos Radeon AI PRO R9700) manteniendo una calidad muy cercana al original en bf16 (KL medio de 0,00390 sobre MT-Bench); por otro, es un ejemplo practico de cuantizacion int8 de alta fidelidad para el ecosistema ROCm/RDNA4, un terreno tradicionalmente menos cubierto que el de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, basada en Qwen3.5; incluye cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R (int8 con rotacion de Hadamard sobre 128; tronco: una escala u8 por 256 pesos bajo una escala bf16 por fila; expertos: una escala bf16 por 128 pesos; activaciones int8; lm_head int8 con escala bf16 por 128 pesos). Existe tambien una variante W4A8 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario del motor radiance 2.0.0); el modelo base se distribuye en safetensors/bf16 y FP8 |
| Tamano del archivo | 35,04 GiB |
| Entradas | Texto e imagen |
| Version | 2.0 (2026-11-15) |
| Motor requerido | radiance 2.0.0 o superior |

## Arquitectura y entrenamiento

El modelo base Ornith 1.5 35B-A3B es un transformer con mezcla de expertos construido sobre Qwen3.5, con 35B parametros totales y unos 3B activos por token. Incorpora una cabeza MTP (multi-token prediction) que se reutiliza en esta cuantizacion como mecanismo de decodificacion especulativa con 3 tokens de borrador, lo que acelera la generacion sin necesidad de un modelo drafter separado. El modelo esta afinado para razonamiento, programacion y trabajo con agentes, y admite entradas de texto e imagen.

La cuantizacion IQ8R aplicada por keptn reduce los pesos a int8 mediante rotacion de Hadamard sobre bloques de 128 elementos, una tecnica que reparte los valores atipicos entre dimensiones para minimizar el error de cuantizacion. El tronco usa una escala u8 por cada 256 pesos bajo una escala bf16 por fila, mientras que los expertos y la cabeza de salida emplean una escala bf16 por cada 128 pesos. Las activaciones tambien se cuantizan a int8. Segun la model card, no se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activado por defecto y desactivable por peticion mediante `chat_template_kwargs`.
- Programacion: el modelo esta afinado especificamente para codigo, con ajustes de muestreo recomendados propios (temperatura 0,6 y sin penalizacion de presencia).
- Vision: acepta imagenes como entrada (pipeline image-text-to-text), aunque la model card advierte que las imagenes no se han comparado con HF transformers en esta version.
- Razonamiento con cadenas largas: con thinking activado, las tareas dificiles pueden requerir mas de 32.000 tokens de salida.
- Decodificacion especulativa nativa mediante la cabeza MTP del propio modelo (3 tokens de borrador).
- Contexto largo de 262.144 tokens, con soporte de hasta 8 secuencias concurrentes a longitud completa en dos tarjetas.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo esta descrito como "tuned for coding and agent work", lo que sugiere capacidad para flujos de agente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD o en asistentes de IDE para generar, revisar y corregir codigo, aprovechando su ajuste especifico para programacion y sus ajustes de muestreo recomendados (temperatura 0,6, sin penalizacion de presencia).
- Agentes autonomos multi-paso: con 262.144 tokens de contexto y modo thinking, puede mantener el estado de tareas largas que requieren planificacion, ejecucion de herramientas y verificacion de resultados a lo largo de muchas iteraciones.
- Analisis de repositorios completos: la ventana de contexto permite cargar ficheros y documentacion extensos en una sola sesion, util para auditorias de codigo, generacion de documentacion tecnica o migraciones de bases de codigo grandes.
- Razonamiento sobre documentos e imagenes: al aceptar entradas de imagen, puede emplearse en tareas de extraccion de informacion de capturas, diagramas o documentacion escaneada combinada con texto.
- Despliegue en infraestructura AMD on-premise: gracias a su formato `.rad` y al soporte de radiance sobre RDNA4, encaja en entornos con GPUs Radeon AI PRO R9700 donde no se dispone de hardware NVIDIA, sirviendo APIs de inferencia internas.
- Atencion al cliente tecnica especializada: con contexto largo y capacidad de razonamiento, puede gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta.
- Generacion de codigo con latencia controlada: los 70-103 tokens por segundo medidos en dos tarjetas con 3 tokens MTP lo hacen viable para autocompletado y generacion interactiva en entornos de dos GPUs.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta una evaluacion de fidelidad de la cuantizacion frente al original en bf16 sobre las 80 preguntas de MT-Bench (ambos turnos, 42.305 tokens de respuesta, thinking desactivado):

| Metrica | Este archivo (IQ8R) | keptn/ornith-1.5-35b-a3b-w4a8 |
|---|---|---|
| KL medio | 0,00390 | 0,0122 |
| KL percentil 99 | 0,0466 | 0,140 |
| Token top identico | 98,2% | 96,7% |
| Ratio de perplejidad | x1,000 | x1,003 |

Rendimiento medido en dos Radeon AI PRO R9700 con radiance 2.0.0, KV en i8, greedy y 3 tokens MTP: 70,1 y 102,8 tokens por segundo sobre dos prompts cortos. La model card advierte que la velocidad solo se ha comprobado con dos prompts cortos y que BetterBench no se ha ejecutado aun en radiance 2.0.

## Requisitos de hardware

- VRAM: el archivo de pesos ocupa 35,04 GiB; con KV cache i8 a 262.144 tokens y 8 secuencias, el consumo adicional es de 11,57 GiB por tarjeta en configuracion de dos GPUs.
- Una sola tarjeta no es posible: el fichero de 35 GiB no cabe en una GPU de 32 GB.
- Configuracion probada: dos Radeon AI PRO R9700 (32 GB cada una) con tensor parallelism 2 y p2p activado.
- Configuracion de cuatro tarjetas: soportada mediante `tp: 4`, aunque no probada en radiance 2.0.
- Motor de despliegue: exclusivamente radiance 2.0.0 o superior, distribuido como imagen Docker `stilldeadcode/radiance:2.0.0`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Ecosistema: ROCm sobre AMD RDNA4; no se menciona soporte para NVIDIA ni para GPUs de consumo.
- Throughput: 70,1-102,8 tokens por segundo en dos tarjetas con 3 tokens especulativos; latencia no reportada de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| keptn/ornith-1.5-35b-a3b-fp8 (IQ8R) | 35B | 3B | 262.144 | `.rad` / radiance 2.0 (AMD RDNA4) | MIT | Publico en HF, 106 descargas |
| keptn/ornith-1.5-35b-a3b-w4a8 | 35B | 3B | no disponible | `.rad` / radiance | MIT | Publico en HF; mayor error de cuantizacion (KL medio 0,0122) |
| ornith-ai/Ornith-1.5-35B-A3B (bf16) | 35B | 3B | 262.144 | safetensors / HF transformers | MIT | Modelo base de referencia |

No se dispone de datos de benchmarks que permitan comparar el rendimiento bruto de Ornith 1.5 35B-A3B con otros MoE de tamano similar; la comparativa disponible se limita a variantes de cuantizacion del mismo modelo.

## Limitaciones y advertencias

- No cabe en una sola GPU: requiere al menos dos tarjetas de 32 GB, lo que excluye GPUs de consumo.
- Dependencia total del motor radiance 2.0.0 o superior y del ecosistema AMD RDNA4; el formato `.rad` no es portable a otros motores.
- La evaluacion de velocidad se basa en dos prompts cortos; no hay mediciones de throughput sostenido ni de latencia bajo carga real.
- Las imagenes no se han comparado con HF transformers en esta version, por lo que la fidelidad de la cuantizacion en el procesamiento visual no esta validada.
- Con thinking activado, las tareas dificiles pueden superar los 32.000 tokens de salida, lo que incrementa coste y latencia.
- La configuracion de cuatro tarjetas no se ha probado en radiance 2.0.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados del modelo base.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar el fichero LICENSE del repositorio original (github.com/ornith-ai/Ornith-1) y las condiciones de la imagen Docker de radiance para despliegues en produccion.
- El repositorio se renombro desde `keptn/ornith-1.5-35b-a3b-fp8`; la version 1.1 usaba FP8 en bloques de 128x128 y solo esta disponible mediante la revision `v1.1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/ornith-1.5-35b-a3b-fp8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante W4A8: https://huggingface.co/keptn/ornith-1.5-35b-a3b-w4a8
- Repositorio del modelo original: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
