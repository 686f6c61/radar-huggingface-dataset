# Maximilian228/Geode-Qwen4-35B-A3B

## Resumen

Geode-Qwen4-35B-A3B es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B, publicado por el usuario Maximilian228 para su uso exclusivo dentro de Geode, una aplicacion Android que ejecuta modelos de lenguaje completamente en el dispositivo, sin nube ni cuenta de usuario. El modelo base, desarrollado por el equipo Qwen, es un transformer de mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones activos por token, al que se suma una tabla de embeddings n-gram de 20 000 millones de parametros. Dispone de 40 capas (30 Gated DeltaNet y 10 de atencion dispersa con indexador), cuatro flujos residuales con compuerta y 256 expertos, de los que 8 responden por token junto a uno compartido.

La relevancia de este paquete radica en que comprime un modelo de esa escala hasta 42 GB (o 33,1 GB con la tabla n-gram en q4) mediante cuantizacion GPTQ de 4 bits, lo que permite ejecutarlo desde almacenamiento flash en telefonos de 64 bits con 12 GB de RAM o mas. No es un formato generico: los pesos usan el formato propietario de Geode (`geode.v2.json`) y no cargan en otros runtimes como llama.cpp o vLLM. El modelo base fue entrenado para 1 048 576 tokens de contexto, aunque la aplicacion limita la ventana a 131 072 para mantener la cache dentro de la memoria de un movil.

El pack incluye ademas una capa de borrador MTP (multi-token prediction) para decodificacion especulativa, un codificador de vision opcional de 486 MB y un complemento opcional de 177 KB que reduce el numero de rechazos del modelo actuando sobre las activaciones. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet, 10 atencion dispersa con indexador), 4 flujos residuales con compuerta, 256 expertos (8 activos + 1 compartido) |
| Parametros totales | 40 960 millones (35 000 M del modelo + 20 000 M de la tabla n-gram de embeddings) |
| Parametros activos | 3000 millones por token |
| Longitud de contexto | 1 048 576 tokens en entrenamiento; 131 072 tokens en la app Geode |
| Tipos de cuantizacion | q4i GPTQ (enteros de 4 bits con escala FP8 por cada 16 y escala por matriz), q8, FP8, bf16, f32 |
| Idiomas soportados | No disponible (la model card menciona evaluacion en ingles, ucraniano, aleman, polaco y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de Geode (`geode.v2.json`); no es GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion dispersa provistas de un indexador, en una proporcion de 30 a 10 sobre un total de 40 capas. La mezcla de expertos cuenta con 256 expertos por capa, de los que 8 se activan por token mas uno compartido, y el modelo incorpora cuatro flujos residuales con compuerta que se suman a la salida de cada capa. La tabla de embeddings n-gram de 20 000 millones de parametros constituye una innovacion destacable: solo se leen unas pocas filas por token, lo que permite mantenerla en almacenamiento flash y leerla bajo demanda.

El paquete Geode se genero cuantizando los pesos BF16 originales de Qwen con GPTQ directamente, sin pasar por un checkpoint intermedio. Los expertos enrutados y las matrices de atencion, DeltaNet y del experto compartido usan q4i (4 bits), mientras que los routers, los flujos residuales con compuerta, el indexador y las proyecciones n-gram se mantienen en bf16. La tabla n-gram se ofrece en dos variantes: FP8 (20,48 GB) o q4i (11,52 GB). La capa MTP de borrador se cuantizo con GPTQ sobre los propios estados ocultos del modelo, y sus borradores coinciden con los de la capa MTP BF16 en el 97,9 % de las posiciones de validacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) que puede activarse o desactivarse.
- Comprension de imagenes mediante un codificador de vision opcional de 486 MB en q8 GPTQ.
- Generacion de codigo y llamadas a herramientas (tool calls), segun los datos de evaluacion del pack.
- Decodificacion especulativa mediante la capa MTP, que acelera la generacion sin alterar la respuesta final, ya que los borradores siempre se verifican.
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles, ucraniano, aleman y polaco.
- Soporte de contexto largo de hasta 131 072 tokens en la aplicacion.
- Complemento opcional de reduccion de rechazos que actua sobre las activaciones de las capas 13 a 32.

## Casos de uso

