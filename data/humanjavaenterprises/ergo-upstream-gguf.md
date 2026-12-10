# HumanjavaEnterprises/Ergo-upstream-GGUF

## Resumen

Ergo-upstream-GGUF es una cuantizacion del modelo Ergo de Amazon, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parametros totales y unos 55.000 millones activos por token. El trabajo lo firma HumanjavaEnterprises y su objetivo es concreto: hacer que un modelo de escala frontera quepa y funcione en una sola GPU de 96 GB combinada con memoria RAM del sistema, usando llama.cpp estandar sin parches. El modelo base es Amazon-FMR/Ergo-bf16, publicado por Amazon, y esta version aplica una cuantizacion agresiva de aproximadamente 1,9 bits por peso en los expertos enrutados, mientras que el resto de tensores se mantiene en Q8_0.

La relevancia de esta ficha esta en la receta de despliegue: no se ha recortado ni podado nada del modelo original, se mantienen los 1,1 billones de parametros completos, y se documentan velocidades medidas de decodificacion de entre 7 y 21 tokens por segundo segun la configuracion de hardware. Ademas se publican evaluaciones reproducibles (perplejidad, GSM8K, MMLU, tasa de rechazos) que permiten juzgar el coste de la cuantizacion a 2 bits.

El repositorio ocupa 286,6 GB y se distribuye en siete ficheros GGUF. La licencia es la Amazon Ergo Open Weights License, que no es una licencia de codigo abierto convencional y debe revisarse antes de cualquier uso comercial. La fecha de creacion del repositorio es el 3 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); 256 expertos por capa segun la model card |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | Soportada por el modelo base; medidas de evaluacion a 8k; ejemplos de ejecucion con -c 32768 |
| Tipos de cuantizacion | IQ2_XXS en expertos enrutados (aproximadamente 1,9 bits por peso) con importance matrix; Q8_0 en el resto |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (other) |
| Formato de pesos | GGUF (7 ficheros, 286,6 GB); modelo base en BF16 y MXFP4 |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos: 1,1 billones de parametros totales de los que se activan unos 55.000 millones por token, con 256 expertos en cada capa MoE. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la model card del modelo base de Amazon, que no se ha incluido en la informacion proporcionada.

La innovacion tecnica de esta publicacion no esta en el modelo sino en la cuantizacion: se aplica una importance matrix calculada especificamente sobre este modelo y que cubre los 256 expertos de todas las capas MoE, lo que permite bajar los expertos enrutados a aproximadamente 1,9 bits por peso manteniendo el resto en Q8_0. El proceso, las herramientas y las evaluaciones son reproducibles desde el repositorio ergo-upstream del autor, de modo que la receta se puede repetir para cualquier checkpoint de Ergo. El binario requiere llama.cpp upstream en el commit ee467158 o posterior.

## Capacidades

- Generacion de texto conversacional: el modelo responde y rechaza del mismo modo que el modelo base, sin ajuste fino, fusion ni edicion de comportamiento.
- Razonamiento con modo thinking: el chat template incluye un modo de razonamiento que se puede activar o desactivar mediante chat-template-kwargs (enable_thinking); las evaluaciones publicadas se hicieron con razonamiento desactivado.
- Tool calling / function calling: forma parte del propio modelo; su chat template define un formato de llamada a herramientas con etiquetas ctrl3 y ctrl4, que el parser --jinja de llama.cpp interpreta, incluidas llamadas en paralelo. No se han probado las llamadas a herramientas en esta build.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.
- Razonamiento multi-paso y uso como agente: no documentado explicitamente en la informacion disponible; el soporte de tool calling es el unico indicio.

## Casos de uso

- Estacion de trabajo con una sola GPU de 96 GB: desplegar el modelo completo sin poda en una RTX PRO 6000 Blackwell Max-Q (96 GB) mas 256 GB de DDR5, con decodificacion de aproximadamente 7 tok/s, para tareas de generacion de texto de alta calidad donde la latencia no sea critica.
- Servicio conversacional de baja concurrencia: usar llama-server con -np 1 y contexto de 32k para un asistente interno que atiende una peticion cada vez, aprovechando que el modelo completo cabe en el hardware descrito.
- Evaluacion e investigacion de cuantizacion extrema: reproducir la receta de importance matrix sobre otros checkpoints de Ergo y comparar perplejidad, GSM8K y MMLU con las cifras publicadas (3,2526 de perplejidad, 96,4% en GSM8K, 82,6% en MMLU) para estudiar el coste de bajar a 2 bits por experto.
- Configuracion con dos GPU de 96 GB: repartir los expertos enrutados de las capas 1 a 30 entre dos tarjetas y anadir la cache de expertos para alcanzar aproximadamente 21 tok/s, adecuado para prototipos interactivos o demos en vivo.
- Pruebas de comportamiento y seguridad: el autor publica una puerta de evaluacion con 20 casos de rechazo (19/20 en las tres configuraciones), util para verificar que la cuantizacion no altera la politica de rechazo del modelo base antes de integrarlo en un producto.
- Integracion en pipelines basados en llama.cpp: al ejecutarse sobre llama.cpp upstream, cualquier herramienta construida sobre esa libreria puede cargar el modelo, lo que facilita incorporarlo a flujos existentes de generacion de texto sin cambiar de runtime.
- Analisis de tool calling: validar el formato de llamada a herramientas del chat template con el parser --jinja en un entorno controlado, dado que esta funcionalidad no se ha probado en esta build.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Perplejidad wikitext-2 (contexto 512, 150 fragmentos) | 3,2526 ± 0,0311 |
| GSM8K (250 problemas, greedy, razonamiento desactivado) | 241/250 = 96,4% |
| MMLU (500 preguntas, muestra con semilla, greedy, razonamiento desactivado) | 413/500 = 82,6% |
| Tasa de rechazos | 19/20 |
| Decodificacion, una GPU de 96 GB + RAM | 7,41 tok/s (mediana); 7,4 tok/s ponderado por tokens en las evaluaciones |
| Decodificacion, una GPU con cache de expertos (--moe-cache-mib 24000) | 16,87 tok/s (mediana); 16,4 tok/s ponderado |
| Decodificacion, dos GPU de 96 GB con cache de expertos | 20,98 tok/s (mediana); 20,0 tok/s ponderado |

Las cifras de las tres configuraciones con cache de expertos comparten pesos: perplejidad 3,2526 identica, GSM8K 241/250 o 243/250, MMLU 412/500, 414/500 o 413/500 segun la configuracion, y los mismos 19/20 rechazos. La comparacion MMLU entre la configuracion de una tarjeta con cache (412/500) y la de referencia (413/500) da un p de McNemar exacto de 1,0. No hay linea base en precision completa en la maquina de pruebas: los originales BF16 (2,2 TB) y MXFP4 (583 GiB) no caben en ella.

## Requisitos de hardware

- VRAM: aproximadamente 88 GB en uso con la configuracion de una tarjeta que mantiene los expertos de las capas 1 a 15 en GPU; aproximadamente 85 GB con cache de expertos; aproximadamente 82 + 84 GB con dos tarjetas.
- RAM del sistema: aproximadamente 180 GB con la configuracion de una tarjeta sin cache; aproximadamente 212 GiB de RAM fijada (pinned) y 215 GiB libres para la configuracion con cache de expertos; aproximadamente 130 GiB en la configuracion de dos tarjetas. La opcion -lm none es obligatoria con cache de expertos; con mmap la decodificacion cae a aproximadamente 1,5 tok/s.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q de 96 GB (una o dos). No se documentan pruebas con A100 ni H100.
- GPU de consumo: no cabe en ninguna GPU de consumo; el modelo completo necesita una tarjeta de 96 GB mas RAM del sistema.
- Opciones de despliegue: llama.cpp upstream (commit ee467158 o posterior) mediante llama-server; cualquier herramienta basada en llama.cpp puede cargarlo. No se mencionan vLLM, TGI, Ollama ni otras opciones.
- CPU y plataforma de referencia: Xeon w5-3525 de 16 nucleos con 256 GB de DDR5, -t 16, -ub 2048, -fa on.
- Latencia y throughput: 6-7 tok/s en chats cortos con una tarjeta; 7,4 tok/s ponderado en evaluaciones a 8k de contexto; 16,4-16,87 tok/s con cache de expertos; 20-20,98 tok/s con dos tarjetas y cache. El ajuste de velocidad sigue en curso.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-upstream-GGUF (esta ficha) | 1,1 B / 55B | Evaluado a 8k; ejecutable a 32k | IQ2_XXS + Q8_0, 286,6 GB | amazon-ergo-open-weights-license | GGUF en Hugging Face |
| Amazon-FMR/Ergo-bf16 | 1,1 B / 55B | no disponible | BF16, 2,2 TB | amazon-ergo-open-weights-license | Pesos BF16 en Hugging Face |
| Amazon-FMR/Ergo (MXFP4) | 1,1 B / 55B | no disponible | MXFP4, 583 GiB | amazon-ergo-open-weights-license | Pesos MXFP4 en Hugging Face |

Las tres variantes son el mismo modelo en distintas precisiones; la diferencia practica es el espacio que ocupan y el hardware necesario. No se dispone de datos de benchmarks de las versiones BF16 y MXFP4 en la informacion proporcionada, por lo que no es posible cuantificar la perdida de calidad de la cuantizacion a 2 bits frente a ellas. Tampoco se han proporcionado modelos comparables de otros fabricantes.

## Limitaciones y advertencias

- Perdida de precision no cuantificada: a aproximadamente 2 bits por peso de experto se espera cierta degradacion, pero no existe linea base en precision completa en la maquina de pruebas, asi que no se sabe cuanto se pierde en cada tarea.
- Contexto largo sin verificar: las evaluaciones se hicieron a 8k de contexto; el modelo base soporta contextos mayores, pero no se han probado en esta build.
- Tool calling no probado: el formato existe y el parser --jinja lo lee, pero las llamadas a herramientas no se han validado en esta cuantizacion.
- Idiomas: no hay informacion sobre los idiomas soportados ni sobre su calidad fuera del ingles.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion; al ser una cuantizacion sin ajuste fino, hereda el comportamiento del modelo base de Amazon, cuya model card no se ha incluido en la informacion disponible.
- Licencia restrictiva: la Amazon Ergo Open Weights License no es una licencia de codigo abierto estandar; hay que revisar LICENSE.md antes de cualquier uso comercial o redistribucion.
- Requisitos de RAM poco habituales: la configuracion con cache de expertos necesita aproximadamente 215 GiB de RAM libre y la opcion -lm none; con mmap el rendimiento se desploma a aproximadamente 1,5 tok/s.
- Concurrencia limitada: los ejemplos de despliegue usan -np 1, es decir, una sola peticion simultanea.
- Repositorio con muy poca traccion comunitaria: 1 like y 16.101 descargas en la fecha de consulta; conviene validar la build de forma independiente antes de usarla en produccion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Amazon-FMR/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio de receta, herramientas y evaluaciones: https://github.com/HumanjavaEnterprises/ergo-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/build/README.md
- Evaluaciones detalladas: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/EVALS.md