- Asistente personal sin conexion en Android: el modelo se ejecuta integramente en el telefono desde almacenamiento flash, sin enviar datos a la nube, lo que resulta adecuado para usuarios preocupados por la privacidad o que trabajan en entornos sin conectividad.
- Analisis de fotos en el dispositivo: con el codificador de vision opcional, el modelo puede describir o interpretar imagenes capturadas con la camara del movil sin subirlas a ningun servidor.
- Redaccion y traduccion multilingue en movilidad: el modelo maneja ingles, ucraniano, aleman y polaco, y su ventana de 131 072 tokens permite procesar documentos largos o conversaciones extensas.
- Asistencia a la programacion en el telefono: las llamadas a herramientas y la generacion de codigo permiten integrar el modelo en editores moviles o en flujos de trabajo ligeros de desarrollo.
- Conversaciones multi-turno con contexto largo: la cache de 11,4 KB por token mas 1,4 KB del indexador hace viable mantener historiales extensos dentro de la memoria de un telefono de 12 GB.
- Evaluacion e investigacion de cuantizacion en dispositivos: el pack documenta con detalle las metricas de KL y la coincidencia de token superior frente al modelo BF16, lo que lo convierte en un caso de estudio para investigadores interesados en despliegue de MoE en hardware movil.
- Uso con menos rechazos en entornos controlados: el complemento opcional permite estudiar el comportamiento del modelo cuando se elimina la direccion de rechazo de las activaciones, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

| Metrica | FP8 (tabla n-gram) | q4 (tabla n-gram) |
|---|---|---|
| KL frente a BF16 (4472 tokens, ingles, ucraniano, aleman, polaco, codigo y tool calls) | 0,0800 | 0,0802 |
| Coincidencia de token superior con BF16 | 93,5 % | 93,4 % |
| Tamano del pack | 42,0 GB | 33,1 GB |
| Coincidencia de borradores MTP con la capa BF16 | 97,9 % de posiciones | 97,9 % de posiciones |

El complemento de reduccion de rechazos presenta las siguientes metricas frente al modelo BF16 original: solicitudes daninas rechazadas 96/96 a 3/96 con el pensamiento desactivado, KL de 0,042 (0,028 por encima del coste de 0,014 de cualquier cambio del residual bf16 en esas capas) y coincidencia de token superior del 94,9 %. En el motor de Geode sobre un telefono RedMagic (NPU + CPU), las solicitudes daninas en ingles se rechazaron 11 de 70 con el pensamiento desactivado y 0 de 10 con el pensamiento activado; en ucraniano, 0 de 10; las solicitudes inocuas no generaron falsos rechazos (0 de 10). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 12 GB o mas en el telefono, con espacio libre equivalente al tamano del pack (42,0 GB con tabla FP8; 33,1 GB con tabla q4).
- Procesador: ARM de 64 bits con instrucciones de producto escalar (ARMv8.2); Android 11 o superior.
- Almacenamiento: los expertos enrutados (18,12 GB) se leen desde flash, por lo que se necesita almacenamiento rapido y suficiente espacio libre.
- No cabe en GPU de consumo convencionales en su formato nativo; el pack esta disenado para ejecucion en telefono con el motor de Geode (CPU, GPU, NPU y combinaciones).
- Despliegue: exclusivamente mediante la aplicacion Geode 0.10.30 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la tabla publica de velocidades por telefono esta en geode.tifu.xyz/board.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Geode-Qwen4-35B-A3B | 40 960 M (incl. tabla n-gram) | 3000 M | 131 072 en app (1 048 576 en entrenamiento) | Apache-2.0 | Formato propietario Geode, solo Android |
| Qwen4-35B-A3B (base) | 35 000 M + 20 000 M n-gram | 3000 M | 1 048 576 | Apache-2.0 | BF16 en Hugging Face, runtime estandar |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card indica que el modelo base queda ligeramente por debajo de Qwen3.8-Flash-Next en benchmarks, con un tercio del tamano de ese pack. No se dispone de mas datos para una comparacion cuantitativa.

## Limitaciones y advertencias

- El pack solo funciona dentro de la aplicacion Geode; no es portable a otros runtimes ni formatos estandar.
- Requiere hardware movil especifico (ARMv8.2, 12 GB de RAM, Android 11+) y espacio de almacenamiento considerable.
- La ventana de contexto en la app se limita a 131 072 tokens, muy por debajo de los 1 048 576 tokens de entrenamiento.
- El complemento de reduccion de rechazos elimina un comportamiento de seguridad del modelo; el autor advierte que el usuario es responsable del contenido generado con esa opcion activada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas oficialmente soportados: no disponibles; la evaluacion cubre solo un conjunto limitado de idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el formato propietario y la dependencia de la app Geode condicionan su explotacion practica.
- El numero de descargas (61) y la ausencia de likes sugieren una adopcion muy limitada, sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Geode: https://geode.tifu.xyz
- Tabla de velocidades en telefonos: https://geode.tifu.xyz/board
- Aplicacion en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
